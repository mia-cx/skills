---
name: history-evals
description: Turn the failures that keep recurring in your agent history into an eval, then improve the skills, rules and tools until it passes.
disable-model-invocation: true
---

# History evals

Rebuild the failures your agents keep hitting as test cases, prove they still fail, then fix the setup that causes them: skills, tools, system prompts, `AGENTS.md` and `CLAUDE.md`.

## 1. Collect the failures

Read the history on every machine the user works on: Claude Code in `~/.claude/projects`, Codex in `~/.codex/sessions` and `archived_sessions`, and T3 Code threads. Look for:

- **Corrections**: the user repeats an instruction, says no, undoes the work, or interrupts.
- **Failing tools**: `<this skill's directory>/../hygiene/scripts/tool-calls.py <repo>` counts failures per command, and `--calls PATTERN` lists each one with its transcript.
- **Loops**: the same command or edit retried without progress.
- **Missed instructions**: a rule or skill that applied and was not followed.

Group them by cause. A cause seen in at least three sessions becomes a case. Done when each group has a count, its transcripts, and the instruction or tool it points to.

## 2. Build the cases

Keep everything in one folder that is easy to edit:

```text
evals/
  setup/          the skills, AGENTS.md, CLAUDE.md, settings and tools under test
  cases/<name>/
    prompt.md     what the user asked, close to their words
    files/        the smallest repo state that triggers the failure
    check.*       exits 0 on pass
  run.*           runs cases × repeats, writes scores
```

- Check the result with code wherever code can decide: a file, a command that ran, an exit status. Use a model as judge only for the rest, with one yes-or-no question per check.
- Strip secrets, names and private content from everything taken out of a transcript, because the folder may be published with the repo.
- Set aside a third of the cases as **held-out**. Score them, and leave them unread while you iterate.

Run every case through the real CLI, so it uses the user's subscription and the behaviour is the one they get:

```sh
CLAUDE_CONFIG_DIR=<copy of setup> claude -p "$(cat prompt.md)" --output-format json
```

Run it from a fresh copy of `files/`, with the tool permissions the original session had. The separate config folder keeps the user's own setup out of the run, so sign-in has to reach it too: through the environment, or by a login in that folder. Use `codex exec` with its own `CODEX_HOME` for Codex failures. When the thing under test is a Claude Code plugin, `claude plugin eval` already does all of this.

Run cases in parallel, as many as memory and the usage limit allow.

## 3. Confirm they fail

Run each case 5 times on the current setup. Keep a case when it fails the way the history shows. Rework or drop one that passes, since a case that never fails measures nothing. Done when every kept case has a failure rate and matches its transcript. This is the baseline score.

## 4. Raise the score

1. Take the cause with the most failures. Read the failing runs before changing anything.
2. Make one change in `setup/`, through [refine](../refine/SKILL.md) when it is text. Prefer fixing a tool or deleting a confusing line over adding a rule, because every always-loaded line costs all the other tasks.
3. Rerun every case, not only the one you aimed at. Keep the change when the total rises and nothing else falls by more than the noise between repeats. Otherwise undo it.
4. Repeat until three changes in a row bring nothing.

Then score the held-out cases. A gain that does not show up there is fitted to the examples; go back to step 1 with that in mind.

## 5. Land it

Copy the winning changes from `setup/` to where they really live, one PR per cause through [pr-file](../pr-file/SKILL.md), each with its score before and after. A cause that turns out to be a bug in a repo's own code goes to [file-issue](../file-issue/SKILL.md). Report the total and held-out scores, what changed per cause, and the cases that still fail.
