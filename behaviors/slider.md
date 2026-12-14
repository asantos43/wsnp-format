# `slider`: Sliding Carousels

- **Name:** `slider`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

All items are in the page. Marks: `data-snap-slider` (the moving strip), `data-snap-slider-prev`
and `data-snap-slider-next` (the arrows), each with the carousel's identifier;
`data-snap-slider-dot` `identifier:step`; `data-snap-part` `identifier:n` (a part whose look
changes). `snap-sliders` maps the identifier to:

- `start`: the step shown in the page.
- `attrs`: names of attributes, among `class`, `style`, `hidden`, `aria-hidden`, `aria-current`,
  `aria-selected`, `aria-disabled`, `disabled` and `tabindex`; a reader ignores any other.
- `parts`: for each step, for each part n, the values of those attributes (null: absent).
- `positions`: null, or for each step `{ "transform", "left", "top" }`: the strip's CSS transform and
  scroll position.
- `arrows`: for each step, `[previous, next]`, each null or
  `{ "cls", "disabled", "aria", "hidden" }`: the arrow's `class`, disabled state, `aria-disabled` and
  `hidden`.

## What the reader does

A click on an arrow goes one step back or on, stopping at the ends; a click on a dot goes to its
step. Going to a step gives each part the recorded values of the attributes, places the strip and
gives the arrows their recorded look.

This behaviour takes a click before `disclosure` and `tabs`, when the click could belong to them
too.

## Example

```html
<button type="button" data-snap-slider-prev="s1">&lt;</button>
<button type="button" data-snap-slider-next="s1">&gt;</button>
<div data-snap-slider="s1">
  <div data-snap-part="s1:0" class="slide active">One</div>
  <div data-snap-part="s1:1" class="slide">Two</div>
</div>
<script type="application/json" id="snap-sliders">
{ "s1": { "start": 0, "attrs": ["class"],
  "parts": [[["slide active"], ["slide"]], [["slide"], ["slide active"]]],
  "positions": null, "arrows": [[null, null], [null, null]] } }
</script>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

No, not as a sliding carousel: nothing moves the strip. One item at a time can be shown, with dots
that mark the current one:

```html
<button type="button" id="d-one" class="on"
        data-wsnp-click="show #one; hide #two; add-class on #d-one; remove-class on #d-two">1</button>
<button type="button" id="d-two"
        data-wsnp-click="show #two; hide #one; add-class on #d-two; remove-class on #d-one">2</button>
<div id="one">One</div>
<div id="two" hidden>Two</div>
```

Arrows can be written too (see [`pager`](pager.md)), but `next` and `previous` do not move the mark of
the dots.
