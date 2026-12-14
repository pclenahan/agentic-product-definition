# CLAUDE.md

<!-- Agentic Product Definition kit. Replace every {{PLACEHOLDER}}, then delete this comment. -->

{{PRODUCT_NAME}}: {{ONE_LINE_DESCRIPTION}}

**Start every session** with `docs/status.md`, then the board. **End every session** by rewriting `docs/status.md`.

## Where the truth lives

1. **`docs/product/`, the product definition:** what's true now. Start at `overview.md`. If it isn't there, it isn't decided. It beats any design spec.
2. **`docs/decisions/`, product decisions:** significant product decisions and why they were made. Never rewritten; a change is a new record that supersedes. Write a new record as Accepted, and mark any record it replaces Superseded by, in the same PR: {{OWNER_NAME}}'s merge is the approval.
3. **`{{DESIGN_SPECS_FOLDER}}`, design specs and plans:** written by your coding tool (Superpowers, say), in its own format. Snapshots of one change, frozen once built apart from an *As built* note.

Use whatever skills you like to discuss, design, plan and build a change. This file only says where to read, what to flag, where to write, and how a change lands.

## The contract

1. **Read first:** the overview, the subpages this change touches and the decisions they cite, before designing. Don't ask what they already answer. Open the design spec or plan (or a small change's PR) with a **Read first:** line.
2. **Respect the intent:** flag conflicts with goals, non-goals, anti-goals or decisions. Never work around a decision: recommend following or superseding it.
3. **Update the product definition** in the same PR. Go through the design spec (or, for a small change, the change itself) and move across each item that is true of the product now it's built, that a user, a tester, {{OWNER_NAME}} or a dependent system would notice, and that the product definition doesn't already say (update the existing line rather than add one). A decision record only if it changes or reverses something established, or rejects an alternative likely to come up again; otherwise the why goes in the product definition. The approach, architecture, tasks and UI detail stay in the spec.

**Litmus test:** would a user, a tester, {{OWNER_NAME}} or a system that depends on it (a file format, an API) notice if it changed? Then it's a product decision: it goes in the product definition. If only an engineer would, it stays in the design spec or the code. UI: intent and flows only. **Don't change what people see without saying so in the PR.**

**Before designing a feature,** make sure these are settled, in the product definition or in the conversation with {{OWNER_NAME}}: how deep it goes; what's in scope now, and any known future need that should shape it; scale; what happens to existing users and data; how success is measured; sensitive data.

**Choices during a build:** product choice → write it in and list it under the PR's `## Assumptions`; can't choose sensibly, or it contradicts a decision → a question for {{OWNER_NAME}}; technical choice → the As built note or the code. Unattended: take the option closest to what {{OWNER_NAME}} said, list it under `## Assumptions`, and keep going.

**A major feature** (several areas or releases): before any design, write its intent, goals, non-goals and any known future needs into the product definition, marked not built yet. Phases go in the epic, one ticket per phase.

**One home for each thing:** the glossary is in the overview, decisions in `docs/decisions/`, the style guide in `docs/product/shared-style-guide.md` (or a single file the overview links to, such as a tool's `DESIGN.md`). If a skill wants its own glossary, decision log or style file, write to these instead.

**Writing:** keep pages short; omit what has nothing specific to say; behaviour is fixed unless marked **Open** (the builder chooses, within stated limits) or **Suggested** (a starting point); use the glossary's words.

## How a change lands

1. **Through a PR, never a local merge.** The PR says what was done and how it was checked, not just ticked boxes. Its `## Assumptions`, `## Docs` and `## Follow-ups` sections are the merge gate: `## Docs` gives a line each for the product definition, decisions and design spec, with a reason for every "no". Link the design spec; don't repeat it.
2. **Tickets:** the product-level what and why, no design detail: a goal, a why, what was agreed with {{OWNER_NAME}}, and a *Done when* list that includes updating the product definition. Tick items with evidence. PRs say "Part of #N", never "Closes". Tickets close by hand after the closing check. Shapes for tickets and PRs: `.claude/skills/ticket-hygiene/SKILL.md`{{HOOK_NOTE}}.
3. **Acceptance:** {{ACCEPTANCE_RULE}}
4. {{MERGE_RULE}}

## Working with {{OWNER_NAME}}

{{OWNER_PREFERENCES}}

<!-- {{OWNER_NAME}}'s own working preferences, one per line, e.g. "Number options so I can reply by number." If there are none, delete this section. -->
