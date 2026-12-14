# `modal`: Modal Windows

- **Name:** `modal`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

- A trigger is an element with `data-bs-toggle` or `data-toggle` `modal`, `aria-haspopup`
  `dialog`, `commandfor` or `aria-controls` that names (by `data-bs-target`, `data-target`, `href`
  `#id`, `aria-controls` or `commandfor`) a `dialog` element, an element with `role` `dialog` or
  `alertdialog`, or one with the class `modal`.
- Inside the window, a closing control is an element with `data-bs-dismiss` or `data-dismiss`
  `modal`, or labelled "Close", "Fechar" or "Cerrar" (`aria-label`).

## What the reader does

- A click on a trigger opens the window, or closes it when the trigger's `command` is `close` or
  `request-close`.
- A `dialog` is shown as modal; a Bootstrap `.modal` gets `show`, is displayed and has a backdrop;
  another element loses `hidden`.
- A closing control inside the window closes it; so do a click on the backdrop of a `.modal` and
  Escape.

This behaviour takes a click before `disclosure` and `tabs`, when the click could belong to them
too.

## Example

```html
<button type="button" aria-haspopup="dialog" aria-controls="about">About</button>
<dialog id="about">
  <p>What this is.</p>
  <button type="button" aria-label="Close">x</button>
</dialog>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

No. A box can be opened and closed with `show` and `hide`, and the page's styles can draw it over the
page, but it is not a modal window: the rest of the page stays usable from the keyboard, Escape does
not close it and the focus is not moved.
