# Agentic Product Definition: the guide

The [README](../README.md) gives the short version. [`kit/`](../kit) holds files you can copy into a project as they are. Examples use **Larder**, a made-up app for sharing a grocery list within a household.

1. [The idea](#1-the-idea)
2. [Three types of document](#2-three-types-of-document)
3. [Fit the process to the size of the change](#3-fit-the-process-to-the-size-of-the-change)
4. [Writing the product definition](#4-writing-the-product-definition)
5. [Product decisions](#5-product-decisions)
6. [The contract, and choices during a build](#6-the-contract-and-choices-during-a-build)
7. [The merge gate and closing a ticket](#7-the-merge-gate-and-closing-a-ticket)
8. [Starting, and adapting](#8-starting-and-adapting)

## 1. The idea

Agents build fast, but the product's intent usually lives in a few heads and in agent memory nobody can review. So decisions get quietly reversed, agents guess, and every session starts without product knowledge.

**The fix:** one agreed, current **product definition**, kept true by the agents as part of every change, with a merge gate that won't let it fall behind.

**It's not about planning; it's about context for execution.** Planning decides what to build next. This gives every agent building a change the product context it needs to build it right.

**It works alongside your coding tool, not instead of it.** Tools like Superpowers, gstack or Spec Kit handle one change well: the discussion, the design, the plan, the build and its review. This process says nothing about how they do that. Most write specs per change, and some keep a living behaviour spec, but none hold product-wide intent or enforce keeping it current. This process adds only the memory between changes:

1. **Before a change,** the coding tool reads the product definition and decisions. Every answer already there is a question the coding tool doesn't ask again: who it's for, the goals, non-goals and anti-goals, the constraints, the words, what was decided and rejected. Over time, discussions get shorter and focus on what's new.
2. **After a change,** whatever the coding tool settled and built that the next agent will need goes back into the product definition, and any decision worth a record (section 5) into a decision record. Everything else stays in the tool's design spec, frozen.

Read, flag conflicts, write back, and pass the merge gate: that's the whole interface, so any tool can be swapped in.

Superpowers plus grill-me works well; [Using it with other tools](with-other-tools.md) has setup recipes for those, gstack, OpenSpec, Kiro and Spec Kit.

**Keep it small.** Agents read the product definition before every change, and people review it, or parts of it, in every PR. Every line costs reading time, upkeep and attention, so the test for any line is: *would an agent or a reviewer do something different without it?*

## 2. Three types of document

| Type | Files | Job | Lifespan |
|---|---|---|---|
| **Product definition** | `docs/product/`: an overview, plus feature and shared subpages as needed | What's true now: who it's for, what it does and why, and how it behaves | Living: updated in the same PR as any code change that affects it |
| **Product decisions** | `docs/decisions/`: one file per decision | Significant product decisions and why they were made, including what was rejected | Permanent: only the status changes |
| **Design specs and plans** | Your coding tool's own folder: one set per change, made as your tool makes them today | How a change was built, including its UI detail | Frozen once built, apart from an *As built* note |

Design specs and plans are whatever your coding tool already produces. This process doesn't change how it makes them; it only adds a few lines: what was read first and whether it's built yet at the top, and an *As built* note at close.

Plus one single file, **`docs/status.md`**: one screen on what's running, in flight, next and the gotchas. Read first every session; rewritten at the end of each.

**What, why and behaviour, not implementation.** The product definition says what the product does, the why (its motivation: a user need, a business reason or a real-world constraint, never "because that's how the code works"), and how it behaves: flows, rules, states, and what users and connected systems see. How it's built (architecture, code structure, data models, libraries) belongs in the coding tool's design spec, which is outside the scope of this process.

**The litmus test:** would a user, a tester, the product owner or a system that depends on it (a file format, an API) notice if this changed? If yes, it's a product decision someone should approve, and it belongs in the product definition. If only an engineer would notice, it's an implementation choice: leave it to the design spec and the code. Behaviour outlasts implementation, and an agent builds exactly what's written, including any implementation detail slipped in by accident. When a technical limit forces a product choice, the choice goes in the product definition, and a decision record keeps the limit and the alternative it ruled out, since that alternative will come up again once the limit goes away. To pass on a hint without constraining, mark it *suggested* (section 4).

**The UI.** The product definition holds the UI intent and high-level flows ("shopping mode is calm and glanceable"; "add at home → appears on the shopper's phone → ticked in the shop"), never screens or controls. A style guide, as a shared subpage (`shared-style-guide.md`), holds the system (palette, type, tone). Each design spec holds its feature's detail; the code holds exact values. **Don't change what people see without saying so in the PR.**

## 3. Fit the process to the size of the change

The contract and the merge gate apply to every change. How much design and discussion a change gets is your tool's call. What changes with size is only what happens to the product definition:

| Size | Starts from | Product definition |
|---|---|---|
| **Small change** (a fix, a tweak) | A ticket, or none | Usually "no change needed", or a line edited |
| **Feature** (a new capability in one area) | A ticket | The area's page updated |
| **Major feature** (several areas, or several releases) | An epic or parent ticket; one ticket per phase | Kicked off first: intent written in, marked not built yet; detail added as each phase merges |

**Before designing a feature,** a few product questions are easy for a design conversation to skip. Make sure they're settled, in the product definition or in the conversation (with your coding tool): how deep it goes, what's in scope now and any known future need that should shape it, scale, what happens to existing users and data, how success is measured, and sensitive data. For anything feature-sized or bigger, stress-test the intent (with a grilling skill, say) before design.

**A new product or a major feature starts with a kickoff** ([`prompts/kickoff.md`](../prompts/kickoff.md)), because your coding tool's normal process would go straight to a design. Before any design, the kickoff writes the product definition: for a major feature, its intent, goals, non-goals and any known future needs, marked not built yet. The order of phases goes in the epic, not the product definition. Each phase is then built through the normal flow, and its design spec only adds detail.

**Specify what's being built; mention the future only where it shapes today.** The product definition isn't a roadmap: what to build when lives in your plan, the epic and the board. Specify the current work fully. Later work appears only as a **known future need**, and only if it should shape choices made now ("will need to work offline" changes how data is stored today). Detail for later work is wasted, since the first phase may change it, and it invites the agent to build ahead. With agents, building is cheap, but not free: every feature is something users must understand and something to keep true.

## 4. Writing the product definition

**Shape.** Start with [`overview.md`](../kit/docs/product/overview.md) alone; it's filled in place. Add a **subpage**, copied from [`_subpage-template.md`](../kit/docs/product/_subpage-template.md), only when an area needs more than the overview can hold: Subpages sit flat beside the overview, named for what they are: **`feature-<area>.md`** for a feature (`feature-shopping-mode.md`), **`shared-<topic>.md`** for something several areas rely on (`shared-style-guide.md`, `shared-roles.md`, `shared-data-handling.md`). The prefix shows the type wherever the file is named, groups the listing, and keeps links simple. Aim for a page to fit in a screen or two. When one grows past that, split it into sibling subpages linked from the overview.

**Every page has:**

1. **Intent:** what it's for and who it serves, a short *How it's used* scenario, **non-goals** (so agents don't helpfully add them) and **anti-goals** (outcomes that count as failure even if it technically works; agents use these most).
2. **Behaviour:** what users can do and what happens, one numbered point per line, each with a short **why** (the motivation, not the technical reason) when it isn't obvious. Agents make judgement calls with the why.
3. Optional, only when they decide something: **examples** with known right answers (best where behaviour has right answers; they become tests), **known future needs**, **open questions** with an owner, and **checked** (dated acceptance or measured results, as pointers).

**Fixed, open or suggested.** Behaviour is fixed unless marked. **Open:** the builder chooses, within the limits stated. **Suggested:** a starting point, not a requirement. This replaces "ideally", "TBD" and "engineering to determine", which a human team resolved in meetings and an agent can only guess at.

*Larder, Shopping mode:*

> **Intent:** help whoever is in the shop get everything on the list, fast, even with no signal. Non-goal: price comparison. Anti-goal: an item silently disappearing.
>
> **Behaviour:**
>
> 1. Ticking an item works offline and syncs when the signal returns, without duplicates. *Why: shops often have no signal.*
> 2. Ticked items stay visible until the trip ends (0007).
> 3. **Open:** how a trip ends, as long as nobody has to end it by hand.

**Writing rules:**

1. **Omit what has nothing specific to say.** No "should be fully tested", no "user friendly". An empty heading is better deleted.
2. **True today.** Main sections describe what's built. Unbuilt intent is marked **not built yet**; future needs go under *Known future needs*.
3. **One vocabulary.** The glossary's words, used the same way in docs, UI copy, logs and alerts.
4. **From the user's side,** and never a description of the code.
5. **Link, don't copy.** Cite decisions by number; link shared subpages.
6. **Contracts count.** A file format, API or data shape other people depend on is product definition, even in detail.
7. **Unnumbered headings,** so links to them stay stable.

## 5. Product decisions

One file per decision, `docs/decisions/NNNN-<slug>.md`, from [`0000-template.md`](../kit/docs/decisions/0000-template.md), listed in the [index](../kit/docs/decisions/README.md). The title is the decision as a sentence: *"0007. Ticked items stay visible until the shopping trip ends."*

1. **Never rewritten.** A change is a new record that supersedes the old one, in whole or item by item ("Partly supersedes 0004, item 2"). Numbers are never reused.
2. **Accepted by the merge.** The agent writes a new record as *Accepted* in the PR that makes the decision, and marks any record it replaces *Superseded by NNNN* in the same PR. The owner's merge is the approval, so the PR review is where a decision gets checked.
3. **Alternatives considered is required,** with why each was rejected. It stops agents suggesting the rejected option again. It can link to the approaches section of the design spec rather than repeat it.
4. **Only two cases are worth a record:** the decision **changes or reverses something already established** (in the product definition or an earlier decision), or it **rejects a plausible alternative that's likely to be proposed again** and no non-goal already rules out. Everything else goes in the product definition with a short why. For a new product or feature, that's most choices: otherwise you'd have hundreds of records.
5. **Parallel sessions** get their decision numbers allocated up front.

Decisions discussed in a design (a comparison table, say) become records at merge only if they meet that bar; otherwise their outcome and why go in the product definition. The product definition always holds the assembled current state.

## 6. The contract, and choices during a build

> **Any agentic coding tool must:**
>
> 1. **Read first:** start from the product definition and the relevant decisions, and don't ask what they already answer. The design spec or plan (or a small change's PR) opens with a **Read first:** line.
> 2. **Respect the intent:** flag any conflict with goals, non-goals, anti-goals or decisions rather than quietly resolving it.
> 3. **Update the product definition** in the same PR, ready for the merge gate. Go through the design spec (for a small change without one, the change itself) and move across each item that passes three checks:
>    * **True now:** it's true of the product now it's built, not a plan, an option considered or a step.
>    * **Noticeable:** a user, a tester, the owner or a dependent system would notice if it changed.
>    * **New:** the product definition doesn't already say it. If it partly does, update that line rather than add one.
>
>    A choice that changes something established, or rejects an alternative likely to come up again, also gets a decision record (section 5). The approach, architecture, tasks and UI detail stay in the spec.

Where a design spec and the product definition disagree, the product definition wins. Each design spec opens with a snapshot line ("Design only, not built yet", or "Snapshot as built in PR #N; current truth is the product definition") and gets an **As built** note at close.

Most choices during a build aren't conflicts. Sort each into one of three kinds:

1. **Product choice** (anything users would notice): make it sensibly, write it into the product definition, and list it under the PR's `## Assumptions` for the owner to review at merge.
2. **Question for the owner:** only when the options depend on what the owner wants, or would go against a decision. Never work around a decision: recommend following or superseding it.
3. **Technical choice** (invisible to users): decide, and note it in the As built note or the code.

Unattended, the agent takes the option closest to what the owner said, lists it under `## Assumptions`, and keeps going. A long unattended run ends with one PR per unit of work (a feature or a phase of one, a bug fix), each carrying its own product definition and doc updates, stacked in the order they build on each other, and a short report listing them in merge order with the calls to check. The owner reviews and merges them one after another.

This is deliberate. Asking about every choice stalls the work; deciding sensibly and listing the choice keeps it moving, and the owner still sees every call at the PR. Ask only when a sensible call can't be made.

## 7. The merge gate and closing a ticket

Every change passes the merge, so the check lives there. Changes land through a PR, never a local merge, even where a tool offers one.

**Content, not checkboxes.** A ticked box costs nothing, so the PR shows the check was done. Its `## Docs` section is the gate: one line each, with a reason for every "no".

* **Product definition:** what changed or moved across from the design spec, linking the sections, or "No change needed because …"
* **Decisions:** new or superseded record numbers, or "None needed because …"
* **Design spec:** its As built note, or "No design spec because …"

Code PRs also carry `## Assumptions` (each product choice, with the section that now says it) and `## Follow-ups`. Around them, the [PR template](../kit/.github/pull_request_template.md)'s default shape is a short account of the work: what changed for users and why, visible changes, tests with results, how to try it, and any calls for the owner to check. It links the design spec rather than repeating it. A team with its own PR format keeps it, adding the three sections.

**Enforced, not a convention.** Rules in CLAUDE.md alone are what slip. Solo, the default is a local Claude Code [hook](../kit/.claude/hooks/ticket_hygiene.py) that blocks incomplete PRs and unchecked closes. For teams, a [GitHub Action](../kit/.github/workflows/merge-gate.yml) checks every PR, whoever opened it.

**Who approves: the merge is the review.** Whoever approves should read the PR, or approval becomes a rubber stamp. Three options:

1. **The owner clicks merge** (recommended). The click puts the PR in front of them, so they read it, assumptions included.
2. **The owner approves in chat, then Claude merges,** for owners who'd rather not use GitHub at all. Claude first shows the PR's `## Assumptions`, `## Docs` and calls to check in the chat; the approval names the PR ("approve #12"); and Claude records it as a comment on the PR.
3. **Tiered, for teams:** agents may merge routine PRs once the gate passes; a human merges any PR with a significant product decision (new or reversed decisions, changes to goals and non-goals).

**Tickets.** A ticket is the product-level what and why, written before any design: a goal, a why (who asked, and when), what was agreed, and a *Done when* list that includes updating the product definition. Items are ticked with their evidence ("seen by the owner on the test device, 9 Dec, PR #12"), not bare ticks. PRs say "Part of #N", never "Closes": a ticket usually spans several PRs. A ticket closes after the **closing check** (done-when items verified, PRs merged, product definition current, As built note written, follow-ups ticketed): the agent checks and recommends, the owner says yes, the agent closes. Optionally, "seen working by the owner" is a done-when item of its own. The [ticket-hygiene skill](../kit/.claude/skills/ticket-hygiene/SKILL.md) has the details.

## 8. Starting, and adapting

**A new product.** Set up the repo from the kit. The quickest way is the one-paste prompt in the [README](../README.md#using-it), which runs the [setup skill](../.claude/skills/agentic-product-definition/SKILL.md) and creates the GitHub repo for you. Then run the [kickoff](../prompts/kickoff.md): your brainstorming or grilling skill questions you, and the result is the overview and any decisions, before any design or code. Then the normal flow takes over.

**An existing product.** [`prompts/catch-up.md`](../prompts/catch-up.md) writes the product definition after the fact, tagging each statement *confirmed*, *observed* or *inferred*, and turning doubt into open questions.

**Adapting:**

* **Teams:** name an owner for each page; use the GitHub Action and tiered approval.
* **Not on GitHub Issues** (Jira, say): the ticket rules still apply, but the hook and the Action check GitHub only. Adapt them, or rely on the PR review.
* **Existing tools** (OpenSpec, Kiro, Spec Kit): see [Using it with other tools](with-other-tools.md).
* **Several repos:** the overview and cross-cutting decisions in one place; feature pages beside their code.
* **Cold read,** once per milestone: a fresh agent reads only the product definition, decisions and status, and lists contradictions and stale lines.
