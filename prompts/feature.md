# Feature prompts

Replace anything in {{braces}}.

## Discuss first

Most features start as a conversation, not a build.

> Don't change anything yet: let's discuss {{idea}}. Read the overview and any related feature pages and decisions first. Grill me one question at a time, with numbered options and a recommendation. When we've agreed, write a ticket: a one-line goal, an "Agreed with {{owner}}" numbered list, a Done when checklist, and links to the product definition sections and decisions it touches.

## Pick up a ticket

> Pick up #{{N}}. Start, as always, with CLAUDE.md, docs/status.md and the board.
>
> Do: read #{{N}} and the product definition sections and decisions it links to, and open the plan with a "Read first:" line. Follow the ticket-hygiene skill. One PR per ticket, "Part of #{{N}}", with Assumptions, Docs and Follow-ups.
>
> Anything only {{owner}} can decide: numbered questions with a recommendation. Rewrite docs/status.md at the end.

## Unattended run

> Build #{{N}} unattended while {{owner}} is away. Start with CLAUDE.md, docs/status.md, then #{{N}} (its "Agreed with" list is the requirement), then the plan's Read-first docs. Use the ticket-hygiene skill.
>
> Decisions are taken already. If you hit a product choice the ticket, plan and product definition don't settle, take the option closest to what {{owner}} said, write it under the PR's ## Assumptions, and keep going. Don't merge anything. Commit and push often.
>
> Done when: the PR is open with a passing test suite, and your final message is a report: what was built, how to try it, your calls for {{owner}} to check, and the skills you used.

## End of session

> Update the product definition and decisions with anything we decided, run the end-of-session sweep from the ticket-hygiene skill, rewrite docs/status.md with where we left off, and commit.
