# `lightbox`: Lightbox Galleries

- **Name:** `lightbox`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

An `a` element with `data-snap-lightbox`, whose `href` is the large picture. Links with the same
value make one gallery. The caption is `data-caption`, else `title`, else the `alt` of its picture.

## What the reader does

A click on such a link shows the picture of its `href` over the page, with its caption, and with
Close, Previous and Next among the links with the same value (Escape and the arrow keys too).

This behaviour takes a click before `disclosure` and `tabs`, when the click could belong to them
too.

## Example

```html
<a href="assets/images/large-1.png" data-snap-lightbox="g1" data-caption="One">
  <img src="assets/images/small-1.png" alt="One"></a>
<a href="assets/images/large-2.png" data-snap-lightbox="g1" data-caption="Two">
  <img src="assets/images/small-2.png" alt="Two"></a>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

Partly. A writer can put the overlay in the page, hidden, with one item for each picture, open it
with `show` and `hide` from each thumbnail, step with `next` and `previous` and close it with `hide`.
The captions are written into the items. A `data-wsnp-key` attribute on `body` can bind Escape to `hide` and the arrow keys to `previous` and
`next`. There is no handling of focus: the basic actions do not move it into the overlay or back.
