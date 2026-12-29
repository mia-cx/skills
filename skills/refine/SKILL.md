---
name: refine
description: Use when the user asks to create, edit, refine, slim, or audit a document that agents read, like a skill, a memory or rules file, or a plan.
---

# Refine

1. **Load the checks.** Read [agent-copy](../agent-copy/SKILL.md), then the branch for the target:

   | Target | Branch |
   | --- | --- |
   | `SKILL.md` (any harness) | [refine-skill](../refine-skill/SKILL.md) |
   | AGENTS.md, CLAUDE.md, Cursor rules, anything always-loaded | [refine-rule](../refine-rule/SKILL.md) |
   | Plans, PRDs, handoffs, documents another agent executes | [refine-plan](../refine-plan/SKILL.md) |
   | Anything else an agent reads | agent-copy alone |

2. **Read around the target.** Read the documents that load together with it, and search for everything that points at its name, path, or headings. Settle any contradiction you find, because an agent that meets two conflicting rules may follow either one.
3. **Audit every section** against every lever in agent-copy and every check in the branch. Delete, move, sharpen, or add per failed check. Write a new document from agent-copy first, then audit it the same way.
4. **Verify every fact.** Resolve each path and link from the document's own folder, and look up each command, flag, tool, and model name. They rot silently, because nothing typechecks prose.
5. **Read the result cold**, top to bottom, as a reader who has only this document. Fix every sentence that needs an earlier draft or the editing conversation to make sense. Keep revision history only when the user asks for it.
6. **Commit** once every section, and every pointer to the target, is accounted for.
