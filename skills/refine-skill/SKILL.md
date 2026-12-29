---
name: refine-skill
description: Turn a skill into a procedure an agent can follow cold, and test when it fires, what it does, and when it stops.
disable-model-invocation: true
---

# Refine a skill

Invoked directly? Start with [refine](../refine/SKILL.md) and use this branch throughout.

A skill is a standard operating procedure: when it starts, what it needs, what to do in which order, how to decide, and what finished looks like. Its value is the procedure. Roles, motivation, and background are packaging.

## Find the entry point

- **Owner.** A skill that `skills-lock.json` restores from upstream loses local edits on reinstall. Ask before you take ownership.
- **Who fires it.** When the agent must notice the moment, write the trigger as `Use when the user asks to …`, in the user's words. When only a person fires it, set `disable-model-invocation: true` and describe the result to that person. Keep entry points that other skills or people use.
- **Whether it fires.** Try three matching requests and the two nearest misses against nothing but the visible descriptions. If the wrong skill wins, fix the distinction there. If the right one wins and the work goes wrong, fix the procedure.

## Rebuild the run

Set the headings aside and demonstrate one successful run, from real inputs to the result. Replace each role with the move it stood for: what did the expert inspect, which clue changed the decision, and what would have made them reject the result?

> **Before:** You are a meticulous senior editor. Verify every citation.
>
> **After:** For each figure, compare what the draft says it measures with what the cited passage measured. A study of signups doesn't support a claim about sales. Send the author both passages for each mismatch.

Then write the run down as a procedure:

1. **Start.** Name the inputs and where to get them, and ask only for what the agent can't recover itself. Put each prerequisite before the first action that needs it.
2. **Order.** Give each step what it produces and how the next step uses it. Cut steps whose output nobody uses. Show a worked example where a judgement is hard to describe.
3. **Decide.** Interrupt the run with a missing input, a failed check, and an ambiguous result. Give each an observable condition and a next move: what to retry, where to resume, or which decision to take to whom.
4. **Finish.** Read each step as an agent looking for the earliest excuse to stop. Replace "verify" or "handle" with evidence that would reject a plausible but incomplete result. Name the deliverable, its proof, who gets it, and any cleanup.

Run a second, different request through the draft, to catch details that belong only to the first.

## Test loops and scripts

- **List every outcome** a step or script can produce: success, failure, blocked, timed out, cancelled elsewhere. Each one leads to a next step, the finish, or a person. A blocker that needs a person gets its own way out of the loop.
- **Run one more pass of each loop.** What wakes it, what carries over, what expires, what ends it? When a check passed on version A and the work then produced B, B needs its own evidence.
- **Read each script the skill calls.** Compare its arguments, units, starting state, exit codes, and idea of "done" with what the skill claims.

## Place the material

The body holds what every run needs. Detail for one path goes in `references/`, behind a pointer at the fork. Work that runs keep rebuilding goes in `scripts/`. A procedure another skill owns stays there, behind a link. Write paths relative to the skill's folder, and name one harness's tools only where the step says what the others do.
