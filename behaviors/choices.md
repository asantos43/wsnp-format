# `choices`: Questions That Change the Page

- **Name:** `choices`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

Some forms build their next part when an answer is chosen. The capture chose each option of each
question in turn and recorded the area around it. Areas carry `data-snap-choices` with the question
identifiers, separated by spaces. The data is `snap-choices`: an object with, for each question
identifier:

- `pages`: recorded HTML of the area, one for each state of the question (each option of a radio
  group; unticked then ticked for a check box).
- `group`: how to find the question: `{ "name" }` of its radio buttons; `{ "text" }`, the labels of
  its options joined with `|`, for elements with `role` `radio` in a `radiogroup`; or
  `{ "checkbox": { "id", "name", "value", "text" } }`.
- `up`: the area is this many levels above the element that holds the options (above the box, for a
  check box).
- `parent`: null, or `{ "id", "option" }`: the question and state that revealed this one. The record
  applies only while that question, and those above it, are in those states.

## What the reader does

On `change` of a radio button or check box, or a click on an element with `role` `radio`,
`checkbox` or `switch` (whose `aria-checked` the behaviour turns first), the children of the area
that differ between the recordings are replaced by those of the recording for the chosen state;
children that are the same in every recording stay as the user has them, and a child that holds
other questions is updated inside, so their answers stay. Children of the recordings and of the page
are matched by the question they hold, else by `id`, else by element name, class and text.

## Example

```html
<div data-snap-choices="q1">
  <div>
    <label><input type="radio" name="ready" value="yes"> Yes</label>
    <label><input type="radio" name="ready" value="no"> No</label>
  </div>
</div>
<script type="application/json" id="snap-choices">
{ "q1": { "group": { "name": "ready" }, "up": 1, "parent": null, "pages": [
  "<div><label><input type=\"radio\" name=\"ready\" value=\"yes\"> Yes</label> <label><input type=\"radio\" name=\"ready\" value=\"no\"> No</label></div><p>Then go on.</p>",
  "<div><label><input type=\"radio\" name=\"ready\" value=\"yes\"> Yes</label> <label><input type=\"radio\" name=\"ready\" value=\"no\"> No</label></div><p>Come back later.</p>"
] } }
</script>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

Only the simplest case. One question whose whole area can be replaced can be written with a
fragment for each option:

```html
<div id="area">
  <label><input type="radio" name="ready" id="r-yes" data-wsnp-click="swap #area #yes"> Yes</label>
  <label><input type="radio" name="ready" id="r-no" data-wsnp-click="swap #area #no"> No</label>
</div>
<template id="yes">
  <label><input type="radio" name="ready" id="r-yes" checked data-wsnp-click="swap #area #yes"> Yes</label>
  <label><input type="radio" name="ready" id="r-no" data-wsnp-click="swap #area #no"> No</label>
  <p>Then go on.</p>
</template>
<template id="no">
  <label><input type="radio" name="ready" id="r-yes" data-wsnp-click="swap #area #yes"> Yes</label>
  <label><input type="radio" name="ready" id="r-no" checked data-wsnp-click="swap #area #no"> No</label>
  <p>Come back later.</p>
</template>
```

A `swap` replaces everything in the region, so it cannot keep the answers to other questions, and
there are no conditions, so it cannot follow from one question to another. A form to be filled in
should use the behaviour.
