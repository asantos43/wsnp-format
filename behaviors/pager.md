# `pager`: Carousels With One Item in the Page

- **Name:** `pager`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

The region has `data-snap-pager` with an identifier; `snap-pagers` maps it to
`{ "pages": [recorded HTML, one for each item], "start": the position of the item shown }`. An array
in place of the object (older files) is `pages`, with `start` 0. The arrows are elements inside the
region whose `aria-label` means next or previous.

## What the reader does

A click, inside the region, on an element whose `aria-label` means next or previous replaces the
region's content with the following or preceding item, stopping at the ends. Labels are compared in
lower case, without accents (NFD, combining marks removed) and with single spaces, with these
expressions:

```javascript
NEXT = /^(?:(?:next|proxim[oa]|seguinte|siguiente)(?: (?:item|slide|image|photo|picture|card|imagem|foto|cartao|elemento|diapositiva|imagen|tarjeta))?|(?:item|slide|imagem|foto|cartao|elemento|diapositiva|imagen|tarjeta) (?:seguinte|siguiente|proxim[oa]))$/

PREVIOUS = /^(?:(?:previous|prev|anterior)(?: (?:item|slide|image|photo|picture|card|imagem|foto|cartao|elemento|diapositiva|imagen|tarjeta))?|(?:item|slide|imagem|foto|cartao|elemento|diapositiva|imagen|tarjeta) anterior)$/
```

This behaviour takes a click before `disclosure` and `tabs`, when the click could belong to them
too.

## Example

```html
<div data-snap-pager="p1">
  <p>First item</p>
  <button type="button" aria-label="Previous">&lt;</button>
  <button type="button" aria-label="Next">&gt;</button>
</div>
<script type="application/json" id="snap-pagers">
{ "p1": { "start": 0, "pages": [
  "<p>First item</p><button type=\"button\" aria-label=\"Previous\">&lt;</button><button type=\"button\" aria-label=\"Next\">&gt;</button>",
  "<p>Second item</p><button type=\"button\" aria-label=\"Previous\">&lt;</button><button type=\"button\" aria-label=\"Next\">&gt;</button>"
] } }
</script>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

Yes for what it does, not for its markup: a writer that puts every item in the page, as the
children of one element, gets stepping that stops at the ends with `next` and `previous`:

```html
<button type="button" data-wsnp-click="previous #items">&lt;</button>
<button type="button" data-wsnp-click="next #items">&gt;</button>
<div id="items">
  <p>First item</p>
  <p hidden>Second item</p>
</div>
```
