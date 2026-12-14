# Catch-up prompt: an existing product

A one-off, for a product that exists without a product definition. First set the project up from the kit (the [setup skill](../.claude/skills/agentic-product-definition/SKILL.md) does this, or copy [`kit/`](https://github.com/pclenahan/agentic-product-definition/tree/main/kit) by hand), so the templates are in place. Then give this prompt to a coding agent in the project. Afterwards, the normal flow takes over.

> Write the product definition for this product, using the templates already in the project: `docs/product/overview.md`, plus a subpage from `docs/product/_subpage-template.md` (`feature-<area>.md` or `shared-<topic>.md`, beside the overview) only where the overview can't hold the detail, and draft product decisions from `docs/decisions/0000-template.md`.
>
> Sources, most trusted first:
> 1. Explicit decisions and notes from the team: docs, tickets, PRs, and design specs or plans from earlier changes.
> 2. What agents have recorded: CLAUDE.md files and anything your coding tool has remembered about this project (for Claude Code, its auto memory). These often hold the owner's decisions, but second-hand.
> 3. Behaviour seen in the product or its tests.
> 4. Inferences from the code.
>
> Rules:
> - From the user's side: who it's for, what it does and why, and how it behaves today. Product decisions only; never a description of the code, screens or layouts.
> - Tag every statement [confirmed] (an explicit decision or note), [observed] (seen in behaviour or tests) or [inferred] (needs checking). Anything taken only from agent memory is [inferred] until the owner confirms it. Never present an inference as fact. As the owner confirms or corrects each statement, drop its tag: the tags are for the catch-up review, not the finished product definition.
> - Put every unknown, conflict or suspected bug in that page's Open questions, phrased so the team can answer quickly.
> - Draft a decision record only for a past choice where a rejected alternative is known and likely to be proposed again; cite it. Other reasons go in the product definition as short whys.
> - Keep it short. Delete sections with nothing specific to say rather than filling them with guesses.
>
> Output: the pages, the draft decisions, the open questions grouped by owner or area, and a list of what you took from agent memory, so the owner can confirm it. Once it's confirmed, suggest which memory entries the product definition now makes redundant, but don't delete them.
