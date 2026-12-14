# WSNP standard behaviours

A saved page has no scripts of its own, or none that a reader may run. A **standard behaviour** gives
such a page back something its site did (tabs, a carousel, a window that opens): it has a stable
name, a markup contract (the markup and recorded data it works from) and a description of what it
does, and it is **implemented by the reader**. Script that a file carries is never a standard
behaviour, whatever it is called or declares.

The framework is Section 7.2 of the [draft](../draft-santos-wsnp-format-01.md#behaviour-set), and the
registry of names is Section 14.3. **The documents of this folder are part of the format and are
normative.** A new behaviour needs one document here and one line in the list below; the draft does
not change.

For simple changes of view (show, hide, add, remove or turn over a class, next and previous, put in a
recorded fragment) a new file may not need a behaviour at all: see the
[basic actions](../draft-santos-wsnp-format-01.md#basic-actions).

## Requirements

A behaviour must:

- work from the page's markup and recorded data only;
- treat recorded content as data: nothing in it is run;
- use no network and no storage, and need no permission;
- change nothing in the file, signed or not: it changes only what is shown;
- leave the page readable where it is not available;
- not change what another standard behaviour does.

A published behaviour never changes its meaning. Its document may gain: what it adds must not change
what a reader does with markup and recorded data that it covered before. Anything else is a new
behaviour, with a new name.

## List

| Name | What it restores | With the basic actions |
| --- | --- | --- |
| [`tabs`](tabs.md) | tabs and their panels | yes, but for `data-state` on panels; `aria-selected` needs `swap` |
| [`disclosure`](disclosure.md) | parts that open and close, and links to a fragment | partly: opening and closing, not fragment links |
| [`toggles`](toggles.md) | Bootstrap dropdowns, collapses and tabs | partly: the classes, not the ARIA state |
| [`modal`](modal.md) | modal windows | no (only a box that is not modal) |
| [`choices`](choices.md) | questions that change the page | partly: not a part that depends on two separate answers |
| [`pager`](pager.md) | carousels with one item in the page | yes, with the items written into the page |
| [`slider`](slider.md) | sliding carousels | no (one item at a time, without sliding) |
| [`sequence`](sequence.md) | picture sequences | partly: stepping, with the pictures written into the page |
| [`lightbox`](lightbox.md) | lightbox galleries | partly: an overlay written into the page |
| [`editors`](editors.md) | code editors: copying and word wrap | partly: word wrap, not copying |
| [`splitter`](splitter.md) | split views | no |

The last column says whether a new page could get the same with the basic actions. It changes nothing
for existing files, which carry the markup of the behaviours. The column and the notes in each document
are about what the actions do directly: as `swap` puts in any recorded fragment, a writer can also
record each state of a part as a fragment of its own, at the price of repeating its content, of losing
what the reader had typed in it, and of having no transition.

These first behaviours come from the offline library of
[PageKeep](https://github.com/asantos43/webpage-snapshot).

## Adding a behaviour

1. Choose a name: lowercase ASCII letters, digits and hyphens, starting with a letter, at most 64
   characters, never used before.
2. Write `behaviors/<name>.md` with the parts the others have: name and status, markup contract, what
   the reader does, which behaviour takes a click when two could, and an example.
3. Add its line to the list above.
4. Open a pull request. It is checked against the requirements. Once the registry exists, the name is
   also registered with IANA, under the Specification Required policy.
