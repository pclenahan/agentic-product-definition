# Kickoff prompts

For a new product, once the kit is in place (the [setup skill](../.claude/skills/agentic-product-definition/SKILL.md) does this, or copy [`kit/`](https://github.com/pclenahan/agentic-product-definition/tree/main/kit) by hand). Run in order; replace anything in {{braces}}. They name the step, not the method: your brainstorming and grilling skills decide how the questions are asked.

## 1. Brief

Often easiest in a chat. Keep the result as `docs/brief.md` (history only, once the overview exists).

> I'm starting a new product: {{one paragraph}}. Interview me (with your brainstorming or grilling skill, if you have one) and write a short brief: vision (and any deadline), users, what it should and shouldn't do, constraints, risks, and the thinnest end-to-end slice to build first. Tag each item **[decided]** if I've settled it, or **[open]**. Nothing generic: leave out anything I haven't said something specific about.

## 2. Brief → overview

> Read the brief and docs/product/overview.md. Brainstorm the brief into the overview, following its template. Treat [decided] items as settled; work through the [open] ones with me. Product decisions only, nothing about how it's built. Keep it short: delete sections with nothing specific to say. Record significant decisions in docs/decisions/, from 0001.

## 3. Grill

> Grill me on docs/product/overview.md until the intent, goals, non-goals and anti-goals are sharp enough that an agent couldn't misread them. Update the overview and decisions as we go.

## 4. Walking skeleton

> Read CLAUDE.md, docs/status.md and the overview. Propose the thinnest end-to-end slice as a ticket: a one-line goal, a Done when list, links to the overview sections. Don't build it until I agree.
