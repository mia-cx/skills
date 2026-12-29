---
name: test-browser
description: Open a project's own Chromium for visual checks, in the background and with Bitwarden ready.
disable-model-invocation: true
---

# Test browser

Every project has one Chromium profile, `~/.t3/chromium-profiles/<repo name>`, shared by all its sessions and worktrees. Its windows have their own colour, so the user can tell projects apart. A new profile has Bitwarden and is signed out of every site.

1. **Get the port.** Run `<this skill's directory>/scripts/open.sh <repo name>`. It makes the profile if there is none, starts the browser if it isn't running, and prints the debug port.
2. **Open your own tab** over CDP with `Target.createTarget({ url, background: true })`. Leave every tab you didn't open alone.
3. **Stay in the background.** The user is working on the same screen, so never call `Page.bringToFront` or `Target.activateTarget`. Send `Emulation.setFocusEmulationEnabled({ enabled: true })` and keep that CDP session open, or animations stop while the tab is hidden.
4. **Clean up.** Close your tabs and stop the dev servers you started. Quit the browser when no tabs of other sessions are left, and keep the profile.

Leave browsers that a service manages alone, such as T3's `chrome-headless-shell`.
