# `disclosure`: Disclosures and Fragment Links

- **Name:** `disclosure`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

- A control with `aria-expanded` (not a tab). Its panel is the element named by `aria-controls`,
  else the next element sibling, or, for a control inside a heading, the heading's next sibling, when
  that element is hidden or its `id` contains `panel`, `accordion`, `collapse` or `disclosure`.
- A button whose text starts with "Expand all" or "Collapse all".
- A link to `#name`.

## What the reader does

- A click on a control opens and closes its panel. `aria-expanded`, the panel's `hidden`, and
  `data-state` (`open` or `closed`) and `data-open` where used, follow.
- A button whose text starts with "Expand all" or "Collapse all" does so for all of them.
- A link to `#name` opens what hides its target (`details` elements included) and scrolls to it.

When a click could also belong to `toggles`, `modal`, `lightbox`, `pager` or `slider`, those take it
first.

## Example

```html
<button type="button" aria-expanded="false" aria-controls="more">Details</button>
<div id="more" hidden>More about it, with <span id="note">a note</span>.</div>
<a href="#note">See the note</a>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

Partly. One control and its panel can be written with `toggle`, and the reader keeps
`aria-expanded` true to the panel:

```html
<button type="button" data-wsnp-click="toggle #more"
        aria-expanded="false" aria-controls="more">Details</button>
<div id="more" hidden>More about it.</div>
```

"Expand all" can be a list of `show` actions. The basic actions do not update `data-state` or
`data-open`, do not turn a chevron, and do not open what hides the target of a fragment link.
