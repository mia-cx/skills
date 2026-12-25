---
name: hygiene
description: 'Deep-clean a repo and the agent setup around it: history retention, compute, tool-call speed, tests, CI, slop, and the issue and PR backlog.'
disable-model-invocation: true
---

# Hygiene

Make this repo faster, cheaper and smaller for the user and their agents. There are seven passes: **history**, **compute**, **tool calls**, **tests**, **CI**, **slop** and **backlog**. Run all of them, or only the ones the user names (`hygiene ci tests`).

You orchestrate. Delegate the reading and the building the way the user's instructions say to, and give each delegate the absolute path of this file, the name of its pass, and "Rules for every pass".

## Rules for every pass

- **Measure first.** A finding without a number is a guess. Take the baseline before changing anything, then repeat the same command afterwards on the same machine, with nothing else heavy running.
- **Disprove every finding.** Give each one to a second agent whose job is to prove it wrong. Hand over the claim and the code, and keep the finder's reasoning out of it. Build only what survives; most ideas should die here.
- **One PR per win.** Each gets its own agent and worktree, goes out through [pr-file](../pr-file/SKILL.md), and is watched with [babysit](../babysit/SKILL.md). The body opens with:

  ```markdown
  **<LABEL>**
  Improvement: 2m31s → 1m54s (25% less)
  Over 30 days: 852 h → 640 h, about $85 saved
  Risk: <low|standard|high>, <why, in one clause>
  ```

  Work out the 30-day line from how often the thing really ran in the last 30 days. Leave the money out when nobody pays for it.
- **Merge** only what the user's instructions let you merge. High-risk PRs always wait for the user.
- **Fit the machine.** Check free memory, load and disk before each wave, and size the wave to them, with 30 read-only agents as the ceiling. Run one heavy command (build, full test suite, benchmark) at a time, because two at once slow the machine and spoil both measurements.
- **Match the model to the job.** Cheap models read and sort. The strongest one verifies and builds.

## Order

1. Run **history** yourself. Every other pass reads what it protects.
2. Audit in parallel, read-only: **compute**, **tool calls**, **slop**, **backlog**.
3. Send the user the slop report and the backlog totals as soon as each is ready. Both need a go. Carry on with step 4 while you wait.
4. Build in sequence: **compute**, **tool calls**, **tests**, **CI**. They edit the same scripts and workflows, and each one changes the next one's baseline.
5. On the user's go, delete the approved slop and close the approved items.
6. **Report**: one table of every PR, high win and low risk first, with its before and after numbers and state. Then what you ruled out, one line each, and what waits on the user.

## Passes

### History

Every coding agent on every machine the user works on keeps its history for at least 180 days.

1. List the machines: this one, the environments linked in T3 Code, and the hosts in `~/.ssh/config` that the user works on. Name any you cannot reach.
2. On each, find the installed agents and their retention setting. Look up the current docs for each agent, because these settings move between releases. Known starting points:
   - Claude Code: `cleanupPeriodDays` in `~/.claude/settings.json`. Unset, it deletes transcripts after 30 days.
   - Codex: `[history]` in `~/.codex/config.toml`, where `persistence` must not be `none`. Transcripts sit in `~/.codex/sessions` and `archived_sessions`.
   - Gemini CLI: `general.sessionRetention` in `~/.gemini/settings.json`.
3. Raise anything shorter than 180 days, and keep any longer value. Look for cron jobs, timers and cleanup scripts that delete transcripts too.

Done when every agent on every reachable machine has a row: setting, old value, new value, oldest transcript, size on disk. Say so when a disk cannot hold 180 days at the current growth.

### Compute

Find where agents were held up by CPU, memory, disk or too few machines, and make the repo and the workflow need less.

1. Run `<this skill's directory>/scripts/tool-calls.py <repo>` for the commands that cost the most waiting time (`--days`, `--calls PATTERN`, `--help`). The tool-calls pass uses the same output, so run it once for both.
2. Search the transcripts for starvation: `exit code 137`, `out of memory`, `heap`, `ENOSPC`, `timed out`, lock waits, retries with fewer workers, and several agents running the same build at once.
3. Look for work nobody needed: full suites run for a one-file change, caches missing or missed between worktrees, one install per worktree, watchers and dev servers left running, too many workers per process.

