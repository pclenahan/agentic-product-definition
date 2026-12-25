---
name: ticket-hygiene
description: Use when writing a ticket, writing a PR description, proposing to close an issue, ending a session, or finding a follow-up mid-work. Covers the ticket shape, "Part of #N", what a PR description says, the closing check and the end-of-session sweep.
---

# Ticket hygiene

The docs and the board are the project's memory; this keeps the trail that shows they were checked. Every record shows the work and the evidence, not just its shape: a bare ticked box reads as pro forma. If the project has the hook (`.claude/hooks/ticket_hygiene.py`) and it blocks a command, do what its message says; don't work around it.

The shapes below are the kit's defaults. If the team already has its own ticket or PR format, keep it, but make sure it carries the parts marked **required**.

## 1. Tickets

A ticket is the product-level what and why, written before any design. It holds no design detail, then or later: the design spec links to the ticket, not the other way round.

```markdown
**Goal:** one line, in the user's terms.                        (required)

**Why (who, date):** the motivation, in their words.            (required)

**What happens today:** current behaviour and where it comes from, so nobody rediscovers it. (For a bug: **Found:** how, and where.)   (optional)

**Proposed shape (to confirm when picked up):** a suggested approach, numbered.   (optional)

**Agreed with the owner (date, where):** numbered, so items can be referred to. For an unattended build, this is the requirement.

**Done when:**                                                  (required)
- [ ] … each a check someone can verify
- [ ] Product definition updated: which subpages or sections
- [ ] Seen working by the owner, where   (if the project has the acceptance gate)

**Note:** anything easy to miss.                                (optional)

**Product definition:** sections by name · **Decisions:** numbers · **Related:** #N, with a few words on why
```

Tick each *Done when* item with its evidence, not a bare tick: "Seen by the owner on the test device (9 Dec, PR #295): it reloaded by itself". Move anything unfinished on: "→ #N, with why".

## 2. PR descriptions

One PR per unit of work: a feature or a phase of one, a bug fix. Its product definition and doc updates go in the same PR as the code they describe; a docs-only PR is only for when the docs change is the whole point. First line: "Part of #N" (never Closes/Fixes/Resolves). A PR that only writes the design says "Spec for #N"; groundwork says "Prepares #N"; a status-only update says "Records #N". A PR built on another unmerged one says so on its second line ("Stacked on #12: merge after it"); after each merge, point the next PR in the stack at the main branch. After a long unattended run, report the stack in merge order.

Then the usual content, as a short account of the work rather than a checklist (the PR template's default shape):

* **Read first:** what you read, including the design spec and plan by path.
* **What changed:** for users and why, in their terms; numbered points if there's more than one thing. Link the design spec; never repeat its detail. **Visible changes:** one line each, or "None".
* **Tests,** with results, and **how to try it.**
* **Calls for the owner to check:** judgement calls of any kind worth a glance (optional).

Then the merge gate, **required**, each section with content:

* **Code PRs** (any changed file outside `docs/` that isn't Markdown):
  * `## Assumptions`: each product choice made during the build, with the product definition section that now says it; or "None".
  * `## Docs`: one line each, with a reason for every "no". **Product definition:** what changed or moved across from the design spec, linking the sections, or "No change needed because …". **Decisions:** new or superseded numbers, or "None needed because …". **Design spec:** its As built note, or "No design spec because …".
  * `## Follow-ups`: each → #N, or "no ticket because …"; or "None". Items a tool parks as "deferred" go here, so each gets a ticket.
* **Docs-only PRs:** `## Follow-ups`.

## 3. Closing check

You check and recommend, the owner says yes, you close. Releasing is separate from closing.

1. Verify each *Done when* item and tick it with its evidence. Move anything unfinished to another ticket ("→ #N, with why"). Reword items the plan changed to what was done.
2. Make sure the product definition says what was built, the design spec has its **As built (PR #N, date)** note and snapshot line, and decision statuses are right.
3. Post this comment on the issue, ticking each box only once confirmed, with its detail:

   ```markdown
   **Closing check**

   - [ ] **Done-when items verified and ticked**, with evidence (any moved: "→ #N")
   - [ ] **PRs all merged or closed:** each "Part of #N" PR, with a one-line summary
   - [ ] **Assumptions approved** at merge, or "None made"
   - [ ] **Product definition current:** links to the sections
   - [ ] **Design spec finished:** As built note, or "No design spec"
   - [ ] **Visible changes summarised**, or "None"
   - [ ] **Product decisions added**, or "None needed because …"
   - [ ] **Follow-ups ticketed**, or "None"
   ```

4. Ask the owner, one numbered line per ticket. On yes: `gh issue close N`, then move its card to the top of the board's Done column.

## 4. End of session

Rewrite `docs/status.md`. Then list for the owner, with a recommendation each: issues closed without a closing check, and open issues whose "Part of" PRs have all merged.

The hook checks the trail exists, not that it's true: the owner's yes and a periodic cold read check the truth.
