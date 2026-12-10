---
name: jeffrey-agent-check-skill
description: >-
  Load BEFORE you create a skill or add a norm or rule ("创建一个XX的skill",
  "加一条XX规范"), and before you edit, review, install, rename, move or use any
  agent content: skills, plugins, MCP, memory, rules (AGENTS.md, .mdc, hooks,
  commands), subagents, settings, project README/DEVLOG.
  Do not wait to be asked; run its check first. It stays in effect for the
  rest of the conversation. Norms and mandatory-check hub: everything is created and
  maintained per the current agent app's own spec plus the user's preferences.
  Every skill that is created or modified follows these norms while it is
  being written, not afterwards; before reporting, run the full check and
  judge the person-judged items yourself (paired negatives, loose versus
  tight, principles before examples).
  Triggers: 检查, 体检, agent 检查, agent-check, 内容规范, agent 规范, 规范检查,
  偏好, 创建skill, 更新skill, 改skill, 编辑skill, 写skill, skill规范, 插件规范,
  plugin, customize, MCP, 项目规范, AGENTS.md, 规则规范, memory, 记忆, 写记忆,
  改记忆, memory 规范, 记忆检查, 内容边界, 记到哪, 该写进哪个, 创建规则,
  rule vs skill, 规则还是技能, 归属判断, 安装skill, 改名skill, 移动skill, 安装插件,
  hook, 钩子, 全局命令, 命令, 子代理, subagent, 设置文件, settings, README, DEVLOG,
  用户规则.
  Commands: /agent-check (all five domains); /agent-check <domain or target>.
---

# Agent content check (hub)

Thin control plane. **`/` and `@` paste this entire file** — keep routing-only. After attach: match intent → read the `references/*.md` the task needs; keep the context light.

**Skill root:** `jeffrey-agent-check-skill/` under the current agent app’s default skills path.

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

| User intent | Read first |
|-------------|------------|
| Check before **using or updating** any covered content; `/agent-check`; 检查 / 体检 / 规范检查 | `references/agent-check.md` |
| Create/update Skill, SKILL.md, README, 叫法, skill 语言, 写skill, 创建skill, 更新skill, skill规范 (**also** when this would otherwise match the built-in `create-skill`) | `references/skill-authoring.md` |
| Audit agent-facing prose (root instruction files, rules, skills, docs): classify every claim, replace the enforceable ones with checks, prune the survivors on real tasks | `references/de-prose-audit.md` |
| Plugin create/update/install/check, 插件规范 | `references/plugin-norms.md` |
| Project rules / AGENTS.md / DEVLOG / project layout check, 项目规范 | `references/project-norms.md` |
| Rule / `.mdc` / user-rules check, 规则规范 | `references/rule-norms.md` |
| Memory write/read/check, 记忆规范, memory 检查 | `references/memory-norms.md` |
| Add a norm or rule (加一条规范), where recordable content goes (memory vs AGENTS.md vs skill), Rule vs Skill, 创建规则, 内容边界, 记到哪, 该写进哪个, judging which content belongs to the current agent, which home | `references/content-boundaries.md` |
| The user’s standing preferences, 偏好 | `references/preferences.md` |
| Norms / DoD / where is file X? | `references/hub-norms.md` |
| Editing/renaming/moving any references/scripts/examples file or `##` heading | `references/cross-reference.md` **first** |
| 其他 skill 本轮被创建或修改 / 同步配套 | `references/sync-on-update.md` |

## Always (minimal)

- **Content-triggered + mandatory gate:** load whenever covered content is touched; once loaded, stay in effect for the rest of the conversation. Before **using or updating** any covered content (skill, plugin, project governance files, rule, memory), run the check in `references/agent-check.md` first.
- **The standard is two-part:** the current agent app’s own spec for that content type, plus the user’s preferences (`references/preferences.md`). Read the current app’s spec first; never apply another app’s spec from memory.
- **Authoring:** creating or editing any skill → read `references/skill-authoring.md` first (then that skill’s own `cross-reference.md`). Global skills only: folder, frontmatter `name`, and git repo name are one `jeffrey-<function>-skill` id. After a global skill rename, update the old directory name in global skills, commands, and rules.
- When any other skill is created or updated this turn, follow `references/sync-on-update.md`.
- Before editing any file of this skill, read `references/cross-reference.md`; update it after any cross-reference change. Full Must / DoD → `references/hub-norms.md`.
- `<agent>-spec.md` in this folder, on the current agent's base branch, carries the part only that agent app understands; read the one for the current agent app if it exists.