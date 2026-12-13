# Catch-up prompt: writing the product definition for an existing product

A one-off prompt for a product that already exists without a product definition. Give it to a coding agent with access to the code, the [guide](../docs/guide.md), the kit templates, and whatever history exists (tickets, notes, session history, past decisions). Once the product definition exists, the normal flow takes over.

> You are writing the product definition for an existing product, following the attached guide: docs/product/overview.md, one page per feature area where needed, shared pages, and product decision records. Use the kit's templates.
>
> Sources, in order of trust:
> 1. Explicit decisions and notes from the team (decision records, tickets, design notes, chat or session history).
> 2. Behaviour you can observe in the product or its tests.
> 3. Inferences from the code.
>
> Rules:
> - Write from the user's point of view: who it's for, what they need, what it does today. Describe what and why, not how.
> - Apply the litmus test: if changing something would be a product decision someone should approve, include it; if it's an implementation choice, leave it out. Don't describe the code, and don't list screens, buttons or layouts unless they're product decisions.
> - Start every page with its intent: purpose, who it serves, non-goals.
> - Tag every statement with its confidence:
>   - [confirmed] backed by an explicit team decision or note
>   - [observed] seen in the product's behaviour or tests
>   - [inferred] deduced from code or context; needs checking
> - Never present an inference as fact. If you can't tell whether behaviour is intended or a bug, say so.
> - Put every unknown, conflict or suspected bug in that page's Open questions, phrased so the team can answer it quickly.
> - Where you find a past choice with clear reasoning, draft it as a product decision (status: Proposed) and cite its number.
> - Leave a section empty with "Unknown: see open questions" rather than filling it with guesses.
>
> Output: the product definition files, a list of draft product decisions, and a summary of the open questions grouped by owner or area.
