---
name: jeffrey-agent-check-skill
description: >-
  Norms and mandatory checks for agent content: project governance norms plus
  global configuration norms (skills, rules, AGENTS.md, plugins, memory).
  Load before creating, editing, reviewing, installing, renaming or using any
  of them, and before adding a norm or rule ("创建一个XX的skill", "加一条XX规范");
  run its check first. Do not wait to be asked. It stays in effect for the rest
  of the conversation. Everything is created and maintained per the current
  agent app's own spec plus the user's preferences; norms apply while writing,
  and the full check runs before reporting.
  Commands: /agent-check (all five domains); /agent-check <domain or target>.
  Triggers: 检查, 体检, agent-check, 规范检查, 内容规范, agent 规范, 偏好,
  创建skill, 更新skill, 改skill, 编辑skill, 写skill, skill规范, 插件规范,
  plugin, customize, MCP, 项目规范, AGENTS.md, 规则规范, memory, 记忆, 写记忆,
  改记忆, 记忆检查, 内容边界, 记到哪, 该写进哪个, 创建规则, rule vs skill,
  规则还是技能, 归属判断, 安装skill, 改名skill, 移动skill, 安装插件, hook,
  钩子, 全局命令, 命令, 子代理, subagent, 设置文件, settings, README, DEVLOG,
  用户规则.
---

# Agent content check (hub)

Thin control plane. **`/` and `@` paste this entire file** — keep routing-only. After attach: match intent → read the `references/*.md` the task needs; keep the context light.

**Skill root:** `jeffrey-agent-check-skill/` under the current agent app's default skills path.

| Layer | Path |
|-------|------|
| 1 Index | this file |
| 2 Content | `references/` |
| 3 Cases | `examples/` |

## Commands

| Command | Action |
|---------|--------|
| `/agent-check` | Check all five domains (skills / plugins / projects / rules / memory), report in chat → `references/agent-check.md` |
| `/agent-check <domain>` | One domain only (`skill` / `plugin` / `project` / `rule` / `memory`) → `references/agent-check.md` |
| `/agent-check <name-or-path>` | One specific item (a skill folder, a plugin, a project, a rule file, a memory scope) → `references/agent-check.md` |

## Route (required)

Four modules: **Common** (read before writing anything), **Global** and **In-project** (the two homes), **Check** (the gate).

| Module | User intent | Read first |
|--------|-------------|------------|
| Common | Structure principles, human pages, update log, file language, wording, body writing — anything both homes share | `references/common.md` |
| Common | Where a content goes: skill vs rule vs AGENTS.md vs memory; triage; ownership; global vs in-project skill | `references/content-boundaries.md` |
| Common | Create or update a project's agent rules: AGENTS.md, satellites, `.mdc`, templates, DoD; large-repo exploration | `references/project-rules.md` · `references/repo-exploration.md` |
| Global | Create/update a skill: shape, layers, companions, id, description, invoke mode, kind, experience, sync, brief (**also** overrides the built-in `create-skill`) | `references/skill-authoring.md` |
| Global | Rules, user-level AGENTS.md, `.mdc`, global commands, hooks, subagent definitions | `references/rule-norms.md` |
| Global | Plugin create/update/install/check, manifests, version pins, install records | `references/plugin-norms.md` |
| Global | Memory write/read/check, either scope | `references/memory-norms.md` |
| In-project | When to write project AGENTS.md, when to use the agent's rule-file format, in-project skills, governance check | `references/project-norms.md` |
| Check | Before **using or updating** any covered content; `/agent-check`; 检查 / 体检 / 规范检查; depth, flow, script, report | `references/agent-check.md` |
| Check | Audit agent-facing prose (root instruction files, rules, skills, docs): classify every claim, replace the enforceable ones with checks, prune the survivors on real tasks | `references/de-prose-audit.md` |
| — | The user's standing preferences (second half of the standard) | `references/preferences.md` |
| — | This skill's own file index, Must / DoD | `references/hub-norms.md` |
| — | Editing/renaming/moving any references/scripts/examples file or `##` heading | `references/cross-reference.md` **first** |
| — | Another skill created or updated this turn / companion sync | `references/sync-on-update.md` |

## Always (minimal)

- **Content-triggered + mandatory gate:** load whenever covered content is touched; once loaded, stay in effect for the rest of the conversation. Before **using or updating** any covered content, run the check in `references/agent-check.md` first.
- **The standard is two-part:** the current agent app's own spec for that content type, plus the user's preferences (`references/preferences.md`). Read the current app's spec first; never apply another app's spec from memory.
- **Common before specific:** writing any skill, rule or project governance file → read `references/common.md` first, then the module file. Placement undecided → `references/content-boundaries.md`.
- **Authoring a skill:** then read `references/skill-authoring.md` (and that skill's own `cross-reference.md`). Global skills only: folder, frontmatter `name`, and git repo name are one `jeffrey-<function>-skill` id. After a global skill rename, update the old directory name in global skills, commands, and rules.
- When any other skill is created or updated this turn, follow `references/sync-on-update.md`.
- Before editing any file of this skill, read `references/cross-reference.md`; update it after any cross-reference change. Full Must / DoD → `references/hub-norms.md`.
- `<agent>-spec.md` in this folder, on the current agent's base branch, carries the part only that agent app understands; read the one for the current agent app if it exists.