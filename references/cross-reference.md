# Cross-reference map

Records **who references each tracked file** and whether the reference is to the **whole file (whole file)** or a **specific section (§)**.

**How to read:** Grep `^## ` for the target filename, then read only its row group.

## Maintenance rule (required)

- **Before editing** any file listed below (rename, move, delete, or rename/remove a `##` / `§` heading that appears in the Scope column), **read this record first** and update every listed referencer.
- **After editing**, keep this record in sync.
- **Scope of tracking:** all `references/*.md`, `examples/*`, `scripts/*`, and `kind.txt`. `SKILL.md` / `README.md` / `README-EN.md` appear as **referencers** only.

## references/

### cross-reference.md (this file)
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「Editing…」+ Always | whole file |
| `hub-norms.md` (top table + File index + Must + DoD) | whole file |
| `common.md` § Before writing | whole file |
| `skill-authoring.md` § Exploration checklist | whole file |

### common.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「Common」+ Always「Common before specific」 | whole file |
| `hub-norms.md` File index + Must + Must not + DoD | whole file + § Structure principles / § Human pages / § File language / § Wording / § Body writing / § Committed content |
| `agent-check.md` header + § Covered content + § Depth + § Flow + § Domains + § Cross-domain | whole file + § File language / § Body writing / § Structure principles / § Committed content |
| `skill-authoring.md` header + § File roles + § Thin hub + § README + § Synchronize | § Human pages / § File language / § Wording / § Partial read / § Body writing |
| `content-boundaries.md` § Rule vs Skill triage (Writing norms) | § Body writing |
| `rule-norms.md` header + § Check list | § Body writing / § Committed content |
| `project-norms.md` header + § Governance files + § Check list | § Human pages / § File language / § Body writing |
| `plugin-norms.md` § Structure | § Wording |
| `memory-norms.md` § Check list | § Wording |
| `preferences.md` § Skill shape & language | § Body writing / § File language |
| `examples/agent-snippet.md` § Norms | § Body writing |
| `references/project-rules.md` (§ Partial read line + § Writing norms + DoD) | § Partial read / § Positive / negative norms |
| sibling `jeffrey-agent-workflow-skill/references/external-cli-dispatch.md` (intro) | § Agent-app names (dispatch-target exemption) |
| sibling `jeffrey-agent-workflow-skill` `references/configuration-updates.md` § Updating skills + `AGENTS.md` | § File language / § Wording / § Body writing |
| sibling `jeffrey-agent-config-skill/references/hub-norms.md` | § Agent-app names / § Positive / negative norms |
| **Cites:** `skill-authoring.md` § README / § Install prompt / § Spoken names / § Agent-specific spec file / § Thin hub / § Exploration checklist; `content-boundaries.md`; `agent-check.md` § Depth / § Cross-domain; `references/project-rules.md` § Writing norms; sibling `jeffrey-agent-workflow-skill` `references/startup-and-layout.md` § Projects, `references/git-workflow.md` § Privacy in committed content, `references/configuration-updates.md` § Updating skills, `references/external-cli-dispatch.md`; sibling `jeffrey-product-design-skill` | pointer |

### content-boundaries.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「Common / where a content goes」 | whole file |
| `hub-norms.md` File index + Must | whole file + § Skill placement |
| `common.md` top table | whole file |
| `rule-norms.md` header + § Which home + § User-level AGENTS.md | § Rule vs Skill triage / § Rule creation workflow / § Decision tree |
| `project-norms.md` § When to write project AGENTS.md + § Agent-specific rule format + § In-project skills + § Check list | § Rule vs Skill triage / § Judging agent-specific content / § Where agent-specific content lives / § Skill placement |
| `skill-authoring.md` § Global skill id + § Experience records | § Skill placement / whole file |
| `preferences.md` § Naming & creation | § Rule vs Skill triage |
| sibling `jeffrey-agent-workflow-skill/SKILL.md` § Situations + § Agent-specific spec index | § Rule vs Skill triage / § Judging agent-specific content |
| `references/project-rules.md` (triage gate + templates table) + sibling `jeffrey-agent-workflow-skill/references/delegate-new-chat.md` § Agent-specific procedure | § Rule vs Skill triage / § Where agent-specific content lives |
| sibling `jeffrey-agent-workflow-skill/README.md` / `README-EN.md` | whole file |
| **Cites:** `memory-norms.md` § Write; `rule-norms.md` § Which home; `skill-authoring.md` § File roles / § Agent-specific spec file / § Global skill id; `common.md` § Body writing; `project-norms.md`; `preferences.md` header; `references/project-rules.md` §1.1.1 + sibling `jeffrey-agent-workflow-skill/SKILL.md` § Agent-specific spec index | pointer |

