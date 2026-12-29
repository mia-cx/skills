---
name: root-domain
description: Serve a Cloudflare Worker on a root domain, with www redirecting to it.
disable-model-invocation: true
---

# Root domain

A Worker on a root domain (`example.com`) also serves `www.example.com`, and the Worker itself redirects `www` to the root. Do it in the Worker, not in a Cloudflare dashboard redirect rule.

1. In the wrangler config, add both hostnames as custom domains: `{ "pattern": "www.example.com", "custom_domain": true }` beside the root one.
2. If the Worker has static assets, set `assets.run_worker_first` to `true`. Otherwise matching files are served before the script runs, and asset paths never redirect.
3. Redirect at the top of the fetch entry, before any routing (SvelteKit: first in `handle` in `hooks.server.ts`), with a 301 that keeps the path and query.

Done when `curl -sI "https://www.example.com/some/path?a=1"` answers 301 with `location: https://example.com/some/path?a=1`, for a page and for a static file.
