---
name: win-hunt
description: Hunt for a hidden 10x runtime performance win, and keep hunting past the first good answers.
disable-model-invocation: true
---

# Win hunt

An agent that looks for "some performance improvements" stops at the first few. An agent that works from the premise that a 10x win exists keeps digging. So one agent hunts on that premise, and you send it back every time it settles.

## 1. Launch the hunter

Start one long-running delegate on the strongest model, the way the user's instructions say to delegate, with this brief plus the repo path and how to run the app:

> Work from the premise that this app has a 10x+ performance win hiding in its runtime. Find it.
>
> Use lots of subagents to hunt everywhere it could be: startup, rendering, network, database, memory, background work. Measure what happens today before you propose anything. No number, no theory.
>
> When you're confident in one, give it its own agent and worktree to build the fix and measure before and after. Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.
>
> File a PR for each win with the `pr-file` skill. Open each description with "10WH (10x Win Hunt)", then the before and after numbers.
>
> Keep a running rank of the PRs by size of win and level of risk (high, medium and low for each). Fit the number of agents to the machine's free memory, and run one benchmark at a time.

If the hunter cannot start agents of its own, have it return its measured candidates, and launch the builders yourself.

## 2. Send it back

When the hunter reports, check its numbers: rerun the before and after for its top win. Then continue the same agent, so it keeps what it has learned:

> These are impressive wins, and the 10x is still out there. Keep hunting. For every PR that isn't low risk yet, tell the agent that owns it to fix the risks where possible. I want as many low-risk, high-win PRs as possible.

Name the areas it has not measured yet. When a win did reach 10x, say so and send it after the next one.

## 3. Stop

Stop after two rounds in a row without a new measured win, or when the user says so. Report the PRs in one table, high win and low risk first, with before and after numbers, and every area measured with what it showed. Say plainly whether a 10x turned up.
