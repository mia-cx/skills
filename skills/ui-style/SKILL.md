---
name: ui-style
description: Use when the user asks to choose or change typography, color, palette, shape, spacing, depth, icons, or design tokens; add micro-interactions or make controls feel better; add or fix dark mode, themes, or contrast; extract a design system from a site; or write DESIGN.md. Stage 2 of ui-design.
---

# UI style

A recognisable visual identity grows from the product's work and its audience. This stage sets a bar, not a house style.

## Choose

Choose typography, color, density, shape, and depth together with the composition from [ui-layout](../ui-layout/SKILL.md). Record the reasoning briefly in `DESIGN.md`, then keep it consistent with the implemented result. Mark proposed choices as proposed.

There is no required palette size, typeface count, spacing ratio, or neutral-to-accent ratio. Choose type, spacing, shape, depth, and color from the design. Do not invent poetic token names or fixed scales to satisfy a checklist.

Nested rounded corners are concentric: outer radius = inner radius + the padding between them.

Derive palette and type from the product's domain. An unreasoned choice lands on the model's defaults: the indigo-violet gradient with aurora blobs, or its over-correction, cream paper with an editorial serif, a mono accent font, and terracotta or sage.

Each animation, gradient, blur, glow, and border shows state or hierarchy. Delete one; if a user loses nothing, it stays deleted.

When the screen has a menu, tooltip, dialog, toast, tabs, carousel, avatar stack, theme switch, card that opens a page, live number or count, copy, like or async button, code or password field, delete action, or a list whose rows appear, move, or swipe, read [references/interaction-details.md](references/interaction-details.md) for how each should behave.

Show a status only when it departs from the normal state: "Disconnected", "Syncing 3 items", "Error". A perpetual state such as signed-in, verified, or live shows nothing. Animate a status only while its process is in flight.

Use one consistent icon set where icons help; emoji are content, never icons or heading decoration. Controls need recognizable affordances. Static elements must not imply actions.

## Tokens and components

Tokenize repeated decisions and name tokens by their role. Extract components for coherent behavior or actual reuse.

Inspect installed components and dependencies within the authorized workspace. Reuse working behavior where appropriate. Follow an explicitly requested design system. Otherwise choose components from the product's needs; do not install a styled kit by default.

To reverse-engineer a public site's tokens into starter files, read [references/extract-design-system.md](references/extract-design-system.md).

## Color modes

Support the requested color modes. When unspecified, choose and document an appropriate appearance rather than adding an automatic theme switcher. Preserve explicit brand color pairings in every state. Resolve contrast through placement or treatment without violating those pairings.

The stage is done when `DESIGN.md` names every choice the implementation makes, every repeated value is a role-named token, each supported theme renders every state with those tokens alone, and every control listed in the interaction details follows its entry.
