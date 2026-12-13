---
name: agentic-product-definition
description: Use when setting up a new project with the Agentic Product Definition process (living product definition, product decisions, merge gate), bringing an existing project up to date with the kit, or running the kickoff that writes a new product's first product definition.
---

# Agentic Product Definition: set up a project

Copies the kit from this repository (`kit/`) into a target project, fills in its settings, and runs the kickoff. Read `docs/guide.md` first: it's short.

## 1. Ask the settings (numbered, one message, a recommendation for each)

1. **Product name** and a one-line description.
2. **Owner** (approves product decisions, merges PRs).
3. **Toolset:** Superpowers plus grill-me (recommended), gstack, or something else (OpenSpec, Kiro, Spec Kit, own equivalents). A personal choice: never decide it for them. Follow the matching recipe in `docs/with-other-tools.md`.
4. **Coding tool's docs folder** for design specs and plans. Default: `superpowers`; for gstack, ask where it saves design docs.
5. **Enforcement:** local Claude Code hook (recommended solo), GitHub Action (recommended for teams), or both.
6. **Acceptance gate:** must a ticket be "seen working by the owner" before it closes? If yes, where.
7. **Approval:** owner merges every PR (recommended solo), or tiered: agents approve routine updates, a human approves significant product decisions.

## 2. Copy the kit

From `kit/` into the target project's root, keeping paths:

* `CLAUDE.md` (if one exists, merge: add the kit's sections, keep the project's rules, show the owner)
* `docs/product/overview.md`, `docs/product/_subpage-template.md`
* `docs/decisions/README.md`, `docs/decisions/0000-template.md`
* `docs/status.md`
* `.claude/skills/ticket-hygiene/SKILL.md`
* `.github/pull_request_template.md`
* Hook: `.claude/hooks/ticket_hygiene.py` and `.claude/settings.json` (merge with existing settings)
* Action: `.github/workflows/merge-gate.yml`

Never overwrite an existing file without showing the owner the difference.

## 3. Fill in the settings

| Placeholder | Value |
|---|---|
| `{{PRODUCT_NAME}}`, `{{ONE_LINE_DESCRIPTION}}` | Setting 1 |
| `{{OWNER_NAME}}` | Setting 2 |
| `{{WORKFLOW_FOLDER}}` | Setting 4 |
| `{{HOOK_NOTE}}` | " (enforced by a hook)" if the hook was chosen; otherwise empty |
| `{{ACCEPTANCE_RULE}}` | On: "A ticket that changes anything users see needs a Done-when item 'seen working by {{OWNER_NAME}} {{where}}'. Releasing is separate from closing." Off: "No acceptance gate; tickets close after the closing check." |
| `{{MERGE_NOTE}}` | Solo: "; Claude never merges". Tiered: " that makes a significant product decision; agents may approve routine updates" |

**Toolset:** follow its recipe in `docs/with-other-tools.md`. Check whether each recommended skill is already available (installed, or synced from the person's claude.ai account) and do nothing if so; otherwise offer the recipe's install commands and let the person choose the scope (never project scope unless they ask). If the project already has `openspec/`, `.kiro/` or `.specify/`, say so and propose that page's reduced setup instead of the full kit.

Remove the kit's instruction comments; keep the italic hints for whoever fills the pages in. Ask the owner for any working preferences for the *Working with* section (e.g. "number options so I can reply by number"); if none, delete the section. If the Action was chosen, tell the owner how to make `merge-gate` a required check.

## 4. Commit

One commit (or one PR, if others use the main branch): "Add Agentic Product Definition kit", listing the settings chosen.

## 5. Kickoff

New product: run `prompts/kickoff.md`, which writes the overview and any decisions before any design. Existing product: `prompts/catch-up.md`. Later, a major feature also starts with `prompts/kickoff.md`.

## 6. Updating a project that uses an earlier version

Compare its files with `kit/` and list the differences as numbered recommendations (adopt, adapt or skip, with a reason). Change nothing until the owner agrees.
