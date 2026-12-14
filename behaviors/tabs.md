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

Yes for the tabs and their panels, but for `data-state` on a panel. `swap` puts in a recorded copy of
the row of tabs with one of them selected, which carries `aria-selected` and whatever else the
behaviour would set on the tabs, and `show` and `hide` do the panels:

```html
<div id="row" role="tablist">
  <button type="button" role="tab" id="tab-one" aria-selected="true" aria-controls="one"
          data-wsnp-click="swap #row #row-one; show #one; hide #two">One</button>
  <button type="button" role="tab" id="tab-two" aria-selected="false" aria-controls="two"
          data-wsnp-click="swap #row #row-two; show #two; hide #one">Two</button>
</div>
<div role="tabpanel" id="one">First panel</div>
<div role="tabpanel" id="two" hidden>Second panel</div>
<template id="row-one">
  <button type="button" role="tab" id="tab-one" aria-selected="true" aria-controls="one"
          data-wsnp-click="swap #row #row-one; show #one; hide #two">One</button>
  <button type="button" role="tab" id="tab-two" aria-selected="false" aria-controls="two"
          data-wsnp-click="swap #row #row-two; show #two; hide #one">Two</button>
</template>
<template id="row-two">
  <button type="button" role="tab" id="tab-one" aria-selected="false" aria-controls="one"
          data-wsnp-click="swap #row #row-one; show #one; hide #two">One</button>
  <button type="button" role="tab" id="tab-two" aria-selected="true" aria-controls="two"
          data-wsnp-click="swap #row #row-two; show #two; hide #one">Two</button>
</template>
```

`add-class` and `remove-class` alone give the look of the selected tab, not `aria-selected`: no action
sets an attribute, so a screen reader is not told which tab is selected. That will do for plain
buttons, which promise no such thing:

```html
<button type="button" id="b-one" class="active"
        data-wsnp-click="add-class active #b-one; remove-class active #b-two; show #one; hide #two">One</button>
<button type="button" id="b-two"
        data-wsnp-click="add-class active #b-two; remove-class active #b-one; show #two; hide #one">Two</button>
<div id="one">First panel</div>
<div id="two" hidden>Second panel</div>
```
