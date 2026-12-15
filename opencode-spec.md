# opencode specification

opencode-specific paths, formats and tooling bindings for `jeffrey-agent-check-skill`. Every fact below names where it was read (source file in the opencode repository, or an observation on this machine) and the date it was read: source facts 2026-12-11, machine observations re-checked 2026-12-15. A fact with no such mark is not recorded here.

## Discovery paths

- Global skills: `~/.blackbean/skills/<id>/SKILL.md` (observed 2026-12-15: the skills of this user live under that directory on this machine). More directories or HTTP catalogs go in the `skills` array of the config. Source: `packages/core/src/plugin/skill/extend.md` § Skill.
- Project skills: `.opencode/skills/<id>/SKILL.md`. Source: `extend.md` § Skill, the example path.
- Global config: `~/.blackbean/opencode.json` (observed 2026-12-15: the file exists on this machine); plugins are listed in its `plugins` entries (`extend.md` § Plugin).
- Global instructions: `~/.blackbean/AGENTS.md` (source: `extend.md`; not present on this machine, observed 2026-12-15); project instructions: `AGENTS.md` where the guidance applies; files are combined, nearest last, and conflicts are not resolved. Source: `extend.md` § Instructions.
- The pre-2026-12-15 root `~/.config/opencode` is legacy and unused (the root moved to `~/.blackbean` on 2026-12-15); global paths belong under `~/.blackbean`.

## Skill spec (`SKILL.md`)

- One directory per skill, with `SKILL.md` carrying `name` and `description` in its frontmatter; the `description` is the trigger that tells the agent when to load the skill. Scripts and references sit beside `SKILL.md` and are referred to by relative path. Source: `extend.md` § Skill.
- The session lists each skill with its `name`, `id` and `description` and loads the body on demand through the `skill` tool (observed in this session's skill list).

## Running checks

- Python 3.14.3 is on PATH (observed). The gate script's default skills root is the parent of this skill's folder, which is the global skills path above, so no `--skills-root` is needed here. Source: `scripts/run_agent_check.py`, the `--skills-root` default.
- A quick run on this skill passed with no must-fix finding: `python scripts/run_agent_check.py --depth quick jeffrey-agent-check-skill`, run from this skill's folder (observed 2026-12-11).

## Term mapping

| Generic term | opencode equivalent |
| --- | --- |
| Question-card tool | `question` |
| Subagent | `subagent` tool, with an optional `model` (`packages/core/src/tool/plugin/subagent.ts`) |
| Project rules | `AGENTS.md` at the project root or in a subdirectory (`extend.md` § Instructions) |
