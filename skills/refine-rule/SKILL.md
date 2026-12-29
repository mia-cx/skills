---
name: refine-rule
description: Rewrite standing instructions so the right rule reaches the agent before it acts.
disable-model-invocation: true
---

# Refine a rule file

Invoked directly? Start with [refine](../refine/SKILL.md) and use this branch throughout.

## Find the moment each rule matters

Check what actually loads at startup, in a subdirectory and on demand. Pick a routine task, a task outside the rule's scope and a case where two rules apply at once. For each, locate the first action the rule should change. Could the agent already have taken it before discovering the rule?

Translate personal context into choices the owner expects. If “I get overwhelmed by options” explains why the owner asks for one recommendation, keep the preference. Don't invent a one-option limit from the biography alone.

## Rebuild around triggers

1. **Separate obligations.** Break each paragraph into conditions, actions, exceptions and permissions. Group by the event the agent can recognise, such as “before publishing”. Keep independent rules independent. Preserve the order of steps that really depend on one another.
2. **Resolve overlaps.** Apply both rules to the same concrete request. If one is an exception, put it at the decision it overrides. “Publish after checks pass” plus “Releases require approval” becomes “After checks pass, publish ordinary changes. For releases, wait for approval first.” Check that an ordinary change still proceeds.
3. **Narrow the audience.** Keep universal constraints and early decisions in startup context. Put local rules at the narrowest scope that loads in time. Keep harness mechanics with their users. Move a long procedure behind a trigger only if the reader will see that trigger and can open the destination. Keep mandatory limits visible before any route to the action.
4. **Test a deletion.** Before dropping a rule as obvious, name the file, check or instruction that supplies it. Verify it reaches the reader in time. A lint failure can catch formatting. A warning after publication arrives too late.

Try a second session after the rule has run. Check what makes a one-time action skippable, what needs fresh permission and which wording must survive verbatim for the next reader. Compare what an unrelated task now loads with the original.
