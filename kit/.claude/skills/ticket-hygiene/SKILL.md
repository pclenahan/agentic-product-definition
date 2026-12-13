---
name: ticket-hygiene
description: Use when writing a PR description, proposing to close an issue, ending a session, or finding a follow-up mid-work. Covers "Part of #N", the PR sections, the closing check and the end-of-session sweep.
---

# Ticket hygiene

The docs and the board are the project's memory; this keeps the trail that shows they were checked. If the project has the hook (`.claude/hooks/ticket_hygiene.py`) and it blocks a command, do what its message says; don't work around it.

## 1. PR descriptions

First line: "Part of #N" (never Closes/Fixes/Resolves). A PR that only writes the design says "Spec for #N"; groundwork says "Prepares #N"; a status-only update says "Records #N". Fill in the PR template, including **Visible changes** (one line each, linking to the design spec, or "None") and the merge gate boxes.

* **Code PRs** (any changed file outside `docs/` that isn't Markdown): `## Assumptions`, `## Docs` and `## Follow-ups`, each with content or "None".
* **Docs-only PRs:** `## Follow-ups`.

Every follow-up gets a ticket or "no ticket because …".

## 2. Closing check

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

## 3. End of session

Rewrite `docs/status.md`. Then list for the owner, with a recommendation each: issues closed without a closing check, and open issues whose "Part of" PRs have all merged.

The hook checks the trail exists, not that it's true: the owner's yes and a periodic cold read check the truth.
