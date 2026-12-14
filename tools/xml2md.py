#!/usr/bin/env python3
"""Make the Markdown copy of a draft from its RFCXML v3 source.

    python3 tools/xml2md.py draft-santos-wsnp-format-01.xml

writes draft-santos-wsnp-format-01.md beside the source.  The XML is the
source of truth; do not edit the .md by hand.

xml2rfc does the numbering: the source is first run through
"xml2rfc --preptool", which adds the section, figure and table numbers, the
text of the cross-references and the boilerplate, and the result is what is
converted here.  Set XML2RFC if the command is not on the PATH.  Nothing
else is needed beyond the Python standard library.

An element this script does not know stops it, so that nothing is dropped
without notice.
"""

import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

BLOCKS = {"t", "ul", "ol", "dl", "figure", "table", "sourcecode", "artwork"}


def fail(message):
    sys.exit("xml2md: " + message)


def prep(source):
    """Return the root of the source as xml2rfc's preptool leaves it."""
    command = os.environ.get("XML2RFC", "xml2rfc")
    with tempfile.TemporaryDirectory() as folder:
        out = os.path.join(folder, "prep.xml")
        try:
            subprocess.run(
                [command, "--quiet", "--preptool", "-o", out, source],
                check=True,
            )
        except FileNotFoundError:
            fail("xml2rfc not found; install it or set XML2RFC")
        except subprocess.CalledProcessError as error:
            fail("xml2rfc failed with status %d" % error.returncode)
        return ET.parse(out).getroot()


def escape(text):
    return re.sub(r"([\\`*_\[\]<>])", r"\\\1", text)


def collapse(text):
    return re.sub(r"[ \t\r\n]+", " ", text)


def indent(lines, prefix):
    return [prefix + line if line else "" for line in lines]


