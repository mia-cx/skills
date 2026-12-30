---
name: refine-plan
description: Rebuild a plan, PRD, or handoff so an agent that missed the conversation can execute it without guessing.
disable-model-invocation: true
---

# Refine plan

The method for plans. Run it through the steps in [refine](../refine/SKILL.md); start there when this skill is invoked on its own.

The executor has the repo and this plan. It has none of the conversation, the dead ends, or the agreements behind it.

## Start at acceptance

Read the request and the current state of the project. Separate what already works, what must change, what must keep working, and what is out of scope, including the tempting work next door. Turn each outcome into a demonstration the executor can perform. For a PRD, keep these at the level of user behaviour unless the design is settled.

Try two endings. In one, the outcome works. In the other, every listed step is complete and the outcome still fails. A migration can pass every test on a fresh install and lose data on upgrade. That gap is a missing check: add it, and work backwards to what it needs.

## Build the path back to the start

1. **Follow the dependencies.** For each demonstration, name the result it uses and the step that produces it, back to inputs that exist today. Add missing prerequisites. Drop work that serves no outcome or constraint.
2. **Write each step to stand alone.** Give it a starting point, the change to make, and the evidence that permits the next step. Put constraints and reasons beside the choice they govern, because a notes section at the end is forgotten by step 5.
3. **Record decisions, not directions.** State what was decided, why, and what was ruled out, so nobody reopens it. Pin an interface, schema, or state machine exactly once it is agreed. Leave other implementation choices open. Check that every existing path, symbol, and command is real, and mark the files still to be created.
4. **Settle each unknown.** Name the cheapest observation that would answer it, and how the answer changes the next step. Set apart the decisions only the owner can make, and show which work can go on meanwhile.
5. **Resume halfway**, as an agent with only this document. Can it tell finished work from assumptions, find its next input, and recover from a failed check without repeating a destructive step? Add the evidence it lacks. Where later steps tempt it to rush earlier ones, split the plan into separate issues or handoffs.

Read it forward once. Every outcome has a check, every check has inputs the executor can reach, and the end says what evidence to return.
