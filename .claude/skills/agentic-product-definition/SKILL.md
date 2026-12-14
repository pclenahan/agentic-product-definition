---
name: agentic-product-definition
description: Use when setting up a new project with the Agentic Product Definition process (living product definition, product decisions, merge gate), bringing an existing project up to date with the kit, or running the kickoff that writes a new product's first product definition.
---

# Agentic Product Definition: set up a project

Copies the kit from this repository (`kit/`) into a target project, fills in its settings, and runs the kickoff. Read `docs/guide.md` first: it's short.

## 0. Make sure there's a repo

If the project folder isn't a git repository with a GitHub remote, offer to create one (private by default) and do every git and GitHub step yourself. Many owners don't use git or GitHub directly: walk them through only what they must do themselves, such as signing in to GitHub.

## 1. Ask the settings (numbered, one message, a recommendation for each)

1. **Product name** and a one-line description.
2. **Owner** (approves product decisions, merges PRs).
3. **Toolset:** Superpowers plus grill-me (recommended), gstack, or something else (OpenSpec, Kiro, Spec Kit, own equivalents). A personal choice: never decide it for them. Follow the matching recipe in `docs/with-other-tools.md`.
4. **Design specs folder:** where the coding tool saves design specs and plans. Default: `docs/superpowers/`; for gstack or another tool, ask where it saves them.
5. **Enforcement:** local Claude Code hook (recommended solo), GitHub Action (recommended for teams), or both.
6. **Acceptance gate:** must a ticket be "seen working by the owner" before it closes? If yes, where.
7. **Approval** (the merge is the review, so whoever approves should read the PR): owner clicks merge on GitHub (recommended: the click puts the PR in front of them); owner approves each PR in chat, then Claude merges it (for owners who'd rather not use GitHub at all); or tiered, for teams: agents merge routine PRs once the gate passes, a human merges any PR with a significant product decision.
8. **Working preferences** (optional): anything the owner wants every agent to do, e.g. "number options so I can reply by number".

## 2. Copy the kit

From `kit/` into the target project's root, keeping paths:

* `CLAUDE.md` (if one exists, merge: add the kit's sections, keep the project's rules, show the owner)
* `docs/product/overview.md`, `docs/product/_subpage-template.md`
* `docs/decisions/README.md`, `docs/decisions/0000-template.md`
* `docs/status.md`
* `.claude/skills/ticket-hygiene/SKILL.md`
* `.github/pull_request_template.md` (if the project already has one, keep it and add the kit's `## Assumptions`, `## Docs` and `## Follow-ups` sections; show the owner)
* Hook: `.claude/hooks/ticket_hygiene.py` and `.claude/settings.json` (merge with existing settings)
* Action: `.github/workflows/merge-gate.yml`

Never overwrite an existing file without showing the owner the difference. If the team already has its own ticket format, keep it: the ticket-hygiene skill lists the parts it must carry.

## 3. Fill in the settings

| Placeholder | Value |
|---|---|
| `{{PRODUCT_NAME}}`, `{{ONE_LINE_DESCRIPTION}}` | Setting 1 |
| `{{OWNER_NAME}}` | Setting 2 |
| `{{DESIGN_SPECS_FOLDER}}` | Setting 4 |
| `{{OWNER_PREFERENCES}}` | Setting 8, one per line; if none, delete the *Working with* section |
| `{{HOOK_NOTE}}` | " (enforced by a hook)" if the hook was chosen; otherwise empty |
| `{{ACCEPTANCE_RULE}}` | On: "A ticket that changes anything users see needs a Done-when item 'seen working by {{OWNER_NAME}} {{where}}'. Releasing is separate from closing." Off: "No acceptance gate; tickets close after the closing check." |
| `{{MERGE_RULE}}` | Setting 7. Owner merges: "{{OWNER_NAME}} merges every PR; Claude never merges." Approve in chat: "{{OWNER_NAME}} approves every PR in chat. Claude first shows the PR's Assumptions, Docs and calls to check, asks for approval of that PR by number, records the approval as a PR comment, then merges; never without that approval." Tiered: "{{OWNER_NAME}} merges every PR that makes a significant product decision; agents may merge routine PRs once the merge gate passes." |

**Toolset:** follow its recipe in `docs/with-other-tools.md`. Check whether each recommended skill is already available (installed, or synced from the person's claude.ai account) and do nothing if so; otherwise offer the recipe's install commands and let the person choose the scope (never project scope unless they ask). If the project already has `openspec/`, `.kiro/` or `.specify/`, say so and propose that page's reduced setup instead of the full kit.

Remove the kit's instruction comments; keep the italic hints for whoever fills the pages in. If the Action was chosen, tell the owner how to make `merge-gate` a required check.

## 4. Commit

One commit (or one PR, if others use the main branch): "Add Agentic Product Definition kit", listing the settings chosen.

## 5. Kickoff

New product: run `prompts/kickoff.md`, which writes the overview and any decisions before any design. Existing product: `prompts/catch-up.md`. Later, a major feature also starts with `prompts/kickoff.md`.

## 6. Updating a project that uses an earlier version

Compare its files with `kit/` and list the differences as numbered recommendations (adopt, adapt or skip, with a reason). Change nothing until the owner agrees. Where the kit has renamed or moved something (for example, subpages moved from `features/` and `shared/` folders to `feature-<area>.md` and `shared-<topic>.md` beside the overview), propose moving the project's files and fixing every link to them, in one PR.
