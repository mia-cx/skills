---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Follow the `testing` skill for what to test and when to run it. Run typechecking regularly.

Once done, commit your work to the current branch.

Then use `how-to-review` to review all commits made in this session. Commit any fixes on top.
