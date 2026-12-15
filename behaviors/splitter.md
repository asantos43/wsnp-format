# `splitter`: Split Views

- **Name:** `splitter`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

A handle is an element with `data-resize-handle`, `data-panel-resize-handle-id`, or `role`
`separator` and `tabindex`, between two elements of a flex box.

## What the reader does

Dragging the handle, or the arrow keys (20 pixels a press), resizes the siblings before and after
it in a flex box, down to 24 pixels; `data-resize-handle-state` and `data-panel-size` follow where
present.

## Example

```html
<div style="display: flex">
  <div style="flex: 1 1 0px">Left</div>
  <div role="separator" tabindex="0" style="width: 6px"></div>
  <div style="flex: 1 1 0px">Right</div>
</div>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

No. The basic actions have no dragging and no sizes. A key or a click can show or hide a part, but nothing moves a divider.
