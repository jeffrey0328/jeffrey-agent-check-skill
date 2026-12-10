# Antigravity specification

Antigravity-specific paths, formats, and tooling bindings for `jeffrey-agent-check-skill`.

## Discovery paths

- **Global personal skills:** `~/.agents/skills/<skill-name>/SKILL.md` (discovered automatically into `<skills>`). Optional explicit registration: `~/.gemini/config/skills.json` or `~/.gemini/config/skills/<skill-name>/SKILL.md`.
- **Global plugins:** `~/.gemini/config/plugins/<plugin-name>/plugin.json` (optional `mcp_config.json`, `hooks.json`, `rules/AGENTS.md`, `skills/<skill-name>/SKILL.md`).
- **Global MCP config:** `~/.gemini/config/mcp_config.json`.
- **Workspace customizations:** `.agents/skills/*/SKILL.md`, `.agents/rules/*.md`, `.agents/rules.json`, `.agents/skills.json`, `.agents/plugins/*/plugin.json`, plus `AGENTS.md` and `GEMINI.md` (discovered walking up to the repository root).

## Skill spec (`SKILL.md`)

- **Structure:** `skills/<skill_name>/SKILL.md` (required), with optional `scripts/`, `examples/`, `resources/`, and `references/`.
- **Frontmatter:** YAML frontmatter must include `name` (lowercase hyphenated, matching folder name) and `description` (non-empty summary of what the skill does and when to load it).
- **Progressive disclosure:** Only `name` and `description` load at session start; the full `SKILL.md` loads on demand via `read_file` or user `/` / `@` mention.

## Running checks & subagents

- **Gate script:** Run `python scripts/run_agent_check.py --depth quick|full --skills-root ~/.agents/skills [target ...]` (resolve `~` to the user's home directory). On Windows, run with `BypassSandbox: true` when checking `~/.agents/skills` outside the active workspace.
- **Subagents:** Built-in subagents are `self`, `research`, and `image-generator`; session-defined subagents use `define_subagent` and `invoke_subagent`.

## Term mapping

| Generic term | Antigravity equivalent |
| --- | --- |
| Question-card tool | `ask_question` |
| File-read / file-search tools | `read_file`, `run_command` (PowerShell `Get-ChildItem` / `Select-String`) |
| Project rules | `AGENTS.md`, `GEMINI.md`, `.agents/rules/*.md`, `.agents/rules.json` (`.mdc` is not used natively) |