### agent-check.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Commands + Route「Check」+ Always | whole file + § When / § Depth |
| `hub-norms.md` File index + Must + DoD | whole file |
| `common.md` § File language + § Committed content | § Depth / § Cross-domain |
| `skill-authoring.md` header | whole file (gate) |
| `plugin-norms.md` / `project-norms.md` / `rule-norms.md` / `memory-norms.md` headers + check lists | § Depth / § Flow |
| `sync-on-update.md` § Resident | whole file (full depth) |
| **Cites:** sibling `jeffrey-agent-workflow-skill/references/corrections.md` § From the first correction (check placement by scope) | Pointer |

### skill-authoring.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「Global / skill」+ Always「Authoring」 | whole file + § Install prompt + § Global skill id + § Agent-specific spec file |
| `hub-norms.md` File index + Must + DoD | whole file + § File roles / § Spoken names / § Global skill id / § Agent-specific spec file / § README |
| `common.md` § Human pages + § File language + § Wording + § Partial read + § Before writing | § README / § Install prompt / § Spoken names / § Agent-specific spec file / § Thin hub / § Exploration checklist |
| `agent-check.md` § Covered content + § Depth + § Domains | whole file + § Agent-specific spec file |
| `content-boundaries.md` § Skill placement + § Rule vs Skill triage (Structure row) | § Global skill id / § File roles |
| `plugin-norms.md` § Structure + § Check list | whole file (bundled skills) |
| `project-norms.md` § In-project skills + § Check list | whole file (shape) |
| `rule-norms.md` § Which home | § Agent-specific spec file |
| `preferences.md` § Skill shape & language | § Skill kind + § Post-write user brief + § Description: when to load |
| `sync-on-update.md` § Resident + § Companion sync | § Agent-specific spec file + § Synchronize companion files |
| sibling `jeffrey-agent-workflow-skill` `references/configuration-updates.md` § Updating skills + `references/startup-and-layout.md` § Layout | § Spoken names + § Experience records |
| sibling `jeffrey-agent-workflow-skill/AGENTS.md` + skills-root `AGENTS.md` | whole file (authoring pointer) |
| sibling `jeffrey-agent-toolbox-skill/SKILL.md` + `memory/android-host.md` | § Experience records |
| sibling `jeffrey-agent-config-skill/references/hub-norms.md` | § Thin hub + § Prefer static skill assets |
| sibling `jeffrey-product-dev-skill/references/learn-from-runs.md` + `memory/*` | § Experience records + § Skill kind |
| sibling `jeffrey-video-edit-skill/references/update-loop.md`, `jeffrey-human-like-skill/references/update-loop.md` | § Experience records + § Skill kind |
| `examples/three-layer-layout.md` | § Three layers |
| `examples/agent-snippet.md` | § Prefer static skill assets |
| **Cites:** `common.md`; `agent-check.md`; `sync-on-update.md`; `cross-reference.md`; `hub-norms.md`; `content-boundaries.md`; `examples/*`; `references/repo-exploration.md` + sibling `jeffrey-agent-workflow-skill` `references/git-workflow.md` § Git workflow | pointer |

### plugin-norms.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「Global / plugin」 | whole file |
| `hub-norms.md` File index | whole file |
| `agent-check.md` § Covered content + § Domains | whole file |
| `preferences.md` § Naming & creation / § Content hygiene | § Structure / § Check list |

### project-norms.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「In-project」 | whole file |
| `hub-norms.md` File index | whole file |
| `agent-check.md` § Covered content + § Domains | whole file |
| `content-boundaries.md` § Skill placement | whole file (project-side check) |
| `rule-norms.md` § User-level AGENTS.md | whole file (project home) |
| **Cites:** `references/project-rules.md` + sibling `jeffrey-agent-workflow-skill` `references/startup-and-layout.md` § Projects; `common.md`; `content-boundaries.md`; `rule-norms.md` § Which home; `skill-authoring.md` | pointer |

### rule-norms.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「Global / rule」 | whole file |
| `hub-norms.md` File index | whole file |
| `agent-check.md` § Covered content + § Domains | whole file |
| `content-boundaries.md` § Where agent-specific content lives + § Judging agent-specific content | § Which home |
| `project-norms.md` § Agent-specific rule format | § Which home |
| **Cites:** `content-boundaries.md`; `common.md`; `skill-authoring.md` § Agent-specific spec file; `project-norms.md`; `references/project-rules.md` § 3 | pointer |

### memory-norms.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「Global / memory」 | whole file |
| `hub-norms.md` File index | whole file |
| `agent-check.md` § Covered content + § Domains | whole file |
| `content-boundaries.md` § Decision tree | § Write |

### preferences.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「preferences」+ Always | whole file |
| `hub-norms.md` File index + Must | whole file |
| `agent-check.md` § Depth + § Flow + § Cross-domain | whole file |
| `common.md` header; `plugin-norms.md` / `project-norms.md` / `rule-norms.md` / `memory-norms.md` headers | whole file |

