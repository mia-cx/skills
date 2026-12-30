---
name: prune-tests
description: Sweep a test suite and delete the tests that prove nothing.
disable-model-invocation: true
---

# Prune tests

Read [testing](../testing/SKILL.md) first. Its bar decides which tests stay; this skill applies that bar to a suite that already exists.

1. **Scope.** Prune the paths the user names, or the whole suite if they name none. Run the suite once and note its runtime and which tests already fail, so a failure after pruning is never blamed on a deletion. For the whole suite, run it 10 times to catch the flaky tests, and note CI wall time and how often CI failed on unchanged code.
2. **Find the good tests.** For the whole suite, go through the last 30 days of failed CI runs and of failed local runs in the agent history (`<this skill's directory>/../hygiene/scripts/tool-calls.py <repo> --calls <test command>` lists those). A test that failed on a real mistake which was then fixed is a **good test**, and it stays.
3. **Judge.** Read every other test in scope and write its "Proves" line. Keep it, trim it or delete it. A test goes when it has no line, or when it fails the bar in testing:
   - it breaks when the code changes but the behaviour doesn't, such as a renamed private helper or a reworded string;
   - it asserts that a removed feature is gone;
   - it can never fail, because it computes its expected value the way the code does or asserts only on its own mocks;
   - it re-proves what the type checker or a library's own suite already proves.
4. **Keep the proof.** When a doomed test is the only proof of behaviour a caller relies on, rewrite it at the public interface instead of deleting it.
5. **Delete.** Remove the tests, and any helpers, fixtures and mocks only they used. Run the suite: everything that passed before still passes.
6. **Commit.** Commit the deletions with a body that lists each removed test and the reason it failed the bar, one line each.

Flaky tests that stay are fixed at the cause, per "Keeping the suite honest" in testing.

Report the tests removed, the good tests, the tests rewritten with their new "Proves" lines, and the suite's runtime before and after.
