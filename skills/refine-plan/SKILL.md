---
name: refine-plan
description: Rebuild a plan, PRD or handoff around dependencies and prove a new agent can execute it.
disable-model-invocation: true
---

# Refine a plan

Invoked directly? Start with [refine](../refine/SKILL.md) and use this branch throughout.

## Start at acceptance

Read the request and current project state. Separate what already works, what must change, what must keep working and what is out of scope. Turn each outcome into a demonstration a new executor could perform. For a PRD, keep these at the level of user behaviour unless the design is settled.

Try two endings. In one, the requested outcome works. In the other, every listed step is complete but the outcome still fails. For example, a migration can pass every test on a fresh install and lose data on upgrade. In that case, add an upgrade check and work backwards to the pre-upgrade data it needs.

## Build the path back to the start

1. For each demonstration, name the result it consumes and the step that produces it. Follow the dependencies back to inputs available today. Supply missing prerequisites. Drop work that serves no outcome or constraint.
2. Put the steps in executable order. Give each a starting point, the change to make and observable evidence that permits the next step. Put constraints and reasons beside the choices they govern. Distinguish existing paths from files to create. Pin exact interfaces where agreed. Leave implementation choices open elsewhere.
3. At each unknown, name the cheapest observation that would settle it and how the result changes the next step. Isolate decisions only the owner can make. Show which work can proceed and what must wait.
4. Resume midway as an agent with only the handoff. Can it distinguish finished work from assumptions, find the next input and recover from a failed check without repeating a destructive step? Supply whatever evidence or recovery instructions are missing.

Read forward once. Every promised outcome needs a check, every check needs reachable inputs, and the final handoff must say what evidence to return.
