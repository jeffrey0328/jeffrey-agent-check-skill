# Memory norms & checks

Auto-memory (user scope and project scope) is written and read per the current agent app’s memory mechanism plus `preferences.md`. Memory is context for what was true when written — never a substitute for reading current state.

**读法:** § Write for creating/updating entries; § Read for using entries; § Check list for the gate.

## Write

- Save only what persists across conversations: user role/preferences, feedback (corrections and confirmed non-obvious approaches, with the reason), project decisions/owners/deadlines not derivable from code or git (absolute dates), references to external resources.
- One topic per file; the scope’s `MEMORY.md` index links every topic file with a one-line hook. Keep the index and files in sync both ways.
- Single home, no duplicate records (2026-11-21 「不要重复记录」): a fact's full content lives in exactly one file. The user's decision-tendency / language-system facts belong to the user-scope profile `user-decision-language-profile` — absorb them from other entries (move, then delete the source entry or trim it to a pointer). Index hooks and one-line profile pointers are navigation, not second records; behavioral rules live in the fitting skill, not memory. Once a rule lives in a skill, delete the whole memory entry (absorb its unique facts first), leaving no pointer (user ruling 2026-11-25, stricter than a pointer).
- Conversation-only state belongs in plans or tasks, not memory.
- No secrets, tokens, or machine-local values in memory that syncs as committed content; project-scoped memory stays on disk (its folder name encodes machine paths).
- Ask the user before every write (user ruling 2026-12-03: 「以后写入记忆前必须问我」). Any create, update or delete of an entry in either scope — including the index line, the profile update, and an entry the user just asked to remember or forget — goes through one question card that shows the scope, the entry or the exact change, and the reason; write only after the user agrees. Batch several entries from one turn into one card round. The agent's judgment of what deserves memory is not trusted to run unattended; the user's yes is the gate.

## Read

- Read the index and the linked topic files when relevant; always when the user asks to check/recall/remember.
- Before acting on a memory that names a file, function, or flag: verify it still exists (using file-read / search tools). A repo-state snapshot in memory is frozen in time — for recent/current state prefer `git log` or the code.
- When memory conflicts with what you observe now, trust the observation; propose the entry update to the user (§ Write) rather than writing it silently.
- If the user says to ignore memory: do not apply, cite, or compare against it.

## Check list (full)

| Check | Pass |
|-------|------|
| Index integrity | Every `MEMORY.md` link resolves to an existing topic file; every topic file is indexed |
| Type fit | Each entry matches its type (user / feedback / project / reference); conversation-only state is not stored |
| Freshness | Entries naming files/functions/flags verified against current state; stale entries updated or marked |
| Secrets / machine values | None in synced memory content |
| Write consent | Every entry written this turn has the user's agreement on a card from before the write |
| Scope | User-scope facts in user memory; project facts in project memory; no cross-scope duplication |
| Person names | No person's name in an entry, its title or its file name; the person is "the user" (「用户」); identifiers that already carry a name (a skill id, a repository name, a URL) are exempt — `skill-authoring.md` § Person names |

Quick check (before use): the entry’s factual claims verified against current state; index link resolves.

## Must

- Get the user's agreement on a card before any memory write, in either scope, including entries the user asked to remember or forget.
- Verify a memory’s factual claims against current files before recommending or acting on them.
- Keep each scope’s index and topic files in sync.
- Write the person as "the user" (「用户」) every time, never a pronoun for them, and name no one in an entry, its title or its file name.
- Trust current observation over a conflicting memory; propose the entry update through the write gate.

## Must not

- Write, edit or delete any memory entry without the user's prior agreement, even one the user asked to remember. *(← Must: ask before every write)*
- Store conversation-only state in memory. *(← Must: memory holds cross-conversation facts; plans/tasks hold the rest)*
- Act on a memory-named path or symbol without verifying it exists now. *(← Must: verify before acting)*
- Put a person's name, or a pronoun for the user, in a memory entry, its title or its file name. *(← Must: "the user" every time)*