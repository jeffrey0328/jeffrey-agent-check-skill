# Plugin norms & checks

Plugins are created and maintained under the portable [Agent Plugins standard](https://agent-plugins.org/specification) plus the **current agent app’s plugin spec** (manifest layout, bundled skill/agent/hook/MCP structure, version fields, install mechanism) plus `preferences.md`. Read that spec first; the app’s own plugin-authoring skill (when it has one) is the how-to — this file is the check standard.

**读法:** § Structure for authoring/shape; § Version & pins for release checks; § Install records for machine state; § Check list for the gate.

## Structure

- The standalone plugin directory is the package root. Place its portable `plugin.json` directly in that root, with `skills/`, `mcp.json`, `hooks.json`, and other applicable components at their standard root-relative locations. Place source, resources, and runtime entry points within the same package.
- Use one exact plugin ID across the plugin directory basename, portable manifest `name`, and every plugin compatibility manifest `name`. The directory name uses the portable manifest’s valid ID syntax.
- Support mainstream agent apps through the portable Agent Plugins format, shared Agent Skills, and standard MCP transports where applicable. Provide client-specific manifests or setup instructions where a mainstream client requires them, reusing the same implementation and skills. Check each intended client’s current specification and document which integrations were verified and any remaining limitations.
- Bundled skills follow `skill-authoring.md` like any other skill, with the plugin’s packaging rules on top (e.g. a bundled skill pinned as a submodule is edited in its source repo, never hand-edited inside the plugin tree).
- Bundled MCP declarations use sanitized portable paths or placeholders. User-specific MCP configuration travels as sanitized examples; credentials and machine-local paths stay in local configuration.
- Wording: no specific agent app name or project name in shared plugin content — `references/common.md` § Wording.

## Version & pins

- All version manifests of a plugin stay equal to each other and to the product’s release version when the plugin ships with a product.
- Submodule pins point at commits that exist on their declared remotes; after a pin bump the working tree is updated to the pin (`git submodule update --init --recursive`).
- A content change (bundled skill body, manifest, MCP config) ships as a new plugin version through the product’s established release path — updating a bundled skill alone does not count as shipping.
- After a release, the plugin instance installed in the working agent is refreshed and its version verified against the release.

## Install records

- Install output and per-machine state (caches, runtime data, records embedding absolute install paths) are never committed.
- What travels is the sanitized lock inventory: one entry per plugin with id, display name, version, scope, market id/source, visibility, enabled — no paths, no timestamps.
- The lock is regenerated whenever a plugin is installed, removed, or toggled; enabled-plugin settings and the lock agree.

## Check list (full)

| Check | Pass |
|-------|------|
| Package root & ID | Run the fixed check script with `--plugin <plugin-directory>` on the authored source: root portable manifest, directory/manifest ID agreement, and compatible MCP schema when present |
| Mainstream compatibility | Shared portable components and any required client adapters follow each supported client’s current spec; validate actual loading and shared MCP/skills where applicable and record the verified coverage |
| Manifest layout | Matches the current app’s plugin spec; all required manifests present and mutually consistent |
| Versions | All version fields equal; equal to the product release version when shipped together |
| Pins | Every submodule pin exists on its remote; working tree matches the pin |
| Bundled skills | Pass `skill-authoring.md`; edited in source repos, not in the plugin tree |
| Secrets / machine values | Bundled MCP declarations use portable paths; user-specific examples are sanitized, and secrets and machine-local values stay local |
| Lock & settings | Lock inventory matches installed records and enabled settings; regenerated after the last install/remove/toggle |
| Settings file | Edited per the current app's settings spec, read first; the tracked settings file holds only the enabled-plugin list and CLI settings, with no keys, absolute paths or other per-machine values |
| Installed instance | The working agent’s installed copy matches the released version |

Quick check (before use): verify the source root and plugin ID with the fixed check script when source is available, plus enabled state, version fields present, no broken pin, and installed instance loadable. The source directory check applies to the authored package; versioned installation-cache paths are checked through their install records.

## Must

- Read the portable standard and current app’s plugin spec before authoring or checking a plugin, then verify the intended mainstream client integrations.
- Ship content changes as a new version through the established release path, and refresh the working agent’s installed instance.
- Keep the sanitized lock in sync with installs, removals, and toggles.

## Must not

- Hand-edit a bundled submodule skill inside the plugin tree. *(← Must: bundled skills edited in source repos)*
- Commit install output, runtime state, or records with absolute paths. *(← Must: only the sanitized lock travels)*