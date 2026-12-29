---
name: refine
description: Use when the user asks to create, edit, refine, slim, or audit a skill, agent rules, a memory file, or a plan for another agent.
---

# Refine

Refining means making the next agent act better. Find the decisions it would get wrong, change what it reads before each one, then try the same job again. Shorter text is a side effect, not the goal.

Read [agent-copy](../agent-copy/SKILL.md) and the one branch that fits, then run the steps below once. If a branch sent you here, keep that branch.

| Target | Branch |
| --- | --- |
| Skill | [refine-skill](../refine-skill/SKILL.md) |
| Always-loaded or scoped rules, memory files | [refine-rule](../refine-rule/SKILL.md) |
| Plan, PRD, or handoff | [refine-plan](../refine-plan/SKILL.md) |
| Other text an agent follows | The steps below, with agent-copy |

## 1. Recover the job

Read the request, the whole target, and everything that loads alongside it. Then find out:

- **What it is for.** Work backwards from success: what must be true at the end, which decisions make that true, and what must the reader know before each one? Write it as one sentence: "Because of this document, an agent does X instead of Y."
- **Why it says what it says.** Read its history (`git log -p -n 5 -- <file>`). An odd or emphatic rule is often the scar of a real failure. Learn what it prevents before you touch it.
- **Who depends on it.** Search for its name, path, and headings, and trace any build that copies it. List the exact strings others rely on: cited headings, markers, templates.
- **What contradicts it.** Settle conflicts by scope and instruction priority. If two policies still conflict, keep the existing limits, ask the owner about that choice, and carry on with the rest.

## 2. Try the original

Pick two requests with the branch: an ordinary one, and one where a small change should change what the agent does. Prefer a real correction, a failing test, or a past run over an invented case. Write a yes/no check for each before you draft anything.

Walk each request through the document as the agent that will follow it, holding only what that agent would see. Simulate the actions; don't carry them out. At each step name the next action and what in the text triggered it. Follow links only where the text says to. Mark every guess, competing action, wasted lookup, dead end, and early stop.

Then take the same decisions without the document. Where the result is the same, the instruction does nothing. For a new document, this unaided attempt is the baseline.

## 3. Rewrite around the decisions

Treat the first wrong turn, not its symptoms:

- The reader never reaches the right paragraph: fix the trigger or the pointer.
- Two actions fit: supply the fact that decides.
- Following the text exactly still fails: change the procedure.
- The cause is a broken tool or another file: finish this document and report the rest.

Draft from the job you recovered instead of patching the old structure. Where the wording could go two ways, write both, run them against your hardest case, and keep the one that rules out the wrong action earliest with the least reading.

Then compare old and new both ways. Every obligation, exception, permission, and exact string from the original takes effect somewhere, or has a reason to be gone. Every addition names the failure it prevents. A change of policy is the owner's to make: propose it.

## 4. Prove the change

Replay the same requests, then change one more fact to catch a rewrite that only fits your examples. Compare the actions, the results, and how much had to load. Fix the first wrong turn that remains and replay everything. Keep only changes that improve a result, or save work without losing required behaviour.

A walkthrough only predicts behaviour. When a result is disputed or a skill triggers unreliably, run it: fresh isolated runs, same model and prompt, only the document changed, repeated, with passes counted per version. For failures that recur across sessions, use [history-evals](../history-evals/SKILL.md).

Check what nothing else checks: every link and path from where the reader will use it, the frontmatter as YAML, and each command, flag, tool, and model name against its source or current help. Flag what you couldn't verify.

## 5. Hand back

Commit the revision, unless the user asked to see it first. For an audit, change nothing and hand over the failing cases with replacement wording. Report the decisions that now go differently, with one concrete before and after, how you tested them, and what is left for the owner. If nothing beat the original, keep it and say so.
