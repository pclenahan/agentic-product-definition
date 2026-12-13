---
name: agentic-product-definition
description: Use when setting up a new project with the Agentic Product Definition process (living product definition, product decisions, merge gate), bringing an existing project up to date with the kit, or running the kickoff that writes a new product's first product definition.
---

# Agentic Product Definition: set up a project

This skill copies the kit from this repository (`kit/`) into a target project, fills in its settings, and runs the kickoff. The process itself is explained in `docs/guide.md`; read sections 2, 3, 7 and 9 before starting.

## 1. Ask the settings (numbered, one message)

Ask the owner, with a recommendation for each:

1. **Product name** and a one-line description.
2. **Owner's name** (who approves product decisions and merges PRs).
3. **Feature workflow tool** and its docs folder (e.g. Superpowers → `superpowers`). Default: `superpowers`.
4. **Enforcement:** local Claude Code hook (recommended for solo work), GitHub Action (recommended for teams), both, or neither.
5. **Acceptance gate:** should a ticket require "seen working by the owner" before it closes? If yes, where (e.g. "on the test device", "on staging").
6. **Approval:** owner merges every PR (recommended for solo work), or tiered: agents approve routine updates, a human approves significant product decisions.

## 2. Copy the kit

From this repository's `kit/` into the target project's root, keeping paths:

* `CLAUDE.md` (if the project already has one, merge: add the kit's sections, keep the project's own rules, and show the owner the result)
* `docs/product/overview.md`, `docs/product/features/_template.md`, `docs/product/shared/_template.md`
* `docs/decisions/README.md`, `docs/decisions/0000-template.md`
* `docs/status.md`, `docs/requirements-brief.md`
* `.claude/skills/ticket-hygiene/SKILL.md`
* `.github/pull_request_template.md`
* If the hook was chosen: `.claude/hooks/ticket_hygiene.py` and `.claude/settings.json` (merge with any existing settings rather than overwriting)
* If the Action was chosen: `.github/workflows/merge-gate.yml`

Never overwrite an existing file without showing the owner the difference first.

## 3. Fill in the settings

Replace the placeholders in the copied files:

| Placeholder | Value |
|---|---|
| `{{PRODUCT_NAME}}`, `{{ONE_LINE_DESCRIPTION}}` | Setting 1 |
| `{{OWNER_NAME}}` | Setting 2 |
| `{{WORKFLOW_FOLDER}}` | Setting 3 |
| `{{HOOK_NOTE}}` | ", enforced by a hook" if the hook was chosen; otherwise empty |
| `{{ACCEPTANCE_RULE}}` | If on: "A ticket that changes anything users see needs a Done-when item 'seen working by {{OWNER_NAME}} {{where}}', never skipped. Releasing is separate from closing." If off: "No acceptance gate; tickets close after the closing check." |
| `{{MERGE_NOTE}}` | Solo: "; Claude never merges". Tiered: "for significant product decisions (new or reversed decisions, changes to goals or non-goals); agents may approve routine updates" |

Remove the kit's instruction comments. Leave the italic hints in the templates: they're for whoever fills them in.

If the Action was chosen, tell the owner how to make `merge-gate` a required check (repository Settings → Branches or Rules → require status checks).

## 4. Commit

One commit (or one PR, if the project already has a main branch others use): "Add Agentic Product Definition kit". List what was added and the settings chosen.

## 5. Kickoff (new products)

Follow `prompts/kickoff.md`, in order:

1. **Requirements brief:** interview the owner one question at a time to fill `docs/requirements-brief.md`, tagging items [decided] or [open].
2. **Brief → product definition:** brainstorm the brief into `docs/product/overview.md`. Treat [decided] items as settled; work through [open] ones with the owner. Record significant decisions from 0001.
3. **Stress-test:** grill the owner on intent, goals, non-goals and anti-goals, one question at a time.
4. **Walking skeleton:** propose the thinnest end-to-end slice as a ticket, and wait for agreement before building.

For an existing product, use `prompts/catch-up.md` instead of steps 1 and 2.

## 6. Bringing an existing project up to date

When the project already follows an earlier version of the process: compare its files with `kit/`, list the differences as numbered recommendations (adopt, adapt or skip, each with a reason), and change nothing until the owner agrees. Moving an existing spec or decision log into the kit's layout is a separate ticket.
