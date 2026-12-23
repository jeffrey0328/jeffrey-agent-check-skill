# The user’s standing preferences

The second half of the check standard (the first half is the current agent app’s spec). These are the user’s stated preferences that apply across agents and projects; a domain norms file plus this page is what a full check measures against. When a preference here conflicts with a project’s `AGENTS.md`, the project file wins inside that project — report the conflict.

**读法:** scan the section matching the domain being checked; § Adding a preference when the user states a new one.

## Naming & creation

- Global skill id and prefixed-name proposal: `skill-authoring.md` § Global skill id.
- Plugin package root, one matching directory/manifest ID, and mainstream agent compatibility: `plugin-norms.md` § Structure and § Check list.
- Before creating any skill files: confirm the exact name, then ask whether to create a git repo and whether private or public. Never infer a default from silence or from a previous skill.
- Rule vs Skill triage and confirmation: `content-boundaries.md` § Rule vs Skill triage.

## Skill shape & language

- Skill shape, companion files and trigger description: `skill-authoring.md` and `hub-norms.md`. Structure principles, file language, wording and body writing: `common.md`. Project human pages and progress log: `jeffrey-agent-workflow-skill` `references/startup-and-layout.md` § Projects. Conversation language: `jeffrey-agent-workflow-skill` `references/conversation-norms.md` § Language.
- Rewrite policy: each skill's `kind.txt` (`skill-authoring.md` § Skill kind).
- Principles first, examples later: a skill states its principle and adds a concrete case only after the principle failed repeatedly in real use (`common.md` § Body writing).
- Every skill is matched by situation and by content, not by a name: its description states the situations that need it and lists what it covers, with the trigger inside the first 300 characters. A spoken name is optional and only recorded when the user has one (`skill-authoring.md` § Description: when to load, § Spoken names).
- Creating or changing any skill follows this skill's norms while writing, then the full check before reporting (`skill-authoring.md` § Post-write user brief).

## Working style

- Question cards, context-on-card, one-card-one-question, repeat-avoidance: `jeffrey-agent-workflow-skill` `references/conversation-norms.md` § Asking the user.
- Memory-update announcements and profile auto-maintenance: `jeffrey-agent-workflow-skill` `references/configuration-updates.md` § Memory updates.
- Feedback and reports describe every change or gap by its content and purpose in plain language, never by bare file name — the user does not memorize file roles. A file path may follow as a trailing hint, never as the subject of the finding. The shape of every report after a change is `jeffrey-agent-workflow-skill` `references/conversation-norms.md` § Language, Report shape.
- Scriptable checks through the fixed gate script: `agent-check.md` § Flow.
- One conversation one thing; unrelated input: `jeffrey-agent-workflow-skill` `references/conversation-norms.md` § Unrelated input.
- Edit the original in place: `jeffrey-agent-workflow-skill` `references/configuration-updates.md` § Updating skills.
- Tell-then-ask before push: `jeffrey-agent-workflow-skill` `references/configuration-updates.md` § Updating skills.
- The user's decisions asked before execution: `jeffrey-agent-workflow-skill` `references/workflow.md` § Workflow.

- One correction, the whole class (2026-12-12): when the user points out one item, look for every other place the work has the same cause and fix them all in the same turn; do the judgments the user would otherwise have to ask for (where a lesson belongs, which tasks, files or checks the change also touches, whether a stub in a design has no owner) without waiting. The user must not have to name each instance, and a read-only turn that ends with no change is not an answer.

## Content hygiene

- Machine-local values in committed content: `agent-check.md` (machine-local values check row).
- User-specific MCP config travels as sanitized `*.example.json` snippets; bundled portable MCP declarations follow `plugin-norms.md` § Structure.
- Plugins: only the sanitized lock inventory travels; install output and per-machine runtime state never get committed.

## Product & UI taste

- No helper captions or process-restating microcopy unless the user asks.
- Projects keep a Chinese `README.md` with an English `README-EN.md` companion and a Chinese `DEVLOG.md`: `jeffrey-agent-workflow-skill` `references/startup-and-layout.md` § Projects.

## Adding a preference

When the user states a new standing preference: record it here at the fitting section (in place, not appended), in English, agent-agnostic wording; then check whether existing covered content contradicts it and report what needs updating. A preference stated for one project only goes to that project’s `AGENTS.md`, not here.