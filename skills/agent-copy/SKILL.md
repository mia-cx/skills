---
name: agent-copy
description: 'Use when writing text an agent will consume: a skill, rule or memory file, plan, or subagent prompt.'
---

# Agent copy

How to write for agents, so that every run takes the same *process*. To rework an existing document, use [refine](../refine/SKILL.md), which applies this one. The agent has only what the document says, so apply [reader-context](../reader-context/SKILL.md) too.

## Sentences

- **Change what the agent does.** Delete each sentence it would follow without being told. Models differ, so settle a dispute by running the document.
- **Write down what no lookup reveals**: the unwritten convention, the reason behind a choice, the gotcha no config confesses. A copy of package scripts, `--help` output, or the directory layout goes stale.
- **Give each rule one home**, together with its exceptions and its reason. Everywhere else, point to it.
- **Explain why.** "Use X because Y" also decides the case you didn't foresee. ALL-CAPS marks a missing reason.
- **Be precise.** "2–3 sentences, high-school reader, one concrete example" beats "keep it short".
- **Let one strong word replace a paragraph.** Models already know how to work *adversarially*, *verbatim*, or *idempotently*, and what *self-contained*, *atomic*, and *exhaustive* demand. Use the same word everywhere you mean it. A coined term costs its definition, and a weak one (*be thorough*) changes nothing.
- **Say what to do**: "write one-line comments". Keep a prohibition for a hard limit, next to what to do instead.

## Context

Put each piece as low on this list as it can go and still arrive in time:

1. **Always loaded**: a rule line or a skill description. It costs tokens and attention in every session, so it gets the hardest pruning.
2. **In the document**: what every run needs.
3. **Behind a link**: what only some runs need. Left inline, it buries the steps.
4. **In a script**: work that every run would otherwise rebuild.

The wording of a link decides whether the agent opens it. Say what is there and when to read it. When agents skip a link they need, sharpen its wording first, and inline the material only if that fails. Material nothing links to depends on a person remembering it, which is right only where the choice should be theirs.

## Procedures

A skill, a plan, and a brief are standard operating procedures. Describe the work, not a character: "You are a meticulous senior editor" hides the procedure. What does that editor inspect, which clue changes the decision, and what would make them reject the result? Write that down, leaving out the parts a job doesn't have:

- **Start**: the trigger, the neighbouring jobs it leaves alone, and each input with where to get it.
- **Steps**: ordered by dependency, each naming what it produces for the next.
- **Decisions**: an observable condition and the next move, for the failed check, the missing input, and the ambiguous result too.
- **Finish**: the deliverable, its proof, and who gets it.
- **Way out**: when to stop, and which decision to take to whom.

End every step on a check that is clear and exhaustive: "every modified file accounted for", not "produce a list". After a vague one ("understanding reached"), the steps still in view pull the agent ahead. If it rushes even past a sharp check, move the later steps behind a real boundary: a handoff or a subagent.

Standing rules are not a procedure. Keep them a flat list, grouped by the moment the agent can recognise ("before publishing").

## Subagent briefs

A subagent starts with nothing but its prompt, and repeats at full cost every discovery you leave out. Hand over:

- The goal and why it matters, so it can make judgment calls.
- Exact paths and line numbers you found, and what they contain.
- What you ruled out and why.
- The limits: branch, commands that build and test, what it must not touch.
- Acceptance criteria, and the shape of the report you want back.

For a review or a second opinion, give the code and the question, and keep your own conclusion out: a reader handed your hypothesis tends to confirm it.

## Skill mechanics

- **Model-invoked** (the default): the agent and other skills can fire it, and its description loads in every session. Write that description as `Use when the user asks to …`, in words the user has used, naming each separate trigger once.
- **User-invoked** (`disable-model-invocation: true`): only a person can fire it, and it costs nothing until then. Describe the result in one line for that person. Another skill can still send an agent to its file with a link.
- **Split a skill** when a separate trigger should fire part of it, or two skills need the same part. The part becomes a plain file they both link to, or its own skill if agents must find it alone.
- **Too many user-invoked skills to remember**: add one that names the others and when to reach for each.
