---
name: refine-rule
description: Rewrite standing rules so the right one reaches the agent before it acts, at the lowest cost to every other session.
disable-model-invocation: true
---

# Refine rule

The method for always-loaded files. Run it through the steps in [refine](../refine/SKILL.md); start there when this skill is invoked on its own.

Every line in an always-loaded file is paid for in every session, and competes for attention with the line that matters now. A rule earns its place by changing an action in enough sessions, or by preventing one costly mistake.

## Find the moment each rule matters

Check what really loads: at startup, in a subdirectory, on demand, and in each harness that reads the file. Pick a routine task, a task outside the rules' scope, and a case where two rules apply at once. For each, find the first action a rule should change. Could the agent already have taken it before it met the rule?

Translate personal context into the choices the owner expects. If "I get overwhelmed by options" explains why they want one recommendation, keep the preference. Don't invent a limit from the biography alone.

## Rebuild around triggers

1. **Separate the obligations.** Break each paragraph into conditions, actions, exceptions, and permissions. Group them by a moment the agent can recognise, such as "before publishing". Leave independent rules as a list. Keep an order only where one step depends on another.
2. **Resolve overlaps.** Apply both rules to the same request. Put an exception at the decision it overrides: "Publish after checks pass" plus "Releases require approval" becomes "After checks pass, publish ordinary changes. For releases, wait for approval first." Then check that an ordinary change still goes through.
3. **Move each rule to the narrowest place that still loads in time.** Rules for everyone stay in the shared file, one harness's mechanics in that harness's file, local rules in a scoped one.
   - A long procedure moves behind its trigger, if the reader will see the trigger and can open the destination.
   - A topic a skill covers keeps one pointer line, or none when the skill's description already names the moment.
   - Hard limits stay visible before any route to the action they limit.
4. **Test each deletion.** Before you drop a rule as obvious, name what supplies it: a file, a check, another instruction, or the model's own default. That source must reach the agent in time. A lint failure can catch formatting. A warning after publishing comes too late.

## Replay later sessions

Run a second session after the rule has done its work. What makes a one-time setup skippable? Which permission has expired? Which wording must survive verbatim for the next reader? Then compare what an unrelated task loads now with what it loaded before.
