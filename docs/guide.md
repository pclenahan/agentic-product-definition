# Agentic Product Definition: the guide

This guide explains the process in full. The [README](../README.md) gives the short version, and [`kit/`](../kit) holds files you can copy into a project as they are.

Examples throughout use **Larder**, a made-up app for sharing a grocery list within a household.

## Contents

1. [The problem and the idea](#1-the-problem-and-the-idea)
2. [What the product definition is, and isn't](#2-what-the-product-definition-is-and-isnt)
3. [How the docs are organised](#3-how-the-docs-are-organised)
4. [The overview page](#4-the-overview-page)
5. [Feature and shared pages](#5-feature-and-shared-pages)
6. [Product decisions](#6-product-decisions)
7. [The agentic coding tool contract](#7-the-agentic-coding-tool-contract)
8. [Choices during a build](#8-choices-during-a-build)
9. [The merge gate and closing a ticket](#9-the-merge-gate-and-closing-a-ticket)
10. [Starting a new product](#10-starting-a-new-product)
11. [Adapting the process](#11-adapting-the-process)
12. [Review checklist](#12-review-checklist)

---

## 1. The problem and the idea

Agents build fast, but the product's intent usually isn't written down. It lives in a few people's heads and in scattered agent memory that nobody can read or review. The symptoms:

* **Decisions quietly reversed:** nothing records why something was done, so a later session undoes it with a sensible-looking change.
* **Silent assumptions:** agents fill gaps with plausible guesses that may not match what users need.
* **Inconsistent behaviour:** different sessions and tools each work from their own partial memory.
* **Starting without product knowledge:** the code shows what was built, but not the decisions behind it or the non-goals.

Historically this knowledge lived in a product manager's head. Writing it all down wasn't practical, and nobody would have read it. Agents change both: they need it written down, and they can read it and keep it current.

**The idea:** one agreed, current **product definition**, shared by every agent and every person, kept true by the agents as part of every change, with a merge gate that won't let it fall behind.

This sits alongside product planning, not in place of it. Planning decides what to build next. This process makes sure every change gets built true to the product's intent, and that the record stays accurate afterwards.

It also works with whatever agentic coding tool a team prefers (Superpowers, gstack, Spec Kit, Kiro and others). Those tools handle a single change well. Nothing in them manages the product memory across changes. That's the gap this fills.

## 2. What the product definition is, and isn't

**The product definition is the agreed description of the product as it stands today: who it's for, what they need, and what it does to meet those needs.** It combines requirements with a high-level functional spec, written from the user's side.

| It is | It isn't |
|---|---|
| Users, their needs and goals | A description of the code (functions, classes, schemas) |
| Goals, non-goals and anti-goals | Engineering design, unless it's a constraint on the product |
| What the product does, area by area | A backlog or roadmap |
| Rules, behaviour and acceptance criteria | One feature's design notes (those are snapshots) |
| Constraints, including measurable non-functional targets | Marketing copy |
| True of the product **today** | |

**The litmus test:** if changing something would be a product decision someone should approve, it belongs in the product definition. If it's an implementation choice, leave it to the code.

### The UI: intent and flows, not detail

Describing every detail of a UI is impossible, and would be out of date by the next commit. So UI information is split by grain, and each thing is said once:

| Where | What it holds | Larder example |
|---|---|---|
| **Product definition** | The UI intent (a few principles and anti-goals per area) and **high-level flows**: the steps users take and what happens, in *Key journeys* and *How it's used*. Never screens, layouts or controls. | "Shopping mode is calm and glanceable." "Add an item at home → it appears on the shopper's phone → ticked off in the shop." |
| **Style guide** (a shared page) | The shared system: palette, type, tone, motion. | "Ticked items fade; nothing flashes." |
| **Design spec** | Each feature's UI detail: mockups, layouts, states, plus the *As built* note at close. The detail lives here, once. | The shopping mode mockups. |
| **Code and assets** | The exact values. The current look is treated as approved by default. | Sizes, colours, timings. |
| **PR and closing check** | A short summary of each visible change, linking to the design spec. No repeated detail. | "Ticked items now fade instead of moving to the bottom (design spec, As built)." |

**The rule for agents:** don't change what people see without saying so in the PR. A visible change is a product choice: it's summarised in the PR and approved at merge, even when it seems minor.

**Built versus not built.** Main sections describe only what's built. Unbuilt intent goes in a *Later* section, or is marked **not built yet** where it appears. A product definition that mixes history, plans and current state stops being trustworthy.

## 3. How the docs are organised

```
CLAUDE.md                      # rules for agents, and where to read for which work
docs/
├─ product/                    # the product definition (living)
│  ├─ overview.md              # product-level requirements
│  ├─ features/<area>.md       # one page per feature area, when more detail is needed
│  └─ shared/<component>.md    # things several areas rely on: auth, data, branding…
├─ decisions/                  # product decisions (permanent)
│  ├─ README.md                # the index
│  └─ 0001-<decision>.md …
├─ status.md                   # now: what's running, in flight, next, gotchas
└─ <workflow>/                 # your coding tool's folder, e.g. superpowers/
   ├─ specs/                   # design specs: snapshots, frozen once built
   └─ plans/
```

Three kinds of document, three jobs:

| Document | Job | Lifespan |
|---|---|---|
| **Product definition** | What's true now | Living: updated with every change that alters it |
| **Product decisions** | Why | Permanent: only the status changes |
| **Design specs and plans** | How we got here, including each feature's UI detail | Frozen once built, with an *As built* note |

Plus **status.md**, a one-screen snapshot of the moment, rewritten at the end of every session and read first at the start of the next.

**Keep it shallow.** Start with the overview alone. Add a feature page only when an area needs more detail than the overview can hold. If a feature page grows too long, split it into flat sibling files linked from the overview, rather than nesting deeper.

**Linking runs one way.** Product definition pages cite decision numbers. To find where a decision applies, search for its number. Back-links kept by hand go stale.

### Writing rules

1. **Intent first.** Every page opens with what it's for, who it serves and what it deliberately doesn't do. A short *How it's used* scenario works well.
2. **User's point of view.** "The shopper sees…", not "the service calls…".
3. **Testable.** Prefer statements someone could check. Put numbers on non-functional requirements.
4. **Current, not aspirational.** See *built versus not built* above.
5. **One vocabulary.** Use the glossary's words, the same way, everywhere: docs, UI copy, logs and alerts.
6. **Link, don't copy.** Cite decisions by number, and link shared pages.
7. **Unknowns are visible.** Anything unsettled goes in *Open questions*, never guessed.
8. **Unnumbered headings,** so links to them stay stable.

## 4. The overview page

Sections marked **Core** suit every product. Add the **Larger** ones as the product grows. The template is [`kit/docs/product/overview.md`](../kit/docs/product/overview.md).

| Section | What goes here | Larder example |
|---|---|---|
| **Intent** *(Core)* | What the product is, why it exists, and what success looks like. | A shared grocery list for a household, so whoever is at the shop buys the right things. Success: no duplicate milk, nothing forgotten. |
| **Goals** *(Core)* | What it must achieve. | Changes appear on every phone within a few seconds. |
| **Non-goals** *(Core)* | What it deliberately doesn't do, so agents don't helpfully add it. | No recipes or meal planning. |
| **Anti-goals** *(Core)* | Outcomes that count as failure even if the product technically works. Usually the most useful section for agents. | An item silently disappearing from the list. |
| **Users** *(Core)* | Each user class: role, goals, how technical they are, context. | The household organiser; family members who add items; whoever is shopping. |
| **Key journeys** *(Larger)* | The few end-to-end flows that matter most. | Add an item at home → it's on the shopper's phone → ticked off in the shop. |
| **Roles and permissions** *(Larger)* | Who can see and do what. | Only the organiser can remove a member. |
| **Scope and phases** *(Core)* | What's built today, and what's planned, clearly marked. | Phase 2, not built yet: shared lists across two households. |
| **Constraints** *(Core)* | Limits the product must work within: legal, business, technical. Imposed architecture belongs here. | Works offline in a shop with no signal. |
| **Non-functional requirements** *(Core)* | Measurable qualities: performance, availability, security, privacy, accessibility. | Sync within 5 seconds on a normal mobile connection. |
| **Integrations and data** *(Larger)* | External systems and data flows, as a user would recognise them. | Optional import from a supermarket's order history. |
| **Assumptions and dependencies** *(Core)* | What's taken as true but unproven. | Most households have fewer than 8 members. |
| **Risks** *(Larger)* | Product-level risks, each with a mitigation. | Supermarket import relies on an unofficial interface. |
| **Feature area map** *(Core)* | Each feature area with a one-line intent and a link. Agents use it to find the right page. | List · Sharing · Shopping mode · Import |
| **Glossary** *(Core)* | The product's words, used the same way everywhere. | *Item*, *list*, *household*, *ticked*. |
| **Open questions** *(Core)* | Unknowns, each with an owner. | Should ticked items expire after a week? (Owner: product lead) |

## 5. Feature and shared pages

### Feature pages

One page per feature area, in the same order every time so agents know where to look. Template: [`kit/docs/product/features/_template.md`](../kit/docs/product/features/_template.md).

1. **Intent:** what it's for, who it serves, and its non-goals (and anti-goals, if any).
2. **How it's used:** a short scenario.
3. **Behaviour:** what the user can do and what happens, including rules, states, edge cases and errors.
4. **Acceptance criteria:** testable statements, ideally *Given / When / Then*.
5. **Non-functional notes:** only where they add to the overview's.
6. **Depends on:** links to shared pages and other areas.
7. **Decisions:** the decision numbers that shaped this area.
8. **Open questions.**
9. **Checked:** optional. A dated record of acceptance or measured results, for example "seen by the product lead on the test device, 3 March".

*Larder example, Shopping mode:*

> **Intent:** help whoever is in the shop get everything on the list, fast, even with no signal. Not a price comparison tool.
>
> **Acceptance:** *Given* the phone is offline, *when* the shopper ticks an item, *then* it shows as ticked at once and syncs when the signal returns, without creating duplicates.
>
> **Decisions:** 0007 (ticked items stay visible until the trip ends)

### Shared pages

For anything several areas rely on: the style guide (palette, type, tone, motion), authentication, the data model as users see it, privacy, AI behaviour, logging. Template: [`kit/docs/product/shared/_template.md`](../kit/docs/product/shared/_template.md). Each opens with its intent, then what it provides, which areas use it, the rules others must follow, and the relevant decisions.

## 6. Product decisions

Product decisions record the **why**. The product definition says what's true now; decisions say how it got that way and what was rejected. They follow the established pattern of architecture decision records (ADRs), applied to product decisions. Engineering can keep its own architecture records however it likes. A technical choice that constrains the product belongs here too.

### One file per decision

`docs/decisions/NNNN-<decision-as-a-slug>.md`, from the template [`kit/docs/decisions/0000-template.md`](../kit/docs/decisions/0000-template.md):

* **Title:** the decision itself, as a sentence, so the index reads without opening files. *"0007. Ticked items stay visible until the shopping trip ends"*
* **Fields,** each on its own line: Status · Date · Decided by · Ticket · Tags · Supersedes · Superseded by
* **Context:** the situation, with facts and the decider's own words where possible.
* **Decision:** a numbered list, so later records can refer to single items.
* **Consequences.**
* **Alternatives considered:** required. Each with why it was rejected and by whom. This is what stops agents suggesting the rejected option again.

### Rules

1. **Numbers are permanent** and never reused.
2. **Never rewritten.** To change a decision, add a new record that supersedes it.
3. **Status-only edits are allowed,** and are the agent's job at merge: *Proposed → Accepted* when the PR merges, and *Superseded by NNNN* on the old record when a new one replaces it. Without this, records sit at "Proposed" for ever, and readers of old records can't tell they're dead.
4. **Partial supersession is fine:** "Partly supersedes 0004, item 2". The product definition always holds the assembled current state, so nobody has to piece it together from several records.
5. **Tags** name the feature areas affected, so "every decision about sharing" is a filter, not a search.
6. **Parallel sessions:** allocate decision numbers up front, so two sessions don't both take 0036.
7. **Small, easily reversed choices stay out.** Record a decision when it's hard to reverse, affects other areas, or is likely to be questioned.

## 7. The agentic coding tool contract

Any agentic coding tool works, if it meets this contract.

> **The contract: any agentic coding tool must…**
>
> 1. **Read first:** start from the product definition and the relevant product decisions, not from scratch.
> 2. **Respect the intent:** flag any conflict with goals, non-goals or existing decisions, rather than quietly resolving it.
> 3. **Update the product definition:** as part of the change, alongside code and tests, revise it and record new product decisions, ready for the merge gate.

In practice:

* **Read first** means every ticket pickup starts by reading the overview, the relevant feature and shared pages (intent first) and the decisions they cite. The plan, or for small tickets the first PR, opens with a **Read first:** line listing what was read.
* The tool's own design specs and plans are fine, but they're snapshots. Where a design spec and the product definition disagree, **the product definition wins**.
* Each design spec opens with a snapshot line: *"Design only, not built yet"*, or *"Snapshot as built in PR #N (date). Current truth is the product definition."* At close it gets an **As built** note listing where the build differed.

## 8. Choices during a build

The contract covers conflicts, but most choices during a build aren't conflicts. Sort every choice into one of three kinds:

1. **Product choice** (anything users would notice, or that changes how the product is run): make it sensibly, write it into the product definition in the same PR, and list it under `## Assumptions` in the PR description. The owner reviews it at merge. This keeps work moving while making every assumption visible.
2. **Question for the owner** (numbered, with a recommendation): only when the options genuinely depend on what the owner wants, or when a choice would go against an existing decision. **Never quietly work around a decision.** Recommend either following it or superseding it with a new record.
3. **Technical choice** (invisible to users): decide, and record it in the design spec's As built note or in the code. Add a decision record only if it constrains the product.

For unattended runs (overnight, say), the rule is: take the option closest to what the owner said, record it under `## Assumptions`, and keep going.

## 9. The merge gate and closing a ticket

### The merge gate

The merge is the one point every change passes, ticket or no ticket, so the check lives there. Each PR checks its own slice of change:

* [ ] Product definition updated, **or** explicitly noted: no change needed
* [ ] New product decision recorded, **or** none made
* [ ] Product definition cites any new or superseded decision numbers
* [ ] Linked ticket (if none, flag it: that's a signal)

Code PRs carry `## Assumptions`, `## Docs` and `## Follow-ups` sections, and summarise any visible change in a line, linking to the design spec rather than repeating its detail. Docs-only PRs need only `## Follow-ups`. The kit's [PR template](../kit/.github/pull_request_template.md) has all of this.

**Enforced, not a convention.** Two options in the kit:

* **Local hook (default for solo work):** a Claude Code hook ([`ticket_hygiene.py`](../kit/.claude/hooks/ticket_hygiene.py)) blocks PRs missing their sections and ticket closes without a closing check. It only sees commands Claude runs, which is enough when one person merges every PR.
* **GitHub Action (for teams):** [`merge-gate.yml`](../kit/.github/workflows/merge-gate.yml) checks every PR's description, whoever opened it. Make it a required check with branch protection.

**Who approves.** On a solo project, the owner merges every PR, which is where the `## Assumptions` get reviewed. In a team or a heavily agentic setup, approval can be tiered: routine updates approved by agents, significant product decisions (new or reversed decisions, changes to goals and non-goals) approved by a human.

### Tickets

* PRs say **"Part of #N"**, never "Closes #N". A ticket usually spans several PRs, and auto-close shuts tickets before they're accepted. Use **"Spec for #N"** for a PR that only writes a ticket's design, and **"Prepares #N"** for groundwork.
* Each ticket is self-contained: a one-line goal, a *Done when* checklist, and links to the product definition sections and decisions it touches.
* **A ticket closes after the closing check:** every *Done when* item verified, all its PRs merged, the product definition current, the design spec's As built note written, visible changes summarised (one line each, linking to the As built note), decisions recorded, and leftovers ticketed. The agent does the check and recommends. The owner says yes. The agent closes.
* **Optional acceptance gate:** for products where it matters, add "seen working by the owner in the test environment" as a *Done when* item of its own. Releasing stays separate from closing.

### End of session

Agents rewrite `docs/status.md`, then sweep: tickets closed without a closing check, and open tickets whose PRs have all merged. Each gets a recommendation. The kit's [ticket-hygiene skill](../kit/.claude/skills/ticket-hygiene/SKILL.md) holds the full rules.

## 10. Starting a new product

1. **Set up the repo** from the kit, either by copying `kit/` or by using the setup skill ([`.claude/skills/agentic-product-definition`](../.claude/skills/agentic-product-definition/SKILL.md)).
2. **Write a requirements brief:** a short, informal document of everything known so far, with items tagged **[decided]** or **[open]**. Template: [`kit/docs/requirements-brief.md`](../kit/docs/requirements-brief.md).
3. **Brainstorm the brief into the product definition:** treat [decided] items as settled, and work through the [open] ones with the owner.
4. **Grill it:** have the agent stress-test the overview one question at a time, especially goals, non-goals and anti-goals.
5. **Build a walking skeleton first:** a thin, end-to-end slice that works, before polishing any one part.

The brief is then kept as history. The product definition takes over as the source of truth. Prompts for each step are in [`prompts/`](../prompts).

**For an existing product,** use [`prompts/catch-up.md`](../prompts/catch-up.md): it writes the product definition after the fact, tagging every statement as confirmed, observed or inferred, and turning uncertainty into open questions.

## 11. Adapting the process

* **Solo:** one owner approves everything; the local hook is enough; the ownership roles collapse into "the owner".
* **Team:** name an owner for each living document (for example, product lead for the overview, feature owners for feature pages); use the GitHub Action and tiered approval.
* **Several repos:** keep the overview and cross-cutting decisions in one shared place, and feature pages beside the code they describe.
* **Large products:** add the *Larger* overview sections, split long pages into flat siblings, and run a periodic cold read: a fresh agent reads only the product definition, decisions and status, and lists contradictions.
* **Engineering design:** out of scope here, but it faces similar issues, and the same pattern (living current-state doc, permanent decisions, merge gate) applies.

## 12. Review checklist

For any product definition page:

* [ ] Opens with intent, including non-goals
* [ ] Written from the user's side; no description of the code
* [ ] Passes the litmus test: product decisions only, no implementation detail
* [ ] UI covered as intent and high-level flows only; detail left to the design spec
* [ ] Every statement true of the product today; unbuilt work clearly marked
* [ ] Rules and acceptance criteria are testable
* [ ] Non-functional requirements have numbers
* [ ] Decisions cited by number, not re-argued
* [ ] Shared topics linked, not copied
* [ ] Unknowns in Open questions, with owners
* [ ] Uses the glossary's words
