---
name: agentic-product-definition
description: Use when setting up a new project with the Agentic Product Definition process (living product definition, product decisions, merge gate), bringing an existing project up to date with the kit, or running the kickoff that writes a new product's first product definition.
---

# Agentic Product Definition: set up a project

Copies the kit from this repository (`kit/`) into a target project, fills in its settings, and runs the kickoff. Read `docs/guide.md` first: it's short.

## 1. Ask the settings (numbered, one message, a recommendation for each)

1. **Product name** and a one-line description.
2. **Owner** (approves product decisions, merges PRs).
3. **Companion skills:** Superpowers plus grill-me (recommended: they work well with this process), the person's own equivalents, or none. This is a personal choice: never decide it for them.
4. **Coding tool's docs folder** for design specs and plans. Default: `superpowers`.
5. **Enforcement:** local Claude Code hook (recommended solo), GitHub Action (recommended for teams), or both.
6. **Acceptance gate:** must a ticket be "seen working by the owner" before it closes? If yes, where.
7. **Approval:** owner merges every PR (recommended solo), or tiered: agents approve routine updates, a human approves significant product decisions.

## 2. Copy the kit

From `kit/` into the target project's root, keeping paths:

* `CLAUDE.md` (if one exists, merge: add the kit's sections, keep the project's rules, show the owner)
* `docs/product/overview.md`, `docs/product/_template.md`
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

**Companion skills, if chosen:** first check whether each is already available (installed, or synced from the person's claude.ai account); if so, do nothing. If not, offer these commands and let the person run them, choosing the scope (user scope is the usual choice; never project scope unless they ask, since it imposes their choice on everyone who works in the repo):

* Superpowers: `claude plugin install superpowers@claude-plugins-official`
* grill-me (it relies on the grilling skill, so install both): `npx skills add mattpocock/skills --skill grill-me --skill grilling -g -a claude-code` (`-g` installs for the user; without it, the skills are written into the project), or the whole set with `claude plugin install mattpocock-skills@claude-plugins-official`

Remove the kit's instruction comments; keep the italic hints for whoever fills the pages in. Ask the owner for any working preferences for the *Working with* section (e.g. "number options so I can reply by number"); if none, delete the section. If the Action was chosen, tell the owner how to make `merge-gate` a required check.

## 4. Commit

One commit (or one PR, if others use the main branch): "Add Agentic Product Definition kit", listing the settings chosen.

## 5. Kickoff

New product: follow `prompts/kickoff.md` (brief → overview → grill → walking skeleton). Existing product: `prompts/catch-up.md`.

## 6. Updating a project that uses an earlier version

Compare its files with `kit/` and list the differences as numbered recommendations (adopt, adapt or skip, with a reason). Change nothing until the owner agrees.
