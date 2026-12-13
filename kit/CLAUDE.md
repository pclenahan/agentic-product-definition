# CLAUDE.md

<!-- Agentic Product Definition kit. Replace every {{PLACEHOLDER}}, then delete this comment. -->

{{PRODUCT_NAME}}: {{ONE_LINE_DESCRIPTION}}

**At the start of every session, read `docs/status.md` first** (what's running where, what's in flight, next steps, gotchas), then the board. **At the end of every session, rewrite it.**

## Where the truth lives

1. **`docs/product/`: the product definition.** The single source of current intent: who the product is for, what they need, and what it does today. Start with `docs/product/overview.md`. If it isn't in the product definition, it isn't decided. Where a design spec and the product definition disagree, the product definition wins.
2. **`docs/decisions/`: product decisions.** The why. One numbered file per decision; never rewritten (a change is a new record that supersedes the old). Status-only edits are made by the agent at merge.
3. **`docs/{{WORKFLOW_FOLDER}}/specs/` and `plans/`: design specs and plans.** Snapshots, frozen once built, apart from an *As built* note added at close.
4. **`docs/status.md`:** now. **The board:** what's left, in which ticket.

## The contract

Every change, whatever tool or workflow builds it:

1. **Read first:** start from the product definition and the relevant product decisions, not from scratch. Open the plan (or, for a small ticket, the first PR) with a **Read first:** line listing what you read.
2. **Respect the intent:** flag any conflict with goals, non-goals, anti-goals or existing decisions, rather than quietly resolving it. Never work around a decision: raise it, recommending "follow it" or "supersede it".
3. **Update the product definition:** as part of the change, alongside code and tests, revise it and record new product decisions, ready for the merge gate.

**Litmus test:** if changing something would be a product decision someone should approve, it belongs in the product definition. If it's an implementation choice, it stays in the code. No description of the code. For the UI, the product definition holds intent and high-level flows; detail lives in the design spec; exact values in the code. **Don't change what people see without saying so in the PR.**

**Choices during a build:** product choice → write it into the product definition and list it under the PR's `## Assumptions`; can't choose sensibly, or it contradicts a decision → a numbered question with a recommendation; technical choice → the design spec's As built note or the code. Details: `.claude/skills/ticket-hygiene/SKILL.md`.

## Standing rules

1. **Walking skeleton first.** Get a thin end-to-end path working early, then flesh out each part. Don't polish one part before the whole path works.
2. **Tickets and PRs.** Work is tracked as GitHub issues. Each issue is self-contained: a one-line goal, a *Done when* checklist, and links to the product definition sections and decisions it touches. PRs say "Part of #N" (never "Closes"); code PRs carry `## Assumptions`, `## Docs` and `## Follow-ups`. Tickets close by hand after the closing check (skill: ticket-hygiene{{HOOK_NOTE}}).
3. **Acceptance.** {{ACCEPTANCE_RULE}}
4. **Secrets** never go in the repo: `.env` locally, `.env.example` committed with names only.
5. **Parallel sessions** get their own decision numbers up front.

## Working with {{OWNER_NAME}}

<!-- How agents should work with the owner. Edit freely; these are starting points. Rules that would otherwise live only in an agent's private memory belong here. -->

1. Explain alternatives and recommend one, rather than deciding silently. Make every assumption explicit. Explain technical trade-offs in plain terms.
2. **Number options and items**, so {{OWNER_NAME}} can reply by number.
3. When grilling, ask one question at a time.
4. For hands-on steps {{OWNER_NAME}} does, give one small step per message.
5. {{OWNER_NAME}} merges every PR{{MERGE_NOTE}}.
