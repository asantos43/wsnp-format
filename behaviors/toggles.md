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
- `tab`, `pill`, `list`: gives `active` to the toggle among those of its `.nav`, `.list-group` or
  `tablist`, and `active` and `show` to its pane among its siblings.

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

Partly. A collapse or a dropdown menu that the page's styles open with a class can be written with
`toggle-class`:

```html
<button type="button" data-wsnp-click="toggle-class show #more">Details</button>
<div id="more" class="collapse">More about it.</div>
```

It does not set `aria-expanded` or `collapsed`, and a dropdown is not closed by a press outside or by
Escape. Accordions and tabs, pills and lists cannot be written: they need a class to move from one
element to another, which turning a class over does not do.
