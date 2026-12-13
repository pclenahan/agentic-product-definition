# Catch-up prompt: an existing product

A one-off, for a product that exists without a product definition. Give it to a coding agent with the code, the kit templates and whatever history exists (tickets, notes, past decisions). Afterwards, the normal flow takes over.

> Write the product definition for this product, using the kit's templates: docs/product/overview.md, plus a page per feature area or shared topic only where the overview can't hold the detail, and draft product decisions.
>
> Sources, most trusted first: explicit team decisions and notes; behaviour seen in the product or its tests; inferences from the code.
>
> Rules:
> - From the user's side: who it's for, what they need, what it does today. Product decisions only; never a description of the code, screens or layouts.
> - Tag every statement [confirmed] (an explicit decision or note), [observed] (seen in behaviour or tests) or [inferred] (needs checking). Never present an inference as fact.
> - Put every unknown, conflict or suspected bug in that page's Open questions, phrased so the team can answer quickly.
> - Draft a past choice with clear reasoning as a decision (status: Proposed) and cite it.
> - Keep it short. Delete sections with nothing specific to say rather than filling them with guesses.
>
> Output: the pages, the draft decisions, and the open questions grouped by owner or area.
