# Open questions

- **Should `review-relay` and `review-council` switch to Opus 5.6 and GPT-6.3 Astra?** Their model tables still list Opus 5.5 and GPT-6.2 Sol, which `AGENTS.md` says never to run. `autopilot` reviews through `review-relay`, so every `/hygiene` PR is affected. Options: switch both skills, or keep the older models for reviews only.
