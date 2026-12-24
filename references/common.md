# Common norms — shared by every module

What global configuration and project content both follow. Read this before writing any covered content. The common layer is a floor, not the whole: each section names the condition that sends you deeper.

**读法:** § Structure principles when shaping a skill or rule file; § Human pages / § File language / § Wording for every file; § Body writing for sentences; § Committed content before any commit.

| Need | Section |
|------|---------|
| How to split and order content | § Structure principles |
| Human pages, update log | § Human pages and update log |
| Which language a file uses | § File language |
| Names and pronouns | § Wording |
| Affirmative/negative, freedom, partial read | § Body writing |
| Secrets, machine-local values | § Committed content |
| Which home a content goes to | `references/content-boundaries.md` |

## Structure principles (required)

Apply when writing any skill or rule file. Each rule carries its test.

1. **One content, one home.** Write it once; elsewhere cite it with a condition ("when X, read Y"), never a bare pointer. Test: search the whole skill for one norm; only one place carries its body.
2. **The common layer is a floor, not the whole.** State that it is incomplete and list the branches below with their trigger conditions. Test: a reader who stops here knows what exists below and when to go there.
3. **The branch condition lives one level up.** Where the reader is now, they can tell whether to go deeper; the branch itself only says what to do once inside.
4. **Specialization adds, never overrides.** A lower layer adds constraints. If a case must contradict the common rule, the common rule is too wide: narrow it, or state the exception at the common layer.
5. **Structure by category, entry by situation.** Files follow content modules; each section's heading and first line name the situation that needs it. Category decides where content lives; situation decides whether it is found.
6. **The common layer stays readable in one pass.** It is a toll booth, not a warehouse. Move detail down when it grows past a screen.
7. **Depth stays at three:** hub → module → section. Deeper costs more to navigate than it saves.
8. **Prune before splitting.** Splitting answers volume; it is not a default. A twenty-line skill is not split. After splitting, ask of each line: would behavior change if this were deleted? If not, delete it.
9. **Description: summary and trigger in the first sentence, spoken names after.** The trigger words sit inside the first 300 characters.

Whole-file test: pick a situation, walk from the hub down; reach the right section without backtracking or guessing. If not, a hook is missing — not content.

## Human pages and update log (required)

