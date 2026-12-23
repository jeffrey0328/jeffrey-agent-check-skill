"""Fixed gate check script for agent content (common / skill-authoring / agent-check norms).

When: agent-check.md § Flow — run at quick depth before using covered content,
full depth before updating it or on /agent-check. Scriptable checks live here;
the agent judges `review` findings and everything this script does not cover.
New repeatable checks are added to this file, not re-written as chat-only code.

Usage:
  python scripts/run_agent_check.py [--depth quick|full] [--agent NAME] [--no-fetch] [--json] [--skills-root PATH] [target ...]
  python scripts/run_agent_check.py --project PATH [--depth quick|full] [--json]
  python scripts/run_agent_check.py --plugin PATH [--depth quick|full] [--json]

Targets: skill folder names under the skills root, or absolute skill paths.
No targets = every global skill under the skills root (dirs with SKILL.md).
NAME is the lowercase name of the current agent app (default: environment variable
AGENT_APP). The `sync` check runs at both depths on every skill that is a git checkout:
it runs the workflow skill's scripts/git_state.py and maps its flags to findings.
Exit code: 1 when any must-fix finding exists, else 0.

Heuristics (language ratio, machine-local values, forbidden names) emit
`review` findings with context; the agent decides exceptions per the norms.
DEVLOG.md is the user's progress log (Chinese in practice) — language-exempt.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

CJK = re.compile(r"[\u4e00-\u9fff]")
ASCII_LETTER = re.compile(r"[A-Za-z]")
FENCE = re.compile(r"^(```|~~~)")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
BACKTICK_PATH = re.compile(r"`((?:references|examples|scripts)/[^`<>{}\s]+\.(?:md|py|ps1|sh|json|txt))`")
H2 = re.compile(r"^##\s+(.+?)\s*$", re.M)
HEADING = re.compile(r"^#{1,6}\s+")

FORBIDDEN_NAMES = re.compile(
    r"\b(cursor|claude\s*code|claude|codex|gemini|antigravity|copilot|workbuddy|trae|codebuddy)\b",
    re.I,
)
NAME_EXCEPTION = re.compile(
    r"(cursor\.com|cursor://|`cursor:|push-cursor|cursor-config|-u\s+cursor|add\s+cursor|CSS|Forbidden names|external-cli-dispatch)",
    re.I,
)
# Dispatch-target home: CLI names in this file are external tools the agent
# runs, not the host app (common.md § Agent-app names exemption).
NAME_EXEMPT_FILES = {"external-cli-dispatch.md"}
MACHINE_LOCAL = [
    (re.compile(r"\b[A-Za-z]:[\\/][\w.\- ]"), "drive-letter path"),
    (re.compile(r"/(?:home|Users)/[\w.\-]+"), "user home path"),
    (re.compile(r"\b(?:localhost|127\.0\.0\.1):\d+"), "local port"),
    (re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]+)"), "token"),
    (re.compile(r"\bBasic [A-Za-z0-9+/=]{16,}"), "embedded Basic credential"),
]
# A pronoun for the user is a review finding: the norm is "the user" every time.
USER_PRONOUN = re.compile(r"\b(?:he|his|him|himself|she|her)\b|(?<![其另别])[他她](?![人山国乡])", re.I)
USER_PRONOUN_EXAMPLE = re.compile(r"he / his|「他」")
SKIP_FILE_NAMES = {"local.md", "local.example.md"}
# Standard install locations and documented product defaults are generic, not
# machine-local: Program Files paths.
DEFAULT_PORTS = set()
# /home/box is the documented shared-agent-host alias (product AGENTS.md uses
# it as a fixed convention), not a per-machine secret.
DOCUMENTED_HOME_ALIASES = {"/home/box"}
# A cited path explicitly marked conditional is not a broken pointer.
OPTIONAL_PATH = re.compile(r"有的话|if present|if it exists", re.I)
# Historical logs record past file names, paths, and wording — exempt from
# language, pointer, and hygiene checks (they are records, not live guidance).
LOG_FILES = {"DEVLOG.md", "changelog.md", "error-log.md"}
# A rule↔enforcement table: a markdown table whose header names the rule and what
# enforces it, in either language (workflow skill corrections.md § The rule table).
RULE_TABLE_HEADER = re.compile(
    r"^\|\s*(?:rule|规则)\b[^|]*\|\s*(?:enforced by|enforcement|强制|由谁强制|执行方式)\b[^|]*\|",
    re.I,
)
TABLE_SEP = re.compile(r"^\|\s*:?-{2,}")
# An enforcement cell that names no mechanism: the agent confirms the rule is a
# judgment call and that the row records why.
# git_state.py flags (workflow skill scripts/git_state.py) -> severity and wording.
SYNC_SCRIPT = ("jeffrey-agent-workflow-skill", "scripts", "git_state.py")
SYNC_FLAGS = {
    "NO_REPO": ("must-fix", "not a git repository"),
    "NO_REMOTE": ("must-fix", "repository has no remote"),
    "FETCH_FAILED": ("must-fix", "fetch failed; the other sync flags are not judged"),
    "NOT_ON_EXPECTED": ("must-fix", "not resting on the branch it belongs on"),
    "BEHIND_REMOTE": ("must-fix", "behind its remote branch"),
    "BEHIND_TRUNK": ("must-fix", "does not contain the latest remote trunk"),
    "EDITING_PROTECTED": ("must-fix", "uncommitted edits sit on the trunk or a base branch; move them to a work branch"),
    "DIRTY": ("review", "uncommitted changes"),
    "UNPUSHED": ("review", "commits not pushed"),
    "ON_WORK_BRANCH": ("review", "on a work branch"),
    "NO_UPSTREAM": ("review", "branch is not on the remote yet"),
    "DETACHED": ("review", "HEAD is detached"),
}
SKILL_MENTION = re.compile(r"\bjeffrey-[a-z0-9]+(?:-[a-z0-9]+)*-skill\b")
SKILL_MENTION_SUFFIXES = {".md", ".py", ".ps1", ".yaml"}
UPDATE_LOOP_TEXT = re.compile(r"更新标准|update[ -]loop", re.I)
NO_MECHANISM = re.compile(r"^\s*(?:none|n/?a|prose|text only|judgment call|判断|文字|无|没有)\b", re.I)


def cjk_ratio(text: str) -> float:
    cjk = len(CJK.findall(text))
    letters = len(ASCII_LETTER.findall(text))
    return cjk / (cjk + letters) if cjk + letters else 0.0


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:]
    return text


def strip_inline_code(text: str) -> str:
    # Backticked spans are identifiers (paths, commands, folder names), not prose.
    return re.sub(r"`[^`\n]*`", "", text)


def strip_fences(text: str) -> str:
    out, in_fence = [], False
    for line in text.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def frontmatter_field(text: str, field: str) -> str | None:
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    block = text[3:end]
    m = re.search(rf"^{field}:\s*(.*)$", block, re.M)
    if not m:
        return None
    value = m.group(1).strip()
    if value in (">", "|", ">-", "|-"):
        lines = []
        for line in block[m.end():].splitlines():
            if line.startswith((" ", "\t")):
                lines.append(line.strip())
            elif line.strip():
                break
        value = " ".join(lines)
    return value.strip("'\"")


class Report:
    def __init__(self, target: Path):
        self.target = target
        self.findings: list[dict] = []

    def add(self, check: str, severity: str, detail: str, file: str = "", line: int = 0):
        self.findings.append(
            {"check": check, "severity": severity, "detail": detail, "file": file, "line": line}
        )

    def must_fix(self, check: str, detail: str, file: str = "", line: int = 0):
        self.add(check, "must-fix", detail, file, line)

    def review(self, check: str, detail: str, file: str = "", line: int = 0):
        self.add(check, "review", detail, file, line)


def iter_text_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix not in {".md", ".txt", ".py", ".ps1", ".sh", ".json"}:
            continue
        rel = path.relative_to(root)
        if any(part.startswith(".") or part in {"node_modules", "__pycache__"} for part in rel.parts):
            continue
        if path.name in SKIP_FILE_NAMES or path.name in LOG_FILES or path.name.endswith("-spec.md"):
            continue
        yield path


def check_language(report: Report, path: Path, rel: str, expect: str):
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        report.must_fix("encoding", f"{rel} is not valid UTF-8", rel)
        return
    body = strip_inline_code(strip_fences(strip_frontmatter(text)))
    ratio = cjk_ratio(body)
    if expect == "en":
        # Headings are live guidance, not quoted keywords: English-only even when
        # the body ratio stays low (a few bilingual headings otherwise slip through).
        in_fence = False
        in_front = text.startswith("---")
        for i, line in enumerate(text.splitlines(), 1):
            if in_front:
                if i > 1 and line.strip() == "---":
                    in_front = False
                continue
            if FENCE.match(line):
                in_fence = not in_fence
                continue
            if not in_fence and HEADING.match(line) and CJK.search(line):
                report.must_fix("heading-language", f"{rel} heading must be English-only: {line.strip()[:60]}", rel, i)
    if expect == "zh" and ratio < 0.15:
        report.must_fix("language", f"{rel} must be Chinese (default human page); CJK ratio {ratio:.2f}", rel)
    elif expect == "en":
        if ratio > 0.20:
            report.must_fix("language", f"{rel} must be English; CJK ratio {ratio:.2f}", rel)
        elif ratio > 0.10:
            report.review("language", f"{rel} CJK ratio {ratio:.2f} — confirm English body", rel)


def check_links(report: Report, root: Path, path: Path, rel: str):
    text = path.read_text(encoding="utf-8")
    in_fence = False
    for i, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue  # fenced blocks hold templates/examples, not live links
        prose = re.sub(r"`[^`\n]*`", "", line)  # inline code spans hold link examples
        for m in LINK.finditer(prose):
            target = m.group(1).split("#")[0]
            if not target or re.match(r"^[a-z]+:", target) or target.startswith("<"):
                continue
            if not (path.parent / target).exists():
                report.must_fix("pointer", f"broken link → {target}", rel, i)
        for m in BACKTICK_PATH.finditer(line):
            target = m.group(1)
            if "*" in target:
                continue
            if OPTIONAL_PATH.search(line):
                continue
            if re.search(r"`(?:jeffrey-[a-z0-9-]+-skill|stride-[a-z0-9-]+)`", line):
                continue  # cross-skill citation — resolved by the agent, not this tree
            if not (root / target).exists() and not (path.parent / target).exists():
                report.must_fix("pointer", f"cited path missing → {target}", rel, i)


def check_hygiene(report: Report, path: Path, rel: str):
    text = path.read_text(encoding="utf-8")
    for i, line in enumerate(text.splitlines(), 1):
        for pattern, label in MACHINE_LOCAL:
            for m in pattern.finditer(line):
                snippet = m.group(0)
                start = m.start()
                if "<" in line[max(0, start - 1):start + len(snippet) + 1]:
                    continue
                if label == "drive-letter path" and re.search(r"Program Files", line, re.I):
                    continue
                if label == "local port" and snippet.rsplit(":", 1)[-1] in DEFAULT_PORTS:
                    continue
                if label == "user home path" and snippet in DOCUMENTED_HOME_ALIASES:
                    continue
                report.review("machine-local", f"possible {label}: {snippet!r} — confirm or move to local.md", rel, i)
        if path.suffix == ".md" and not USER_PRONOUN_EXAMPLE.search(line):
            for m in USER_PRONOUN.finditer(strip_inline_code(line)):
                report.review("user-pronoun", f"pronoun {m.group(0)!r} — if it points at the user, write \"the user\" (用户)", rel, i)
        if path.suffix == ".md" and path.name not in NAME_EXEMPT_FILES and not NAME_EXCEPTION.search(line):
            for m in FORBIDDEN_NAMES.finditer(line):
                report.review("agent-name", f"forbidden app name {m.group(0)!r} — confirm exception or rewrite", rel, i)


def check_rule_enforcement(report: Report, path: Path, rel: str):
    """When: a project AGENTS.md at full depth — every rule names what enforces it."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return
    found = in_fence = in_table = False
    for number, line in enumerate(lines, 1):
        if FENCE.match(line):
            in_fence, in_table = not in_fence, False
            continue
        if in_fence:
            continue
        if RULE_TABLE_HEADER.match(line):
            found, in_table = True, True
            continue
        if not in_table:
            continue
        if not line.lstrip().startswith("|"):
            in_table = False
            continue
        if TABLE_SEP.match(line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        rule_cell, enforcement = cells[0], cells[1]
        if not rule_cell:
            report.must_fix("rule-enforcement", f"{rel} table row has no rule", rel, number)
        elif not enforcement:
            report.must_fix("rule-enforcement", f"rule {rule_cell[:40]!r} has no enforcement entry", rel, number)
        elif NO_MECHANISM.match(enforcement):
            report.review(
                "rule-enforcement",
                f"rule {rule_cell[:40]!r} names no mechanism — confirm it is a judgment call and that the row records why",
                rel, number,
            )
    if not found:
        report.review("rule-enforcement", f"{rel} has no rule↔enforcement table", rel)


def check_readme_pair(report: Report, root: Path, depth: str):
    zh, en = root / "README.md", root / "README-EN.md"
    if not zh.is_file():
        report.must_fix("structure", "README.md (Chinese default) missing", "README.md")
    if not en.is_file():
        report.must_fix("structure", "README-EN.md (English companion) missing", "README-EN.md")
    if (root / "README.zh.md").exists():
        report.must_fix("structure", "legacy README.zh.md present — migrate to README.md (zh) + README-EN.md (en)", "README.zh.md")
    for path, other, label in ((zh, "README-EN.md", "English"), (en, "README.md", "中文")):
        if not path.is_file():
            continue
        head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:6])
        if f"]({other})" not in head:
            report.must_fix("readme-link", f"{path.name} lacks top link [{label}]({other})", path.name)
    if zh.is_file():
        check_language(report, zh, "README.md", "zh")
    if en.is_file():
        check_language(report, en, "README-EN.md", "en")
    if depth != "full":
        return
    specs = (
        (zh, ["安装", "功能介绍", "怎么用", "常见改动"], "仓库：", "步骤"),
        (en, ["Install", "Features", "How to use", "Common changes"], "Repo:", "Steps"),
    )
    for path, order, repo_key, steps_key in specs:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        heads = H2.findall(text)
        if not heads or heads[0] != order[0]:
            report.must_fix("readme-order", f"first H2 must be {order[0]!r}, got {heads[:1]}", path.name)
        positions = []
        for want in order:
            if want not in heads:
                report.must_fix("readme-order", f"missing H2 {want!r}", path.name)
            else:
                positions.append(heads.index(want))
        if positions != sorted(positions):
            report.must_fix("readme-order", f"H2 order must be {' → '.join(order)}", path.name)
        if positions:
            block = heads[positions[0] + 1:positions[-1] + 1] if len(positions) > 1 else []
            allowed = set(order)
            for extra in block:
                if extra not in allowed:
                    report.must_fix("readme-order", f"unexpected H2 {extra!r} inside the three content sections", path.name)
        first = heads[0] if heads else ""
        if first:
            m = re.search(rf"^##\s+{re.escape(first)}\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
            section = m.group(1) if m else ""
            fence = re.search(r"```[^\n]*\n(.*?)```", section, re.S)
            if not fence:
                report.must_fix("install-prompt", "Install section lacks a fenced agent prompt", path.name)
            else:
                body = fence.group(1)
                if repo_key not in body or steps_key not in body:
                    report.must_fix("install-prompt", f"prompt must contain {repo_key!r} and {steps_key!r}", path.name)
            if "git clone" in section:
                report.must_fix("install-prompt", "no human git clone command in Install", path.name)


def check_sync(report: Report, root: Path, skills_root: Path, agent: str | None, fetch: bool):
    """When: every skill that is a git checkout, both depths ? level with the remote."""
    if not (root / ".git").exists():
        return
    if not agent:
        report.review("sync", "sync check skipped: --agent / AGENT_APP is not set")
        return
    script = skills_root.joinpath(*SYNC_SCRIPT)
    if not script.is_file():
        report.review("sync", f"sync check skipped: {'/'.join(SYNC_SCRIPT)} not found under the skills root")
        return
    cmd = [sys.executable, str(script), "--repo", str(root), "--agent", agent, "--json"]
    if not fetch:
        cmd.append("--no-fetch")
    try:
        run = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        state = json.loads(run.stdout)
    except (OSError, subprocess.TimeoutExpired, ValueError) as exc:
        report.review("sync", f"sync check could not run: {type(exc).__name__}")
        return
    facts = state.get("facts", {})
    for flag in state.get("flags", []):
        severity, text = SYNC_FLAGS.get(flag, ("review", f"unknown flag {flag}"))
        where = f" (on {facts['branch']}, belongs on {facts['expected']})" if facts.get("branch") and facts.get("expected") else ""
        report.add("sync", severity, f"{flag}: {text}{where}")


DEVLOG_STAMP = re.compile(r"^## (\d{4}-\d{2}-\d{2}) (\d{2}:\d{2})\b")
TIER_SCRIPT = ("jeffrey-agent-workflow-skill", "scripts", "tier_check.py")


def check_devlog_order(report: Report, path: Path):
    """When: every skill and project, both depths. The title line comes first, entries run newest first."""
    lines = path.read_text(encoding="utf-8").splitlines()
    first = next((i for i, l in enumerate(lines) if l.strip()), None)
    for i, l in enumerate(lines):
        if re.match(r"^# \S", l) and i != first:
            report.must_fix("devlog-order", "entries sit above the title line: the title comes first", path.name, i + 1)
            break
    stamps = [(i + 1, m.group(1) + " " + m.group(2)) for i, l in enumerate(lines) if (m := DEVLOG_STAMP.match(l))]
    for (_, older), (line_no, newer) in zip(stamps, stamps[1:]):
        if newer > older:
            report.must_fix("devlog-order", f"entry {newer} sits below the older entry {older}: newest first", path.name, line_no)
            break


def check_tiers(report: Report, root: Path, skills_root: Path, agent: str | None):
    """When: every project check. The model tiers are set in the current agent; says whether the project has an override file."""
    if not agent:
        report.review("tiers", "tier check skipped: --agent / AGENT_APP is not set")
        return
    script = skills_root.joinpath(*TIER_SCRIPT)
    if not script.is_file():
        report.review("tiers", f"tier check skipped: {'/'.join(TIER_SCRIPT)} not found under the skills root")
        return
    cmd = [sys.executable, str(script), "--agent", agent, "--project", str(root), "--json"]
    try:
        run = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        data = json.loads(run.stdout)
    except (OSError, subprocess.TimeoutExpired, ValueError) as exc:
        report.review("tiers", f"tier check could not run: {type(exc).__name__}")
        return
    for f in data.get("findings", []):
        text = f["text"] if f["severity"] != "info" else "info: " + f["text"]
        report.add("tiers", "must-fix" if f["severity"] == "must-fix" else "review", f"{f['code']}: {text}")


def check_skill_mention(report: Report, root: Path, skills_root: Path):
    """When: every skill, both depths — a skill name cited in the text must be an installed skill."""
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix not in SKILL_MENTION_SUFFIXES or path.name == "DEVLOG.md":
            continue
        rel = path.relative_to(root)
        if any(part in {".git", "__pycache__"} for part in rel.parts):
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        seen = set()
        for i, line in enumerate(lines, 1):
            for m in SKILL_MENTION.finditer(line):
                name = m.group(0)
                if name in seen:
                    continue
                seen.add(name)
                if not (skills_root / name).is_dir():
                    report.review("skill-mention", f"mentions skill {name}, which is not installed", rel.as_posix(), i)


def check_evolving_loop(report: Report, root: Path):
    """When: every skill whose kind.txt is 演进, both depths — an update loop is documented."""
    kind = root / "kind.txt"
    if not kind.is_file() or kind.read_text(encoding="utf-8").strip() != "演进":
        return
    refs = root / "references"
    if any((refs / n).is_file() for n in ("update-loop.md", "learn-from-runs.md")):
        return
    candidates = [root / "SKILL.md"]
    if refs.is_dir():
        candidates += [p for p in sorted(refs.glob("*.md")) if p.name != "cross-reference.md"]
    for path in candidates:
        try:
            if path.is_file() and UPDATE_LOOP_TEXT.search(path.read_text(encoding="utf-8")):
                return
        except UnicodeDecodeError:
            continue
    report.review("evolving-loop", "evolving skill without a documented update loop", "kind.txt")


DESCRIPTION_FRONT = 300


def check_description(report: Report, desc: str):
    """When: every skill check. The app's skill listing cuts a description near this length, so the trigger must sit in front of it."""
    head = desc[:DESCRIPTION_FRONT]
    if not re.search(r"\b(load|use|whenever|when|before)\b|当|触发|加载", head, re.I):
        report.review("description", f"first {DESCRIPTION_FRONT} chars do not state when to load the skill", "SKILL.md")



def check_skill(root: Path, depth: str, skills_root: Path, agent: str | None, fetch: bool) -> Report:
    report = Report(root)
    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        report.must_fix("structure", "SKILL.md missing")
        return report
    text = skill_md.read_text(encoding="utf-8")
    name = frontmatter_field(text, "name")
    if name != root.name:
        report.must_fix("id", f"frontmatter name {name!r} != folder {root.name!r}", "SKILL.md")
    description = frontmatter_field(text, "description")
    if not description:
        report.must_fix("structure", "frontmatter description missing", "SKILL.md")
    else:
        check_description(report, re.sub(r"\s+", " ", description).strip())
    if re.search(r"^disable-model-invocation:\s*true\s*$", text.split("\n---", 1)[0], re.M):
        report.review("description", "disable-model-invocation: true — never loaded from its description; confirm manual-only was chosen", "SKILL.md")
    if not re.fullmatch(r"jeffrey-[a-z0-9]+(?:-[a-z0-9]+)*-skill|stride-[a-z0-9]+(?:-[a-z0-9]+)*", root.name):
        report.must_fix("id", f"global skill id pattern broken: {root.name}")
    try:
        url = subprocess.run(
            ["git", "-C", str(root), "remote", "get-url", "origin"],
            capture_output=True, text=True, timeout=10,
        ).stdout.strip()
        if url:
            repo = url.rstrip("/").rsplit("/", 1)[-1].removesuffix(".git")
            if repo != root.name:
                report.must_fix("id", f"origin repo {repo!r} != folder {root.name!r}")
    except (OSError, subprocess.TimeoutExpired):
        pass
    kind = root / "kind.txt"
    if not kind.is_file() or kind.read_text(encoding="utf-8").strip() not in {"演进", "底本"}:
        report.must_fix("structure", "kind.txt missing or not one line 演进 / 底本", "kind.txt")
    devlog = root / "DEVLOG.md"
    if not devlog.is_file():
        report.must_fix("structure", "DEVLOG.md (Chinese update log) missing", "DEVLOG.md")
    else:
        check_language(report, devlog, "DEVLOG.md", "zh")
        check_devlog_order(report, devlog)
    xref = root / "references" / "cross-reference.md" if (root / "references").is_dir() else root / "cross-reference.md"
    if not xref.is_file():
        report.must_fix("structure", "cross-reference.md missing", str(xref.relative_to(root)))
    examples = root / "examples"
    if not examples.is_dir() or not any(examples.iterdir()):
        report.must_fix("structure", "examples/ missing or empty (layer 3)", "examples/")
    check_readme_pair(report, root, depth)
    check_sync(report, root, skills_root, agent, fetch)
    check_skill_mention(report, root, skills_root)
    check_evolving_loop(report, root)
    if depth == "full":
        body = strip_frontmatter(text)
        if len(body.splitlines()) > 100 or len(body) > 4000:
            report.review("thin-hub", f"hub body {len(body.splitlines())} lines / {len(body)} chars — keep routing-only", "SKILL.md")
    for path in iter_text_files(root):
        rel = path.relative_to(root).as_posix()
        if path.suffix == ".md":
            check_links(report, root, path, rel)
            if rel not in {"README.md", "README-EN.md", "DEVLOG.md"}:
                check_language(report, path, rel, "en")
        if path.suffix in {".md", ".py", ".ps1", ".sh", ".json", ".txt"}:
            check_hygiene(report, path, rel)
    return report


def check_project(root: Path, depth: str, skills_root: Path, agent: str | None) -> Report:
    report = Report(root)
    check_tiers(report, root, skills_root, agent)
    if (root / "DEVLOG.md").is_file():
        check_devlog_order(report, root / "DEVLOG.md")
    for required in ("README.md", "README-EN.md", "DEVLOG.md", "AGENTS.md"):
        if not (root / required).is_file():
            report.must_fix("structure", f"{required} missing", required)
    check_readme_pair(report, root, "quick")
    for name in ("AGENTS.md",):
        path = root / name
        if path.is_file():
            check_language(report, path, name, "en")
            check_links(report, root, path, name)
            check_hygiene(report, path, name)
            if depth == "full":
                check_rule_enforcement(report, path, name)
    return report


def check_plugin(root: Path) -> Report:
    """Check the portable layout and identity of an authored plugin package."""
    report = Report(root)
    manifest_path = root / "plugin.json"
    if not manifest_path.is_file():
        report.must_fix("plugin-root", "portable plugin.json missing at the plugin directory root", "plugin.json")
        return report

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as error:
        report.must_fix("plugin-manifest", f"cannot read portable manifest: {error}", "plugin.json")
        return report
    if not isinstance(manifest, dict):
        report.must_fix("plugin-manifest", "portable manifest must be a JSON object", "plugin.json")
        return report

    name = manifest.get("name")
    if name != root.name:
        report.must_fix("plugin-id", f"manifest name {name!r} != plugin folder {root.name!r}", "plugin.json")
    if not isinstance(name, str) or not re.fullmatch(r"(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]{0,62}[a-z0-9])?", name):
        report.must_fix("plugin-id", f"invalid portable plugin ID: {name!r}", "plugin.json")

    schema = manifest.get("$schema")
    if not isinstance(schema, str) or not re.fullmatch(r"https://agent-plugins\.org/schemas/[^/]+/plugin\.schema\.json", schema):
        report.must_fix("plugin-schema", "root manifest must declare the Agent Plugins schema", "plugin.json")

    for overlay in sorted(root.glob(".*-plugin/plugin.json")):
        relative = overlay.relative_to(root).as_posix()
        try:
            data = json.loads(overlay.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError) as error:
            report.must_fix("plugin-manifest", f"cannot read compatibility manifest: {error}", relative)
            continue
        if not isinstance(data, dict) or data.get("name") != name:
            report.must_fix("plugin-id", f"compatibility manifest must use plugin ID {name!r}", relative)

    mcp_path = root / "mcp.json"
    if mcp_path.is_file():
        try:
            mcp = json.loads(mcp_path.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError) as error:
            report.must_fix("plugin-mcp", f"cannot read portable MCP config: {error}", "mcp.json")
        else:
            expected = schema.replace("/plugin.schema.json", "/mcp.schema.json") if isinstance(schema, str) else None
            if not isinstance(mcp, dict) or mcp.get("$schema") != expected or not isinstance(mcp.get("mcpServers"), dict):
                report.must_fix("plugin-mcp", "root MCP config must use the matching Agent Plugins schema and mcpServers object", "mcp.json")
    return report


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("targets", nargs="*", help="skill folder names or absolute paths")
    parser.add_argument("--skills-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--depth", choices=["quick", "full"], default="quick")
    domains = parser.add_mutually_exclusive_group()
    domains.add_argument("--project", action="store_true", help="treat targets as project repos")
    domains.add_argument("--plugin", action="store_true", help="treat targets as authored plugin directories")
    parser.add_argument("--agent", default=os.environ.get("AGENT_APP") or None, help="lowercase agent app name (default: AGENT_APP)")
    parser.add_argument("--no-fetch", action="store_true", help="sync check: skip git fetch")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if args.project or args.plugin:
        roots = [Path(t).resolve() for t in args.targets]
        if not roots:
            parser.error("--project or --plugin needs at least one target path")
        reports = [check_plugin(r) if args.plugin else check_project(r, args.depth, args.skills_root, args.agent) for r in roots]
    else:
        if args.targets:
            roots = []
            for t in args.targets:
                p = Path(t)
                roots.append(p.resolve() if p.is_absolute() or p.exists() else args.skills_root / t)
        else:
            roots = sorted(
                d for d in args.skills_root.iterdir()
                if d.is_dir() and (d / "SKILL.md").is_file() and not d.name.startswith(".")
            )
        reports = [check_skill(r, args.depth, args.skills_root, args.agent, not args.no_fetch) for r in roots]

    must_fix = sum(1 for r in reports for f in r.findings if f["severity"] == "must-fix")
    if args.json:
        print(json.dumps(
            {"depth": args.depth, "must_fix": must_fix,
             "results": [{"target": str(r.target), "findings": r.findings} for r in reports]},
            ensure_ascii=False, indent=2,
        ))
    else:
        for r in reports:
            fixes = [f for f in r.findings if f["severity"] == "must-fix"]
            reviews = [f for f in r.findings if f["severity"] == "review"]
            print(f"{r.target.name}: {'PASS' if not fixes else f'{len(fixes)} must-fix'}"
                  f"{f', {len(reviews)} review' if reviews else ''}")
            for f in r.findings:
                loc = f"{f['file']}:{f['line']}" if f["line"] else f["file"]
                print(f"  [{f['severity']}] {f['check']}: {f['detail']}" + (f"  ({loc})" if loc else ""))
        print(f"total must-fix: {must_fix}")
    return 1 if must_fix else 0


if __name__ == "__main__":
    sys.exit(main())