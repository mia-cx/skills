---
name: ui-copy
description: Use when the user asks to write or fix text the interface shows, such as labels, button names, headings, error messages, empty states, confirmations, placeholders, tooltips, or marketing page copy. Stage 3 of ui-design.
---

# UI copy

Write only what is needed. Every string the interface shows is a design decision, and the response skills apply to it.

## Show, don't tell

Keep UI prose to controls, results, and requested copy. Add supplementary information, notices, warnings, caveats, or callouts only when the user explicitly asks; the user decides what warrants attention. For example, omit "16.6 d of data" beside a completion estimate unless requested.

Convey through a visual example what a visual example can convey. Prefer a working product interaction. Delete text that repeats what is already visible.

Never add eyebrows or subheadings. No decorative preheading labels, kickers, overlines, or section numbers above headings, and no taglines or subtitle lines under them. This holds for anything rendered, video frames and motion graphics included: a heading stands alone.

Keep necessary labels, prices, terms, instructions, accessible alternatives, and error recovery. A missing label is not brevity. A sentence earns its place when removing it makes an action or decision harder.

Every displayed field must have a purpose in this product; incidental metadata is not decoration.

## Name actions

Write from the user's side of the screen: name what people control ("notifications", not "webhook config"), in their words rather than the schema's ("Save 3 contacts", not "Save 3 contacts as known people" from a `relation: known` field). A control says what happens ("Save changes", not "Submit") and keeps its name through the workflow ("Publish" becomes "Published"). A disabled control keeps its action name ("Import", not "Select items to import").

Use plain verbs for what the product does: "Assign bugs, track progress, and ship updates." Hype verbs (elevate, supercharge, unleash, empower, seamless) and "not just X, it's Y" formulas fill space where the writer did not know what the screen does.

Confirmations name their consequence, so the dialog is answerable without reading its body: "Delete this project?" offers "Delete project" and "Cancel", never "Yes", "No", or "OK". Links name their destination ("Read the billing docs", not "Learn more"). Toggles are labelled for the ON state ("Send read receipts"). One capitalization policy per element type; sentence case is the default.

Error messages identify the problem and the recovery. Empty states offer the first action.

Ship whole templated strings with real pluralization. Word order and plural forms differ per language, so a sentence assembled from fragments around a variable breaks in translation.

## Keep it out of the UI

Copy speaks about the user's task. The stack, the architecture, the brief, and the instructions given to the builder stay out: "Built with Hugo", "Processed locally in your browser" on an internal tool, a client's campaign line as a heading. Implementation commentary, founder research, and design rationale live in `DESIGN.md` and the README, never in customer-facing UI.

The stage is done when every visible string has been re-read as rendered, and each one enables an action, names a result, or supplies explicitly requested copy.
