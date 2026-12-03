---
name: file-issue
description: Use whenever the user describes an issue or bug, or asks to file an issue.
---

# File issue

Track every problem the user describes as one complete, actionable GitHub issue. Research first and
file once, because a new issue starts automated reviewers such as Pullfrog: a thin issue followed by
edits pays them to work on guesses.

## Workflow

### 1. Find an existing issue

```bash
gh issue list --state all --search "<key terms>"
```

An open issue that covers the problem is the issue. Comment on it only when your research changes
what it says, then go to step 4.

### 2. Research until it is actionable

Reproduce the problem or trace it through the code. Done when a fresh agent could start the fix from
the issue alone:

- What happens versus what should happen, in the user's terms.
- Where: files and functions as `path:line`, plus the steps or input that trigger it.
- Why: the root cause with its evidence, or the leading hypothesis marked as one.
- The fix direction, and acceptance criteria a reviewer can check.

### 3. File it

- Title: the problem in plain words.
- Body: start with the attribution note from
  [gh-comment](../gh-comment/SKILL.md), then use the repo's issue template sections
  (`.github/ISSUE_TEMPLATE/`) as headings. Without a template: Problem, Cause, Fix, Acceptance
  criteria. Pass it with `--body-file`.
- Labels, milestone and project: the ones sibling issues use, including a model label when the repo
  has one.

### 4. Hand off

When the fix follows right away, continue with [address-issue](../address-issue/SKILL.md) on this
issue; it carries the work through to the PR. Otherwise report the issue URL.
