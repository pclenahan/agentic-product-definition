---
name: ticket-hygiene
description: Use when picking up a ticket, making a product choice during a build, writing a PR description, proposing to close an issue, or ending a session. Covers reading first, sizing the change, choices during a build, PR sections, the closing check and the end-of-session sweep.
---

# Ticket hygiene

Each session starts with no memory, so the docs and the board are the project's memory. Keep them true. If the project has the hook (`.claude/hooks/ticket_hygiene.py`) and it blocks a command, do what its message says; don't work around it.

## 1. Pick up: read first, then size it

Read the product definition sections and decisions the ticket links to, plus anything else the work touches. Open the plan (or a small change's PR) with **Read first:** and what you read.

* **Small change:** build it.
* **Feature:** grill the owner, then a design spec and plan.
* **Major feature:** grill, then a design spec with the requirements, the phases (now / next / later) and a roll-up map (which part goes to the overview, which page, which shared page). One ticket per phase.

**Grilling:** one question at a time, numbered options and a recommendation. Ask only what this change needs:

1. Who is it for, and what problem does it solve, in their words?
2. How deep: a checklist item, solid for the common case, or fully built out?
3. What's out of scope, and what would count as failure even if it works?
4. What's fixed, and what can the builder choose?
5. What's in this phase, and what's next or later?
6. Typical and maximum scale?
7. What happens to existing users and data, and how is it switched on?
8. How will we know it worked?
9. Sensitive data, permissions or legal limits?
10. Any cases with known right answers?
11. Which decisions does it touch?

Parallel sessions: get decision numbers allocated up front.

## 2. Choices during a build

1. **Product choice** (anything users would notice): make it sensibly, write it into the product definition, and list it under `## Assumptions`.
2. **Question for the owner**, numbered with a recommendation: only when it depends on what the owner wants, or goes against a decision.
3. **Technical choice:** decide; note it in the As built note or the code. A visible change is never a technical choice.

Unattended: take the option closest to what the owner said, list it under `## Assumptions`, keep going.

## 3. PR descriptions

First line: "Part of #N" (never Closes/Fixes/Resolves). A PR that only writes the design says "Spec for #N"; groundwork says "Prepares #N"; a status-only update says "Records #N". Fill in the PR template: what changed, **Visible changes** (one line each, linking to the design spec, or "None"), the merge gate boxes, and:

* **Code PRs** (any changed file outside `docs/` that isn't Markdown): `## Assumptions`, `## Docs` and `## Follow-ups`, each with content or "None".
* **Docs-only PRs:** `## Follow-ups`.

Every follow-up gets a ticket or "no ticket because …".

## 4. Closing check

You check and recommend, the owner says yes, you close. Releasing is separate from closing.

1. Verify each *Done when* item and tick it. Move anything unfinished to another ticket ("→ #N"). Reword items the plan changed to what was done.
2. Make sure the product definition says what was built, the design spec has its **As built (PR #N, date)** note and snapshot line, and decision statuses are updated.
3. Post this comment on the issue, ticking each box only once confirmed:

   ```markdown
   **Closing check**

   - [ ] **Done-when items verified and ticked** (any moved: "→ #N")
   - [ ] **PRs all merged or closed:** each "Part of #N" PR, with a one-line summary
   - [ ] **Assumptions approved** at merge, or "None made"
   - [ ] **Product definition current:** links to the sections
   - [ ] **Design spec finished:** As built note, or "No design spec"
   - [ ] **Visible changes summarised**, or "None"
   - [ ] **Product decisions added**, or "None needed because …"
   - [ ] **Follow-ups ticketed**, or "None"
   ```

4. Ask the owner, one numbered line per ticket. On yes: `gh issue close N`.

## 5. End of session

Rewrite `docs/status.md`. Then list for the owner, with a recommendation each: issues closed without a closing check, and open issues whose "Part of" PRs have all merged.

The hook checks the trail exists, not that it's true: the owner's yes and a periodic cold read check the truth.
