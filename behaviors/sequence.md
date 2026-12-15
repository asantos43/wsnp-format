# `sequence`: Picture Sequences

- **Name:** `sequence`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

A reader of pictures with one picture per page. `snap-sequence` is one object: `pictures` (for
each page the path of its saved picture, or null), `start`, `bars` (null, or for each page the
recorded HTML of each navigation bar, or null), `jump` (null, or `{ "html" }`: the site's "go to
page" window), `states` (null, or for each page, for each control,
`[class, class of its parent, disabled, "aria-disabled", [classes of the elements inside it]]`),
`pictureStep` (-1, 0 or 1: what a click on the picture does) and `modes` (null, or for each view mode
a `[class, style]` for each element it changes). It may also have `direction`, the reading direction:
`"ltr"` (the default) or `"rtl"`. It is OPTIONAL; any other value, or none, is `"ltr"`. And it may
have `pictureSides`: `true` when on the site the side of the picture that was clicked decided which
way the page turned. It is OPTIONAL; any other value, or none, is `false`. A writer records it only
when the site did that.

Marks: `data-snap-sequence` (the picture); `data-snap-seq-page` n, from 1 (a link to page n), with
`data-snap-seq-step` `1` or `-1` when it means next or previous; `data-snap-seq-current` (the page
number); `data-snap-seq-bar` i; `data-snap-seq-control` i; `data-snap-seq-select` (a `select` of the
pages); `data-snap-seq-jump` (opens the window, which goes where `data-snap-seq-jump-host` is);
`data-snap-mode` i and `data-snap-mode-target` k.

## What the reader does

Showing a page changes the picture's `src` (none, and `data-snap-missing` set, when it could not
be saved), removes its `srcset`, puts in the page's bars and control states, and updates the number
and the list. Links, the list, the window, the picture (when `pictureStep` is not 0, or by its sides,
below) and the left and right arrow keys (outside form fields) change the page. Without recorded
`jump`, the window is a plain one with a number field.

The arrow keys follow `direction`. With `"ltr"`, ArrowRight goes to the next page and ArrowLeft to
the previous one. With `"rtl"` they swap: ArrowLeft goes to the next page and ArrowRight to the
previous one. It also mirrors the sides of the picture, when `pictureSides` is true. Nothing else
changes: the step controls (`data-snap-seq-step`), `pictureStep` and the page numbering already carry
the site's own meaning (page n+1 is always the next one in reading order).

With `"pictureSides": true`, the side of the picture that is clicked decides, whatever `pictureStep`
is and wherever a link around the picture points: a click on its right half goes to the next page, one
on its left half to the previous one. With `"rtl"` the halves are mirrored: the left half goes to the
next page. Nothing happens past the first or the last page. Activating the picture's link from the
keyboard, which has no side, goes to the next page. Step controls and buttons are not affected.
Without `pictureSides`, a click on the picture does what is said above, whatever the side.

`direction` and `pictureSides` were added after the first version of this behaviour. Files without
them are not affected. A reader written before them ignores them: it keeps ArrowRight as next, and a
click on the picture turns the way `pictureStep` says, or follows the link around it, whichever side
was clicked.

## Example

```html
<img data-snap-sequence src="assets/images/page-1.png" alt="Page">
<a href="#" data-snap-seq-page="1" data-snap-seq-step="-1">Previous</a>
<span data-snap-seq-current>1</span>
<a href="#" data-snap-seq-page="2" data-snap-seq-step="1">Next</a>
<script type="application/json" id="snap-sequence">
{ "pictures": ["assets/images/page-1.png", "assets/images/page-2.png"], "start": 0,
  "bars": null, "jump": null, "states": null, "pictureStep": 0, "modes": null }
</script>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

Partly. With every picture in the page as the children of one element, `next` and `previous` step
through them, `show` and `hide` go to a given one, and `add-class` and `remove-class` change a view
mode that the page's styles make with a class. `next` and `previous` do not update a page number
outside the pictures or redraw the bars, and no basic action sees which side
of a picture was clicked (a writer can lay a button over each half) or takes a page number typed into
a field. The arrow keys are `data-wsnp-key="ArrowLeft: previous #pics; ArrowRight: next #pics"` on
`body`; the page decides which key goes on, and the direction does not change with a right-to-left
reading.
