---
name: refine-rule
description: 'Audit and slim always-loaded guidance: AGENTS.md, CLAUDE.md, Cursor rules.'
disable-model-invocation: true
---

# Refine rule

The checks for always-loaded files, which pay their cost every session, so prune hardest here. Run them through the steps in [refine](../refine/SKILL.md); start there when this skill is invoked on its own.

- **Right file for the audience.** Harness-agnostic guidance goes in AGENTS.md, harness-specific mechanics in that harness's file (CLAUDE.md, `.cursor/rules/*.mdc`). Cursor rules scope by glob; prefer a scoped rule over an always-apply one.
- **When a skill covers the topic**, keep one pointer line, or none when the skill's description already names the moment to use it. Restated bullets drift from the skill.
- **Delete what context will supply.** "When working on X, do Y" is suspect: Y is often self-evident inside X, visible in the files being edited or surfaced by typecheck, lint, or tests. *Can* be found ≠ *will* be encountered; facts in obscure corners stay written down.
- **Under 50 lines per section.** Longer is sediment.
