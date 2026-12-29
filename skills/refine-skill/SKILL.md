---
name: refine-skill
description: Turn a skill into a procedure an agent can follow cold, and test when it fires, what it does, and when it stops.
disable-model-invocation: true
---

# Refine skill

The method for skills. Run it through the steps in [refine](../refine/SKILL.md); start there when this skill is invoked on its own.

## Before the trial

- **Owner.** A skill listed in the repo's `skills-lock.json` is restored from upstream, which overwrites local edits. Ask the user whether to take ownership before you change one.
- **Invocation mode**, against agent-copy's "Skill mechanics". The wrong mode invalidates how the description should read.
- **Trigger**, for a model-invoked skill. Add three requests that should fire it and the two nearest misses to the trial sheet, and judge them from the visible descriptions alone. The template is `Use when the user asks to …`, in words the user has used. When the wrong skill wins, fix the description. When the right one wins and the work goes wrong, fix the procedure.

## Rebuild it as an SOP

Set the headings aside. Write down one successful run, from real inputs to the result, then turn that run into the procedure agent-copy describes under "Procedures". Run a second, different request through it, to catch details that belong only to the first.

- **Outcomes.** List everything a step or script can produce: success, failure, blocked, timed out, cancelled elsewhere. Each leads to a next step, the finish, or a person.
- **Loops.** Run one more pass. What wakes it, what carries over, what ends it? When a check passed on version A and the work then produced B, B needs its own evidence.
- **Early stops.** Read each step as an agent looking for an excuse to finish. Replace "verify" or "handle" with evidence that would reject a plausible but incomplete result.
- **Scripts.** Read each one the skill calls, and compare its arguments, units, starting state, and exit codes with what the skill claims.
- **Harnesses.** Write paths relative to the skill's own folder. Where a step needs one harness's tool, say what the others do.
