# Feature prompts

For a project already set up from the kit. Replace anything in {{braces}}.

## Discuss first

For a feature or a major feature. A small change can go straight to a ticket.

> Don't change anything yet: let's discuss {{idea}}. Read the overview and the related pages and decisions first, and don't ask me what they already answer. Tell me whether you think it's a small change, a feature or a major feature. Then grill me on what's new, including anything CLAUDE.md says must be settled before designing a feature. When we've agreed, write the ticket (or, for a major feature, the epic and a ticket for the first phase): a one-line goal, an "Agreed with {{owner}}" list, a Done when list, and links to the product definition sections and decisions it touches.

## Pick up a ticket

> Pick up #{{N}}. Start with CLAUDE.md, docs/status.md and the board, then the ticket and what it links to. Follow the ticket-hygiene skill. Anything only {{owner}} can decide: numbered questions with a recommendation. Rewrite docs/status.md at the end.

## Unattended run

> Build #{{N}} unattended while {{owner}} is away. Start with CLAUDE.md, docs/status.md, then #{{N}} (its "Agreed with" list is the requirement). Follow the ticket-hygiene skill. If a product choice isn't settled by the ticket, plan or product definition, take the option closest to what {{owner}} said, list it under the PR's ## Assumptions, and keep going. Don't merge. Commit and push often. Finish with a report: what was built, how to try it, and your calls for {{owner}} to check.

## End of session

> Update the product definition and decisions with anything we decided, run the ticket-hygiene end-of-session sweep, rewrite docs/status.md, and commit.
