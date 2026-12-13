# Product decisions

Why things are the way they are. One short file per significant product decision. The [product definition](../product/overview.md) says what's true now; these records say how it got that way and what was rejected.

## Rules

1. **Numbers are permanent** and never reused. Parallel sessions get their numbers allocated up front.
2. **Never rewritten.** To change a decision, add a new record that supersedes it (in whole, or item by item: "Partly supersedes 0004, item 2").
3. **Status-only edits** are made by the agent at merge: *Proposed → Accepted* when the PR merges, and *Superseded by NNNN* added to the old record when a new one replaces it.
4. **Alternatives considered** is required, with why each was rejected and by whom.
5. Small, easily reversed choices stay out. Record a decision when it's hard to reverse, affects other areas, or is likely to be questioned.

New record: copy [`0000-template.md`](0000-template.md), take the next number, name the file after the decision, and add a row below.

## Index

| # | Decision | Status | Tags |
|---|---|---|---|
| | | | |
