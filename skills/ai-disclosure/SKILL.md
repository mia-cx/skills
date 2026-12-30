---
name: ai-disclosure
description: Add the 0rwx badge and AI disclosure to a repo that doesn't have them yet.
disable-model-invocation: true
---

# AI disclosure

Every PR and project carries a [0rwx](https://0rwx.com) level. It measures how much of the work the user can still read, not which tool made it:

- `AI:0` hand made: AI never touched the work.
- `AI:R` AI inspired: AI read and advised; the user wrote it.
- `AI:W` AI collaboration: AI wrote it; the user read it.
- `AI:X` AI made: AI wrote it and the user did not read it.

PRs get theirs as a label, through [pr-file](../pr-file/SKILL.md). Projects are `AI:W`: the user reviews everything eventually, uses their own software, and releases only once it works as intended. Use another level only when the user says so, and swap the `W` in both blocks below.

Set up only the repo you are working in:

1. **README.** Put the badge directly under the title, if it is missing:

   ```html
   <a href="https://0rwx.com">
     <picture>
       <source media="(prefers-color-scheme: dark)" srcset="https://0rwx.com/static/AI-W-dark.svg">
       <img alt="AI:W" src="https://0rwx.com/static/AI-W-light.svg" height="48">
     </picture>
   </a>
   ```

2. **CONTRIBUTING.md.** Add this section if it is missing, creating the file if needed:

   ```md
   ## AI disclosure

   This project is [0rwx](https://0rwx.com) `AI:W`: AI writes most of the code, and every release is reviewed in use and at the architecture level before it ships. Each PR carries its own level, `AI:0`, `AI:R`, `AI:W` or `AI:X`. State yours in your PR description.

   The label is here for transparency with users, not to judge contributions. If your code is good and does its job well, use as much AI as you like. A good product is the goal.
   ```

3. **AGENTS.md.** Add this line, creating the file if needed, so later sessions skip all of this: `The README and CONTRIBUTING.md carry the 0rwx AI:W disclosure.`
4. Commit the three together.
