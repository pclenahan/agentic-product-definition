# Kickoff prompts

For a new product, after the kit is in place (see the [setup skill](../.claude/skills/agentic-product-definition/SKILL.md)). Run each in Claude Code, in order. Replace anything in {{braces}}.

## 1. Write the requirements brief

Often easier in a chat (with Claude in a project, say) than in Claude Code. Paste the result into `docs/requirements-brief.md`.

> I'm starting a new product: {{one-paragraph description}}. Interview me, one question at a time with numbered options where it helps, to fill in the requirements brief template (attached). Tag each item **[decided]** if I've clearly settled it, or **[open]** if not. Cover users, what it should and shouldn't do, constraints, risks and the thinnest end-to-end slice we could build first.

## 2. Brief → product definition

> Read docs/requirements-brief.md and the guide's sections on the product definition. Use brainstorming to turn the brief into docs/product/overview.md, following its template. Treat items marked [decided] as settled, and work through the [open] items and open questions with me, one at a time. Apply the litmus test: product decisions only, nothing about how it's built. Record any significant decisions in docs/decisions/, starting at 0001.

## 3. Stress-test it

> Grill me on docs/product/overview.md, one question at a time, until the intent, goals, non-goals and anti-goals are sharp enough that an agent couldn't misread them. Focus on what would count as failure even if it technically works. Update the overview and decisions as we go.

## 4. Walking skeleton

> Read CLAUDE.md, docs/status.md and docs/product/overview.md. Propose the thinnest end-to-end slice that proves the whole path works, as a ticket with a one-line goal, a Done when checklist and links to the overview sections it touches. Don't build it until I've agreed the ticket.
