---
name: cut-costs
description: Find everything in a codebase that costs money or makes users wait, then ship the fixes one small PR at a time.
disable-model-invocation: true
---

# Cut costs

Dig through the codebase for everything that costs the user money or makes their users wait, and ship what holds up.

## 1. Get the numbers

Check the providers and their bills: hosting, database, storage, bandwidth, logs, AI models, third-party APIs. Use the CLIs and dashboards you already have access to. When a bill or a usage figure is out of reach, ask for it right away and carry on with the rest.

Done when each service has a monthly cost and what drives it, or an open question to the user.

## 2. Find the waste

Look for:

- repeated database trips, and queries that fetch more than they use
- missing caches
- huge payloads
- noisy logs
- jobs that run when nobody needs them

Follow the money: start with the service that costs the most and the request that runs the most. Give every idea an estimate in money per month or time per request, from real usage.

## 3. Try to kill each idea

Before any work starts, give each idea to a separate agent whose job is to prove it wrong: the path is rarely hit, the cache would serve stale data, the saving is smaller than claimed, something else depends on it. Build only the survivors.

## 4. Ship

- One small PR per win, each with its own agent and worktree, filed with [pr-file](../pr-file/SKILL.md), with before and after numbers.
- Each PR is watched with [babysit](../babysit/SKILL.md) until CI is green and the review comments are handled.
- Merge the easy wins with no downside yourself, through [pr-merge](../pr-merge/SKILL.md). Running this skill is the permission for those.
- Anything that touches billing, auth, migrations or deleting data waits for the user, and so does every change on the provider's side, such as a plan, a limit or a setting.

## 5. Go again

When you run out of ideas, ask a fresh agent "how else can we trim <the biggest remaining cost>?", with the list of what was already tried. Database trips are a good first question. Stop when two rounds in a row find nothing worth shipping.

Report the monthly cost and the slowest requests before and after, the merged PRs, the PRs waiting for the user, and the ideas that died with the reason. Mark a saving as estimated until a bill or usage graph confirms it.
