# Project norms & checks

A project's **governance files** are created and maintained per the current agent app's project-rules spec plus `references/preferences.md`. Shared norms are `references/common.md`; read that first. The canonical layout and writing rules live in sibling `jeffrey-agent-workflow-skill/references/project-rules.md` — this file routes there and adds the check standard; it does not restate the layout. Product code is out of scope.

**读法:** § When to write project AGENTS.md / § Agent-specific rule format / § In-project skills for the three project decisions; § Governance files for what is covered; § Check list for the gate.

## When to write project AGENTS.md

- Write it when a rule applies only inside this project and every agent working in it must follow it. Its content stays neutral and agent-agnostic.
- Short repo-wide bullets (under 10 lines) go inline. Longer content, or content scoped to one directory or file type, goes to a satellite `.md` plus an `AGENTS.md` pointer stating trigger, path and how to read it. The canonical inline-vs-satellite gate is sibling `jeffrey-agent-workflow-skill/references/project-rules.md` §1.1.1.
- Triage Rule vs Skill before creating either: `references/content-boundaries.md` § Rule vs Skill triage.
- Content only one agent app can follow never goes into the neutral file — § Agent-specific rule format.

## Agent-specific rule format

- When a passage only one agent app can follow (its tools, install paths, model keys, spec file), it goes to that app's adapter home: the project's `.agents/` directory and that app's adapter file, or the app's own rule-file format when the app defines one (a `.mdc` with globs / alwaysApply is one such format).
- Ownership tests: `references/content-boundaries.md` § Judging agent-specific content. Which repo or branch holds it: `references/rule-norms.md` § Which home.
- The neutral `AGENTS.md` keeps at most a pointer to the adapter, never the adapter's body.
- The neutral `AGENTS.md` never names an agent's base branch (2026-12-11). The branch name is agent-specific, and a repository where the agent has no spec file has no such branch; the branch flow is `jeffrey-agent-workflow-skill` `references/git-workflow.md` § Git workflow, Default flow.

## In-project skills

- **Placement first:** global or in-project is decided by `references/content-boundaries.md` § Skill placement. One skill, one home.
- **Shape:** an in-project skill follows `references/common.md` and `references/skill-authoring.md` like any other skill — companions, trigger description, layers. Only the global `jeffrey-<function>-skill` id rule is out of scope.
- **Loading:** the project's `AGENTS.md` carries the pointer that loads it. The spoken-name catalog stays in the skill's own `description`, not duplicated in project rules.

## Governance files

| File | Standard |
|------|----------|
| `AGENTS.md` (project root) | Neutral, agent-agnostic; required-skill gates point at skills that exist; startup order and task rules follow sibling `jeffrey-agent-workflow-skill/references/project-rules.md` |
| `.agents/` + agent adapter files | Only content that one agent alone needs; layout per `project-rules.md` §1.0 and `references/content-boundaries.md` § Where agent-specific content lives |
| `.mdc` rules | Format and gate per `project-rules.md` § 2–3 |
| Human pages (`README.md` / `README-EN.md` / `DEVLOG.md`) | Pair and language per `references/common.md` § Human pages / § File language; project-specific shape per sibling `jeffrey-agent-workflow-skill` § Projects |
| Skill pointers | Every pointer resolves to an existing skill; spoken-name catalog stays in each skill's `description` |

## Check list (full)

| Check | Pass |
|-------|------|
| Layout | `AGENTS.md` neutral + `.agents/` for agent-only content, per sibling `jeffrey-agent-workflow-skill/references/project-rules.md` |
| Base branch | The neutral `AGENTS.md` names no agent's base branch (`<agent>/main`) |
| Required-skill gates | Every must-load skill named in `AGENTS.md` exists and is loadable in the current app |
| Pointers | All file/skill pointers resolve; no leftover path to a renamed skill |
| Human pages | Pair per `references/common.md`; project shape per sibling `jeffrey-agent-workflow-skill` § Projects |
| File language | `references/common.md` § File language |
| Writing norms | Positive/negative pairing per `references/common.md` § Body writing; no machine-local values in committed files |
| In-project skills | Placement decided by `references/content-boundaries.md` § Skill placement; shape per `references/skill-authoring.md`; no duplicate global copy |
| Freshness | Rules that cite code paths/symbols still match the code (verify before relying) |

Quick check (before use): required-skill gates loadable, pointers resolve, no machine-local values, `AGENTS.md` startup order readable, file language per `references/common.md` § File language.

## Must

- Check governance files against sibling `jeffrey-agent-workflow-skill/references/project-rules.md` and the current app's spec before working under them or editing them.
- Keep project human pages and the progress log current: sibling `jeffrey-agent-workflow-skill` § Projects.

## Must not

- Put agent-only content into the neutral `AGENTS.md` or other shared parts. *(← Must: layout per project-rules.md — agent-only content lives in `.agents/` / adapter files)*
- Restyle product code as part of a governance check. *(← scope is governance files; product code is out of scope)*