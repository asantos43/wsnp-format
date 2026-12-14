# `toggles`: Bootstrap Toggles

- **Name:** `toggles`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

Elements with `data-bs-toggle` or `data-toggle`, as in Bootstrap; the target is given by
`data-bs-target`, `data-target` or `href`.

## What the reader does

- `dropdown`: toggles the class `show` on the parent and on its `.dropdown-menu`, and
  `aria-expanded`; a press outside or Escape closes it.
- `collapse`: toggles `show` on the targets, and `collapsed` and `aria-expanded` on the toggle;
  `data-bs-parent` (or `data-parent`) makes an accordion.
- `tab`, `pill`, `list`: gives `active` and `aria-selected` to the toggle among those of its `.nav`,
  `.list-group` or `tablist`, and `active` and `show` to its pane among its siblings.

This behaviour takes a click before `disclosure` and `tabs`, when the click could belong to them
too.

## Example

```html
<button type="button" data-bs-toggle="collapse" data-bs-target="#more"
        aria-expanded="false" class="collapsed">Details</button>
<div id="more" class="collapse">More about it.</div>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

Partly. The changes of class can be written: `toggle-class` for a collapse or a menu, `add-class` and
`remove-class` to move a class from one element to another, as accordions, tabs, pills and lists do.
An accordion of two:

```html
<button type="button" id="t-one" class="collapsed"
        data-wsnp-click="remove-class show #two; add-class collapsed #t-two;
                         toggle-class show #one; toggle-class collapsed #t-one">One</button>
<div id="one" class="collapse">First.</div>
<button type="button" id="t-two" class="collapsed"
        data-wsnp-click="remove-class show #one; add-class collapsed #t-one;
                         toggle-class show #two; toggle-class collapsed #t-two">Two</button>
<div id="two" class="collapse">Second.</div>
```

No action sets `aria-expanded` or `aria-selected` for a class, and a menu is not closed by a press
outside or by Escape.
