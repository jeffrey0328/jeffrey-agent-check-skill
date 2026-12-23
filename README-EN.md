# jeffrey-agent-check-skill

[中文](README.md)

Norms and mandatory checks for all agent-related content — skills, plugins, projects, rules, and memory. Everything is created and maintained to two standards: the current agent app’s own spec for that content type, plus the user’s standing preferences. A check runs before any covered content is used or updated; results are reported in the conversation (there is no Review page).

## Install

Install through the current agent. Paste the fenced block to that agent.

```
Install the skill "jeffrey-agent-check-skill" into the agent app you are currently running in.
Repo: https://github.com/jeffrey0328/jeffrey-agent-check-skill.git
Steps:
1. First read and follow this agent app's current skill spec (install directory, frontmatter, how skills are attached, project pointers, human-page requirements). Do not edit files until that spec is read. Do not apply another agent product's paths or fields from memory.
2. Following that spec, clone this repo into this agent app's default skills path, using the folder name "jeffrey-agent-check-skill".
3. Then change only the parts of this skill that must bind to the current agent, following that spec. Do not read through the process prose in references/ or examples/.
```

## Features

- Covers five domains: skills, plugins (including the settings file), projects (governance files), rules (including global commands, hooks and subagent definitions), and memory — each with its own norms and check list, all measured against the current agent app’s spec plus the user’s preferences.
- Content is organized in four modules: Common (norms both homes follow, including nine structure principles), Global (skills / rules / user-level AGENTS.md / plugins / memory), In-project (when to write project AGENTS.md, when to use the current agent's rule-file format, how to write in-project skills), and Check (the gate's timing, depth, script and report). A norm's body lives in exactly one file; other places cite it with a condition, and every layer states when the reader must go deeper.
- Plugins use the portable Agent Plugins root layout, a matching folder name and plugin ID, and mainstream agent compatibility. The check script validates layout and identity; client integrations are verified separately.
- Record-boundary dispatch: when a statement is worth keeping, a decision tree picks its single home (skill / user-level AGENTS.md / project rules / auto-memory), with explicit conflict precedence; Rule-vs-Skill criteria, rule-creation steps, content-ownership judgment (shared / current app / another app), and whether a skill belongs globally or in a project live in the same boundary file.
- Mandatory gate: a quick check before covered content is used, a full check before it is created or updated. Must-fix findings are fixed before proceeding; preference-level findings are listed for the user’s decision.
- Ask before every memory write: creating, updating or deleting any memory entry (index lines and profile updates included, and entries the user asked to remember) first goes to the user on a question card showing the scope, the change and the reason; nothing is written until the user agrees.
- Scriptable checks run through a fixed check script (structure, id, pointers, machine-local values, file language, README pair shape, update log (including entry order: the title first, newest entries on top), sync with the remote, the model tiers being set in the current agent and whether a project has an override file, skill names cited in the text being installed, evolving skills documenting an update loop, and the rule↔enforcement table in a project `AGENTS.md`) instead of throwaway code each run; newly discovered repeatable checks are placed by scope: cross-skill checks into the fixed script, skill-domain checks into that skill's scripts, and a check that only targets one project stays in that project with a row in its rule↔enforcement table. The table is checked at full depth: a missing table is a review finding, an empty enforcement cell is must-fix, and a cell that names no mechanism is a review finding the agent settles by confirming it is a judgment call and recording why.
- Audits agent-facing prose claim by claim: claims that restate code are deleted, mechanically enforceable claims become types, checks or tests and their prose is deleted with them, irreducible judgment calls stay short, and the survivors have to earn their place on real tasks (several conditions, several isolated runs each, the keep-or-drop bar written down first, only blinded diffs and artifacts graded, a judge model from another vendor); operational, runtime and security rules stay until real enforcing code exists and passes verification. The flow lives in references/de-prose-audit.md.
- `/agent-check` checks all five domains and reports in chat; it can be narrowed to one domain or one specific item.
- Keeps every skill in the same shape: thin routing hub, three layers, bilingual README pair (`README.md` Chinese default + `README-EN.md` English), an all-Chinese update log `DEVLOG.md` (newest first, each entry 改了什么 / 为何 / 涉及), spoken names (叫法) from the user, one `jeffrey-<function>-skill` id for folder / name / repo, and old-name cleanup after a rename.
- A skill is written loose or tight by one question per place, which the writer answers itself and takes to the user only when unsure: does this need a judgment that depends on the actual situation? Where it does, the skill states the result, the boundaries and how to tell it came out right, and neither prescribes the method nor builds in ready-made answers (template libraries, case libraries, lookup tables, "similar, so copy it"). Where the result is fixed, it is written concretely, step by step. Boundaries are written in both. Violations are flagged in the check and left to the user to decide.
- A skill never carries a person's name (headings and display titles included): the person using it is "the user" every time, never a pronoun (no he / his, no they / their); anyone else is a role or a placeholder. Fixed identifiers such as the skill id, folder name, repository name and URL are exempt, but are not copied into running text or titles.
- Evolving skills that accumulate experience all store it the same way: experience goes into the `memory/` of the skill it belongs to, one file per kind, with a distilled table at the top and appended entries below, written as generic facts without project names or paths. An experience moves into the skill's own content only when it can be written as ordered steps for doing one task; what cannot be steps (preferences, numbers, one-off failures) stays in the records.
- Agent-specific settings keep their own branch: what only one agent app needs lives on its `agent/<agent>` branch in `<agent>-spec.md`, never in the shared default branch; every skill update runs this conformance split.
- Records the user’s standing preferences in one page; a newly stated preference is written in place and existing content is checked for contradictions.
- Companion sync: when any other skill is created or updated in the same turn, its companions are checked and aligned before the turn ends.

