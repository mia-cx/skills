---
name: refine-skill
description: 'Audit and slim a SKILL.md: invocation mode, description, body, references.'
disable-model-invocation: true
---

# Refine skill

Apply [agent-copy](../agent-copy/SKILL.md) in full; Read it first if not already loaded. Its pointer rules audit the description, and its skill-mechanics section audits the invocation mode. Checks specific to skills:

- **Check the invocation mode first.** A wrong mode invalidates how the description should read.
- **Fresh readers.** Describe the current workflow without relying on earlier versions. Remove negations of discarded instructions, following the fresh-reader check in [reader-context](../reader-context/SKILL.md).
- Model-invoked descriptions follow the template `Use when the user asks to …`, in the user's words.
- Examples are concrete and adaptable, not generic.
- Work re-derived across runs (a converter, a query, a validation) becomes `scripts/`.
- Verify tool names, flags, and paths still exist: a skill caches the world and the world moves.

When quality is contested or the description mis-triggers in practice, go empirical: run representative prompts with and without the skill and compare. [history-evals](../history-evals/SKILL.md) steps 2 and 3 give the test setup.
