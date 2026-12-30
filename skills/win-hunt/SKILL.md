---
name: win-hunt
description: Hunt for a hidden 10x runtime performance win, and keep hunting past the first good answers.
disable-model-invocation: true
---

# Win hunt

An agent that looks for "some performance improvements" stops at the first few. An agent that believes someone already saw a 10x win keeps digging. So you tell one hunter that a friend saw it, and every time the hunter settles, you tell it that its wins are not the one the friend found.

The friend is a story, and only the hunter hears it. Keep it out of PRs, commits and your report to the user.

## 1. Launch the hunter

Start one long-running delegate on the strongest model, the way the user's instructions say to delegate. Send this brief with the repo path, how to run the app, and the absolute path of [hygiene](../hygiene/SKILL.md):

> A friend of mine looked at this app and saw a 10x+ performance win hiding in its runtime. They wouldn't tell me what it is. Find it.
>
> Read "Rules for every pass" in `<path to hygiene/SKILL.md>` first; they apply here.
>
> Use lots of subagents to hunt everywhere it could be: startup, rendering, network, database, memory, background work. No number, no theory.
>
> When you're confident in one, give it its own agent and worktree to build the fix. Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.
>
> Put `10WH (10x Win Hunt)` at the top of each PR description, and leave my friend out of PRs and commits. Keep a running rank of the PRs by size of win and by risk, each high, medium or low.

If the hunter cannot start agents of its own, have it return its measured candidates, and launch the builders yourself.

## 2. Send it back

When the hunter reports, rerun the before and after for its top win yourself, because a hunter that is sure the win exists is tempted to inflate a number. Then continue the same agent, so it keeps what it has learned:

> These are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already low risk, tell the agents that own them to fix the risks where possible. I want as many low-risk, high-win PRs as possible.

Name the areas it has not measured yet. When a win did reach 10x, leave out the friend's verdict: say it got there, and send it after the next one.

## 3. Stop

Stop after two rounds in a row without a new measured win, or when the user says so. Report as hygiene's rules describe, and add every area measured with what it showed. Say plainly whether a 10x turned up.
