---
name: refine
description: Use when the user asks to create, edit, refine, slim or audit a skill, agent rules, a memory file or a plan for another agent.
---

# Refine

Find a decision the next agent would get wrong, change what it reads before that decision, then try the same job again.

Read [agent-copy](../agent-copy/SKILL.md) and just the branch that fits. If a branch sent you here, keep that branch. Run the steps below once.

| Target | Branch |
| --- | --- |
| Skill | [refine-skill](../refine-skill/SKILL.md) |
| Always-on or scoped guidance | [refine-rule](../refine-rule/SKILL.md) |
| Plan, PRD or handoff | [refine-plan](../refine-plan/SKILL.md) |
| Other agent instructions | Use the steps below directly |

## 1. Recover the job

Read the request and the whole target, if it exists. Simulate the target's actions without carrying them out. For an audit, leave files untouched.

Search for callers by name, path and heading. Trace what reaches the reader through any build or router. Read the instructions that load alongside it. What does the caller supply and expect back? Which instructions belong only to another environment?

Work backwards from success. What must be true at handoff? Which decisions make that true? What must the reader know **before** each one? Trace obligations, exceptions and permissions to their sources. Settle conflicts by scope and instruction priority. If policies still conflict, preserve the existing limits and ask the owner about that choice. Continue with unrelated edits.

## 2. Try the original

Use the branch to pick an ordinary request and one where a small change should change the action. Prefer a real correction, failing test or past run. Reconstruct the input just before the mistake, withholding the correction. Set a yes/no check per case before drafting.

Walk each request from the first visible instruction to the result. Name the next action, what triggered it and what evidence lets you continue. Follow links only as directed. Mark the first guess, competing action, wasted lookup or premature stop. Try the same decision without the instruction. For a new document, this unaided attempt is the baseline.

## 3. Rewrite around the decisions

If the reader never reaches the right paragraph, fix the trigger. If two actions fit, supply the deciding fact. If following the text exactly still fails, change the procedure. Report a broken tool separately.

Use the branch to draft from the job you recovered. Where the fix is unclear, try two versions. For instance, put an exception beside an action, then try checking eligibility first. Keep the one that rules out the wrong action earliest with the least extra reading.

Compare both ways, section by section. Where does each original obligation now take effect? For each addition, what failure does it prevent and what evidence supports the choice? Leave unsupported policy changes out.

## 4. Prove the change

Replay the same cases with the same starting information. Vary one more fact to catch a rewrite fitted to the examples. Compare actions, results and what had to load. Fix the first remaining wrong turn and rerun all cases. Keep only changes that improve a result or save work without losing required behaviour.

A walkthrough predicts behaviour. For disputed results or unreliable triggering, use fresh, isolated runs when available and authorised. Hold the model, tools, files and prompt fixed, vary only the guidance, repeat and count passes per version. For recurring failures use the case design in [history-evals](../history-evals/SKILL.md), steps 2–3.

Resolve every link and path from where the reader will use it, including incoming links to moved sections. Parse frontmatter as YAML. Verify each command, flag, tool and model name against current help, source or a catalogue. Fix affected references in scope and flag any you couldn't change or verify.

Deliver the revision where requested, or the failing cases and replacement wording for an audit. Report a concrete before and after, how you tested it and what remains undecided. If nothing beat the original, say so and keep it.
