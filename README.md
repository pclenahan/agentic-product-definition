# Agentic Product Definition

A lightweight process, and a copy-ready kit, for keeping a product's intent written down, current and shared, when most of the code is written by AI agents.

> Agents are fast. Shared, agreed intent is what stops fast work turning into drift.

## The problem

We're building faster than ever, but the product's intent isn't written down. It lives in a few people's heads and in scattered agent memory that no one can read or review. So:

1. **Decisions get quietly reversed:** nothing records why something was done, so a later session undoes it with a sensible-looking change.
2. **Silent assumptions:** agents fill gaps with plausible guesses that may not match what users need.
3. **Behaviour drifts:** different sessions and tools each work from their own partial memory.
4. **Every session starts without product knowledge:** the code shows what was built, but not the decisions behind it or the non-goals.

Historically, product knowledge lived in a product manager's head. Writing it all down wasn't practical, and nobody would have read it. Agents change both: they need it written down, and they can read it and keep it current.

## The idea

One agreed, current **product definition**, shared by every agent and every person:

* **Product definition** (`docs/product/`): who the product is for, what it does and why, and how it behaves today, with its goals, non-goals and anti-goals. Not code, not engineering design.
* **Product decisions** (`docs/decisions/`): significant product decisions and why they were made, one small file each, with the alternatives rejected.
* **Design specs and plans:** whatever your agentic coding tool produces for each change. Snapshots, frozen once built.
* **A contract for your coding tool:** read the product definition first, respect its intent (flag conflicts rather than resolving them quietly), and update it as part of every change.
* **A merge gate:** every PR says what it changed in the product definition and decisions, or why nothing needed to change. Enforced, not left to discipline.

It works alongside your agentic coding tool and says nothing about how it discusses, designs or builds a change. Most tools write specs per change, and some keep a living behaviour spec, but none hold product-wide intent (goals, non-goals, anti-goals, users, product decisions) or enforce keeping it current. That's what this adds: a place to read before a change, so agents don't ask again what's already settled, and a place to write back what the next agent will need. See [Using it with other tools](docs/with-other-tools.md) for Superpowers, grill-me, gstack, OpenSpec, Kiro and Spec Kit. **It's not about planning; it's about context for execution:** planning decides what to build, and this makes sure every change gets built true to the product's intent.

## What's here

| Path | What it is |
|---|---|
| [`docs/guide.md`](docs/guide.md) | The guide: the three types of document, sizing the process to the change, writing the product definition, decisions, the contract and the merge gate |
| [`docs/with-other-tools.md`](docs/with-other-tools.md) | How it fits with Superpowers, grill-me, gstack, OpenSpec, Kiro and Spec Kit, with setup recipes |
| [`docs/Agentic-Product-Definition.pdf`](docs/Agentic-Product-Definition.pdf) | The slides, for presenting the idea |
| [`kit/`](kit) | Copy-ready files, laid out as they'd sit in a project |
| [`prompts/`](prompts) | Kickoff (a new product or a major feature) and catch-up (an existing product) prompts: the moments the product definition is written before or after the code |
| [`.claude/skills/agentic-product-definition/`](.claude/skills/agentic-product-definition/SKILL.md) | A Claude Code skill that sets up a project from the kit and runs the kickoff |

### The kit

| File | Purpose |
|---|---|
| `CLAUDE.md` | Agent rules: where the truth lives, the contract, how a change lands |
| `docs/product/overview.md` | The product definition's front page |
| `docs/product/_subpage-template.md` | One template for the overview's subpages: `feature-<area>.md` and `shared-<topic>.md`, beside the overview |
| `docs/decisions/README.md`, `0000-template.md` | Decision index and record template |
| `docs/status.md` | The "now" page, rewritten every session |
| `.claude/skills/ticket-hygiene/SKILL.md` | PR wording and sections, the closing check and the end-of-session sweep |
| `.claude/hooks/ticket_hygiene.py`, `.claude/settings.json` | Local hook enforcing the PR sections and closing check (default for solo work) |
| `.github/pull_request_template.md` | PR template: a short account of the work, plus the merge gate sections |
| `.github/workflows/merge-gate.yml` | GitHub Action enforcing the merge gate, for teams |

It's deliberately small: agents read it before every change and people review it in every PR, so every line has to earn its place.

## Using it

**Take what's useful.** Every file stands alone: copy the templates, or just the PR template, or just the decision format.

**Or start a new project with it.** Open Claude Code in an empty folder and paste this. You don't need to know git or GitHub:

> I'm starting a new project: {{a paragraph on what it is}}.
>
> Set it up with the Agentic Product Definition process from https://github.com/pclenahan/agentic-product-definition: clone that repo into a temporary folder and follow its setup skill (`.claude/skills/agentic-product-definition/SKILL.md`).
>
> I don't use GitHub directly. Create a private GitHub repo for this project and handle every git and GitHub step yourself. Walk me through anything only I can do, such as signing in.
>
> Then run the kickoff.

The skill asks a few settings (your toolset, enforcement, acceptance gate, who approves), copies the kit, and runs the kickoff, which writes the product's overview before any design. When it asks who approves, clicking merge on GitHub is recommended even if you don't otherwise use GitHub: it puts the PR in front of you. If you'd rather not use GitHub at all, choose "I approve in chat, then Claude merges". For an existing project, the same prompt works without the first and third paragraphs.

**For an existing product,** start with [`prompts/catch-up.md`](prompts/catch-up.md).

## Related work

* [Agentics Beyond Code](https://github.com/chrizbo/agentics-beyond-code) by Chris Butler: agentic workflows for product, ops and compliance roles. It covers the planning side that this process deliberately leaves out of scope, and shares several patterns (living documents, decision records, agents draft and people decide).
* [Architecture decision records](https://adr.github.io/): the pattern behind product decisions.

## Status

An early version, extracted from a real project and generalised. The examples use a made-up app, *Larder*. Suggestions and issues welcome.
