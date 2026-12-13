# CLAUDE.md

<!-- Agentic Product Definition kit. Replace every {{PLACEHOLDER}}, then delete this comment. -->

{{PRODUCT_NAME}}: {{ONE_LINE_DESCRIPTION}}

**Start every session** with `docs/status.md`, then the board. **End every session** by rewriting it.

## Where the truth lives

1. **`docs/product/`, the product definition:** what's true now. Start at `overview.md`. If it isn't there, it isn't decided. It beats any design spec.
2. **`docs/decisions/`, product decisions:** the why. Never rewritten; a change is a new record that supersedes. At merge, update statuses (Accepted, Superseded by).
3. **`docs/{{WORKFLOW_FOLDER}}/`, design specs and plans:** snapshots, frozen once built apart from an *As built* note.

## The contract

1. **Read first:** the product definition and the decisions it cites. Open the plan (or a small change's PR) with a **Read first:** line.
2. **Respect the intent:** flag conflicts with goals, non-goals, anti-goals or decisions. Never work around a decision: recommend following or superseding it.
3. **Update the product definition** in the same PR, ready for the merge gate.

**Litmus test:** a product decision someone should approve goes in the product definition; an implementation choice stays in the code. UI: intent and flows only; detail in the design spec. **Don't change what people see without saying so in the PR.**

**Choices during a build:** product choice → write it in and list it under the PR's `## Assumptions`; can't choose sensibly, or it contradicts a decision → a numbered question with a recommendation; technical choice → the As built note or the code.

**Size:** small change → read first, then build. Feature → grill, then design spec. Major feature → grill, then a design spec with phases and a roll-up map. Details: `.claude/skills/ticket-hygiene/SKILL.md`.

**Writing:** keep pages short. Omit anything with nothing specific to say. Rules are fixed unless marked **Open** or **Suggested**. Use the glossary's words.

## Standing rules

1. **Walking skeleton first:** a thin end-to-end path before polishing any part.
2. **Tickets:** a one-line goal, a *Done when* list, links to product definition sections and decisions. PRs say "Part of #N", never "Closes". Tickets close by hand after the closing check{{HOOK_NOTE}}.
3. **Acceptance:** {{ACCEPTANCE_RULE}}
4. **Secrets** never go in the repo.

## Working with {{OWNER_NAME}}

<!-- Starting points; edit freely. Rules that would otherwise live only in an agent's memory belong here. -->

1. Recommend one option and say why; make every assumption explicit; explain trade-offs in plain terms.
2. Number options and items, so {{OWNER_NAME}} can reply by number. When grilling, one question at a time.
3. {{OWNER_NAME}} merges every PR{{MERGE_NOTE}}.
