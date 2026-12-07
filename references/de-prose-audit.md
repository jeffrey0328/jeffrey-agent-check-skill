# De-prose audit: agent-facing text that earns its place

Read this when agent-facing text has grown (root instruction files, rules directories, skills, architecture and spec docs), when a correction repeats because nothing enforces the rule behind it, or when a review finds prose that restates what code already says.

| When | Read |
|---|---|
| Classifying a claim | § Classify every claim |
| Deciding what to do with an enforceable claim | § Enforce first, then delete |
| Deciding whether surviving prose stays | § The survivors earn their place |

## Classify every claim (2026-12-07)

Audit claim by claim rather than file by file. Every claim in scope is one of three kinds:

- **Restates code, types, package scripts or a rule an existing check already enforces** → delete it.
- **Mechanically enforceable** → convert it (§ Enforce first, then delete).
- **An irreducible judgment call** → keep it, and keep it short.

## Enforce first, then delete (2026-12-07)

Convert a mechanically enforceable claim into a type, a typed API, a check whose message names the replacement, or a test. Verify the new check fails on a real violation, then delete the prose it replaced completely.

An operational, runtime or security rule stays until real enforcing code exists and passes verification; it is never deleted on the strength of a sketch for code that was not inspected or edited. Always-on root files shrink to the survivors no check can catch, and task-specific judgment calls live in on-demand skills or path-scoped rules.

## The survivors earn their place (2026-12-07)

The prose that survives has to earn its place on real tasks:

1. Pick one or two representative tasks from the repository, each with an objective rubric and automated probe tests.
2. Write the keep-or-drop rule down before any run.
3. Run each condition in fresh isolated replicates on clean commits that differ only in the text under test: the full current text; domain-only text; minimal root text with no skills.
4. Grade blinded diffs and artifacts only, with a judge model from another vendor.
5. Delete every doc, rule or skill that misses the pre-registered bar.

Every recurring failure seen across the runs becomes a check, not new prose.
