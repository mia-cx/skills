# Interaction details

How specific controls behave when they are finished. Apply an entry when the screen already has that control. An effect is never a reason to add one.

[transitions-polish](../../transitions-polish/SKILL.md) owns duration, easing, distance, scale, blur, and stagger values: look each one up there by usage. The figures below cover only what it has no token for.

Every entry meets these rules:

- Animate `transform` and `opacity`, except where the entry names another property.
- A new input interrupts the animation at once.
- Under reduced motion, the state still changes, without the movement.
- It stays smooth at 6x CPU slowdown in DevTools, because cheap laptops run it too. If it does not, drop blur first, then the effect.

## Menus and overlays

- **Submenu:** keep it open while the pointer travels diagonally towards it (the "safe triangle"), even across sibling items. Headless menu libraries often have this built in, such as Radix, Bits UI, and Floating UI's `safePolygon`; check yours before writing it.
- **Dropdown or popover:** grow it from the control that opened it by setting `transform-origin` to that side. Take the variable name from your menu library's source, because a wrong name silently falls back to the centre. The origin itself must not transition: Tailwind's `duration-*` alone transitions every property, so add `transition-none` when a keyframe animation does the opening. Dialogs grow from their own centre.
- **Tooltip:** the first one waits out the intent delay. Its neighbours then show instantly, until the pointer has been off the group for about 300ms. Radix and Bits UI call this `skipDelayDuration`.
- **Dialog:** dim everything behind it, with a slight blur if the frame budget allows. Fade the overlay's opacity; animating the blur radius repaints the page every frame.
- **Toasts:** stack them with the newest in front and the older ones peeking out behind. Hover or focus spreads the stack and pauses auto-dismiss.

## Selection and navigation

- **Tabs or segmented control:** one highlight glides to the new tab, instead of one fading out while another fades in.
- **Card that opens a page:** the card itself grows into the page, and Back shrinks it into place. Use the View Transitions API with the same `view-transition-name` on both ends.
- **Carousel:** the current card is full size and its neighbours are scaled down, so the focus is clear and nothing shifts.
- **Avatar stack:** hover or focus fans it out so each person can be seen and picked. The fan overlays its surroundings and pushes nothing aside.
- **Theme switch:** where the product has one, the new theme spreads from the button. Animate `clip-path: circle()` on `::view-transition-new(root)`.

## Values and feedback

- **Number whose direction matters, such as a price, score, or live total:** roll only the digits that changed, upwards for a rise and downwards for a fall. Screen readers get the whole value, not the digits.
- **Count badge:** pulse it once when the user's own action changes it, such as adding to a cart.
- **Icon swap, such as copy to checkmark:** blur and fade one into the other inside the same box, then swap back after about 2 seconds.
- **Loading to success:** the spinner's arc closes into a circle and the checkmark draws inside it. Use one SVG and animate `stroke-dashoffset`.
- **Like, save, or follow:** change it on click and sync afterwards. If the sync fails, change it back and say so. Payments and anything else that cannot be undone wait for the server.
- **Rejected code or password:** shake the field once, when the server rejects it and never while typing. Keep the error text beside it and return focus to the field.

## Lists and gestures

- **Deleting:** choose by what can be recovered.
  - Undo is possible: delete at once and offer Undo, from every place that can delete. Ask first only when something Undo cannot bring back would go too, such as unsaved edits.
  - No undo, and the label says it all: hold to delete. The button reads "Hold to delete", fills over 2 seconds, and drains in 200ms on early release. Holding Space or Enter works too. A plain click or a screen-reader activation opens a confirmation dialog, because not everyone can hold. Under reduced motion the fill stays, since it shows progress.
  - The consequences need explaining: use a confirmation dialog, worded per [ui-copy](../../ui-copy/SKILL.md).
- **Removed row:** fade it out, then close the gap by moving the rows below, and whatever follows the list, with `transform`. In a grid, an item that wraps to another line fades in at its new place instead of flying across its neighbours. Move focus to the same control of the next row before the removal, because a dialog sends lost focus to its first button. Saving during the fade must save without the row.
- **Dragged row:** scale it to about 1.02, or tilt it slightly, and give it a shadow while held, so it reads as lifted. Give keyboard users another way to reorder.
- **Swipe actions:** touch lists can hide archive and delete behind a swipe, as a shortcut. The same actions stay reachable from a visible control.
- **End of a drag:** a surface you drag with your own pointer code, such as a sheet or slider, resists past its limit and springs back. Leave native scrolling to the platform.
- **List entrance:** on a screen people open rarely, stagger the items the first time the list appears. A screen they open every day shows its list at once, and so do refreshing, filtering, and paging.

## Marketing pages only

- **Text decode:** scrambled letters lock into words, on one headline per page and within about a second. Reserve the final width, and keep the real text available to screen readers throughout.
