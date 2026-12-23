# Agent content check — the mandatory gate

Every covered content type is created and maintained to **two standards**: the **current agent app's own spec** for that type, and **the user's preferences** (`references/preferences.md`). Shared norms across all types are `references/common.md`. This file is the check that runs before content is used or updated. There is no Review page; checks run in the conversation and report in chat.

**读法:** § When + § Depth on every gate; § Flow for the steps; § Domains to route one domain; § Cross-domain for fleet-wide sweeps; § Report for the reply shape.

## Covered content

| Domain | What is covered | Norms file |
|--------|-----------------|------------|
| **skill** | Every skill under the current agent app's default skills path (project skills and system skills: structure check only, no rename/id rule) | `references/common.md` + `references/skill-authoring.md` |
| **plugin** | Installed plugins and any plugin being authored: manifests, bundled skills, MCP config, version pins, install records, the settings file | `references/plugin-norms.md` |
| **project** | A project's governance files: `AGENTS.md`, `.agents/`, agent adapter files, `README.md`, `DEVLOG.md`, skill pointers — not product code | `references/project-norms.md` |
| **rule** | User-level rules (`AGENTS.md` in the agent config home), project `.mdc` rules, global commands, hooks, subagent definitions | `references/rule-norms.md` |
| **memory** | Auto-memory indexes and topic files, user scope and project scope | `references/memory-norms.md` |

## When (required)

- **Before use:** before relying on covered content in a task — loading a skill's instructions, applying a rule, enabling/using a plugin, acting on a memory entry, working under a project's `AGENTS.md` — run the **quick check** on that item. Content already checked this conversation with no change since needs no re-check.
- **Before update:** before creating or editing any covered content, run the **full check** on it first, then apply the norms file while writing.
- **On demand:** `/agent-check` (all domains), `/agent-check <domain>`, `/agent-check <name-or-path>` (one item).

## Depth

| Depth | When | What it covers |
|-------|------|----------------|
| **Quick** | before use | Structure present (required files/fields), id/name consistency, pointers resolve to existing files/skills, no machine-local values in committed content, bind points match the current agent app, file language matches `references/common.md` § File language, sync with the remote (resting on the branch it belongs on, not behind its remote branch, not behind the remote trunk) via the `sync` check of the script |
| **Full** | before update; `/agent-check` | Everything in Quick + the domain norms file's full checklist + `references/common.md` + `references/preferences.md` + (skills) the current app's skill-spec conformance and the agent-specific split (`references/skill-authoring.md` § Agent-specific spec file) + (cross-domain) the enforceable-prose row when agent-facing text is in scope (`references/de-prose-audit.md`) |

A check reads the current app's spec for that content type first (the same spec the skill Install prompt reads). Never check against another app's spec from memory.

## Flow

1. Resolve the target(s): one item, one domain, or all five. Skills root = the current agent app's default personal-skills path; skip non-skill dirs (`logs`, `scripts`, `.git`, dot-names).
2. Read the norms file(s) the checked domains need, `references/common.md`, and `references/preferences.md` for a full check.
3. Run the checks at the required depth. **Script first:** run `python scripts/run_agent_check.py --depth quick|full --agent <lowercase name of the current agent app> [--json] [target …]` (this skill's `scripts/`) for the scriptable checks — structure, id, pointers, machine-local values, file language, README pair shape, DEVLOG presence and language, sync of each skill checkout with its remote (the `sync` check runs the git-state script of sibling `jeffrey-agent-workflow-skill`), skill mentions (every skill name cited in a skill's text is an installed skill: `skill-mention`), the order of the update log (`devlog-order`: the title line first, entries newest first), for a project the model tiers of the current agent and whether the project has an override file (`tiers`: runs the tier script of sibling `jeffrey-agent-workflow-skill`), and the update loop of evolving skills (`evolving-loop`: a skill whose `kind.txt` is 演进 documents how it learns, in `references/update-loop.md`, `references/learn-from-runs.md`, or a section with the text 更新标准 / update loop). For authored plugins, use the `--plugin <plugin-directory>` mode to check root package and ID consistency. The agent judges the script's `review` findings and everything it does not cover. When a new repeatable check is discovered, place it by scope instead of writing chat-only code: a check that only targets one project stays inside that project with a row in its `AGENTS.md` rule table, a cross-skill check goes in this script, a skill-domain check in the owning skill's `scripts/` (scope rule: sibling `jeffrey-agent-workflow-skill` `references/corrections.md` § From the first correction). Verify claims against the files as they are now (a memory or a rule may be stale).
4. **Must-fix found:** fix it before proceeding with the use/update (rename leftovers, broken pointers, missing required files, machine-local values in committed content, id mismatch, file language against the norms). Fixes follow the norms files and the git workflow of sibling `jeffrey-agent-workflow-skill`.
5. **Preference-level findings** (wording, structure taste): report them; fix in the same turn when the user asked for a check-and-fix, otherwise list them for the user's decision.
6. Report (§ Report). No page, no viewer.