class Converter:
    def __init__(self, root):
        self.root = root
        self.references = {r.get("anchor") for r in root.iter("reference")}
        self.anchors = set()
        self.targets = set()

    def anchor(self, name):
        self.anchors.add(name)
        return '<a id="%s"></a>' % name

    def link(self, label, target):
        self.targets.add(target)
        return "[%s](#%s)" % (label, target)

    # Inline content

    def inline(self, element):
        tag = element.tag
        if tag == "xref":
            target = element.get("target")
            shown = element.get("derivedContent", "")
            if element.text and element.text.strip():
                fail("xref with its own text is not handled: " + target)
            if element.get("format", "default") not in ("default", "counter"):
                fail("xref format not handled: " + element.get("format"))
            if target in self.references:
                return self.link(escape("[%s]" % shown), "ref-" + target)
            return self.link(escape(shown), target)
        if tag == "eref":
            if element.text and element.text.strip():
                fail("eref with its own text is not handled")
            return "<%s>" % element.get("target")
        if tag == "bcp14":
            return self.text_of(element)
        if tag == "em":
            return "*%s*" % self.text_of(element)
        fail("unknown inline element: " + tag)

    def text_of(self, element):
        """The text of an element that holds only inline content."""
        parts = [escape(collapse(element.text or ""))]
        for child in element:
            parts.append(self.inline(child))
            parts.append(escape(collapse(child.tail or "")))
        return collapse("".join(parts)).strip()

    # Block content

    def flow(self, element):
        """Blocks of an element that may mix inline text and blocks."""
        blocks = []
        run = [escape(collapse(element.text or ""))]

        def end_run():
            text = collapse("".join(run)).strip()
            if text:
                blocks.append([self.safe_start(text)])
            del run[:]

        for child in element:
            if child.tag in BLOCKS:
                end_run()
                blocks.append(self.block(child))
            else:
                run.append(self.inline(child))
            run.append(escape(collapse(child.tail or "")))
        end_run()
        return blocks

    @staticmethod
    def safe_start(text):
        """Keep a paragraph from being read as a heading or a list."""
        if re.match(r"(#|\+ |- )", text):
            return "\\" + text
        return re.sub(r"^(\d+)([.)] )", r"\1\\\2", text)

    @staticmethod
    def join(blocks):
        lines = []
        for block in blocks:
            if lines:
                lines.append("")
            lines.extend(block)
        return lines

    def item(self, marker, element):
        body = self.join(self.flow(element)) or [""]
        width = " " * (len(marker) + 1)
        return [marker + " " + body[0]] + indent(body[1:], width)

    def block(self, element):
        tag = element.tag
        if tag == "t":
            return self.join(self.flow(element))
        if tag == "ul":
            return self.join(self.item("-", li) for li in element)
        if tag == "ol":
            return self.ordered(element)
        if tag == "dl":
            return self.definitions(element)
        if tag in ("sourcecode", "artwork"):
            return self.code(element)
        if tag == "figure":
            return self.captioned(element, "Figure", [
                self.code(child) for child in element if child.tag != "name"
            ])
        if tag == "table":
            return self.captioned(element, "Table", [self.table(element)])
        fail("unknown block element: " + tag)

    def ordered(self, element):
        lines = []
        for li in element:
            counter = li.get("derivedCounter")
            if re.fullmatch(r"\d+\.", counter):
                part = self.item(counter, li)
            else:
                # Markdown numbers lists with digits only ("S1" and so on).
                part = self.item("-", li)
                part[0] = "- **%s** %s" % (escape(counter), part[0][2:])
            if lines:
                lines.append("")
            lines.extend(part)
        if element.get("anchor"):
            lines = [self.anchor(element.get("anchor")), ""] + lines
        return lines

    def definitions(self, element):
        children = list(element)
        lines = []
        for term, definition in zip(children[::2], children[1::2]):
            if term.tag != "dt" or definition.tag != "dd":
                fail("a dl that is not made of dt and dd pairs")
            head = "- **%s**" % self.text_of(term)
            body = self.join(self.flow(definition))
            if lines:
                lines.append("")
            lines.append(head)
            if body:
                lines.append("")
                lines.extend(indent(body, "  "))
        return lines

    @staticmethod
    def code(element):
        language = element.get("type") or "text"
        text = (element.text or "").strip("\n")
        fence = "```"
        while fence in text:
            fence += "`"
        return [fence + language] + text.split("\n") + [fence]

    def captioned(self, element, kind, parts):
        number = element.get("pn").split("-", 1)[1]
        name = element.find("name")
        caption = "%s %s" % (kind, number)
        if name is not None:
            caption += ": " + self.text_of(name)
        lines = []
        if element.get("anchor"):
            lines = [self.anchor(element.get("anchor")), ""]
        return lines + self.join(parts) + ["", "*%s*" % caption]

    def table(self, element):
        rows = []
        for row in element.iter("tr"):
            cells = []
            for cell in row:
                for span in ("colspan", "rowspan"):
                    if cell.get(span, "1") != "1":
                        fail("table cells that span are not handled")
                blocks = self.flow(cell)
                if len(blocks) > 1 or any(len(b) > 1 for b in blocks):
                    fail("table cells with several blocks are not handled")
                text = blocks[0][0] if blocks else ""
                cells.append(text.replace("|", "\\|"))
            rows.append("| " + " | ".join(cells) + " |")
        if element.find("thead") is None:
            fail("a table without a head is not handled")
        width = len(next(element.iter("tr")))
        return rows[:1] + ["|" + " --- |" * width] + rows[1:]

    # Sections

    @staticmethod
    def number(section):
        """The number as the text rendering shows it, or "" for none."""
        if section.get("numbered") == "false":
            return ""
        pn = section.get("pn")[len("section-"):]
        if pn.startswith("appendix."):
            letter, *rest = pn[len("appendix."):].split(".")
            return ".".join([letter.upper()] + rest)
        return pn

    def title(self, section):
        number = self.number(section)
        name = self.text_of(section.find("name"))
        if not number:
            return name
        top = section.get("pn").startswith("section-appendix.")
        if top and "." not in number:
            return "Appendix %s. %s" % (number, name)
        return "%s. %s" % (number, name)

    def section(self, section, level):
        lines = [
            self.anchor(section.get("anchor") or section.get("pn")),
            "",
            "#" * level + " " + self.title(section),
        ]
        for child in section:
            if child.tag == "name":
                continue
            lines.append("")
            if child.tag == "section":
                lines.extend(self.section(child, level + 1))
            else:
                lines.extend(self.block(child))
        return lines

    def contents(self, sections, depth, limit):
        lines = []
        for section in sections:
            if section.get("toc") == "exclude":
                continue
            target = section.get("anchor") or section.get("pn")
            lines.append(
                "  " * depth + "- " + self.link(self.title(section), target)
            )
            if depth + 1 < limit:
                lines.extend(self.contents(
                    section.findall("section"), depth + 1, limit))
        return lines

    # References

    @staticmethod
    def authors(front):
        names = []
        authors = front.findall("author")
        for position, author in enumerate(authors):
            surname = author.get("surname")
            initials = author.get("initials")
            if surname and initials:
                last = position == len(authors) - 1 and position > 0
                name = (initials + " " + surname) if last \
                    else (surname + ", " + initials)
            else:
                name = author.get("fullname") \
                    or author.findtext("organization")
            if not name:
                fail("a reference author without a name")
            if author.get("role") == "editor":
                name += ", Ed."
            names.append(name)
        if len(names) < 3:
            return " and ".join(names)
        return ", ".join(names[:-1]) + ", and " + names[-1]

    def reference(self, reference):
        front = reference.find("front")
        anchor = reference.get("anchor")
        parts = [escape(self.authors(front)),
                 '"%s"' % self.text_of(front.find("title"))]
        for info in reference.findall("seriesInfo"):
            parts.append(escape(
                "%s %s" % (info.get("name"), info.get("value"))))
        date = front.find("date")
        if date is not None:
            when = " ".join(
                date.get(k) for k in ("month", "year") if date.get(k))
            if when:
                parts.append(when)
        if reference.get("target"):
            parts.append("<%s>" % reference.get("target"))
        return "- %s **%s** %s." % (
            self.anchor("ref-" + anchor),
            escape("[%s]" % anchor),
            ", ".join(parts))

    def reference_section(self, element, level):
        name = element.find("name")
        number = element.get("pn")[len("section-"):]
        lines = [
            self.anchor(element.get("anchor") or element.get("pn")),
            "",
            "#" * level + " %s. %s" % (number, self.text_of(name)),
        ]
        nested = element.findall("references")
        for child in nested:
            lines.append("")
            lines.extend(self.reference_section(child, level + 1))
        entries = element.findall("reference")
        if entries:
            lines.append("")
            lines.extend(self.join([[self.reference(r)] for r in entries]))
        return lines

    def reference_contents(self, element, depth):
        number = element.get("pn")[len("section-"):]
        label = "%s. %s" % (number, self.text_of(element.find("name")))
        lines = ["  " * depth + "- " + self.link(
            label, element.get("anchor") or element.get("pn"))]
        for child in element.findall("references"):
            lines.extend(self.reference_contents(child, depth + 1))
        return lines

    # The document

    def author_address(self, front):
        lines = [self.anchor("authors-addresses"), "", "## Author's Address"]
        for author in front.findall("author"):
            parts = [author.get("fullname")]
            email = author.findtext("address/email")
            uri = author.findtext("address/uri")
            if email:
                parts.append("Email: " + email)
            if uri:
                parts.append("URI: <%s>" % uri)
            lines.append("")
            lines.append("\\\n".join(parts))
        return lines

    def convert(self, source_name):
        front = self.root.find("front")
        middle = self.root.find("middle")
        back = self.root.find("back")
        date = front.find("date")
        month = ["January", "February", "March", "April", "May", "June",
                 "July", "August", "September", "October", "November",
                 "December"][int(date.get("month")) - 1]
        boilerplate = front.findall("boilerplate/section")
        expires = ""
        for t in boilerplate[0].findall("t"):
            found = re.search(r"will expire on (.+?)\.", t.text or "")
            if found:
                expires = found.group(1)
        categories = {"std": "Standards Track", "info": "Informational",
                      "exp": "Experimental", "bcp": "Best Current Practice"}

        lines = [
            "<!-- Made from %s by tools/xml2md.py. Do not edit. -->"
            % source_name,
            "",
            "# " + self.text_of(front.find("title")),
            "",
            "\\\n".join([
                "Internet-Draft: " + self.root.get("docName"),
                "Published: %s %s %s" % (
                    date.get("day"), month, date.get("year")),
                "Intended status: " + categories[self.root.get("category")],
                "Expires: " + expires,
                "Author: " + front.find("author").get("fullname"),
            ]),
            "",
            "## Abstract",
            "",
        ]
        lines.extend(self.join(
            self.block(t) for t in front.find("abstract")))
        for section in boilerplate:
            lines.append("")
            lines.extend(self.section(section, 2))

        lines.extend(["", "## Table of Contents", ""])
        limit = int(self.root.get("tocDepth", "3"))
        lines.extend(self.contents(middle.findall("section"), 0, limit))
        for references in back.findall("references"):
            lines.extend(self.reference_contents(references, 0))
        lines.extend(self.contents(back.findall("section"), 0, limit))

        for section in middle.findall("section"):
            lines.append("")
            lines.extend(self.section(section, 2))
        for references in back.findall("references"):
            lines.append("")
            lines.extend(self.reference_section(references, 2))
        for section in back.findall("section"):
            # The preptool adds this one; it is written from <front> below.
            if section.get("anchor") == "authors-addresses":
                continue
            lines.append("")
            lines.extend(self.section(section, 2))
        lines.append("")
        lines.extend(self.author_address(front))

        missing = sorted(self.targets - self.anchors)
        if missing:
            fail("links to nowhere: " + ", ".join(missing))
        return "\n".join(lines) + "\n"


def main():
    if len(sys.argv) != 2 or not sys.argv[1].endswith(".xml"):
        fail("usage: xml2md.py draft.xml")
    source = sys.argv[1]
    converter = Converter(prep(source))
    text = converter.convert(os.path.basename(source))
    target = source[:-len(".xml")] + ".md"
    with open(target, "w", encoding="utf-8", newline="\n") as out:
        out.write(text)
    print("wrote " + target)


if __name__ == "__main__":
    main()
