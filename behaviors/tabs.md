# `tabs`: Tabs

- **Name:** `tabs`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

Elements with `role="tab"` whose `aria-controls` names an element, the tab's panel, by `id`. The
tabs of one set are those of the same element with `role="tablist"` (or, without one, of the same
parent).

## What the reader does

A click on a tab selects it among the tabs of its `tablist` (or of its parent). Each tab gets
`aria-selected` `"true"` or `"false"` and `tabindex` 0 or -1; each tab's panel gets `hidden` when its
tab is not the selected one; `data-state` (`active` or `inactive`) is updated on those that have it,
and `data-selected` on the tabs when the page uses it.

When a click could also belong to `toggles`, `modal`, `lightbox`, `pager` or `slider`, those take it
first.

## Example

```html
<div role="tablist">
  <button role="tab" aria-selected="true" aria-controls="one">One</button>
  <button role="tab" aria-selected="false" aria-controls="two">Two</button>
</div>
<div role="tabpanel" id="one">First panel</div>
<div role="tabpanel" id="two" hidden>Second panel</div>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

Partly. Showing one panel and hiding the others can be written with `show` and `hide`:

```html
<button type="button" data-wsnp-click="show #one; hide #two">One</button>
<button type="button" data-wsnp-click="show #two; hide #one">Two</button>
```

The basic actions set none of `aria-selected`, `tabindex`, `data-state` or `data-selected`, and they
cannot give the selected tab its look: `toggle-class` turns a class over, it does not set it. A page
can get the look and the attributes by swapping the whole row of tabs for a recorded copy of it with
that tab selected.