### sync-on-update.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「another skill updated」+ Always | whole file |
| `hub-norms.md` File index + Must | whole file |
| `skill-authoring.md` header | whole file |

### hub-norms.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「own file index / DoD」+ Always | whole file |
| `common.md` § Partial read (thin-hub reference layout) | whole file |
| **Cites:** sibling `jeffrey-agent-workflow-skill/references/corrections.md` § From the first correction (check placement by scope) | Pointer |

### de-prose-audit.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Route「Audit agent-facing prose」 | whole file |
| `agent-check.md` § Depth (full) + § Cross-domain (Enforceable prose) | whole file |
| `hub-norms.md` File index | whole file |
| `README.md` / `README-EN.md` 功能介绍 + 常见改动 | whole file |
| sibling `jeffrey-agent-workflow-skill/references/corrections.md` § De-prose audit (trigger + pointer) | whole file |
| **Cites:** sibling `jeffrey-agent-workflow-skill/references/corrections.md` § Fix at the highest level that works (the enforcement levels) | pointer |

### project-rules.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` Route「Common」+ project-rule authoring rows | whole file |
| `content-boundaries.md` § Rule vs Skill triage + § Rule creation workflow | § Rule vs Skill triage / § 1.1.1 / § 3 / § Constraints |
| `common.md` § Body writing | § 3 |
| `project-norms.md` header + § When to write project AGENTS.md + § Governance files + § Check list + § Must | Whole file / § 1.0 / § 1.1.1 / § 2–3 |
| `rule-norms.md` header + § Check list | § 3 |
| `hub-norms.md` File index | whole file |
| `examples/agent-adapter.md` + `examples/project-rule-bootstrap.mdc` | Templates |
| sibling `jeffrey-agent-workflow-skill` `references/tier-models.md` § Not configured here (writer model, § 8.5) | § 8.5 |
| **Cites:** `references/content-boundaries.md` § Rule vs Skill triage; `references/rule-norms.md` § Which home; `references/common.md` § Positive / negative norms; sibling `jeffrey-agent-workflow-skill/references/git-workflow.md` § Git workflow; sibling `jeffrey-agent-workflow-skill/references/tier-models.md` § Not configured here; `repo-exploration.md`; `../examples/agent-adapter.md`; `../examples/project-rule-bootstrap.mdc` | Pointer |

### repo-exploration.md
| Referenced by | Scope |
|---------------|-------|
| `SKILL.md` Route「Common」+ large-repo rows | whole file |
| `skill-authoring.md` header + § Exploration checklist (large repos) | whole file |
| `references/project-rules.md` § 2.1 + § 11 (templates table) | whole file |
| `examples/agent-snippet.md` § Workflow | pointer |
| sibling `jeffrey-agent-workflow-skill/SKILL.md` § Situations (large repo row) | whole file |
| **Cites:** none in-repo | — |

## scripts/

### run_agent_check.py
| Referenced by | Scope |
|---------------|------|
| `agent-check.md` § Flow + § Must | whole file (script-first gate) |
| `plugin-norms.md` § Check list | plugin package check |
| `hub-norms.md` File index + § Must | whole file |
| `preferences.md` § Working style | whole file |
| `README.md` / `README-EN.md` 功能介绍 + 常见改动 | whole file |
| **Cites:** sibling `jeffrey-agent-workflow-skill/scripts/git_state.py` (the `sync` check runs it as a subprocess) | pointer |

## examples/

### three-layer-layout.md
| Referenced by | Scope |
|---------------|------|
| `SKILL.md` Layers table | whole file |
| `hub-norms.md` File index | whole file |
| `skill-authoring.md` § Thin hub (Reference layout line) | whole file |

### agent-snippet.md
| Referenced by | Scope |
|---------------|------|
| `hub-norms.md` File index | whole file |
| `skill-authoring.md` § Thin hub (Reference layout line) | whole file |
| **Cites:** `skill-authoring.md` § Prefer static; `common.md` § Body writing; `references/repo-exploration.md` | pointer |

### agent-adapter.md
| Referenced by | Scope |
|---------------|-------|
| `references/project-rules.md` § 1.2, § 4, § 8, § 10.2, § 11 (adapter steps + templates table + DoD) | whole file |

### project-rule-bootstrap.mdc
| Referenced by | Scope |
|---------------|-------|
| `references/project-rules.md` § 11 (templates table) | whole file |

## kind.txt
| Referenced by | Scope |
|---------------|------|
| `skill-authoring.md` § Skill kind + § File roles + § Synchronize companion files | whole file |
| `hub-norms.md` File index | whole file |
| `preferences.md` § Skill shape & language | whole file |