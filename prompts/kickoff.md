# Kickoff prompt: a new product or a major feature

For the moments your coding tool's normal process doesn't cover: the product definition has to be written, or extended, before any design. Use it in a project already set up from the kit (the [setup skill](../.claude/skills/agentic-product-definition/SKILL.md) does this, or copy [`kit/`](https://github.com/pclenahan/agentic-product-definition/tree/main/kit) by hand). Replace anything in {{braces}}, and give it any notes you already have.

> Kick off {{a new product / a major feature}}: {{one paragraph}}. Before any design or code, write its product definition.
>
> - **New product:** `docs/product/overview.md`, following its template.
> - **Major feature:** its feature subpage or subpages (`docs/product/feature-<area>.md`, from `_subpage-template.md`), plus anything it changes in the overview (users, goals, non-goals, anti-goals). Mark it **not built yet**. Note any known future need that should shape choices made now; the order of phases belongs in the epic, not here.
>
> Put the reasons for choices in the product definition as short whys. Record a decision in `docs/decisions/` only for an alternative we rejected that's likely to be proposed again. Use your brainstorming or grilling skill to question me, and don't ask what the product definition or my notes already settle. Product only: who it's for, what it does and why, and how it behaves; nothing about how it's built. Keep it short: delete sections with nothing specific to say. Stop when we've agreed it: no design spec, plan or code yet.

Then the normal flow takes over. For a major feature, each phase is built as its own change, and its design spec only adds detail.
