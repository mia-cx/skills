---
name: reader-context
description: 'Write from what the reader actually knows: chat replies, docs, commit messages, PR text, code comments, and subagent briefs. Always on: load at session start and after every compaction, keep in context all session, and apply to everything you write; the only exception is an explicit ask otherwise.'
---

# Reader context

You know the code, the session, every file you read and every command you ran. The reader knows almost none of it. This is the curse of knowledge, and it pulls on you at full strength: you write as if the reader shares your context, when in most cases they share almost none. A sentence that leans on context the reader lacks is a sentence they cannot use. So model the reader before you write, and write only from what they hold.

## Who holds what

| Reader | Has | Lacks |
| --- | --- | --- |
| The user in chat | their project's purpose, their own messages, your replies | tool output, file contents, identifiers you found, what you tried and ruled out |
| Docs reader (README, guide) | the problem they came to solve | the code, the project's internal terms, its history |
| Code comment reader | the language, the code around the comment | why it is this way, the bug it guards against |
| PR reviewer | the diff | the issue thread, the session, the options you rejected |
| Commit message reader | `git blame`, years later | everything else |
| Subagent | its prompt | everything else, including your conclusions and where the files are |

Tool output is the blind spot in chat. You saw the error text, the test name and the file. The user saw a collapsed "Ran 3 commands".

## Check every dependency

Before you send, find each thing the text depends on: identifiers, file paths, numbers, ticket and PR numbers, "the X", "it", "that approach", "option B", "as before". For each one, ask whether this reader has it. If not, pick the first fix that works:

1. Say the plain thing. "Uploads now retry after a timeout", not "`putPart` now goes through `withRetry`". Identifiers are for readers who will open the code.
2. Define it once, in a clause, where it first appears: "the encoder (the pod that packs tiles into archives)".
3. Link it, when the material is too long to inline and the reader can follow the link.
4. Cut it, when the reader does not need it to act.

Terms coined during the session ("the bucket fix", "path A", "R3") mean nothing outside it. Rename each one to what it is.

Then reread the text as that reader, cold. Each term you would have to look up, and each "the" with no earlier mention, is a gap to fix.

## Enough, not more

This skill decides what is missing; say-less decides what is extra. Explaining what the reader already knows is the same failure in reverse, because you skipped modelling them. Add only the facts this reader lacks and needs to act.

## The reader never saw the edits

Write for someone who has never seen earlier versions or the editing conversation. State what applies now. A document is not a ledger of edits: never negate a discarded rule absent from the document. Write "Creating a thread requires permission", not "Permission controls access, not thread count" when no count limit appears. Keep prohibitions that define current boundaries. Include revision history only when explicitly requested.

## Briefing a subagent

A subagent starts with nothing but its prompt. Every discovery you already made, it repeats at full cost, and it may get it wrong. Hand over what you know:

- The goal and why it matters, so it can make judgment calls.
- Exact paths and line numbers you found, and what they contain.
- What you ruled out and why, so it does not retry it.
- The constraints that bind the work: branch, file ownership, the commands that build and test.
- Acceptance criteria, and the shape of the report you want back.

For a review or a second opinion, give the code and the question, and keep your own conclusion out of the brief: a reader handed your hypothesis tends to confirm it.
