---
name: ticket-hygiene
description: Use when picking up a ticket, making a product choice during a build, writing or updating a PR description, proposing to close a GitHub issue, ending a session or writing a status report, or finding a follow-up, assumption or bug mid-work. Covers which doc is the source of truth, reading before planning, choices during a build, "Part of #N" and the Assumptions/Docs/Follow-ups PR sections, the closing check, and the end-of-session sweep.
---

# Ticket hygiene

Every session starts with no memory, so the docs and the board are the project's memory. Keep them true, so a fresh session reading only them gets an accurate picture and doesn't remake or contradict decisions already made. The owner may not read the product definition often; they rely on the written trail (PR sections, the closing comment) to see that it was checked and updated.

If the project has the hook (`.claude/hooks/ticket_hygiene.py`), it blocks: `gh issue close` without a complete closing check (section 6); PR bodies with Closes/Fixes/Resolves #N; PR bodies missing a required section (section 4). Don't work around it; if it blocks, do what its message says.

## 1. Which doc says what

1. **`docs/product/`** (the product definition): the single source of **current intent**. If it's not in the product definition, it isn't decided.
2. **`docs/decisions/`** (product decisions): the **why**. Never rewritten; a change is a new record that supersedes. Status-only edits are yours to make at merge.
3. **Design specs and plans** (the coding tool's folder): **snapshots**, true when built, then frozen apart from an As built note. Each opens with a snapshot line. Where a design spec and the product definition disagree, **the product definition wins**.
4. **`docs/status.md`**: now. **The board**: what's left, in which ticket.

## 2. Picking up a ticket: read first

Before brainstorming or planning, read the product definition sections and decision records the ticket links to, plus anything else the work touches (search the product definition for the feature's words). Open the plan, or for a small ticket the first PR, with a line: **Read first:** the sections and records read.

## 3. Choices during a build

1. **Product choice** (anything users would notice, or that changes how the product is run): make it sensibly, write it into the product definition in the same PR, and list it under `## Assumptions`. The owner reviews at merge.
2. **Question for the owner** (numbered, with a recommendation) only when the options really depend on what the owner wants, or when a choice would go against an existing decision. **Never quietly work around a decision:** raise it, recommending "follow it" or "supersede it with a new record".
3. **Technical choice** (invisible to users; a visible change is never a technical choice): decide; record it in the design spec's As built note or the code, not the product definition. Add a decision record only if it constrains the product.

Unattended runs: take the option closest to what the owner said, record it under `## Assumptions`, and keep going.

## 4. PR descriptions

Start with "Part of #N" (never Closes/Fixes/Resolves), each ticket on its own line. A PR that only writes a ticket's design or plan says "Spec for #N"; one that only prepares the ground says "Prepares #N"; a status-only update says "Records #N". When the design **is** the ticket's goal, its PR is "Part of #N". Keep the usual content (what changed and why, tests, your calls for the owner to check, how to try it). **Visible changes:** summarise each in a line, linking to the design spec; don't repeat its detail. Never change what people see without listing it. Then:

1. **Code PRs** (any changed file outside `docs/` that isn't Markdown), each section with content:
   1. `## Assumptions`: each product choice, with the product definition section that now says it; or `None`.
   2. `## Docs`: what changed in the product definition, product decisions, design specs and status; or `None needed because …`.
   3. `## Follow-ups`: each item → #N or "no ticket because …"; or `None`.
2. **Docs-only PRs:** `## Follow-ups` only.

Merge gate (in the PR template): product definition updated **or** explicitly noted "no change needed"; new product decision recorded **or** none made; product definition cites any new or superseded decision numbers; linked ticket.

## 5. Tickets and follow-ups

1. **Ticket shape:** a one-line goal, a *Done when* checklist, links to product definition sections by name and to decision records.
2. **When work becomes a ticket:** if it's outside the current ticket's scope, or won't be finished before this ticket closes.
3. **Follow-up capture:** before finishing a PR description, status update or closing comment, list every follow-up, assumption and "later" item. Each gets a new issue or a line "no ticket because …".
4. **Done enough is fine:** when the work is built and accepted, recommend closing; move leftovers to a new ticket.

## 6. Closing check (before recommending a close)

Every close goes through one door: you do the check and recommend → the owner says yes → you close. Releasing is separate from closing: a ticket never waits for a release.

1. **Done when:** verify each item against code, tests or the running product, then tick it. Anything not done → move it to another ticket and tick it with "→ moved to #N". An item the plan changed is reworded to what was done, never ticked on its old wording.
2. **Acceptance** (if the project uses the gate; see CLAUDE.md): a *Done when* item of its own, never skipped.
3. **Product definition:** the sections describing this say what was built.
4. **Design spec:** an **As built (PR #N, date)** note listing where the build differs (including UI detail), and the snapshot line.
5. **Product decisions:** new records if needed; statuses updated (Accepted, Superseded by).
6. **Status:** `docs/status.md` updated if affected.
7. **Post the closing comment** on the issue, each box ticked once confirmed. Leave a box unticked, with a line saying what's missing, if it isn't done.

   ```markdown
   **Closing check**

   - [x] **Done-when items verified and ticked** (any moved: "→ #N")
   - [x] **PRs all merged or closed:** every "Part of #N" PR, each with a one-line summary of its Docs section
   - [x] **Assumptions approved** at merge: one line each with its PR, or "None made"
   - [x] **Product definition checked and current:** links to the sections that describe this
   - [x] **Design spec finished:** As built note and snapshot line in place, or "No design spec"
   - [x] **Visible changes summarised:** one line each, linking to the design spec's As built note; or "None"
   - [x] **Product decisions added or not needed:** links, or "None needed because …"
   - [x] **Leftovers and follow-ups ticketed:** each → #N, or "None"
   ```

8. **Ask the owner** to close, one numbered line per ticket. On their yes: `gh issue close N`.

## 7. End-of-session sweep

Rewrite `docs/status.md`. Then bring the owner these lists, with a recommendation for each item:

1. **Closed without a check:** issues closed since the last sweep with no `**Closing check**` comment. Recommend: do the check now, or reopen.
2. **Lingering:** open issues whose "Part of" PRs are all merged. Recommend: close (after the check) or keep open, saying what's left.

```bash
gh issue list --state closed --search "closed:>=YYYY-MM-DD" --json number,title
gh pr list --state all --search '"Part of #N" in:body' --json number,state
```

## Known limits

The hook checks that the trail exists and is complete, not that it's true: the owner's yes and a periodic cold read are the checks on truth. It only sees commands Claude runs; the sweep catches the rest.
