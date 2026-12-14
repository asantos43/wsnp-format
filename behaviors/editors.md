# `editors`: Code Editors

- **Name:** `editors`
- **Status:** initial entry of the WSNP Standard Behaviours registry, which the draft requests and
  IANA has not created yet

This document is part of the WSNP format and is normative. The rules common to all behaviours,
and the meaning of the key words MUST, SHOULD and MAY, are in Section 7.2 of the
[draft](../draft-santos-wsnp-format-01.md#behaviour-set).

## Markup contract

An editor is saved as `pre` with `data-snap-editor`. Its controls are buttons near it whose text
is "Copy", "Copy file", "Copy code", "Copy text" or "Copy all", or whose name has "word wrap".

## What the reader does

A copy button copies the editor's text (in a sandboxed frame this needs the reader's help); one
named "word wrap" turns line wrapping on and off. The editor counts as wrapped unless its inline
`white-space` is `pre`.

## Example

```html
<div>
  <button type="button">Copy</button>
  <button type="button">Enable word wrap</button>
  <pre data-snap-editor style="white-space: pre">const answer = 42;</pre>
</div>
```

## With the basic actions

For comparison only: the [basic actions](../draft-santos-wsnp-format-01.md#basic-actions) are another
way for a new file to get a simple change of view. This behaviour and its markup stay as they are.

Word wrap yes, copying no. With a style in the page for a class, a button can turn that class over:

```html
<style>.wrapped { white-space: pre-wrap; }</style>
<button type="button" data-wsnp-click="toggle-class wrapped #code">Word wrap</button>
<pre id="code">const answer = 42;</pre>
```

No basic action writes to the clipboard.