## How to use

**Content-triggered** — the agent attaches this skill on its own whenever the conversation creates, edits, reviews, installs, renames, moves, or uses agent-related content (skills, plugins including customize, MCP, memory, project rules such as AGENTS.md and a project's README and DEVLOG, user-level rules, global commands, hooks, subagent definitions, the settings file, agent specs); you do not have to `@` it. Once loaded it stays in effect for the rest of the conversation. You can still say `/jeffrey-agent-check-skill` or `@jeffrey-agent-check-skill`.

| You say | What happens |
|---------|--------------|
| `/agent-check` | Checks skills, plugins, projects, rules, and memory; reports per domain in chat |
| `/agent-check skill` (or `plugin` / `project` / `rule` / `memory`) | Checks that one domain only |
| `/agent-check <name-or-path>` | Checks one specific skill, plugin, project, rule file, or memory scope |
| “create a skill that …” / “update this skill” | The agent reads the authoring spec, runs the update-time check, writes to the shared form, and syncs the READMEs |
| “check whether this plugin follows the spec” | The plugin norms check runs and reports |
| “from now on I prefer …” | The preference is recorded in place; contradicting content is listed |

## Common changes

Say one of these to the agent; it finds and edits the right file itself.

| What to change | Say to the agent |
|----------------|------------------|
| The skill-authoring norms (how any skill must be written) | “Change the skill-authoring norms: `<new requirement>`, and roll it out to every skill” |
| Common norms or structure principles (layering, one home, affirmative-first, description) | “Change the common norms: `<new requirement>`” |
| A domain’s checking standards (plugin / project / rule / memory) | “Add a check to the `<domain>` norms: `<rule>`, and treat it as must-fix” |
| When and how deep the gate checks | “Before use, also check `<item>`” / “Make the quick check cover `<item>`” |
| What the fixed check script covers | “Add `<check>` to the check script” — new checks are placed by scope, not chat-only code |
| The de-prose audit criteria and flow | “Change the de-prose audit rule: `<rule>`” |
| A standing preference | “From now on I prefer `<preference>`” — recorded in the preferences page, contradictions reported |
| Which content types are covered | “Also cover `<content type>` in the check” |
| A shared convention across all skills (companion files, hub shape) | “`<new convention>` — apply it to every skill, not just this one” |