- `README.md` is the Chinese default human page; `README-EN.md` is the English companion. Same facts, mutual top links.
- `DEVLOG.md` is the Chinese update log: newest first, one entry per meaningful update (content, scripts, layout). Entry heading `## YYYY-MM-DD HH:MM +08` (local time). Each entry carries three bullets: **改了什么** (the concrete change), **为何** (the trigger: the user's instruction, an observed pitfall, a cited source change), **涉及** (files touched; companions checked, or why skipped). A pure typo/format fix may skip the entry but still runs the companion check. Entries already written in another language are translated into Chinese in place (same facts), not left bilingual. Missing `DEVLOG.md`, or a non-Chinese body, is must-fix at both check depths.
- Writing a skill → its README shape (install prompt, the three content sections) is `references/skill-authoring.md` § README at skill root + § Install prompt.
- Writing a project → its README shape (intro, progress log) is sibling `jeffrey-agent-workflow-skill` `references/startup-and-layout.md` § Projects.

## File language (required)

| File | Language |
|------|----------|
| `README.md` | Chinese (default human page); top link to `README-EN.md` |
| `README-EN.md` | English; top link to `README.md` |
| `DEVLOG.md` | Chinese; paths, identifiers and commands keep their original form |
| Everything else: `SKILL.md`, `references/`, `examples/`, headings, body | English |

- The YAML `description` is English and carries a spoken name (which may be Chinese) only when the user has one — `references/skill-authoring.md` § Spoken names.
- Speak to the user in the user's language in conversation; this table governs files only.
- A language violation is must-fix at both check depths — `references/agent-check.md` § Depth.

## Wording (required)

### Agent-app names

Do not use a specific agent app name or a specific project name. Write **the current agent app**, **Agent**, or **the agent**; for a project write a placeholder such as `<Project>` or `<Plugin>`. This applies anywhere in a skill or rule file: hub, README, references, examples, scripts, templates, agents, tools, filenames.

Forbidden names (any capitalization or spacing): Cursor, Claude, Claude Code, ClaudeCode, Codex, Gemini, Antigravity, Copilot, WorkBuddy, Trae, CodeBuddy — including those names inside paths and filenames (a file or directory named after an agent, such as that agent's own instruction file or config directory, counts).

The ban covers every agent app and every project, not only the names in the list above. The list is what the check matches; a project name has no list and is judged by reading.

**Must:** discover the current app's skills path from the skill's location or from that app's spec; never hard-code an agent app directory. Refer to an agent-specific file as "the agent-specific adapter / rule file"; the agent finds its real name in its own spec.

**Must not:** use a specific agent app name, that app's path, or a specific project name. *(← Must: agent-agnostic wording, placeholders for projects)*

The install prompt says「某一个 Agent 产品」, not an agent app name.

**The one exception — the agent-specific spec file.** A skill repo can be referenced by several agent apps. The part only one agent app understands lives on that app's own base branch of the skill repo, as one file in the skill folder root named `<agent>-spec.md`. It is the only file where an agent app name may appear, in its name and in its text. The mechanism, index line and update-time check are `references/skill-authoring.md` § Agent-specific spec file. The check skips root files matching `*-spec.md`.

**External CLI dispatch targets (exception).** When a banned name is the *target* of a shell dispatch — an external CLI the agent runs for the user — the name, its commands, launcher/config paths and model keys are tool identifiers, not the host agent app, and may appear in shared files that document that dispatch flow (their home: sibling `jeffrey-agent-workflow-skill/references/external-cli-dispatch.md`). The flow must stay one any agent app can follow as-is; naming the *host* app or writing host-specific procedure into shared files is still forbidden.

This section is the ban list (needed so the check can name what is forbidden). CSS `cursor:` in stylesheets is the CSS property, not an agent app name. A git host (`origin.cursor.com`, `cursor.com`), a hyphenated command or record id (`/push-cursor`, `cursor-config`), a git remote name written as a code span or after `add ` / `-u `, or a protocol prompt deeplink (`cursor://…`), is a host/CLI identifier, not an agent app name.

### Person names

Do not write the name of any person (the user, a teammate, a reviewer, an owner) anywhere in a skill or rule file: hub, README, references, examples, scripts, templates, the update log. This holds for headings and display titles as well.

**Must:** call the person who uses the skill **the user** (「用户」 in Chinese) every time, with no pronoun standing in for the user: write 「用户」「用户的」 and **the user / the user's**, and rephrase when repeating it reads heavy. For any other person write the role (reviewer, owner, the toolbox owner) or a placeholder such as `<reviewer>`.

**Must not:** write a person's name, or any pronoun for the user: **he / his / him / himself / she / her** and 「他」「她」, and equally **they / their / them / themselves** when they point at the user. *(← Must: "the user" every time, a role or placeholder for anyone else)*

**Exempt:** identifiers that already carry a name and must stay stable: the skill id and folder name, a repository name, a URL, a command or file name. Do not copy an identifier into running text, a title or a display name. A person name has no list; the check judges it by reading.

## Body writing (required)

### Positive / negative norms

Applies to skill `SKILL.md` / `references/` and project rules (`AGENTS.md`, satellites, `.mdc`). Same rule in `references/project-rules.md` § Writing norms.

**Prefer affirmative** imperatives (**Must** / **Do** / **When→Then**).

Write a negative (**Must not / Do not / Never / 禁止 / 不要**) **only when** the affirmative's scope is too broad: it would also cover something that must be excluded, and that part needs saying. The negative is a carve-out inside a positive norm's scope (same concern: what to do instead, or the allowed path), so a **positive** norm that **contains or overlaps** it must already exist. The negative sharpens the positive; it must not stand alone.

| OK | Not OK |
|----|--------|
| Must: human pages = the README pair. Must not: create a separate `human-guide.html`. | Must not: create `human-guide.html`. *(alone)* |
| Must: partial-read needed `##` only. Must not: read a whole multi-section file in full by default. | Must not: read whole file. *(alone)* |
| 提交说明默认中文。 | 同句肯定后再加括号否定（例如默认中文后又写勿用英文）— 括号否定多余，只留肯定 |

**If you cannot name the overlapping positive** → rewrite as **Must** only (state the allowed behavior); drop the orphan negative.

**Human README prose:** prefer affirmative-only. After a complete positive, drop redundant paren negatives (the check flags those).

Authoring / update check: every new or touched Must not has an explicit paired Must (same file or clearly cited). The skill-domain check (`references/agent-check.md`) flags unpaired negatives and redundant paren negatives.

### Loose where judgment is needed, tight where it is not

The model's autonomy is its main value: it often finds things the author did not think of. Autonomy is needed only where the answer depends on the actual situation. Elsewhere the content should be exact.

Judge each place yourself: does it need a judgment that depends on the actual situation? Ask the user only when you cannot tell.

- **Yes, it needs judgment:** state the result wanted, the boundaries, and how to tell it came out right. Do not prescribe the method, and do not build in ready-made answers: template libraries, case libraries, lookup tables, "same industry or similar, so copy it".
- **No, the result is fixed:** write it concretely, step by step, leaving nothing for the model to guess. Long or easy-to-drop sequences belong here.
- **Boundaries stay in both:** what must not be touched, what needs the user's decision first, hard requirements of the format or the platform.

Examples follow principles: write the principle first, and add a concrete case only after the same failure has repeated despite it, taken from a real record, never invented. An empty case index satisfies the layer until then.

Authoring / update check (judged by a person, not scriptable; belongs with the `review` findings): apply it while writing each section, not only when the check runs, because the script cannot catch it. Flag, for the user's decision, a judgment place that prescribes the method or carries a ready-made answer, and a fixed place written vaguely. Reference for wording that passes: sibling `jeffrey-product-design-skill` (a firm flow, a concrete precedence order, no style templates).

### Partial read

**Consuming** a skill or project/plugin rules file: do not read the whole file in full by default into context.

Result wanted: the context holds what the task needs and little else. The hub routes to the matching `references/` file; a long multi-section file can be read by section. How to get there is the model's call; the same holds for `AGENTS.md` and plugin rules docs.

**Authoring:** follow the thin-hub budget (`references/skill-authoring.md` § Thin hub / slash-attach budget). For long single files, add a top **读法 / when→which `##`** table. Keep always-on adapters as pointers (omit full body copies).

## Committed content (required)

No machine-local values (absolute paths with a username, device serials, addresses, account or session ids, tokens, keys, phone numbers, emails) and no secrets in committed content. Such values live in a git-ignored `local.md` beside the file that needs them, with a committed `local.example.md` carrying the same keys and `<PLACEHOLDER>` values; committed text refers to the key, not the value.

The full rule, the staged-diff scan and the private-input procedure are sibling `jeffrey-agent-workflow-skill` `references/git-workflow.md` § Privacy in committed content. The check side is `references/agent-check.md` § Cross-domain.

## Before writing

Read the current original and edit in place; explore the source, examples and docs before writing; read the target skill's `references/cross-reference.md` before changing its files. Canonical: sibling `jeffrey-agent-workflow-skill` `references/configuration-updates.md` § Updating skills. Skill-specific exploration order → `references/skill-authoring.md` § Exploration checklist.