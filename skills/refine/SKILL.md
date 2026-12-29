---
name: refine
description: Use when the user asks to create, edit, refine, slim, or audit a document that agents read, like a skill, a memory or rules file, or a plan.
---

# Refine

Refining makes the next agent act better: find the decisions it would get wrong, change what it reads before each one, and try the same job again.

Keep a **trial sheet** in a scratch file as you go, and hand it back with the result. A step that leaves no trace gets skipped, and an empty cell shows it.

| Request | Passes if (yes/no) | Original | Revision |
| --- | --- | --- | --- |

Below the table, list every rule you dropped, with its reason.

## 1. Recover the job

Read [agent-copy](../agent-copy/SKILL.md), the target, and the branch that fits:

| Target | Branch |
| --- | --- |
| `SKILL.md` (any harness) | [refine-skill](../refine-skill/SKILL.md) |
| AGENTS.md, CLAUDE.md, Cursor rules, anything always-loaded | [refine-rule](../refine-rule/SKILL.md) |
| Plans, PRDs, handoffs, documents another agent executes | [refine-plan](../refine-plan/SKILL.md) |
| Anything else an agent reads | agent-copy alone |

Then write three things at the top of the sheet:

- **The job**, in one sentence: "Because of this document, an agent does X instead of Y."
- **The scars.** Read `git log --oneline -- <file>`, and open the commits that explain an odd or emphatic rule. It often records a real failure; note what it prevents.
- **The contracts.** Search the repo for the target's name, path, and headings. List the exact strings others depend on, and every contradiction with a document it loads with or hands work to. Read only the sections it relies on. The document that owns the topic wins. When neither does, ask the user, or keep the stricter rule and report it when nobody can answer.

## 2. Try the original

Fill in three rows before you draft: an ordinary request, one where a small change should change the action, and one that goes wrong halfway. Use a real failure when the user, the history, or an issue names one.

Follow the document through each request as the agent that will use it. Simulate the actions; don't carry them out. You already know more than that agent, so quote the line that causes each action. An action with no line behind it is a guess. Record the first wrong turn: a guess, two actions that both fit, a wasted lookup, a dead end, an early stop.

A new document has no original: record what you would do without it.

## 3. Rewrite around the wrong turns

- The agent never reaches the right line: fix the trigger or pointer.
- Two actions fit: supply the fact that decides.
- Following the text exactly still fails: change the procedure.
- The cause is a tool or another document: finish this one and report the other.

Draft from the job, applying agent-copy and the branch to every section. For the wrong turn that was hardest to fix, write two wordings and keep the one that rules out the wrong action with the least reading.

Settle wording that can be read two ways, and report which reading you chose. What the agent may do, must do, or must ask about is policy: leave it as it is and propose the change in the report.

## 4. Replay

Run every row against the revision, then add a row that changes one more fact, to catch a rewrite that only fits your examples. Rewrite until every row passes. Each addition has a row that needs it. Each rule, exception, and exact string from the original still takes effect, or has its reason for going on the sheet.

A replay on paper is a prediction. When the user disputes it, or a skill keeps misfiring, run the versions for real through [history-evals](../history-evals/SKILL.md), steps 2 and 3.

## 5. Check and hand back

1. Run `<this skill's directory>/scripts/check.py <file>...` for frontmatter, links, and size. Look up each command, flag, tool, and model name yourself.
2. Read the result once, top to bottom, as someone who has only this document.
3. Commit, unless the user asked to see it first. For an audit, change nothing and hand over the failing rows with replacement wording.
4. Report the decisions that now go differently, the readings you chose, the policy proposals, and the trial sheet. When nothing beat the original, keep it and say so.
