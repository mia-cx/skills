---
name: agent-copy
description: 'Use when writing text another agent will follow: a skill, rule or memory file, plan, or subagent prompt.'
---

# Write for the agent doing the work

How to write instructions for agents. To rework an existing document, use [refine](../refine/SKILL.md), which applies this one.

Start with a request the reader might actually receive. Apply [reader-context](../reader-context/SKILL.md) from the moment the reader must act. A subagent may have only its brief. A skill may run after a dozen other instructions. What can this reader already see, and what choice is still open?

## Give each sentence a job

Hide the sentence. Finish “Without this, given [input], the agent would [action] instead of [intended action].” Keep facts, examples and reasons that change a choice or let the agent recognise success. Delete sentences where both outcomes are the same. A rule that matters only once, just before an irreversible action, can earn its place.

- Name the evidence and the action together. “Check for duplicates” leaves two reasonable outcomes. “If two rows share an invoice ID, report both row numbers and leave the file unchanged” decides one. Use the actual owner's policy.
- Keep a reason when it lets the reader handle a new case. “Match on invoice ID because different customers can share a name” also settles what to do with two identical names.
- Use familiar terms where they carry the whole meaning. “Quote verbatim” settles wording. “Review thoroughly” leaves the extent of the review open. Name the set to cover and how to tell when it's exhausted.
- State the useful next move. Keep explicit prohibitions where they bound authority, with the permitted way forward. Keep exact strings where another tool or reader matches them.
- Describe the work, not a character. “You are a senior reviewer” hides the procedure. Write what that reviewer checks, in what order, and what would make them say no.
- State what applies now, with no reference to earlier drafts or to the conversation that produced the text.

## Choose when to spend context

Follow a common request and a rare one. For each, count what the agent actually reads, including descriptions, mandatory links and tool output. An unconditional “read these five files” still costs five files. Moving text under a heading frees no context.

| When the reader needs it | Where it goes |
| --- | --- |
| Before choosing a task or tool | A short trigger in material already visible there. If only a person can choose, make the choice clear to them. |
| On every run | In the body, in execution order. Keep a condition, its exceptions and the action together. Independent rules can stay a list. |
| Only on one path | At the fork. Link longer details with **when to read, what to get, where to resume**. Keep the fork itself visible. |
| Repeated mechanical work | A tested script for work agents keep rebuilding, such as a converter or validator. State inputs, result and failure handling. Keep judgement in the text. |
| Already supplied before the choice | Omit it. A fact buried in a config the reader never opens still needs a route to it. |

Keep one authoritative account of each decision. Point to a changing source with the lookup that answers the question. If the reader can't reach it in time, include the minimum they need here. If only one file can travel, keep required templates intact after the procedure and name when to use them.

Read the draft with the request and only the context that will travel with it. At each fork, change one input. If you still can't tell which action to take, supply the missing distinction. If you can, stop explaining.
