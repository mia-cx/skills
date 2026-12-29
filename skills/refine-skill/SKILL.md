---
name: refine-skill
description: Turn a skill into a procedure and test when it fires, what it does and when it stops.
disable-model-invocation: true
---

# Refine a skill

Invoked directly? Start with [refine](../refine/SKILL.md) and use this branch throughout.

## Find the entry point

Check who owns the installed copy. If a lockfile such as `skills-lock.json` restores this skill from upstream, ask before taking ownership. A local edit can disappear on reinstall.

Decide who must recognise the task. If the agent must notice it, write a trigger in the user's words. For manual use, describe the result to the user and check whether the host honours `disable-model-invocation: true`. Preserve existing entry points. A router can explicitly direct a reader to the file. Test that route separately.

For automatic selection, try a matching request and its closest near miss using only the visible descriptions. If the wrong skill wins, fix the distinction there. If the right skill wins but the work goes wrong, fix the procedure.

## Rebuild the run

Set the headings aside. Demonstrate a successful run from actual inputs to the result. Replace each role with the move it contributed. What did the “expert” inspect, which clue changed the decision and what would have made them reject the result?

Suppose an editor returned a draft with both passages marked. The study measured signups and the draft claimed sales. “Verify every citation” still lets an agent check that the links open. Recover the test the editor actually used.

> For each figure, compare what the draft says it measures with what the cited passage measured. Send the author both passages for each mismatch.

1. **Start.** Name required inputs and where to get them. Ask only for what the agent can't recover. Put prerequisites before the first action that depends on them.
2. **Order by dependency.** Turn the demonstration into commands the next agent can follow. Show what each step produces and how the next uses it. Cut steps whose output nobody uses. Show a worked example where a judgement call is hard to describe.
3. **Branch.** Interrupt the run with a missing input, failed check or ambiguous result. Give the reader an observable condition and a next move. Where recovery is possible, say what to retry and where to resume. Where authority runs out, say what to stop and which decision to take to whom.
4. **Finish.** Give the reader a way to reject a plausible but incomplete result. Specify the deliverable, proof, recipient and any cleanup. Run a second, different request through the procedure to catch details specific to the demonstration.

For a loop, simulate one more pass. What wakes it, what carries over, what expires and what ends it? Try a success signal arriving alongside new work. If the check passed on revision A and the work produced B, require evidence for B before declaring success. Give blockers that need a person their own exit from the loop.