Label: `COMPUTE WINS`. Done when every command in the top 20 by total time has a fix, or a reason it stays.

### Tool calls

Find what agents wait on, and make it 10x faster.

1. From the same output, report the total hours spent waiting and the share of the ten slowest commands.
2. Open the slowest calls with `--calls` and read the transcript around them. Separate slow tools from slow habits: a command that is slow every time needs fixing, and a fast one run forty times needs a better instruction or one script.
3. For each, ask what 10x would take: a cache, a narrower default scope, a long-lived process, a script that replaces six calls, output short enough to skip the second look.

Label: `TOOL CALL WINS`. Done when the ten slowest commands each have a fix or a reason they stay.

### Tests

Purge the tests that prove nothing, and make the rest fast and stable. Follow [prune-tests](../prune-tests/SKILL.md) for the judging, with this around it:

1. **Baseline**: total test time, CI wall time, and how often CI failed on unchanged code. Run the full suite 10 times to catch the flaky ones.
2. **Find the good tests.** Go through the last 30 days of failed CI runs and of local failures in the agent history. A test that failed on a real mistake which was then fixed is a **good test**, and it stays.
3. **Judge the rest** with a swarm of small, cheap agents: keep, trim or delete, with a reason each.
4. **Check CI wall time.** If it did not drop, find what holds it up and fix that too.

Done when one PR carries the whole purge, with the before and after numbers and the list of good tests.

### CI

Make CI at least 2x faster. Aim for 4x.

1. Time every job and step over the last 30 days of runs. Find the critical path: the chain of jobs that sets the wall time.
2. Shorten that path: split and parallelise jobs, skip those the changed files cannot affect, cache dependencies and build output, build once and share the result, cancel superseded runs. [T3 Code's workflows](https://github.com/pingdotgg/t3code/tree/main/.github) are a good example of skipping and sharing.
3. On stock GitHub runners, compare faster ones such as Blacksmith and Depot on this repo's own minutes and current prices. Recommend one with numbers; signing up is the user's call.

Every check that guards a merge today still guards it afterwards. Label: `CI Win`. `pr-file` rates every CI change high risk, so these PRs wait. When several safe ones pile up, ask the user once whether you may merge those yourself. Done when the critical path has no step left worth cutting.

### Slop

Find the junk that agents leave in a codebase. This pass reports and changes nothing until the user approves.

1. **Catalog.** Search the web for real examples and write down the kinds: tests that cannot fail, wrappers that do nothing, comments that repeat the code, "legacy" support nobody needs, handling for cases that cannot happen, the same logic written three times.
2. **Read** every source and test file in full against the catalog. Split the file list between agents and tick each file off.
3. **Defend.** The second agent tries to prove the code is needed. Imports are only one kind of caller: check config, entry points, build scripts, dynamic loading, and whatever other people install or fork.
4. **Merge duplicates**, so each line counts once.

Done when every file is ticked off and the report gives, per kind: where it is, how many lines can go, how risky removal is, and any real bugs found on the way. After approval, delete it in one PR per kind.

### Backlog

Close as many open issues and PRs as possible without losing anything that matters. Code is cheap and reopening is free, so lean toward closing.

1. **Pull it once.** `<this skill's directory>/../subtext/scripts/corpus.sh [owner/repo] [out-dir]` saves every issue and PR to JSON, up to 1,000 of each; raise its limit for a bigger repo. Reviewers read those files, which spares the GitHub rate limit.
2. **Set aside** anything a maintainer touched in the last 7 days.
3. **Review every other open item.** Read it whole, then check it against the current code, recent commits and closed items. Close it when it is fixed, a duplicate, stale, out of scope, or too small to matter.
4. **Show the user before closing anything**: the totals per reason, 20 examples including the ones you are least sure about, and 3 sample comments. Wait for the go.
5. **Close.** Recheck each item for new activity right before closing it. Comment through [gh-comment](../gh-comment/SKILL.md) with a short reason, and say it was an automated pass and that you will reopen it if you got it wrong. Write one at a time and stay under 80 writes a minute and 500 an hour, where GitHub starts blocking; a comment plus a close is two.

Done when every open item has a verdict, and the user has a list of the open items to look at first.