## Domains

Route each domain to its norms file; the check items live there, not here:

- skill → `references/common.md` (structure principles, language, wording, body writing) + `references/skill-authoring.md` (shape, companions, id, trigger description, invoke mode, agent-spec conformance). Person-judged review items: a judgment place over-prescribed or carrying ready-made answers, a fixed place written vaguely (`references/common.md` § Body writing); unpaired negatives; a common layer with no downward hook (`references/common.md` § Structure principles).
- plugin → `references/plugin-norms.md`
- project → `references/project-norms.md`
- rule → `references/rule-norms.md`
- memory → `references/memory-norms.md`

## Cross-domain

Run these on `/agent-check` (all) and whenever a rename or move happened:

| Check | Pass |
|-------|------|
| **Renamed-skill leftovers** | No path in global skills, commands, or rules still points at a missing skill directory (`skills/<old-name>`, `<old-name>/SKILL.md`, `<old-name>/references/`) |
| **Pointer resolution** | Every skill/rule/memory-index pointer to another file resolves to an existing file; a cited `§` heading exists in the target file |
| **Machine-local values** | Committed content carries no absolute paths, drive letters, usernames, host names, local ports/URLs, account ids, or tokens; such values live in git-ignored `local.md` with a committed `local.example.md` — `references/common.md` § Committed content |
| **One home** | A norm's body appears in exactly one file; other places cite it with a condition (`references/common.md` § Structure principles) |
| **Preference drift** | Content that states a preference contradicts `references/preferences.md` → update the content or ask the user which wins |
| **Enforceable prose** | No agent-facing claim restates code or states a rule a check could enforce, and the survivors earn their place under `references/de-prose-audit.md` |
| **Rule enforcement table** | A project `AGENTS.md` pairs each rule with what enforces it, and every row carries an enforcement entry — script-checked at full depth: a missing table is a review finding, an empty enforcement cell is must-fix, a cell that names no mechanism is a review finding |

## Report

Short Chinese summary in chat:

- Per domain: 通过 / 需修复 counts, then one line per finding (item + what is wrong + fixed-or-listed).
- Must-fix items already fixed: say what changed.
- Nothing found: one line per domain, no padding.

## Must

- Run the gate before using or updating covered content; quick before use, full before update.
- Run the fixed check script for scriptable checks; sediment newly discovered repeatable checks into their proper home by scope (this script, the owning skill's `scripts/`, or the project itself — sibling `jeffrey-agent-workflow-skill` `references/corrections.md` § From the first correction).
- Read the current agent app's spec for the content type before checking it.
- Fix must-fix findings before proceeding; report preference-level findings for the user's decision.
- Verify against current file state, not against what a memory or an old rule claims.

## Must not

- Skip the gate because the content "worked last time". *(← Must: run the gate before use/update)*
- Check against another agent app's spec from memory. *(← Must: read the current app's spec first)*
- Proceed with a use/update while a must-fix finding is open. *(← Must: fix must-fix before proceeding)*