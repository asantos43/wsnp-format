# WSNP — Web SNaPshot file format

The description of the WSNP format. A `.wsnp` is the photo of one web page: the page as it was on
screen, with every file it needs, in a single ZIP to be read offline. It never changes, and a reader
runs no script of the file. The `.wsnpx` sibling is the living copy: it keeps what its user changed
(form fields, highlights, notes) apart from the untouched original, and may carry an application that
runs only with the user's permission.

What a saved page can still do is done by the reader's own code: **standard behaviours** (tabs,
carousels, windows), each documented in [`behaviors/`](behaviors/README.md), and a few **basic
actions** that a page asks for in its markup, defined in the draft. A click is
`data-wsnp-click="show #panel"`; the other triggers are a change of a form control (`data-wsnp-change`),
a key press (`data-wsnp-key`) and the pointer or the keyboard focus entering an element
(`data-wsnp-hover`).

The current revision of the draft is **-01**. The programs listed below were written against -00; the
draft's "Implementation Status" appendix says what each one does.

| File | What it is |
| --- | --- |
| [`draft-santos-wsnp-format-01.md`](draft-santos-wsnp-format-01.md) | The format as an IETF Internet-Draft, in Markdown, to read on the web. Made from the `.xml` by `tools/xml2md.py` |
| [`draft-santos-wsnp-format-01.txt`](draft-santos-wsnp-format-01.txt) | The same, as the Internet-Draft text. Made from the `.xml` by xml2rfc |
| [`draft-santos-wsnp-format-01.xml`](draft-santos-wsnp-format-01.xml) | The source of the draft (RFCXML v3), **the source of truth** for the format |
| [`draft-santos-wsnp-format-00.txt`](draft-santos-wsnp-format-00.txt), [`.xml`](draft-santos-wsnp-format-00.xml) | The previous revision, kept as published. "Changes from -00" in -01 lists the differences |
| [`behaviors/`](behaviors/README.md) | The standard behaviours, one document each. **Part of the format** (the draft refers to the folder as normative) |
| [`tools/xml2md.py`](tools/xml2md.py) | Converts the draft's XML to Markdown |
| [`FORMAT.md`](FORMAT.md) | Pointer to the draft, with its section numbers |
| [`MANIFEST-SIGNING.md`](MANIFEST-SIGNING.md) | Why and how the manifest is signed, and who controls the keys (the decision record behind section 12) |

## Changing the draft

Edit only the `.xml`, then regenerate the `.txt` and the `.md` and commit all three. Both need
[xml2rfc](https://pypi.org/project/xml2rfc/); the converter needs nothing else beyond Python 3.

```sh
pip install xml2rfc
xml2rfc --text draft-santos-wsnp-format-01.xml
python3 tools/xml2md.py draft-santos-wsnp-format-01.xml
```

A new standard behaviour does not change the draft: it is a new document in `behaviors/` and a new
name in the registry ([how to add one](behaviors/README.md#adding-a-behaviour)).

If `xml2rfc` is not on the `PATH` (a virtual environment that is not activated), give it to the
converter in `XML2RFC`, for instance `XML2RFC=.venv/bin/xml2rfc python3 tools/xml2md.py ...`.

## Who uses it

| Program | Role |
| --- | --- |
| [PageKeep](https://github.com/asantos43/webpage-snapshot) | Browser extension that **writes** `.wsnp` files. It also holds the reference validator and the password-protection code (`tests/wsnp-check.mjs`, `tests/wsnp-crypt.mjs`) |
| [WSNP Viewer](https://github.com/asantos43/wsnp-viewer) | Desktop application that **reads** them |

Both link to this repository and keep no copy of the description. A change to the format is made
here first; the programs follow.

## License

[Mozilla Public License 2.0](LICENSE) (MPL-2.0).
