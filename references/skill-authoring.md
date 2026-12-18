# Agent Skill authoring workflow

Read this when **creating or updating** any Agent Skill. Shared norms — structure principles, file language, wording, body writing, human-page pair — are `references/common.md`; read that first. This file adds what is specific to a skill. For large-repo exploration, also read **`repo-exploration.md`**. Checks run through the gate in `references/agent-check.md`; sync after an update: `references/sync-on-update.md`.

**读法:** § Exploration checklist before editing; § File roles / § Three layers / § Thin hub for shape; § README / § Install prompt for human pages; § Global skill id / § Spoken names / § Description / § Auto-invocation for naming and triggering; § Skill kind / § Experience records for rewrite policy; § Synchronize / § Post-write brief before closing.

## Exploration checklist (required)

Before editing `SKILL.md` or other skill content, read-only exploration in this order:

1. Source paths, modules, and call chains the user named.
2. In-repo **examples** (`examples/`, `samples/`, tests, similar skills).
3. In-repo **docs** (`README`, `docs/`, `*.md`, inline comments).

**关联记录 first:** before editing any skill, read **that skill's** `cross-reference.md`. Before editing this skill's files, read **this** skill's `cross-reference.md`. After changing any cross-reference, update the matching record.

Write only from what you read. Prefer repo-local facts; use **web search** only when the user allows **and** the gap is not a repo-local fact. If information is missing: **list gaps** and ask for paths or excerpts.

**Must not** (overlaps above): guess APIs/paths/behavior without reading; invent to fill gaps; routine web search for repo-local facts.

**Large repos**: follow **`repo-exploration.md`**—scoped tools; no whole-tree recursive scans.

## File roles (canonical)

**Every skill must carry these companion files.** This skill owns the requirement; no other skill restates it. The check (`references/agent-check.md`) marks a missing companion must-fix, and § Synchronize companion files on create/update keeps them aligned.

| Path | Audience | Role |
|------|----------|------|
| `SKILL.md` | Agent | **Thin** English hub: routing + Commands (+ few always-on bullets) |
| `references/` | Agent | Long workflows, full Must/Must-not, DoD, file indexes — **read on demand** |
| `references/cross-reference.md` | Agent | 关联记录 — who references each tracked file (whole/§); read before editing, update after |
| `README.md` | Human | Chinese README — **required**, the default human page; link to `README-EN.md` |
| `README-EN.md` | Human | English README — **required**; link to `README.md` |
| `DEVLOG.md` | Human | Chinese update log — **required**; newest entry first, one entry per meaningful update |
| `kind.txt` | Agent | Rewrite policy: one line `演进` or `底本` — § Skill kind |
| `<agent>-spec.md` | Agent | Optional, **only on that agent app's branch** of the skill repo: the part only that app understands. Indexed from `SKILL.md` by the naming rule alone — see § Agent-specific spec file |
| `memory/` | Agent | Experience records of an evolving skill — § Experience records |
| `examples/` | Both | Layer-3 cases (see **Three layers**) |
| `scripts/` | Agent / local | Bound to flags / SKILL actions |

The shared pair requirement, the update-log entry format and file language are `references/common.md` § Human pages and update log / § File language.

## Three layers (required)

Every skill has **at least** these three layers. The hub (layer 1) indexes the other two. Extra dirs are allowed when the skill's work needs them.

| Layer | Default path | Role |
|-------|--------------|------|
| **1 Index** | `SKILL.md` | Route / Commands only. A short Layers table names layer-2 and layer-3 paths. |
| **2 Content** | `references/` | Playbooks, norms, DoD. Domain aliases: `modules/`, `standards/`. |
| **3 Cases** | `examples/` | Concrete worked examples the agent can copy. If cases already live in `templates/`, `modules/*/code-templates.md`, or `standards/*模板*`, `examples/` still holds a `case-index.md` that points at them. |

