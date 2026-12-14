# Using it with other tools

The process works alongside your agentic coding tool. It never says how a change is discussed, designed or built. It only needs the tool to do four things: **read** the product definition first, **flag** conflicts with it, **write back** what the next agent needs, and land the change through the **merge gate**. This page covers how that fits with common tools, and the guard-rails that stop them clashing.

## How the tools compare

| Tool | What it does | How it fits |
|---|---|---|
| **Superpowers** | Brainstorms, designs, plans, builds and reviews each change | Its design specs and plans are our design specs. Recommended |
| **grill-me** (Matt Pocock's skills) | Stress-tests a plan by questioning you | Use it on the intent of a feature or bigger. Recommended |
| **gstack** | A full workflow: office hours, plan reviews, build, review, QA, ship, release docs | Its design docs are our design specs. See the recipe below |
| **Kiro, Spec Kit** | Specs for each feature (requirements, design, tasks); Kiro also keeps a short product summary | Their specs are our design specs; the product definition sits above them |
| **OpenSpec** | A living behaviour spec for each area, updated as each finished change merges its spec updates into it | Keep it for behaviour; add the product-wide layer and the gate |

Most tools write specs per change, and OpenSpec keeps a living behaviour spec. None holds product-wide intent (goals, non-goals, anti-goals, users, product decisions with the alternatives rejected) or enforces keeping it current. That's the part this adds.

## Moving content into the product definition

Whatever the tool, before merging, the agent goes through the change's spec and moves into the product definition each item that passes the three checks in [the guide's contract](guide.md#6-the-contract-and-choices-during-a-build) (true now it's built, noticeable, not already said). Where to look:

* **Superpowers:** the design doc's intent, goals, non-goals and resolved "left to the builder" items.
* **Kiro and Spec Kit:** the requirements or spec file's user stories, acceptance criteria and success criteria.
* **gstack:** its design doc.

Each item moves only if it passes the checks. Design, plan and task files rarely hold anything that does. OpenSpec needs no step of its own: its specs are already living.

## Recipe: Superpowers plus grill-me

This process was developed and tested alongside these two tools on a real project, so this is the combination the setup skill recommends. Which skills to use is a personal choice, so install them for yourself, not into the project, unless your team agrees otherwise.

* **Install** (skip any you already have, for example synced from your claude.ai account):
  * `claude plugin install superpowers@claude-plugins-official`
  * `npx skills add mattpocock/skills --skill grill-me --skill grilling -g -a claude-code` (grill-me relies on the grilling skill; `-g` installs for you rather than into the project)
  * Install just these two, not all of Matt Pocock's skills: several of the others (TDD, writing PRDs and specs) overlap with Superpowers.
* **Design specs folder:** `docs/superpowers/`.
* **Guard-rails:**
  * Superpowers' end-of-branch step offers a local merge. Always choose the pull request: that's where the merge gate is.
  * Superpowers lists any deferred items in the PR. Put them under `## Follow-ups`, so each gets a ticket.
  * Use grill-me, not grill-with-docs. grill-with-docs keeps its own glossary and decision records, which would duplicate the overview's glossary and `docs/decisions/`.

## Recipe: gstack

*Draft, from gstack's documentation; to be checked by a gstack user.*

* **Before a change:** office hours and the plan reviews are the discussion and grilling stage. They should read the product definition first, which the kit's CLAUDE.md asks for.
* **Design specs folder:** wherever gstack saves its design docs. The setup skill asks.
* **Guard-rails:**
  * **Release docs:** gstack's documentation update may edit the product definition. It must follow the kit's rules: describe what's true now, and never rewrite a decision record (only its status changes).
  * **Style guide:** if gstack's design consultation writes a `DESIGN.md`, treat it as the style guide and link it from the overview, rather than keeping a second one as `docs/product/shared-style-guide.md`.
  * **Landing:** changes land through a pull request that passes the merge gate, not by merging directly. If gstack writes the PR description, make sure it keeps the `## Assumptions`, `## Docs` and `## Follow-ups` sections.

## If you already use OpenSpec, Kiro or Spec Kit

*Untested suggestions.*

* **OpenSpec:** keep `openspec/specs/` for behaviour, in place of feature pages. Add `docs/product/overview.md` and `docs/decisions/`. The merge gate also checks that the change's spec updates were merged into `openspec/specs/`. OpenSpec calls this step "archiving", but it's the step that updates the living spec; only the change's working folder is set aside.
* **Kiro:** make `.kiro/steering/product.md` a short pointer to `docs/product/overview.md`, so there's one source that every session loads.
* **Spec Kit:** keep feature specs as they are; the overview and decisions sit above them.
