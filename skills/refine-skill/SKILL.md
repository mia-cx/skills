---
name: refine-skill
description: 'Audit and slim a SKILL.md: ownership, invocation mode, description, body.'
disable-model-invocation: true
---

# Refine skill

The checks for skills. Run them through the steps in [refine](../refine/SKILL.md); start there when this skill is invoked on its own.

- **Check who owns it first.** A skill listed in the repo's `skills-lock.json` is restored from upstream, which overwrites local edits. Ask the user whether to take ownership before you change one.
- **Check the invocation mode next**, against agent-copy's "Skill mechanics". A wrong mode invalidates how the description should read.
- **Description.** A model-invoked one follows the template `Use when the user asks to …`, in the user's words. A user-invoked one is a one-line summary for a human.
- **Scripts.** Work that every run derives again (a converter, a query, a validation) becomes a file in `scripts/`.

When quality is contested or the description mis-triggers in practice, go empirical: run representative prompts with and without the skill and compare. [history-evals](../history-evals/SKILL.md) steps 2 and 3 give the test setup.