**Optional extras** (only when the skill's content needs them): `scripts/` / `tools/` (runnable), code next to playbooks.

A stub `examples/agent-snippet.md` that only says "load the skill → read X" does **not** count as layer 3. Write a real case or a `case-index.md`.

## Prefer static skill assets (required when **using or authoring** any skill)

When a skill workflow would **dynamically write code** (ad-hoc Shell that grows into a script, one-off `.py`/`.ps1` in the workspace, helpers reinvented each run), **judge staticizability first**.

| Signal → staticize into the **owning skill** | Keep dynamic (do not pollute the skill) |
|----------------------------------------------|-----------------------------------------|
| Same purpose / flags / inputs across runs or machines | Truly one-shot for this chat only |
| Agent (or human) will need it again for this skill's Commands / Route | Tied to one user project's product code, not the skill |
| Stable enough to version next to `SKILL.md` | Secrets, machine-only paths, or ephemeral debug |

**When staticizable — Must:**

1. **Add** the asset under the skill that owns the workflow: `scripts/` (runnable, bound to a Command/flag), `examples/` (templates to adapt), or `references/` (documented snippets).
2. **Document when to use**: Commands / Route row, and/or a short **When** in the script header or the matched `references/*.md` section.
3. **Sync companions** if humans need the new action (`README.md` + `README-EN.md`, `DEVLOG.md` entry) — same as § Synchronize companion files.
4. Tell the user what was added and the **when** trigger.

**Must not:** Re-invent the same helper as chat-only dynamic code every session when it belongs in that skill. *(← Must: prefer static + document when)*

Authoring check: new repeatable automation → ship static + when as the documented path.

## Thin hub / slash-attach budget (required when creating **any** skill)

Applies to **every** Agent Skill created or materially reshaped under this workflow — not only `jeffrey-agent-check-skill`.

**Product fact:** `/skill-name` and `@skill-name` paste the **entire** hub `SKILL.md` into that user turn. Agents cannot lazy-load the pasted body. Description-only auto-attach (no slash) lists the skill without pasting the hub.

| Must | Must not *(← overlapping Must)* |
|------|----------------------------------|
| Keep `SKILL.md` **routing-only**: frontmatter `description`, purpose one-liner, Commands, Route table, optional ≤5 always-on bullets | Stuff full Must/Must-not lists, Definition of Done checklists, large file indexes, or long procedures into `SKILL.md` *(← thin hub)* |
| Put long agent content in `references/*.md` and route to them; after attach, read the matched reference(s) the task needs (by section when long) | Read every `references/*.md` or the whole skill tree in full by default on attach *(← route + partial read)* |
| Prefer a dedicated norms/DoD file when the hub would otherwise bloat (e.g. `references/hub-norms.md` or `references/<domain>-norms.md`) | Duplicate the same long norms in both hub and references *(← single source in references)* |

**Shape checklist (create / update):**

1. Frontmatter `description` (triggers) — what auto-attach exposes every turn.
2. Hub body = Commands + Route (+ minimal Always). Target: short enough that a slash paste is cheap (rough guide: prefer well under ~100 lines / ~4K characters of hub body).
3. Norms, DoD, indexes, multi-step playbooks → `references/`.
4. Long reference files: top **读法** / when→which `##` table — see `references/common.md` § Partial read.
5. **Three layers:** hub indexes content + cases — § Three layers. Missing `examples/` or a stub-only examples dir is unfinished.

Reference layout: this hub's thin `SKILL.md` + `references/hub-norms.md`. Layout example: `examples/three-layer-layout.md`. Wording example for Workflow / Norms: `examples/agent-snippet.md`.

## README at skill root (required)

The shared requirement — Chinese default `README.md` plus English `README-EN.md`, same facts, mutual top links — is `references/common.md` § Human pages and update log. This section adds the skill-specific shape. The check marks a missing file, a missing link between them, or a wrong section order must-fix.

| File | Language | Entry to the other (first line after the `#` title) |
|------|----------|-----------------------------------------------------|
| `README.md` | Chinese (default) | `[English](README-EN.md)` |
| `README-EN.md` | English | `[中文](README.md)` |

**Section order** (both files, same sequence):

1. **简介** — untitled prose right after the language link. One short paragraph: what the skill is.
2. **安装方法** — first H2: Chinese `## 安装` / English `## Install`. One short line: install **through the current agent**. Then **one fenced prompt** in **that file's language** (`README.md` Chinese, `README-EN.md` English). The prompt **must** include the git URL and the install steps. Do **not** give a human `git clone` command. Extra install-only notes (e.g. `-setupproject`) may follow the fence, still inside this H2.
3. **具体内容介绍** — **exactly three** H2s, all written for **the person using the skill**: what it can do, how to use it, then how to change it. English: `## Features`, `## How to use`, `## Common changes`. Chinese: `## 功能介绍`, `## 怎么用`, `## 常见改动`. Nothing else belongs in this block.
4. **其他内容** — extras that are not install and not those three (e.g. Privacy).

**`Features` / `功能介绍` (required)** — what this skill can do, as a short bullet list (about 3–8 items). Each bullet is one capability a person would recognize. Write outcomes, not file names.

**`How to use` / `怎么用` (required)** — how a person triggers this skill, and *when* it fires, in one place:

- One lead line: resident / auto-attach vs `@<name>` vs keywords. Resident: say so plainly (no `@` needed).
- Then a two-column table: **你说什么 / You say** → **会发生什么 / What happens**. Rows are what the person types or says (`/flag`, `@<name>`, a plain request), never internal file paths.
- Fold "when it applies" into this section — do **not** add a separate `When` / `何时` or `How to invoke` / `怎么调用` H2. If the skill only fires in narrow cases, say so in the lead line.

**`Common changes` / `常见改动` (required)** — how the user changes this skill's own content, as a two-column table:

| Column | Content |
|--------|---------|
| 想改什么 / What to change | The user-visible knob: this skill's norms, its checking standards, its templates, its data store, its output paths, its triggers |
| 对 Agent 说 / Say to the agent | One sentence a person can paste. The agent locates the file itself |

Cover every knob a user actually wants to turn in that skill. Name a file only as a trailing hint after the intent, never as the row key. Write the say-to-the-agent sentence in **that README's language** (Chinese in `README.md`, English in `README-EN.md`).

**Must not:** Add any other H2 to 具体内容介绍 — no `When` / `何时`, no `How to invoke` / `怎么调用`, no `What it does` / `做什么`, no file-roles / file-inventory / layout table (`File roles`, `文件角色`, `Layout`, `目录`). One-line purpose stays in the 简介 paragraph; capabilities go in `功能介绍`; trigger timing goes in `怎么用`; file roles are agent-facing (§ File roles + the skill's `references/hub-norms.md` File index). *(← Must: 具体内容 = 功能介绍 + 怎么用 + 常见改动)*

**Must not:** Put `## What` / `## 做什么` before Install; or give a standalone `git clone` as the install method. *(← Must: 简介 → 通过 Agent 安装提示词 → 具体内容 → 其他)*

Include at minimum (split across those four blocks):

- Intro paragraph (purpose and outcomes).
- Install: agent prompt with git URL + steps — § Install prompt.
- `功能介绍`: what it can do. `怎么用`: how it is triggered and when it fires. `常见改动`: how to ask the agent to change its norms, standards, templates, and data.

## Install prompt (required)

`## Install` / `## 安装` is **install through the current agent**. After one short intro line, one fenced prompt in **that README's language**.

The prompt **must** include:

1. The skill folder name.
2. The git URL (`Repo:` / `仓库：https://…/*.git`).
3. Numbered **Steps** / **步骤**: first read **this** agent app's skill spec; then clone into that app's default skills path (folder name = skill name); then adapt only the bind points. Paths come from that spec.

Chinese intro + Chinese prompt in `README.md`. English intro + English prompt in `README-EN.md`. Same facts; do **not** paste the English block into `README.md`.

Fill `<name>` and `<repo.git>`.

Chinese (`README.md`):

```
请把 skill「<name>」安装到你当前所在的 Agent 应用。
仓库：https://github.com/<owner>/<repo>.git
步骤：
1. 先读取并遵守你当前这个 Agent 的 skill 规范（安装目录、frontmatter、挂载方式、项目指针、人类页要求）。未读到该规范之前不要改文件。不要凭记忆套用某一个 Agent 产品的路径和字段。
2. 按该规范把该仓库克隆到当前 Agent 的默认 skills 路径，文件夹名用「<name>」。
3. 再按该规范改本 skill 里需要对接到当前 Agent 的部分。不要通读 references/、examples/ 里的流程正文。
```

English (`README-EN.md`):

```
Install the skill "<name>" into the agent app you are currently running in.
Repo: https://github.com/<owner>/<repo>.git
Steps:
1. First read and follow this agent app's current skill spec (install directory, frontmatter, how skills are attached, project pointers, human-page requirements). Do not edit files until that spec is read. Do not apply another agent product's paths or fields from memory.
2. Following that spec, clone this repo into this agent app's default skills path, using the folder name "<name>".
3. Then change only the parts of this skill that must bind to the current agent, following that spec. Do not read through the process prose in references/ or examples/.
```

**Must:** `README.md` uses the Chinese prompt; `README-EN.md` uses the English prompt (git URL + steps + spec first).

**Must not:** Put a human `git clone` command in Install, put an English prompt in `README.md`, or start installing before the current agent's spec is read. *(← Must: one agent prompt per language; spec first)*

## Agent-specific spec file (required when updating any skill)

The wording ban and its exceptions are `references/common.md` § Wording. This section is the mechanism for the one file where an agent app name may appear.

A skill repo can be referenced by several agent apps (each app's skills parent repo pins it). The part only one agent app understands lives on that app's own **base branch** of the skill repo (the trunk plus that agent's specific files; branch set and work-branch naming are shared rules written with `<agent>` placeholders in `jeffrey-agent-workflow-skill` `references/git-workflow.md` § Git workflow), as **one file in the skill folder root**, and nowhere else.

- **Naming rule:** `<agent>-spec.md`, where `<agent>` is the lowercase agent app name (one lowercase word, no spaces). It is the only file in a skill where an agent app name may appear, in its name and in its text.
- **Index:** `SKILL.md` on the default branch carries one line that states this naming rule and where the file sits (`<agent>-spec.md` in this folder, on the current agent's base branch; read the one for the current agent app if it exists). It names no agent and does not describe the file.
- **Where it exists:** only on that agent's branch. The default branch holds no `*-spec.md`. Files the spec needs (scripts, examples) go on the same branch; rules that belong to that part go on it too.
- **No branch self-location:** the spec file never states which branch it lives on; placement is stated only by the index line (2026-11-21).
- The check skips root files matching `*-spec.md` in the agent-app-name check.

**Update-time check (required when updating any skill):**

1. Check the skill against the current agent app's skill spec — the same spec the Install prompt reads first (install directory, frontmatter, attach mechanism, human-page requirements).
2. Split the fixes by audience: what every agent app reads goes to the **default branch**; what only the current agent app needs goes to its base branch — create it from the default branch when missing, reuse it when it exists.
3. On that branch the agent-specific part goes only into `<agent>-spec.md` (plus the scripts / examples that part needs).

**Must not:** Write an agent-specific fix into `SKILL.md` or any default-branch file to make the skill pass the current agent's spec. *(← Must: update-time check — agent-only fixes live on the agent's base branch in `<agent>-spec.md)*

## Global skill id (required)

This id applies only to **global** skills: directories directly under the current agent app's default skills path. Three strings are the same id:

- the skill directory name
- `SKILL.md` frontmatter `name`
- the git `origin` repository name (last path segment of the remote URL, without `.git`)

The id is `jeffrey-<function>-skill`. `<function>` is one or more lowercase segments: `aaa` or `aaa-bbb-ccc`. It must start with `jeffrey-` and end with `-skill`.

**Stride prefix.** A skill whose job is Stride uses the folder prefix `stride-` and that same string as frontmatter `name`. Example: `stride-workbench`. That skill does not use the `jeffrey-<function>-skill` id. When it has an origin, the repository name matches the folder.

Project skills (a skill that lives in a project, not in that default skills path) are out of scope. Built-in system skills are out of scope. Do not rename them for this rule, and do not flag them in the check. When a skill belongs in a project rather than globally, the placement test is `references/content-boundaries.md` § Skill placement.

**Must:** a global skill's folder, frontmatter `name`, and origin repo name are one `jeffrey-<function>-skill` id, or one `stride-` id when the skill's job is Stride. The check reports a mismatch as must-fix. Project skills and system skills are not checked.

**Must:** after that folder or repo is renamed, update every mention of the old directory name in global skills, global commands, and global rules. The check reports a leftover path to a missing skill directory as must-fix.

**Must not:** Rename a project skill, a system skill, or a `stride-` skill to satisfy the `jeffrey-<function>-skill` id. *(← Must: global skills only; Stride keeps the `stride-` prefix)*

**Must not:** Leave a global skill whose folder, frontmatter `name`, or origin repo name breaks that id or disagrees with the others. *(← Must: one id)*

**Must not:** Leave the old directory name in global skills, commands, or rules after the rename. *(← Must: update mentions after rename)*

## Spoken names (optional)

A skill is matched by the situation the user describes, not by a name. A spoken name (叫法) is recorded only when the user already has a name they say for the skill.

1. **Ask for a 叫法 only when the user has one in mind;** do not ask for names a skill does not need.
2. **Record a given name only in the YAML `description` of that skill's own `SKILL.md`,** after the situations (§ Description: when to load). The body needs no separate names section.
3. **To look up a skill's 叫法, open the `description` in its `SKILL.md`.** Product `AGENTS.md` files and `.mdc` files point at the skill and leave the name catalog to `SKILL.md`.

## Description: when to load (required)

The `description` is the only thing the agent sees when deciding whether to load a skill. A skill whose description does not name its situations is written but rarely called.

**Must:**

1. **First sentence carries the summary and the trigger together.** Say what the skill covers, then when to load it; the trigger words sit inside the first 300 characters (the app's skill listing cuts a description near there; confirm against the app's own spec).
2. **Name every situation** that needs the skill, as action plus object (for example "creating or editing a skill", not "skill management"), phrased the way a user would describe the need in the user's own words. When unsure whether a situation belongs, ask the user before finalizing.
3. **Let the description carry what the skill covers.** List its topics, rules and features in the words the user would use, so that a question about that content ("does the workflow have a rule for X") matches the description by itself. A generic sentence such as "also load when asked about this skill" is not needed and not written.
4. **Spoken names after the situations**, only when the user has one — § Spoken names.
5. **Leave the skill auto-loadable.** `disable-model-invocation: true` means the skill is never loaded from its description; set it only when the user chose manual-only (§ Auto-invocation decision).
6. **Keep the description and the body in step.** Every situation the description names has norms or steps in the body; a trigger with nothing behind it is removed or the body is written.

**Must not:** open with a summary that leaves the first 300 characters without a trigger word. *(← Must: summary and trigger in the first sentence)*

The check script flags a description whose first 300 characters state no moment to load, and a skill set to manual-only; whether every situation is named stays a judgment for the person writing.

## Auto-invocation decision (required when creating)

Two **mechanisms** (configured differently; **both** must be explained to humans when used):

| Mechanism | Configured in (skill / project) | Tell the human in |
|-----------|----------------------------------|-------------------|
| **按 description 加载** | `SKILL.md` frontmatter: `description` triggers; **omit** `disable-model-invocation` to allow | README `怎么用` lead line: resident / `@` / keywords |
| **项目 AGENTS 拉起** | Project root **`AGENTS.md`** pointer | README `怎么用` lead line: the `@` or the words that fire it |

Skill frontmatter = control plane. The README tells the person how they invoke the skill. Agent-only fields stay in `SKILL.md`.

**Before finishing** a new skill (or when the user changes invoke policy), **ask once** which **product** mode:

| Mode | Skill frontmatter | Project `AGENTS.md` |
|------|----------------------------|---------------------|
| **仅手动** | `disable-model-invocation: true` | No required pointer |
| **条件自动** | Often `disable-model-invocation: true` + AGENTS；**or** omit disable and rely on `description` match | If AGENTS path: add pointer |
| **常驻 / 默认** | **Omit** `disable-model-invocation`；`description` 写清常驻意图 | Optional |

Defaults if unanswered: **ask** — do not guess. Current set: **`jeffrey-agent-workflow-skill`** → **常驻 / 默认**（description）；**`jeffrey-agent-check-skill`** → **条件自动 / 相关内容触发**（description：创建、修改、审阅或使用 skill、插件（含 customize）、MCP、记忆、项目规则、应用规格时加载并先检查；挂载后整条对话生效；2026-11-21 定为内容触发）。

## Skill kind (rewrite policy)

Each skill is one type, stored as `kind.txt` (single line, UTF-8, only `演进` or `底本`; missing or any other value = must-fix).

| Value | Who may rewrite the skill |
|-------|---------------------------|
| `演进` | The agent may keep improving the skill from observed use, pitfalls, and implementations. **Required:** a documented update loop in `references/` (or that skill's playbook). Each such update tells the user **更新标准 / 更新依据 / 更新条目**. |
| `底本` | The agent does **not** rewrite the skill on its own. Updates come only from the user's direct command, or when a cited information source itself changed. |

**Before finishing** a new skill:

1. **Propose** a type from the work: growing from use / pitfalls → `演进`; a frozen playbook or source dump → `底本`.
2. **Ask** the user to confirm:
   > 建议类型为「演进型 / 底本型」，是否按这个落盘？可改。
3. Write the confirmed value to **`kind.txt`**.

Existing skills without a type: write `演进` and tell the user they can switch. On update, change `kind.txt` only when the user asks to switch type.

### Evolving kind — update loop + user brief

Must have a written update mechanism (how observation becomes a write). After each agent-driven update (not a user command that already states the exact change), the user-facing brief is three lines:

- **更新标准** — which bar / rule this write is applying
- **更新依据** — what was observed (use / pitfall / implementation)
- **更新条目** — which content changed, in plain words

### Evolving kind — discover on your own

Every evolving skill is fed by the agent's own initiative, not only by the user pointing at a problem. After any work that touches an evolving skill's domain, and before the report, ask once: did this work show anything the skill does not yet hold? Look for a manual step done a second time or one that a script could do, a preference the user stated, a failure with its cause, a case worth keeping, and text the work proved wrong or out of date. What is found goes into that skill through its update loop: a record first, then steps, a script or an in-place correction once it can stand as one (§ Experience records). A find that would change what the skill is for, or how it is triggered, is the user's to decide, so ask. The report names what was found in the report shape (更新标准 / 更新依据 / 更新条目, in plain words); when nothing was found, say nothing.

### Base-text kind — no spontaneous rewrite

Do not add a learn-from-runs or agent-driven rewrite loop. Source-change updates still need one-line **依据** naming the source. Other writes only when the user directly commands them.

## Experience records (`memory/`)

Applies to evolving skills (`kind.txt` = `演进`) that accumulate experience from use. Every such skill stores it the same way, so any agent finds it without learning a new layout (2026-11-29).

**Which skill.** Experience goes into the skill whose work it improves: what it is about decides the home, not where it was noticed. Experience that fits no skill is not a skill record (`references/content-boundaries.md`).

**Where.** `memory/` in that skill's root, one file per kind of experience, named by the kind: `tendencies.md` (preferences), `pitfalls.md` (right or wrong), or a name for the subject (for example `estimates.md`).

**File layout.**

1. Title and one line saying what the file records.
2. `## Distilled` — the table or short list distilled from the log; consult it first; empty until the log supports one.
3. `## Log` — entries appended at the end.

**Entry layout.** `### <short title>`, then bold-labelled fields: **Applies to**, the fields that kind needs (defined in the owning skill's update reference), and **Logged** (date) last.

**Content.** Entries are generic: task kind, observation, numbers. Project names, file paths, accounts and other machine- or person-specific values stay out.

**Using it.** Before the work the records cover, read `## Distilled`, then matching log entries. After the work, append what it showed; distil into `## Distilled` when the log shows a pattern.

**Record or skill content.** An experience stays a record until it can be written as a procedure: ordered steps for doing one task (what to do first, what next, how to tell it is done). Only then does it go into the skill's own content, in the fitting reference, as those steps, and the record is marked as turned into steps and names where (2026-11-29). How often it recurred or how firmly it was said does not decide this. What cannot be steps (preferences, numbers, one-off failures, anything without an order) stays a record and is read before the work. A skill's own wrong or outdated text is not experience: correct it in place, no record first.

**Must:** one `memory/` layout across skills, and the owning skill's update reference and hub file index name each file. **Must not:** keep a skill's experience in a second location, or put an experience into skill content before it can be written as steps. *(← Must: one layout, one home, steps before content)*

## Synchronize companion files on create/update

After **every** skill update (any change to `SKILL.md`, `references/`, `scripts/`, `examples/`, or the layout), check whether `README.md` and `README-EN.md` still describe the skill, and update both when they do not. A typo fix needs only the check. Then check the rest:

- **`DEVLOG.md`**: add this update's entry (改了什么 / 为何 / 涉及), in Chinese — format in `references/common.md` § Human pages and update log.
- **`README.md`**: Chinese; `[English](README-EN.md)` after the title; order 简介 → `## 安装` → `## 功能介绍` → `## 怎么用` → `## 常见改动` → 其他. Install = one **Chinese** agent prompt (git URL + 步骤). No `When` / `How to invoke` H2, no file-roles table. See § README at skill root + § Install prompt.
- **`README-EN.md`**: English; `[中文](README.md)` after the title; same order with `## Install` and the **English** prompt, then Features / How to use / Common changes. Same facts as `README.md`.
- **`常见改动` rows**: if this change added or moved a knob a user would ask to change (norms, checking standards, data store, output paths, triggers), update the row in **both** READMEs.
- **Wording:** do not use a specific agent app name or a specific project name — `references/common.md` § Wording.
- **`kind.txt`**: one line `演进` or `底本` (see § Skill kind). Write on create; change only when the user asks.
- **`examples/`**: layer-3 cases (or `case-index.md` pointing at in-skill templates) — § Three layers.
- **`references/`**: if agent workflows moved out of `SKILL.md`.
- **Thin hub:** create/update still satisfies § Thin hub / slash-attach budget — hub stays routing-only; long norms/DoD/playbooks stay in `references/`.
- **Prefer static:** if the change adds repeatable automation that used to be chat-only dynamic code, ensure `scripts/` / `examples/` / `references/` + **when to use** are present — § Prefer static skill assets.
- **`cross-reference.md` (this skill's 关联记录):** if you added, renamed, moved, or deleted a `references/` / `scripts/` / `examples/` file or a cited `##` / `§` heading, update the affected rows so it stays the single source for "who references what (whole/§)".

## Cross-skill rollout (shared conventions)

When you **create or change a skill-wide convention** — the `cross-reference.md` 关联记录 mechanism, a companion-file requirement, hub / `references` shape, or a shared script / flag — **apply it to every skill**, not only the one in front of you, so all skills stay consistent.

1. **Enumerate** skills: list directories under the current agent app's default skills path (skip parent-level `scripts/` / `logs/` and plugin / system-managed skills).
2. **Apply per skill, adapted to its layout:** a skill with a `references/` dir puts `cross-reference.md` there and wires the rule into `SKILL.md` + `references/hub-norms.md`; a skill with no `references/` puts `cross-reference.md` at its root and wires the rule into `SKILL.md` only.
3. **Keep each skill's `cross-reference.md` current** whenever that skill's files change — this per-skill sync is the ordinary case; the fleet-wide rollout above applies only to **shared conventions**.
4. **Parallelize** across skills when the change is uniform (one subagent per skill), then **report per skill**.

Scope: a routine content or typo fix in one skill only needs **that skill's** `cross-reference.md` kept in sync — it does **not** require touching the others. *(← rollout is for shared conventions, not every edit)*

**Loading:** the skills-repo root `AGENTS.md` points here, so this norm loads before editing any skill via the workspace's AGENTS rules — independent of whether another hub is auto-attached that turn.

## Post-write user brief (required)

After **create or meaningful update** of a Skill (new Route row, new `references/*.md`, new triggers, hub→child dispatch), first run the full check and judge its person-judged items yourself (paired negatives, loose versus tight, no invented cases); fix what you find before reporting, and list only what is the user's to decide. Then the agent **must** end the turn with a user-facing brief in the shape of `jeffrey-agent-workflow-skill` `references/conversation-norms.md` § Language, Report shape, not only "已写入". It covers:

1. **改了什么** — the change in plain words, by content, with no file list.
2. **带来的变化** — what the change makes different in practice: the benefit, the risk, and what the user has to accept.
3. **怎么触发** — only when how the skill is triggered changed: the entry paths in the user's own words (a slash or `@` mention, a description match, a project pointer) and what the agent now does when it matches, in plain steps.

Skip only for pure typo/format fixes with no Route/`description`/workflow change — say so in one line.

If this write was an agent-driven update to a **演进型** skill (observed use / pitfall / implementation, not a user command that already stated the exact change), also include **更新标准 / 更新依据 / 更新条目** — § Skill kind.

If a companion file needs no change, say why in the summary. Meaningful skill changes should keep `SKILL.md`, `README.md`, `README-EN.md`, `DEVLOG.md`, `examples/`, and `references/` aligned in substance.