# Hub norms & file index

**读法:** § File index when locating assets; § Must / Must not when unsure; § Definition of Done before closing a create/update.

| Need | Section |
|------|---------|
| Where is X? | § File index |
| Standing rules | § Must / § Must not |
| Finish checklist | § Definition of Done |
| Who references a file before I edit it? | `references/cross-reference.md` |

## File index

| Path | Audience | When to read |
|------|----------|--------------|
| `SKILL.md` | Agent | Thin hub; pasted on `/` or `@`; four-module Route |
| `README.md` | Human | Chinese default human page; shape per `references/skill-authoring.md` § README |
| `README-EN.md` | Human | English companion; same facts |
| `DEVLOG.md` | Human | Chinese update log; format per `references/common.md` § Human pages |
| `references/common.md` | Agent | **Common module** — structure principles, human-page pair, update log, file language, wording, body writing, committed content. Read before writing any covered content |
| `references/content-boundaries.md` | Agent | **Common module** — which home a recordable item goes to, Rule-vs-Skill triage, rule creation, global vs in-project skill placement, ownership judgment, conflict precedence |
| `references/skill-authoring.md` | Agent | **Global module** — create/update a skill: shape, layers, companions, id, trigger description, invoke mode, kind, experience records, sync, post-write brief |
| `references/rule-norms.md` | Agent | **Global module** — rules, user-level AGENTS.md, commands, hooks, subagents; placement and checks |
| `references/plugin-norms.md` | Agent | **Global module** — plugin structure, versions/pins, install records, checks |
| `references/memory-norms.md` | Agent | **Global module** — memory write/read norms and checks |
| `references/project-norms.md` | Agent | **In-project module** — when to write project AGENTS.md, agent-specific rule format, in-project skills, governance checks |
| `references/agent-check.md` | Agent | **Check module** — the mandatory gate: when/depth/flow/report; `/agent-check` |
| `references/de-prose-audit.md` | Agent | **Check module** — audit agent-facing prose: claim classes, enforce-then-delete, survivors earn their place |
| `references/preferences.md` | Agent | The user's standing preferences (second half of the standard) |
| `references/sync-on-update.md` | Agent | Sync after another skill is created/updated this turn |
| `references/hub-norms.md` | Agent | This file |
| `references/cross-reference.md` | Agent | 关联记录 |
| `scripts/run_agent_check.py` | Agent / local | Fixed gate check script: structure, id, pointers, machine-local values, file language, README pair, DEVLOG; quick/full depth — `references/agent-check.md` § Flow |
| `kind.txt` | Agent | This skill's rewrite policy: one line `演进` or `底本` |
| `examples/three-layer-layout.md` | Both | Three-layer layout example |
| `examples/agent-snippet.md` | Agent | Wording example for a skill's Workflow and Norms |

**Human entry:** the README pair and the Chinese update log are required companions; their shared shape and language are `references/common.md` § Human pages and update log / § File language, and the skill-specific README sections and install prompt are `references/skill-authoring.md` § README at skill root / § Install prompt. Wording bans and the one agent-specific-file exception are `references/common.md` § Wording and `references/skill-authoring.md` § Agent-specific spec file.

## Must

- **The gate runs before use and before update** of any covered content (skill, plugin, project governance files, rule, memory): quick before use, full before update — `references/agent-check.md`. Scriptable checks run through the fixed `scripts/run_agent_check.py`; a newly discovered repeatable check is placed by scope — that script, the owning skill's `scripts/`, or, when it only targets one project, the project itself with a row in its `AGENTS.md` rule table (sibling `jeffrey-agent-workflow-skill` `references/corrections.md` § From the first correction) — not re-written as chat-only code each run.
- The standard is the current agent app's spec for that content type + `references/preferences.md`; read the current app's spec first.
- **Common before specific:** writing any skill, rule or project governance file reads `references/common.md` first, then the module file. Creating or editing a skill then reads `references/skill-authoring.md`.
- This skill is content-triggered (loads when agent-related content is touched) and stays in effect once loaded: other skills created or updated this turn follow `references/sync-on-update.md`.
- **Check the 关联记录 before editing:** read `references/cross-reference.md` first; update it after any cross-reference change.
- Keep this hub thin; long runbooks stay in `references/`.
- **Every skill must have the companion files** (README pair, `DEVLOG.md`, `kind.txt`). This skill is the only place that states the requirement — `references/skill-authoring.md` § File roles; other skills point here instead of restating it.
- **叫法 is decided here for every skill:** ask the user for the 叫法 first and record it only in that skill's `SKILL.md` `description` — `references/skill-authoring.md` § Spoken names. File language and the human-page pair are `references/common.md`.
- Updating any skill runs the agent-spec conformance check: generic fixes on the default branch; fixes only the current agent app needs go to its `<agent>/main` base branch (create if missing) in `<agent>-spec.md` — `references/skill-authoring.md` § Agent-specific spec file.
- Global skills (direct children of the current app's default skills path) use one id for the folder, frontmatter `name`, and origin repo name: `jeffrey-<function>-skill` (`aaa` or `aaa-bbb-ccc`). A Stride skill uses the `stride-` prefix instead, for example `stride-workbench`. The check marks a mismatch must-fix. Project skills and system skills stay out of this rule — `references/skill-authoring.md` § Global skill id; placement test in `references/content-boundaries.md` § Skill placement.
- After a global skill rename, update the old directory name in global skills, commands, and rules. The check marks a leftover path to a missing skill directory must-fix.

## Must not

- Use or update covered content with the gate skipped or a must-fix finding open. *(← Must: the gate runs before use and update)*
- Rename a project skill or a system skill, or apply the global skill id check to one. *(← Must: global skill id)*
- Leave a global skill whose folder, frontmatter name, or origin repo name is not that same id. *(← Must: global skill id)*
- Leave the old directory name in global skills, commands, or rules after a rename. *(← Must: update the old directory name)*
- Stuff the playbooks into `SKILL.md`. *(← Must: keep this hub thin)*
- Write an agent-specific fix into a default-branch file. *(← Must: agent-spec conformance check — agent-only fixes on `<agent>/main`)*
- Restate a shared norm in a module file when `references/common.md` already carries it. *(← Must: common before specific; one content, one home)*

## Definition of Done

- [ ] The gate ran at the required depth before the use/update; must-fix findings fixed, preference-level findings reported.
- [ ] `references/common.md` read before writing; create/update skill work also read `references/skill-authoring.md`.
- [ ] Intent routed to one of: `common.md` / `content-boundaries.md` / `skill-authoring.md` / `rule-norms.md` / `plugin-norms.md` / `memory-norms.md` / `project-norms.md` / `agent-check.md` / `preferences.md` / `sync-on-update.md`.
- [ ] 关联记录 checked + updated when files or `##` headings changed.
- [ ] Global skill folder, frontmatter `name`, and origin repo name are the same `jeffrey-<function>-skill` id, or the same `stride-` id when the skill's job is Stride. Project skills and system skills were not renamed for this rule.
- [ ] After a global skill rename, old directory names are updated in global skills, commands, and rules.
- [ ] Companions aligned (`README.md` / `README-EN.md` / `DEVLOG.md` / `kind.txt`) or explicitly unchanged with reason.
- [ ] Update-time agent-spec check ran; agent-only fixes are on the `<agent>/main` base branch in `<agent>-spec.md`, not in `SKILL.md` or the default branch.
- [ ] Post-write user brief when this skill's Route / workflow changed.