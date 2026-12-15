<!-- Made from draft-santos-wsnp-format-01.xml by tools/xml2md.py. Do not edit. -->

# The Web SNaPshot (WSNP) File Format

Internet-Draft: draft-santos-wsnp-format-01\
Published: 14 December 2026\
Intended status: Standards Track\
Expires: 17 June 2027\
Author: Anderson Santos

## Abstract

This document defines WSNP (Web SNaPshot), a file format that keeps one web page, as it was on screen, together with every file it needs, so that it can be read offline. A WSNP file is a ZIP archive with a fixed structure, described by a JSON manifest. The format has two profiles: ".wsnp", a photograph of one page, which never changes and from which a reader runs no script; and ".wsnpx", a living copy that also keeps what its user changed and may carry an application, run only with the user's permission. This document also defines password protection, signatures, validation and security rules for readers, and two media types.

<a id="status-of-memo"></a>

## Status of This Memo

This Internet-Draft is submitted in full conformance with the provisions of BCP 78 and BCP 79.

Internet-Drafts are working documents of the Internet Engineering Task Force (IETF). Note that other groups may also distribute working documents as Internet-Drafts. The list of current Internet-Drafts is at <https://datatracker.ietf.org/drafts/current/>.

Internet-Drafts are draft documents valid for a maximum of six months and may be updated, replaced, or obsoleted by other documents at any time. It is inappropriate to use Internet-Drafts as reference material or to cite them other than as "work in progress."

This Internet-Draft will expire on 17 June 2027.

<a id="copyright"></a>

## Copyright Notice

Copyright (c) 2026 IETF Trust and the persons identified as the document authors. All rights reserved.

This document is subject to BCP 78 and the IETF Trust's Legal Provisions Relating to IETF Documents (<https://trustee.ietf.org/license-info>) in effect on the date of publication of this document. Please review these documents carefully, as they describe your rights and restrictions with respect to this document. Code Components extracted from this document must include Revised BSD License text as described in Section 4.e of the Trust Legal Provisions and are provided without warranty as described in the Revised BSD License.

## Table of Contents

- [1. Introduction](#introduction)
  - [1.1. Summary](#summary)
  - [1.2. Requirements Language](#requirements-language)
  - [1.3. Terminology](#terminology)
- [2. Container](#container)
- [3. Identification](#identification)
- [4. Layout](#layout)
- [5. Paths](#paths)
- [6. The Manifest](#manifest)
  - [6.1. Top-Level Fields](#manifest-fields)
  - [6.2. Entries of "files"](#manifest-files)
  - [6.3. Example](#manifest-example)
- [7. The Page](#page)
  - [7.1. Scripts of the File and Standard Behaviours](#file-scripts)
  - [7.2. Standard Behaviours](#behaviour-set)
  - [7.3. Basic Actions](#basic-actions)
    - [7.3.1. Syntax](#action-syntax)
    - [7.3.2. The Actions](#action-list)
    - [7.3.3. Reading and Applying a List](#action-applying)
    - [7.3.4. Click](#action-click)
    - [7.3.5. Change](#action-change)
    - [7.3.6. Key](#action-key)
    - [7.3.7. Hover](#action-hover)
    - [7.3.8. Views, State and Writers](#action-limits)
- [8. Profiles: ".wsnp" and ".wsnpx"](#profiles)
  - [8.1. Layout and Manifest of a ".wsnpx"](#x-layout)
  - [8.2. Scripts](#x-scripts)
    - [8.2.1. What May Be Executed](#executables)
  - [8.3. Opening: The User Decides](#x-opening)
  - [8.4. Permissions](#x-permissions)
  - [8.5. The Reader API](#x-api)
  - [8.6. Security Policy of a ".wsnpx"](#x-policy)
  - [8.7. From One to the Other](#x-conversion)
  - [8.8. The State](#state)
    - [8.8.1. Entries](#state-entries)
    - [8.8.2. The "state.json" Object](#state-json)
    - [8.8.3. Form Fields](#state-fields)
    - [8.8.4. Highlights and Notes](#state-marks)
    - [8.8.5. Data Written by an Application](#state-data)
    - [8.8.6. Checking the State](#state-validation)
    - [8.8.7. Signing the State](#state-signature)
    - [8.8.8. Writing and Sharing](#state-writing)
  - [8.9. Application Identity and Stored Data](#stored-data)
- [9. Password Protection](#password)
  - [9.1. Layout of a Protected File](#protected-layout)
  - [9.2. Encryption](#encryption)
  - [9.3. Rules](#protected-rules)
  - [9.4. State and Protected Files](#protected-state)
- [10. Readers and Web Apps](#readers)
  - [10.1. Validation](#validation)
  - [10.2. Additional Checks for ".wsnpx"](#x-validation)
- [11. Versions](#versions)
- [12. Signing the Manifest (1.1)](#signing)
  - [12.1. The File](#signature-file)
  - [12.2. The Signer](#signer)
  - [12.3. Checking](#checking)
  - [12.4. Known Answer](#known-answer)
  - [12.5. Changing a Signed File](#resigning)
  - [12.6. Upgrading a Snapshot](#upgrading)
- [13. Security Considerations](#security)
  - [13.1. Untrusted Content](#security-content)
  - [13.2. Integrity and Signatures](#security-integrity)
  - [13.3. Password Protection](#security-password)
  - [13.4. Privacy](#security-privacy)
  - [13.5. Scripts and the Network](#security-network)
  - [13.6. State and Stored Data](#security-state)
- [14. IANA Considerations](#iana)
  - [14.1. application/vnd.wsnp+zip](#iana-wsnp)
  - [14.2. application/vnd.wsnp.x+zip](#iana-wsnpx)
  - [14.3. WSNP Standard Behaviours Registry](#iana-behaviours)
- [15. References](#section-15)
  - [15.1. Normative References](#section-15.1)
  - [15.2. Informative References](#section-15.2)
- [Appendix A. Standard Behaviours: Markup Contract](#behaviours)
- [Appendix B. Changes from -00](#changes)
- [Appendix C. Implementation Status](#implementation-status)
- [Author's Address](#authors-addresses)

<a id="introduction"></a>

## 1. Introduction

A ".wsnp" file is the "photo" of one web page, to keep and read offline: the page as it was on screen, with every file it needs. It never changes. A reader gives its tabs, carousels and menus their behaviour back with scripts of its own, and makes the simple changes of view that the page asks for in its markup ([Section 7.3](#basic-actions)); nothing that ships in the file is run. Like ".docx" or ".epub", it is a ZIP archive with a fixed structure.

A ".wsnpx" file is its living sibling, in the same container. It keeps, apart from the original, what the user changed (form fields, highlights, notes), and it may carry an application: scripts of its own that turn its pages into a questionnaire, a form, a dashboard or another program, run only when the user allows them ([Section 8](#profiles)), as ".xlsm" is to ".xlsx".

<a id="summary"></a>

### 1.1. Summary

<a id="ex-table-summary"></a>

| Item | Value |
| --- | --- |
| Extensions | ".wsnp" and ".wsnpx" |
| Media types | application/vnd.wsnp+zip and application/vnd.wsnp.x+zip (not registered with IANA yet) |
| Container | ZIP, entries stored or DEFLATE-compressed; no ZIP64, no ZIP encryption |
| Identification | first entry "mimetype", stored, holding the media type |
| Description | "manifest.json" |
| Entry point | "index.html" |
| Version | "format\_version" in the manifest: "1.0" for a ".wsnp" ("1.1" when signed), "1.2" for a manifest written for a ".wsnpx" |
| Signature | optional "signature.json" (1.1): the manifest signed by the writer's key ([Section 12](#signing)) |
| Scripts | ".wsnp": the reader's own code only (standard behaviours, basic actions); ".wsnpx": also the file's application, with the user's permission |
| Changes by the user | ".wsnpx" only, kept in "state/", apart from the signed original ([Section 8.8](#state)) |

*Table 1: Summary of the Format*

No format was found using ".wsnp" or ".wsnpx" when they were chosen (September 2026); the nearest are ".snp", ".wsn", ".npx" and ".wspx", all unrelated.

<a id="requirements-language"></a>

### 1.2. Requirements Language

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14 [\[RFC2119\]](#ref-RFC2119) [\[RFC8174\]](#ref-RFC8174) when, and only when, they appear in all capitals, as shown here.

<a id="terminology"></a>

### 1.3. Terminology

- **Writer:**

  a program that makes WSNP files.

- **Reader:**

  a program or web site that opens WSNP files.

- **Snapshot:**

  the content of one WSNP file.

- **Entry:**

  one file inside the ZIP archive.

- **Original:**

  what a file held when it was made: its pages and their files, described by the manifest.

- **State:**

  what was changed afterwards, in a ".wsnpx" ([Section 8.8](#state)).

- **Application:**

  the scripts a ".wsnpx" carries, with what describes them ([Section 8.1](#x-layout)).

- **Standard behaviours:**

  what a reader's own scripts do for the elements of a page (tabs, carousels and so on), found from the page's markup; a set that can be extended ([Section 7.2](#behaviour-set)).

- **Basic actions:**

  a few changes of the view that a page asks for in its markup and a reader makes with its own code ([Section 7.3](#basic-actions)).

<a id="container"></a>

## 2. Container

- A ".wsnp" is a standard ZIP archive [\[ZIP\]](#ref-ZIP) that any unzip tool opens. Renamed to ".zip" and unzipped, it gives a folder whose "index.html" opens in a browser and works offline.

- Every entry MUST be stored (method 0) or DEFLATE-compressed [\[RFC1951\]](#ref-RFC1951) (method 8), so a browser can read it natively (DecompressionStream('deflate-raw') [\[COMPRESSION\]](#ref-COMPRESSION)).

- The archive MUST NOT use ZIP64 (so it stays under 4 GB) or ZIP-level encryption (the old ZipCrypto is weak, and WinZip AES is not something a browser reads natively). Password protection is the format's own layer ([Section 9](#password)).

- File names are UTF-8 (flag bit 11), although the path rules ([Section 5](#paths)) keep them to ASCII.

- The uncompressed sizes of all entries MUST NOT add up to more than 4 294 967 295 bytes, and "manifest.json" MUST NOT be larger than 64 MiB. Readers MUST refuse a file that exceeds either limit, and MUST stop decompressing an entry, and refuse the file, as soon as it yields more bytes than the ZIP central directory declares for it.

- Readers find the entries through the ZIP's central directory, so they can read any one entry without reading the rest: from a local file (the File API [\[FILEAPI\]](#ref-FILEAPI)) or from a server (HTTP range requests [\[RFC9110\]](#ref-RFC9110)).

<a id="identification"></a>

## 3. Identification

The first entry of the archive MUST be named "mimetype", be stored (not compressed), have no extra field, and contain exactly the media type in ASCII, with no line break. This is the rule EPUB [\[EPUB\]](#ref-EPUB) and OpenDocument [\[ODF\]](#ref-ODF) use: a program recognises the file from its first bytes, whatever its name.

<a id="ex-table-magic"></a>

| Offset | Bytes | Meaning |
| --- | --- | --- |
| 0 | 50 4B 03 04 | ZIP local file header |
| 8 | 00 00 | method: stored |
| 26 | 08 00 | name length: 8 |
| 28 | 00 00 | extra field length: 0 |
| 30 | mimetype | the entry's name |
| 38 | application/vnd.wsnp+zip | the entry's content, the media type |

*Table 2: Fixed Offsets at the Start of a ".wsnp" File*

<a id="ex-figure-dump"></a>

```text
0000 50 4b 03 04 14 00 00 08 00 00 .. .. .. .. .. .. PK..............
0010 .. .. 18 00 00 00 18 00 00 00 08 00 00 00 6d 69 ..............mi
0020 6d 65 74 79 70 65 61 70 70 6c 69 63 61 74 69 6f metypeapplicatio
0030 6e 2f 76 6e 64 2e 77 73 6e 70 2b 7a 69 70 ..    n/vnd.wsnp+zip..
```

*Figure 1: Example of the First Bytes*

(".." are the date, time and CRC, which vary.)

<a id="layout"></a>

## 4. Layout

<a id="ex-figure-layout"></a>

```text
mimetype          application/vnd.wsnp+zip (first, stored)
manifest.json     describes the file (Section 6)
signature.json    the signature of the manifest
                  (optional, 1.1; Section 12)
index.html        the page
assets/           every file the page uses, by kind:
  images/           pictures, icons, SVG, pictures of frames
                    from other sites
  styles/           stylesheets
  fonts/            fonts
  media/            video, audio, subtitles
  files/            files the page links to for download (PDF,
                    archives, office documents...), and anything
                    else
_wsnp/            the format's own files:
  offline.js        the offline scripts of the page (when it needs
                    them; a reader never runs them)
  offline-2.js ...  the offline scripts of a frame that needs a
                    different set
  preview.jpg       a picture of the page as it was on screen
                    (optional)
  original/         in an upgraded file, the manifest and the
                    signature it had before (Section 12.6):
    manifest.json
    signature.json    only if it was signed
```

*Figure 2: Entries of a ".wsnp" Archive*

- Every file of the page MUST be under "assets/", in one of the five folders. The folder is a convenience for people browsing an unzipped copy; readers MUST rely on the manifest's "media\_type", never on the folder.

- The folder "\_wsnp/" is reserved for the format's own files.

- The folders "app/", "data/" and "state/" belong to ".wsnpx" ([Section 8](#profiles)). A writer MUST NOT put entries under them in a ".wsnp".

- A reader MUST ignore entries it does not know, so later 1.x versions can add some.

<a id="paths"></a>

## 5. Paths

Every entry name MUST:

- use only the characters "A-Z a-z 0-9 . \_ - /";

- be relative: no leading "/", no empty segment, no "." or ".." segment;

- be at most 255 characters;

- be unique even when upper and lower case are treated as the same, so it unzips the same way on Windows and macOS.

References inside the page and its stylesheets are relative too: "index.html" refers to "assets/images/logo-1k3f9a.png", and a stylesheet in "assets/styles/" refers to "../fonts/serif-2b7c.woff2". A snapshot unzipped into a folder of any static web server works as is.

<a id="manifest"></a>

## 6. The Manifest

"manifest.json" is JSON [\[RFC8259\]](#ref-RFC8259) encoded in UTF-8. Readers MUST ignore fields they do not know. A field marked REQUIRED MUST be present with the type given here, and a reader MUST refuse a file in which one is absent or has another type. A field marked OPTIONAL may be absent; when present, it has the type given here. The fields are given here as for a ".wsnp"; [Section 8.1](#x-layout) says what differs in a ".wsnpx".

<a id="manifest-fields"></a>

### 6.1. Top-Level Fields

- **"format": "wsnp" (or "wsnpx")**

  REQUIRED.

- **"format\_version": string "major.minor"**

  REQUIRED. "1.0", or "1.1" for a signed file; "1.2" when "format" is "wsnpx"; see [Section 11](#versions).

- **"generator": object { name, version }**

  REQUIRED, with both "name" and "version" as strings. The program that wrote the file, e.g., { "name": "PageKeep", "version": "1.5.0" }.

- **"created": string, ISO 8601 [\[ISO8601\]](#ref-ISO8601)**

  REQUIRED. When the page was captured.

- **"title": string**

  REQUIRED. The original page's title (its title element, else its first h1 element, else its address).

- **"description": string**

  REQUIRED. The original page's description (the "description" meta element, else the "og:description" one); "" when it has none.

- **"source": object**

  REQUIRED. Where the page came from: "url" (REQUIRED), the address in the browser's tab, an absolute URL with the scheme "http", "https" or "file"; "canonical" (OPTIONAL), the page's canonical link, or ""; "language" (OPTIONAL), the page's "lang", or "".

- **"pages": array**

  REQUIRED. The pages of the file: \[{ entry, title, description, source }\], where "entry" is REQUIRED and the others are OPTIONAL; a ".wsnp" holds exactly one, whose "entry" is "index.html".

- **"preview": string**

  OPTIONAL. "\_wsnp/preview.jpg" when there is one.

- **"behaviors": array of strings**

  OPTIONAL. The registered names of the standard behaviours the pages use ([Section 7.2](#behaviour-set)). It grants nothing, and a reader MUST NOT refuse a file because of it: a value that is not an array, and an item that is not a registered name, are ignored.

- **"viewport": object { width, height, device\_pixel\_ratio }**

  REQUIRED, with "width" and "height" (REQUIRED) and "device\_pixel\_ratio" (OPTIONAL), all numbers. The browser window's size in CSS pixels, and its pixel ratio, at capture time.

- **"capture": object**

  OPTIONAL. How it was captured: "load\_whole\_page" (true when the page was scrolled through and "Load more" pressed first).

- **"converted\_from": object**

  OPTIONAL. Present when a program made the file from another format, such as a plain ZIP saved by PageKeep: "format" ("zip") and "tool" (the program named in the original's "snapshot.json", e.g., "Page Snapshot 1.0.0"). Facts the original did not record ("viewport", "capture") then hold defaults.

- **"files": array**

  REQUIRED. One entry per file of the archive except "mimetype" and "manifest.json" ([Section 6.2](#manifest-files)). From 1.1, "signature.json" is not listed either ([Section 12](#signing)), nor, in a ".wsnpx", is any entry under "state/" ([Section 8.8](#state)).

- **"failed": array**

  REQUIRED; \[\] when everything was saved. What could not be saved: \[{ url, reason }\]; those references were removed from the page.

<a id="manifest-files"></a>

### 6.2. Entries of "files"

- **"path": string**

  REQUIRED. The entry's name in the archive.

- **"original\_url": string**

  OPTIONAL. The address it was saved from, for files that came from the web.

- **"media\_type": string**

  REQUIRED. The type to serve it with ("text/css", "image/png"...).

- **"bytes": number**

  REQUIRED. Its size, uncompressed, a non-negative integer.

- **"sha256": string**

  REQUIRED. The SHA-256 [\[FIPS180-4\]](#ref-FIPS180-4) of its uncompressed bytes, as 64 lowercase hex digits.

- **"source": string**

  REQUIRED. How it was obtained, one of: "page" (the bytes the browser had already loaded), "tab" (requested by the tab from its own site), "network" (downloaded in the tab's context), "picture" (a picture the capture took, e.g., of a frame from another site), "generated" (made by the writer and not captured: "index.html", "\_wsnp/\*", the files of an application).

The manifest describes the file, not the page's behaviour: what the standard behaviours need (the recorded carousels, for instance) lives in the page itself, in script elements of type "application/json" that never run.

<a id="manifest-example"></a>

### 6.3. Example

<a id="ex-figure-manifest"></a>

```json
{
  "format": "wsnp",
  "format_version": "1.0",
  "generator": { "name": "PageKeep", "version": "1.5.0" },
  "created": "2026-09-29T14:45:12.345Z",
  "title": "Harbor Times - Local news",
  "description": "News from the harbor and the old town.",
  "source": {
    "url": "https://harbortimes.example/",
    "canonical": "https://harbortimes.example/",
    "language": "en"
  },
  "pages": [{
    "entry": "index.html",
    "title": "Harbor Times - Local news",
    "description": "News from the harbor and the old town.",
    "source": {
      "url": "https://harbortimes.example/",
      "canonical": "https://harbortimes.example/",
      "language": "en"
    }
  }],
  "preview": "_wsnp/preview.jpg",
  "viewport": {
    "width": 1280, "height": 800, "device_pixel_ratio": 1
  },
  "capture": { "load_whole_page": true },
  "files": [
    { "path": "index.html", "media_type": "text/html",
      "bytes": 48213, "sha256": "9f2c...", "source": "generated" },
    { "path": "assets/styles/site-1x05wni.css",
      "original_url": "https://harbortimes.example/site.css",
      "media_type": "text/css",
      "bytes": 10422, "sha256": "4b1e...", "source": "page" },
    { "path": "assets/images/logo-1qg48nw.svg",
      "original_url": "https://harbortimes.example/logo.svg",
      "media_type": "image/svg+xml",
      "bytes": 1804, "sha256": "c07a...", "source": "page" },
    { "path": "_wsnp/offline.js", "media_type": "text/javascript",
      "bytes": 21877, "sha256": "e5d3...", "source": "generated" },
    { "path": "_wsnp/preview.jpg", "media_type": "image/jpeg",
      "bytes": 142380, "sha256": "71aa...", "source": "generated" }
  ],
  "failed": [
    { "url": "https://cdn.example/old-banner.png",
      "reason": "HTTP 404" }
  ]
}
```

*Figure 3: A "manifest.json"*

<a id="page"></a>

## 7. The Page

- "index.html" is the page as it was on screen, with every reference to a saved file rewritten to its path in the archive. Opening it MUST NOT contact the network: the page's own scripts, "ping" attributes, cross-origin frames and every reference to something that could not be saved are removed. Links (the "href" of "a" elements) and canonical links keep their absolute addresses: they load nothing by themselves. A writer SHOULD also remove "meta" elements that reload the page or lead to another one ("http-equiv" "refresh").

- The page MUST NOT contain inline script. The only scripts it refers to are the format's own files in "\_wsnp/" (the writer's offline scripts, never the page's own), loaded with the "src" attribute of script elements; inline event handlers ("onclick=" ...) are removed. So a reader can show the page under a strict Content Security Policy [\[CSP3\]](#ref-CSP3) ([Section 10](#readers)). Data for the behaviours is in script elements of type "application/json", which never run.

- A frame of the page whose content could be read is saved inline (the "srcdoc" attribute of an "iframe" element). The relative references of such a document resolve against the address of the document that holds it [\[HTML\]](#ref-HTML), and it loads files of the archive by them: a reader MUST serve to frames, at any depth, the images, styles, fonts, media and other files of the snapshot as it serves them to the page. What holds for scripts of the page ([Section 7.1](#file-scripts), [Section 8.2.1](#executables)) and the rules of [Section 10](#readers) hold for frames too.

- Inline styles ("style" elements and "style" attributes) are allowed.

<a id="file-scripts"></a>

### 7.1. Scripts of the File and Standard Behaviours

The scripts in "\_wsnp/" are there for one use: a person who unzips the file and opens "index.html" in a browser gets a page whose tabs and carousels work. A reader cannot tell whether such a file holds what an honest writer put there or any other program, so it does not run it:

- A reader MUST NOT run any script that a ".wsnp" carries, whatever its path, the element that refers to it or its media type, in the page, in its frames or in a picture that is a document (SVG).

- A reader SHOULD give the page its behaviour with its own implementation of the standard behaviours ([Section 7.2](#behaviour-set)). It runs it in every document (the page, or a frame saved inline) that has a "script" element whose "src" leads to a file under "\_wsnp/", and in no other. It can do so by answering the request for that script with its own code, or by adding its own script and blocking the file's.

- The implementation is part of the reader, so it needs no permission from the user. It works from the markup of the page and from the recorded data in it, never uses the network, and treats recorded content as data: nothing in a recorded fragment is run.

- A writer that relies on a standard behaviour MUST mark the page as the markup contract of that behaviour describes, and MUST load a script of "\_wsnp/" in that document.

The files under "\_wsnp/" are listed in "files" and checked like any other. These rules also apply to the pages of a ".wsnpx"; what differs there is its application, which has its own folder and its own rules ([Section 8.2](#x-scripts)).

<a id="behaviour-set"></a>

### 7.2. Standard Behaviours

A standard behaviour is one that the registry of [Section 14.3](#iana-behaviours) lists. It has a stable name, a markup contract (the markup and recorded data it works from) and a description of what it does, written in a document of its own, and it is implemented by the reader. Script that a file carries is never a standard behaviour, whatever it is called or declares, and nothing a file says can add one.

Those documents [\[BEHAVIOURS\]](#ref-BEHAVIOURS) are part of this format and are normative. A reader SHOULD provide the registered behaviours; for each one it provides, it follows its document and these rules, which hold for all of them:

- A behaviour acts only on the markup its document names, in the document of the snapshot (the page, or a frame saved inline) that holds it.

- Recorded data is JSON in "script" elements of type "application/json", found by their "id". A behaviour whose data is absent or malformed does nothing.

- "Recorded HTML" is put into the page as markup. No script or event handler in it may run; the Content Security Policy of [Section 10](#readers) ensures this when it does not allow inline script.

- A behaviour only changes what is shown. Which tab or slide is open is not part of the state.

- When a click or a key press could belong to several behaviours, their documents say which takes it. A click or a key press that applies basic actions ([Section 7.3](#basic-actions)) belongs to none.

The first ones come from the offline library of PageKeep [\[PAGEKEEP\]](#ref-PAGEKEEP). The set is extended by registering a behaviour, which takes its document and one entry of the registry, not a new revision of this document. A new behaviour MUST:

- work from the page's markup and recorded data only;

- treat recorded content as data: nothing in it is run;

- use no network and no storage, and need no permission;

- change nothing in the file, signed or not: it changes only what is shown;

- leave the page readable where it is not available;

- not change what another standard behaviour does.

A published behaviour never changes its meaning. Its document MAY gain: what it adds MUST NOT change what a reader does with markup and recorded data that it covered before. Anything else is a new behaviour, with a new name.

Adding a behaviour only adds. It needs no new "format\_version", neither major nor minor ([Section 11](#versions)): a writer gives a file that uses it the version the file would have without it, and files made before stay as they are. A reader MUST ignore markup, recorded data and names of behaviours it does not know. It MUST NOT run a script of the file in their place, and MAY tell the user that some behaviour of the page is not available.

The manifest member "behaviors" ([Section 6.1](#manifest-fields)) is OPTIONAL. It lists the registered names of the behaviours the pages use, so a reader can tell what it lacks. A reader MUST NOT depend on it: a file may have none, as no file written before this revision has it, and what a reader runs is decided as [Section 7.1](#file-scripts) says. Listing a name grants nothing, and a name that is not registered is ignored.

<a id="basic-actions"></a>

### 7.3. Basic Actions

Basic actions let a page say in its markup what a click, a change of a form control, a key press or the pointer's presence changes in what is shown, without any script of the file: a reader makes the change with its own code. They are a small closed vocabulary of actions and a small closed set of triggers, defined here. A writer composes them as its page needs, and a new composition needs nothing, neither a registration nor a new revision; a new action or a new trigger needs a new revision of this document.

An element asks for actions with one of the attributes of [Table 3](#ex-table-triggers), each of which names a trigger. Attribute names that start with "data-wsnp-" are reserved for this document. A reader SHOULD apply basic actions, and one that does applies every trigger of the table as written here, and the rules of [Section 7.3.3](#action-applying). It applies them in every document of a snapshot (the page, or a frame saved inline) that holds the attribute, whether or not that document loads a script of "\_wsnp/". They need no permission, in a ".wsnpx" either, and a reader applies them whether or not an application is enabled. A writer MAY put in "\_wsnp/" a script that does the same for a person who opens the unzipped file; a reader does not run it ([Section 7.1](#file-scripts)).

A reader that does not know a trigger, because it was written before the trigger was defined or applies only some, MUST ignore the attribute of that trigger: the page stays as recorded, the element does what it would without the attribute, and it is never an error. The same holds for an attribute whose value it does not fully know. A reader that applies a trigger applies it as written here, with every action: a trigger that is half implemented would give a page a different view in each reader. A writer therefore SHOULD keep the page readable where the actions are not applied ([Section 7.3.8](#action-limits)).

<a id="ex-table-triggers"></a>

| Attribute | The actions are applied when | Defined in |
| --- | --- | --- |
| data-wsnp-click | the user clicks the element or what is inside it, or activates it from the keyboard | [Section 7.3.4](#action-click) |
| data-wsnp-change | the user changes the value or the checked state of a control (an "input", "select" or "textarea" element) | [Section 7.3.5](#action-change) |
| data-wsnp-key | the user presses a key named in the value while the focus is in the element, or anywhere in the document for "body" | [Section 7.3.6](#action-key) |
| data-wsnp-hover | the element becomes hovered: the pointer is over it, the keyboard focus is in it, or it was tapped; and they are put back when it stops being so | [Section 7.3.7](#action-hover) |

*Table 3: The Triggers*

The table is the registry of triggers: it is closed, and it can only grow by a new revision of this document, not by a registration. An element may have several of these attributes, which are independent of one another.

<a id="action-syntax"></a>

#### 7.3.1. Syntax

The value of "data-wsnp-click", "data-wsnp-change" and "data-wsnp-hover" is a list of actions; that of "data-wsnp-key" is a list of actions with the keys that start them ([Section 7.3.6](#action-key)). In ABNF [\[RFC5234\]](#ref-RFC5234), with the case-sensitive strings of [\[RFC7405\]](#ref-RFC7405):

```abnf
actions      = *ws action *ws *( ";" *ws action *ws ) [ ";" *ws ]
action       = show / hide / toggle / toggle-class / add-class /
               remove-class / next / previous / swap
show         = %s"show" 1*ws target
hide         = %s"hide" 1*ws target
toggle       = %s"toggle" 1*ws target
toggle-class = %s"toggle-class" 1*ws name 1*ws target
add-class    = %s"add-class" 1*ws name 1*ws target
remove-class = %s"remove-class" 1*ws name 1*ws target
next         = %s"next" 1*ws target
previous     = %s"previous" 1*ws target
swap         = %s"swap" 1*ws target 1*ws target
target       = "#" name
name         = 1*name-char
name-char    = %x21-3A / %x3C-7E / %xA1-167F / %x1681-1FFF /
               %x200B-2027 / %x202A-202E / %x2030-205E /
               %x2060-2FFF / %x3001-D7FF / %xE000-10FFFF
               ; any Unicode scalar value but ";", the controls
               ; and the white space characters
ws           = %x09 / %x0A / %x0C / %x0D / %x20
               ; the ASCII whitespace of HTML
```

The terminal values are Unicode code points, those of the attribute's value as the HTML parser gives it. A "name" is any sequence of Unicode scalar values that holds none of the following: ";" (U+003B); a control character (general category Cc: U+0000 to U+001F and U+007F to U+009F); or a character with the Unicode property White\_Space (U+0009 to U+000D, U+0020, U+0085, U+00A0, U+1680, U+2000 to U+200A, U+2028, U+2029, U+202F, U+205F and U+3000) [\[UNICODE\]](#ref-UNICODE). So a name may hold accented letters and any script. Only the five characters of "ws" separate the parts of a list. A reader does not use a programming language's own idea of white space to split or trim the value, which may differ: U+FEFF, for one, is part of a name.

A "target" names the first element of the same document whose "id" is equal to the "name". The "name" of a class is equal to a class of an element when it is equal to one of the parts of its "class" attribute, which HTML separates by ASCII white space. Both are compared code point for code point, with no Unicode normalization and no case folding: a letter written as one code point is not equal to the same letter written as a letter and a combining mark. A "name" is not a URL or a selector, so nothing in it is percent-decoded or unescaped. A writer writes a name in an action exactly as in the "id" or "class" it refers to.

Only elements with an "id" that is such a "name" can be targets: there are no selectors. An action has no condition, repetition, expression, address or stored value.

<a id="action-list"></a>

#### 7.3.2. The Actions

- **"show #x"**

  Removes the "hidden" attribute of x.

- **"hide #x"**

  Gives x the "hidden" attribute.

- **"toggle #x"**

  Does "show" when x has the "hidden" attribute, and "hide" when it has not.

- **"toggle-class c #x"**

  Adds the class c to x when x does not have it, and removes it when it does.

- **"add-class c #x"**

  Adds the class c to x. When x has it already, nothing changes, and that is not an error.

- **"remove-class c #x"**

  Removes the class c from x. When x does not have it, nothing changes, and that is not an error.

- **"next #g" and "previous #g"**

  The items of g are its child elements other than "script", "style" and "template" elements, and the current item is the first one without "hidden". "next" goes to the item after the current one and "previous" to the one before: that item loses "hidden" and every other item gets it. On the last item "next" does nothing, and on the first "previous" does nothing. When every item is hidden, "next" shows the first and "previous" the last.

- **"swap #r #t"**

  Replaces all the children of the region r with a copy of the content of t, a fragment recorded in the page as a "template" element [\[HTML\]](#ref-HTML). r is an element inside "body", other than a "script", "style" or "template" element, and does not contain t.

The copy that "swap" puts in is inert. Before it enters the document, the reader removes from it every "script" element (those of SVG included), every "base", "meta", "object" and "embed" element, and every attribute whose name starts with "on". Nothing in what remains is run, and nothing in it is loaded from outside the snapshot ([Section 10](#readers)). The content of a "template" is part of the page: the rules of [Section 7](#page) for scripts, event handlers and references hold for it too.

Besides "hidden", the classes, the children of a region and "aria-expanded" ([Section 7.3.3](#action-applying)), basic actions change nothing: none can set an event handler, a script, an address or any other attribute.

<a id="action-applying"></a>

#### 7.3.3. Reading and Applying a List

This section holds for every trigger. The reader reads the whole list and looks up every target before it applies the first action. When the value matches the syntax and every action can be applied to its targets, it applies them in order. Otherwise, when any action is unknown or malformed, names no element, or does not fit what it names (the "swap" rules), it applies none of them: it ignores the list, and what the user did has the effect it would have without the attribute. So a list is never half applied. An action that finds nothing to change ("show" on what is shown, "add-class" of a class that is there, "next" on the last item) does not stop the others. An action cannot name what an earlier action of the same list puts in the page. The sanitising of "swap" ([Section 7.3.2](#action-list)) is the same whichever trigger asks for it.

Accessibility. A class changes the look only: no action updates an attribute such as "aria-selected" or "aria-pressed", so a writer that uses one changes it with "swap", whose fragment records it, or leaves it out. When actions add or remove "hidden" on an element, the reader sets "aria-expanded", on each element of that document that has one of the attributes of [Table 3](#ex-table-triggers), "aria-expanded" and an "aria-controls" equal to the "id" of that element, to "true" when the element is now without "hidden" and to "false" when not. This holds when a hover is put back too. When "swap" removes the element that had the focus and puts in one with the same "id" that can take it, the reader SHOULD give it the focus.

A trigger never makes a reader leave the snapshot, load a file, use the network or run a script: the actions are the whole of what it can do.

<a id="action-click"></a>

#### 7.3.4. Click

A click activates the closest element, from the one clicked up to the root, that has "data-wsnp-click" or is an "a" or "area" element with "href", or a "button", "input", "select", "textarea", "label" or "summary" element. Actions are applied only when that element has "data-wsnp-click", so a link or a control inside it keeps what it does. When they are applied, the reader cancels what the click would otherwise do: following a link, or submitting or resetting a form. When they are not (the list is ignored), the click does what it would do without the attribute.

Keyboard. A browser already turns Enter and Space on a "button", and Enter on a link, into a click. A writer SHOULD put the attribute on a "button" element of type "button". When a value that matches the syntax is on an element other than "a" or "area" with "href", "button", "input", "select", "textarea" and "summary", one that a "swap" put in included, the reader MUST make that element operable from the keyboard: it gives it "tabindex" 0 when it cannot take the focus, and treats Enter and Space pressed while it has the focus as a click. A writer SHOULD give such an element "role" "button".

<a id="action-change"></a>

#### 7.3.5. Change

"data-wsnp-change" holds a list of actions. They are applied when the user changes the value or the checked state of an "input", a "select" or a "textarea" element: when the browser fires the "change" event [\[HTML\]](#ref-HTML) for what the user did. That event comes when a choice is made (a select, a checkbox, a radio button that becomes checked, not the one that stops being so) and, for a field of text, when the user commits it (usually by leaving the field), not at each key. A change made by a script, by resetting a form or by a reader that puts back the state of a field ([Section 8.8](#state)) fires no event the user made and applies no actions, and nothing is applied when the page is loaded: the page is shown as recorded, and a writer records the view that goes with the values it records.

The attribute may be on the control or on any element that contains it, such as the "fieldset" of a group of radio buttons. The reader takes the closest element, from the control up to the root, that has the attribute, and applies its list as [Section 7.3.3](#action-applying) says. There is nothing to cancel: the change stays. The native controls already work from the keyboard, and the reader changes nothing about their focus.

Choosing by value. In the value of "data-wsnp-change" only, the text "{value}" in a name (of a target or of a class) stands for the value of the control that changed. That is the "value" of an "input" (the text typed, or the "value" attribute of a radio button or a checkbox, which is "on" when it has none, whether it is checked or not) or of a "textarea", and the value of the selected option of a "select" (the first when several are selected). The replacement is made after the list has been read, and in names only. So the value never adds an action, an element or a separator to the list: whatever it holds, it becomes part of one name. In "data-wsnp-click" and the other attributes, "{value}" is just text, as in any name.

When the name that results is not a "name" (the value is empty, or holds ";", a control character or white space), or is the "id" of no element, the action is *skipped*: it finds nothing to change, as "show" does on what is shown, and the other actions are applied. That is the one case in which an action that names no element does not make the reader ignore the list: a name with no "{value}" that names no element does. An element that is there but does not fit (a "swap" whose second target is not a "template") makes the reader ignore the list, as [Section 7.3.3](#action-applying) says. The names are compared code point for code point, as every name is, and there is nothing else: no expression, no part of a value, no conversion, no test.

A writer SHOULD NOT put the control inside the region of a "swap" that its own change makes.

<a id="action-key"></a>

#### 7.3.6. Key

"data-wsnp-key" holds one or more *key bindings*: the keys that start a list of actions, and the list. In ABNF [\[RFC5234\]](#ref-RFC5234), with the rules "action" and "ws" of [Section 7.3.1](#action-syntax):

```abnf
key-bindings = *ws binding *ws *( ";" *ws ( binding / action ) *ws )
               [ ";" *ws ]
binding      = key-set *ws ":" *ws action
key-set      = key *( "," key )
key          = %s"Enter" / %s"Escape" / %s"Space" /
               %s"ArrowLeft" / %s"ArrowRight" /
               %s"ArrowUp" / %s"ArrowDown" /
               %s"Home" / %s"End" / %s"PageUp" / %s"PageDown" /
               %x61-7A / %x30-39
               ; a lowercase ASCII letter or a digit
```

A binding starts at a key set; the actions that follow it, up to the next key set, belong to it. The first item of the value is a binding, and a key set has no white space inside. The names are those of the "key" values of UI Events [\[UIEVENTS\]](#ref-UIEVENTS) ("Space" stands for " "), and a letter or a digit is the character the key produces: a binding for "a" does not apply on a keyboard layout where that key gives another letter. A letter is written in lowercase; the reader lowercases an ASCII letter it receives, so the binding applies when Caps Lock is on. The set of keys is closed, like the one of actions; "Tab" is not in it, so the attribute can never take the focus from a user. A value that does not match the syntax is ignored whole, and a binding whose actions cannot be applied ([Section 7.3.3](#action-applying)) applies none.

The trigger is the "keydown" event of the key [\[UIEVENTS\]](#ref-UIEVENTS) whose target is the element or an element inside it: the element that has the focus, or the "body" element when nothing has. The attribute on "body" (or "html") therefore sees every key pressed in the document, and on another element only while the focus is inside it. The reader does not give the focus to anything because of this attribute. The reader follows these rules, in this order:

1. Modifiers. A key press while Control, Alt, AltGraph, Meta or Shift is held, and one that is part of an IME composition ("isComposing"), applies nothing. The keys with a modifier belong to the browser, the system and the user's input method.

2. Fields. When the target is an "input" element of any type, a "textarea", a "select" or an editable element, only "Escape" can apply a binding: every other key belongs to the field. When the target is an "a" or "area" element with "href", a "button", a "summary" or an element made operable by "data-wsnp-click" ([Section 7.3.4](#action-click)), "Enter" and "Space" belong to it, so that pressing them still clicks it; its other keys can apply a binding.

3. The binding. From the target up to the root, the reader looks for the first element that has "data-wsnp-key", whose value matches the syntax and that has a binding naming the key. An element whose value does not match, or has no binding for the key, is passed over: an inner binding for Enter does not hide an outer one for Escape. When several bindings of one value name the key, the first is used. When no element has one, the key does what it would do.

4. The actions. The list of that binding is applied as [Section 7.3.3](#action-applying) says. When it is applied, the reader cancels what the key would otherwise do (scrolling, moving a caret), and no other handler of the reader takes the key. When it is not, the key does what it would do, and the search goes no further up.

5. Repeats. While a key is held, the browser repeats the "keydown" event with "repeat" true. A repeat finds the binding and cancels the key's action as the first press did, but applies nothing again: a binding runs once for each press. The "keyup" event and the text a key types are not used.

A writer SHOULD say the keys it binds to people (the "aria-keyshortcuts" attribute is for that) and SHOULD NOT depend on a key as the only way to reach content.

<a id="action-hover"></a>

#### 7.3.7. Hover

"data-wsnp-hover" holds a list of actions that is put back when the element stops being hovered. The list MUST NOT contain "swap", which changes the children of a region and cannot be put back; a list that does is not valid and is ignored. The element is *hovered* while at least one of these holds:

- The pointer is over it or over what is inside it, as "enter" and "leave" events of Pointer Events [\[POINTEREVENTS\]](#ref-POINTEREVENTS) tell, for a mouse or a pen. The events of a touch pointer do not count: they come at every touch, and while the user scrolls.

- The keyboard focus is in it: the element or an element inside it has the focus and the focus is one the browser shows (":focus-visible" [\[SELECTORS4\]](#ref-SELECTORS4)), which is the focus that came from the keyboard. The focus that a click gave to a button or a link does not count, so that what a pointer opened does not stay open after the pointer leaves.

- It was tapped: a click made by a touch pointer was on the element or inside it, and no click by a touch pointer has been outside it since. A tap inside again changes nothing. This is how a device without a pointer that hovers reaches what the attribute shows.

When the element becomes hovered (none of these held before, one holds now), the reader reads the list, looks up its targets and applies it as [Section 7.3.3](#action-applying) says, and notes every change it makes: for each element, the "hidden" attribute and each class that went from one value to another. When the element stops being hovered (none holds now), the reader goes through the notes in reverse order and puts each one back to the value it had, unless the element no longer has the value the actions gave it: something else changed it since (a click, a key, another hover) and that stays. So leaving undoes what entering did, and no more: "show" of an element that was shown changed nothing, and leaving does not hide it. The list is read when the element becomes hovered, never again, and it is not applied again while the element stays so (the pointer moving inside, the focus moving from one element to another inside, or both the pointer and the focus being there). Nothing is applied when the page is loaded, even when the pointer is over the element.

Keyboard. The attribute MUST work from the keyboard. A writer SHOULD put it on an element that can take the focus, such as a link or a button, or that holds one. When a value that is valid is on an element that cannot take the focus and holds no element that can (at that moment), the reader MUST give it "tabindex" 0. An element with "tabindex" "-1" is left as it is.

What a hover shows SHOULD be inside the element, or the pointer, leaving the element to reach it, makes it go; the same holds for the tap. A writer who wants a way to dismiss it that does not move the pointer can add a "data-wsnp-key" binding for "Escape" to the same element: what that hides stays hidden when the element stops being hovered, because it no longer has the value the hover gave it. A writer SHOULD NOT give an element that a tap activates both this attribute and "data-wsnp-click": the tap makes both.

<a id="action-limits"></a>

#### 7.3.8. Views, State and Writers

What basic actions change is a view. It changes nothing in the file, it is not part of the state ([Section 8.8](#state)), and opening the file again shows the page as saved. A writer SHOULD NOT put form fields, or text a user is expected to mark, in a "template" or in the region of a "swap": the next "swap" discards what was typed there, and the state may not find the place again.

A writer SHOULD keep the page readable where the actions are not applied: the content that only a hover, a key or a change of a control shows is also reachable in some other way (not "hidden", or behind a control that "data-wsnp-click" opens), and the page's styles do not keep on screen an element that has "hidden".

The list of actions and the set of triggers can only grow by a new revision of this document. That needs no new "format\_version": a reader ignores an attribute it does not fully know.

For example, a button that opens and closes a part of the page, and a set of pictures with arrows (the examples of the other triggers follow the explanation of each):

```html
<button type="button" data-wsnp-click="toggle #more"
        aria-expanded="false" aria-controls="more">Details</button>
<div id="more" hidden>...</div>

<button type="button" data-wsnp-click="previous #pics">Back</button>
<button type="button" data-wsnp-click="next #pics">Next</button>
<div id="pics">
  <img src="assets/images/one.jpg" alt="One">
  <img src="assets/images/two.jpg" alt="Two" hidden>
</div>
```

A select that shows the part with the chosen value, a checkbox that opens a part, and radio buttons that mark the chosen one with a class (the group's "fieldset" holds the attribute):

```html
<select id="size"
        data-wsnp-change="hide #size-small; hide #size-large;
                          show #size-{value}">
  <option value="">Choose a size</option>
  <option value="small">Small</option>
  <option value="large">Large</option>
</select>
<div id="size-small" hidden>20 cm</div>
<div id="size-large" hidden>40 cm</div>

<label>
  <input type="checkbox" data-wsnp-change="toggle #gift"> A gift
</label>
<div id="gift" hidden>Write the card here.</div>

<fieldset data-wsnp-change="remove-class chosen #tea;
          remove-class chosen #coffee; add-class chosen #{value}">
  <label id="tea">
    <input type="radio" name="drink" value="tea"> Tea</label>
  <label id="coffee">
    <input type="radio" name="drink" value="coffee"> Coffee</label>
</fieldset>
```

Arrow keys and Escape for the whole page, and Escape inside a panel only:

```html
<body data-wsnp-key="ArrowLeft: previous #pics;
                     ArrowRight: next #pics;
                     h: show #help; Escape: hide #help">
<div id="pics">
  <img src="assets/images/one.jpg" alt="One">
  <img src="assets/images/two.jpg" alt="Two" hidden>
</div>
<p id="help" hidden>Arrows: pictures. Escape: close this.</p>

<div id="panel" data-wsnp-key="Escape: hide #panel">
  <button type="button">First</button>
  <a href="https://example.org/">Second</a>
</div>
</body>
```

A menu that opens under the pointer or the keyboard focus, and a note that follows a word:

```html
<ul>
  <li data-wsnp-hover="show #sub; add-class open #products">
    <a id="products" href="products.html">Products</a>
    <ul id="sub" hidden>
      <li><a href="alpha.html">Alpha</a></li>
      <li><a href="beta.html">Beta</a></li>
    </ul>
  </li>
</ul>

<span data-wsnp-hover="show #note">price*</span>
<small id="note" hidden>*per month</small>
```

<a id="profiles"></a>

## 8. Profiles: ".wsnp" and ".wsnpx"

As ".xlsx" and ".xlsm" share one container and differ in what they may contain (macros), the WSNP family has two profiles, told apart by the extension *and* by the "mimetype" entry. A ".wsnp" is a photograph of a page that never changes, and nothing that ships in it is run by a reader. A ".wsnpx" is a living copy and, when it carries an application, a program.

<a id="ex-table-profiles"></a>

|  | ".wsnp" | ".wsnpx" |
| --- | --- | --- |
| Purpose | one page, to read offline | a page the user filled in or marked; or an application (questionnaires, forms, dashboards, programs with scripts of their own) |
| Media type | application/vnd.wsnp+zip | application/vnd.wsnp.x+zip |
| "format" in the manifest | "wsnp" | "wsnpx", or "wsnp" for a ".wsnp" that only gained state |
| Changes after it is made | none | kept in "state/", apart from the original |
| Scripts of the file | never run | only the application's, in "app/", when the user allows them |
| Pages | exactly one | one or more |
| Readers | any WSNP reader | a ".wsnpx"-aware reader only |

*Table 4: The Two Profiles*

A ".wsnpx" has three layers, and keeping them apart is what lets a user change a signed page without breaking its signature, and share it without what they typed:

<a id="ex-table-layers"></a>

| Layer | Entries | Rule |
| --- | --- | --- |
| Original | "manifest.json", "signature.json", the pages, "assets/", "\_wsnp/" | described and hashed by the manifest, which can be signed; using the file never changes it |
| State | "state/" | what the user changed and what the application wrote; has its own hashes; changing it leaves the original and its signature as they were |
| Application (optional) | "app/", "data/" and the "app" object | described by the manifest like the original; its scripts run only with the user's permission |

*Table 5: The Three Layers of a ".wsnpx"*

A ".wsnpx" with no application is valid: a page the user filled in or marked. No permission is needed for it, since the reader's own code records the state and no code of the file runs. A ".wsnpx" may also be an application with no captured page at all.

A reader that only knows ".wsnp" MUST refuse a ".wsnpx" and say that it is a ".wsnpx" (a filled-in copy or an application) that it cannot open, as office programs warn about macros, never "broken file".

Everything in Sections [2](#container) to [7](#page) and [9](#password) to [12](#signing) applies to ".wsnpx" too, except what this section changes.

<a id="x-layout"></a>

### 8.1. Layout and Manifest of a ".wsnpx"

<a id="ex-figure-x-layout"></a>

```text
mimetype          application/vnd.wsnp.x+zip (first, stored)
manifest.json     describes the original and the application
signature.json    the signature of the manifest (optional)
index.html        the first page (other pages: any .html file
                  listed in "pages")
assets/           the pages' files, as in a .wsnp
_wsnp/            the format's own files, as in a .wsnp
app/              the application (optional): its scripts, styles,
                  pictures and fonts
data/             the initial data of the application (optional):
                  JSON, text, CSV...
state/            the state (optional):
  state.json      what the user changed
  data/           the files the application wrote
  signature.json  the signature of the state (optional)
```

*Figure 4: Entries of a ".wsnpx" Archive*

Every entry other than "mimetype", "manifest.json", "signature.json" and those under "state/" MUST be listed in "files". Entries under "state/" MUST NOT be listed there.

The "format" field of the manifest tells which of two kinds of manifest the file has:

- **"wsnpx"**

  The manifest was written for a ".wsnpx". A writer MUST give it "format\_version" "1.2".

- **"wsnp"**

  The manifest of a ".wsnp", byte for byte, with its "signature.json" if it had one, in a ".wsnpx" that adds only state ([Section 8.7](#x-conversion)). Its "format\_version" stays "1.0" or "1.1". Such a file has no application: a reader MUST ignore an "app" field in it and MUST NOT run any of its scripts.

An application need not come from a captured page. In a manifest whose "format" is "wsnpx", the fields "created", "source", "viewport" and "failed" are therefore OPTIONAL; when present, they have the types of [Section 6.1](#manifest-fields). The other fields required there stay REQUIRED. "pages" may list several pages, each { entry, title, description, source }; "source" is absent for a page that was not captured.

The manifest adds "app", an object. It is OPTIONAL in a ".wsnpx" and REQUIRED when any entry is under "app/". Its members:

- **"id": string**

  REQUIRED. The application's identifier: two or more labels separated by ".", each of lowercase ASCII letters, digits and hyphens, neither starting nor ending with a hyphen; at most 255 characters. By convention a domain name the author controls, reversed, and a name ("org.example.quiz").

- **"name": string, "version": string, "description": string**

  REQUIRED. The name, version and purpose of the application (in one or two sentences), shown to the user before its scripts run.

- **"entry": string**

  OPTIONAL. The page opened first (default: the "entry" of the first of "pages").

- **"permissions": array**

  REQUIRED; \[\] when it needs none. What it asks for beyond running offline, one object for each permission ([Section 8.4](#x-permissions)).

- **"own\_fields": boolean**

  OPTIONAL (default false). True when the application keeps the content of its own form fields: while it runs, the reader neither records nor restores form fields ([Section 8.8.3](#state-fields)).

Each object of "permissions" has these members:

- **"name": string**

  REQUIRED. The permission, no two objects with the same one.

- **"required": boolean**

  REQUIRED. True when the application does not work without it.

- **"reason": string**

  REQUIRED, not empty. Why it is asked for, shown to the user.

- **"origins": array of strings**

  REQUIRED, not empty, when "name" is "network", and absent otherwise. The origins it may contact: each "https://" followed by a host and an optional port, or "http://localhost" with an optional port; no path, query or wildcard.

<a id="ex-figure-x-manifest"></a>

```json
{
  "format": "wsnpx",
  "format_version": "1.2",
  "generator": { "name": "Example Packer", "version": "1.0.0" },
  "title": "Quiz",
  "description": "A short quiz that works offline.",
  "pages": [{ "entry": "index.html", "title": "Quiz" }],
  "app": {
    "id": "org.example.quiz",
    "name": "Quiz",
    "version": "1.2.0",
    "description": "Asks ten questions and keeps your best score.",
    "permissions": [
      { "name": "storage", "required": false,
        "reason": "Keep your best score on this computer." },
      { "name": "network", "required": false,
        "reason": "Fetch new questions.",
        "origins": ["https://questions.example.org"] }
    ]
  },
  "files": [
    { "path": "index.html", "media_type": "text/html",
      "bytes": 1042, "sha256": "1d0c...", "source": "generated" },
    { "path": "app/main.js", "media_type": "text/javascript",
      "bytes": 5120, "sha256": "83aa...", "source": "generated" },
    { "path": "data/questions.json",
      "media_type": "application/json",
      "bytes": 2210, "sha256": "0f4e...", "source": "generated" }
  ]
}
```

*Figure 5: The "manifest.json" of an Application with No Captured Page*

<a id="x-scripts"></a>

### 8.2. Scripts

- The scripts of an application MUST be files under "app/", listed in "files" with their SHA-256 and "text/javascript". Loading code from the network is forbidden, even with the "network" permission: every line of the application that runs is in the file and covered by its hashes.

- Pages load them with the "src" attribute of script elements (classic or of type "module"), and modules import each other by relative paths. Inline scripts and inline event handlers stay forbidden, so readers can keep "script-src 'self'".

- Scripts MUST NOT build code from strings ("eval", "new Function", "setTimeout" with a string): readers do not allow "'unsafe-eval'". WebAssembly modules [\[WASM\]](#ref-WASM) in "app/" MAY be used; readers that allow them add "'wasm-unsafe-eval'".

- The application talks to the reader only through the reader API of [Section 8.5](#x-api); it sees nothing of the reader, of other snapshots or of the user's computer.

- The sandbox the application runs in ([Section 8.6](#x-policy)) has no "localStorage", "sessionStorage", IndexedDB or cookies (using them throws "SecurityError"), no "eval" ("EvalError"), no workers (starting one from a file of the snapshot throws "SecurityError"), no service workers, no form submission, no new windows and no navigation of the reader's window. An application MUST NOT depend on any of them. Workers are left to a later version.

- A writer SHOULD NOT copy a site's own scripts into "app/": they expect their server and would fail offline. ".wsnpx" scripts are written for the snapshot.

<a id="executables"></a>

#### 8.2.1. What May Be Executed

In a ".wsnp", no entry of the file is executed. In a ".wsnpx", a script element (or an "import") may lead to execution only when it names a file under one of two folders:

- **"app/"**

  The bytes of the file are executed (JavaScript and WebAssembly), only when the file is listed in "files" and the user has enabled the application.

- **"\_wsnp/"**

  What is executed is the reader's own implementation of the standard behaviours ([Section 7.1](#file-scripts)), never the bytes of the file. It needs no permission.

A reader MUST NOT execute any other entry, whatever refers to it and whatever its name or "media\_type": not those of "assets/", "data/" or "state/", nor the HTML, SVG or other documents of the archive by way of code inside them. For example, it serves what is not an executable file of "app/" with a media type that is not a script's and with "X-Content-Type-Options: nosniff" [\[FETCH\]](#ref-FETCH), never serves "state/" entries as files of the snapshot, and applies its Content Security Policy to every document it serves.

<a id="x-opening"></a>

### 8.3. Opening: The User Decides

- A reader MUST open a ".wsnpx" with its application off, showing its pages with their state ([Section 8.8](#state)), and, when the file has an application, a bar naming it ("name", "version", "description") and each permission it asks for, with its reason, whether it is required and, for "network", the origins; with a control to enable it.

- The scripts of the application run only after the user enables it. The user accepts all of the permissions or only some. When a required one is refused, the application MUST NOT run; the reader goes on showing the original. An optional one refused does not stop it: the application learns from "info" ([Section 8.5](#x-api)) what it was granted.

- A permission the reader does not know is shown as unknown and is not granted; when it is required, the application MUST NOT run.

- The reader MAY remember the choice for that exact application: the SHA-256 of the bytes of "manifest.json", which covers every file of the original and of the application. Changes of the state do not affect it; for any other change it asks again.

- A file whose hashes do not match its manifest MUST never run its scripts.

- The user can turn the application off again at any time.

- A signature ([Section 12](#signing)), even from a trusted signer, MUST NOT enable the scripts by itself.

<a id="x-permissions"></a>

### 8.4. Permissions

With no permission, an application runs offline, reads the data of the file, changes it in the state, asks the user to pick files of theirs and prints ([Section 8.5](#x-api)). It can ask for:

<a id="ex-table-permissions"></a>

| Permission | What the reader grants |
| --- | --- |
| storage | keep data between openings in the reader's own store, outside the file, through "storage.\*" ([Section 8.9](#stored-data)) |
| save | ask the reader to write the state into the file ("save"), after the user confirms; without it the state is written only when the user asks the reader to |
| download | offer files to the user ("download"), who chooses where to save them |
| clipboard | write text to the clipboard, only in answer to an action of the user |
| network | contact the origins of its "origins", and only those ("connect-src"); never to load code |

*Table 6: Permissions*

A reader grants only the permissions it knows and the user accepted; the others are refused.

<a id="x-api"></a>

### 8.5. The Reader API

The application runs in a sandboxed frame without "allow-same-origin", so it has no storage of its own. It asks the reader with "window.parent.postMessage", and the reader answers the same way. Both use the target origin "\*", since the frame's origin is opaque, so each side MUST check which window a message comes from.

<a id="ex-figure-api"></a>

```javascript
// request
{ wsnpx: 1, id: 7, call: 'storage.get', args: { key: 'notes' } }

// answer
{ wsnpx: 1, id: 7, result: { value: 'buy milk' } }

// answer, on error
{ wsnpx: 1, id: 7, error: 'not allowed' }
```

*Figure 6: A Request and Its Possible Answers*

"id" is a number or a string the application chooses, which the answer repeats. "error" is one of "unknown call", "bad request", "not allowed", "not found", "too large" and "failed".

<a id="ex-table-calls"></a>

| Call and arguments | Result | Permission |
| --- | --- | --- |
| info | { reader, version, permissions, calls }: the reader's name and version, the names of the permissions granted, the names of the calls it answers | none |
| data.list | { files: \[{ path, bytes, media\_type, written }\] }: the files under "data/" and those the application wrote ("written" true) | none |
| data.read { path, type } | { text }, or { bytes } when "type" is "bytes": the file as "data.write" left it, else as it is in the archive | none |
| data.write { path, text } or { path, bytes } | {}: changes the state in memory ([Section 8.8.5](#state-data)) | none |
| file.open { accept, multiple } | { files: \[{ name, media\_type, bytes }\] }: the files the user picked, \[\] when none | none |
| print | {}: the reader prints the page shown, through a dialog the user confirms | none |
| save | { saved }: true when the user confirmed and the file was written | "save" |
| storage.get { key } | { value }, null when there is none | "storage" |
| storage.set { key, value }, storage.remove { key } | {} | "storage" |
| download { name, media\_type, text } or { name, media\_type, bytes } | { saved } | "download" |
| clipboard.write { text } | {} | "clipboard" |

*Table 7: Calls of the Reader API*

- A "path" of "data.\*" starts with "data/" and follows [Section 5](#paths); "data.write" refuses one that differs only in case from a file of "data/" or "state/data/".

- "accept" (OPTIONAL) is a list of media types or extensions, and "multiple" (OPTIONAL) a boolean. For "file.open" a reader MUST let the user choose in a file dialog and read nothing they did not choose; "name" is the file's name without its folder.

- Values are anything structured clone accepts [\[HTML\]](#ref-HTML); "bytes" is a Uint8Array.

- A reader MUST answer only calls from the frame in which it enabled the application, and refuse calls that need a permission not granted.

- New calls come in later minor versions; an application calls "info" first and relies only on the calls it lists.

<a id="x-policy"></a>

### 8.6. Security Policy of a ".wsnpx"

As in [Section 10](#readers), with scripts from the file only, and the network opened only to the origins of the "network" permission when it is granted:

```text
default-src 'self' data:; script-src 'self';
style-src 'self' 'unsafe-inline' data:;
connect-src 'self' <origins of "network", when granted>
```

(plus "'wasm-unsafe-eval'" in "script-src" for readers that allow WebAssembly). The frame's sandbox is "allow-scripts", plus "allow-modals" when the reader wants to allow "alert" and "confirm". A reader MUST NOT add "allow-same-origin", "allow-forms", "allow-popups", "allow-top-navigation", "allow-top-navigation-by-user-activation" or "allow-downloads": downloads go through the reader API.

The policy does not govern navigation or WebRTC; the rules of [Section 10](#readers) for them are part of this one.

<a id="x-conversion"></a>

### 8.7. From One to the Other

- **Filling in or marking a ".wsnp"**

  A ".wsnp" never changes. A reader that saves what the user changed in it makes a ".wsnpx": the same entries, byte for byte, except "mimetype", which takes the ".wsnpx" media type, plus "state/". "manifest.json" and "signature.json" are untouched, so the signature stays valid. Removing "state/" and restoring "mimetype" gives the ".wsnp" again.

- **Adding an application**

  A program that adds an application to a ".wsnp" changes "mimetype", "format" and "format\_version", and adds "app/", "data/" and "app". The manifest changes, so [Section 12.5](#resigning) applies; the page stays as it was.

- **Removing an application**

  Removing "app/", "data/", "state/", "app" and the extra pages turns a ".wsnpx" back into a ".wsnp" when what a ".wsnp" requires is there ([Section 6.1](#manifest-fields), and one page, "index.html"). [Section 12.5](#resigning) applies.

<a id="state"></a>

### 8.8. The State

The state is what was changed after the file was made: what the user typed, ticked, chose, highlighted and noted, and the files the application wrote. Only a ".wsnpx" has one, and it is optional. The reader records it with its own code, as it runs the standard behaviours, so recording it needs no permission.

<a id="state-entries"></a>

#### 8.8.1. Entries

- **"state/state.json"**

  REQUIRED when any entry is under "state/". UTF-8 JSON [\[RFC8259\]](#ref-RFC8259) of at most 16 MiB.

- **"state/data/..."**

  The files the application wrote ([Section 8.8.5](#state-data)).

- **"state/signature.json"**

  OPTIONAL. The signature of the state ([Section 8.8.7](#state-signature)).

A reader ignores other entries under "state/" and members of "state.json" that it does not know.

<a id="state-json"></a>

#### 8.8.2. The "state.json" Object

- **"state\_version": string "major.minor"**

  REQUIRED. "1.0". The rule of [Section 11](#versions) applies.

- **"manifest\_sha256": string**

  REQUIRED. The SHA-256 of the bytes of "manifest.json" of this file, in lowercase hex. It binds the state to its original.

- **"saved": string, ISO 8601 [\[ISO8601\]](#ref-ISO8601)**

  OPTIONAL. When the state was written.

- **"generator": object { name, version }**

  OPTIONAL. The program that wrote it.

- **"pages": array**

  REQUIRED. One object for each page with something recorded: "entry" (REQUIRED, the page), and "fields" ([Section 8.8.3](#state-fields)), "highlights" and "notes" ([Section 8.8.4](#state-marks)), arrays, each OPTIONAL.

- **"files": array**

  REQUIRED. One object for each entry under "state/data/": "path", "media\_type", "bytes" and "sha256", all REQUIRED, as in [Section 6.2](#manifest-files).

<a id="ex-figure-state"></a>

```json
{
  "state_version": "1.0",
  "manifest_sha256": "5d7a...",
  "saved": "2026-12-14T10:15:00Z",
  "generator": { "name": "Example Reader", "version": "2.0.0" },
  "pages": [{
    "entry": "index.html",
    "fields": [
      { "at": { "tag": "input", "type": "text", "name": "fullname" },
        "value": "Ana Lima" },
      { "at": { "tag": "input", "type": "radio",
                "name": "q1", "value": "yes" },
        "checked": true },
      { "at": { "tag": "select", "id": "country" },
        "selected": [2] },
      { "at": { "tag": "textarea", "index": 1, "frame": [0] },
        "value": "Done." }
    ],
    "highlights": [
      { "id": "h1", "start": 1204, "exact": "the old town",
        "prefix": "harbor and ", "suffix": ".",
        "color": "yellow", "note": "Ask about this." }
    ],
    "notes": [
      { "id": "n1", "text": "Read again on Friday." }
    ]
  }],
  "files": [
    { "path": "state/data/answers.json",
      "media_type": "application/json",
      "bytes": 27, "sha256": "b90c..." }
  ]
}
```

*Figure 7: A "state.json"*

<a id="state-fields"></a>

#### 8.8.3. Form Fields

The fields recorded are "input" elements (except those of type "password", "file", "hidden", "button", "submit", "reset" and "image"), "textarea" and "select" elements, and other elements whose "role" is "checkbox", "switch" or "radio". A field is recorded when its state differs from the one it has in the page as saved in the file. A writer of state MUST NOT record a password or a chosen file, and SHOULD NOT record a field whose "autocomplete" attribute asks for a password, a one-time code or payment card data.

Each object of "fields" has "at", which says where the field is, and exactly one of:

- **"value":**

  string, the content of a text-like "input" or of a "textarea".

- **"checked":**

  boolean, for a check box, a radio button or an element with one of the roles above.

- **"selected":**

  array of the positions (from 0) of the chosen "option" elements of a "select".

"at" is an object with these members:

- **"tag":**

  REQUIRED. The element's local name, in lower case.

- **"type":**

  REQUIRED for an "input": its type ("text" when it has none).

- **"role":**

  REQUIRED for an element recorded because of its role.

- **"id":**

  the element's "id"; a writer gives it when the element has one.

- **"name":**

  its "name"; given when it has one and there is no "id".

- **"value":**

  for a check box or radio button located by name: its "value" attribute ("on" when it has none).

- **"index":**

  which of the elements that match the other members, from 0 (default 0).

- **"frame":**

  for a field inside frames saved inline: the positions (from 0) of the "iframe" elements to go through, among the "iframe" elements of each document.

To find the field, a reader takes the page, goes into the frames of "frame", takes the elements, in document order, whose local name is "tag" and whose type and role are those given; keeps those with the "id" given, or else with the "name" (and "value") given; and takes the one at "index".

A reader MUST apply the fields after the page has loaded, in the order of the array, setting the DOM property (for a role, activating the element when "aria-checked" differs) and then dispatching "input" and "change" events, so that the standard behaviours show what depends on an answer before the next field is looked for. A field that is not found is left out, MUST be kept when the state is saved again, and the user SHOULD be told that part of the state could not be placed. Every string of the state is text: a reader MUST NOT treat any of it as HTML, CSS, script or an address to load.

While an application with "own\_fields" true runs, the reader neither records nor applies fields, and keeps those already in the state.

<a id="state-marks"></a>

#### 8.8.4. Highlights and Notes

The text of a page is the data of the text nodes of its body, in document order, joined, leaving out those inside "script", "style", "noscript" and "template" elements. Positions in it are counted in UTF-16 code units, as the DOM does.

An object of "highlights" marks a passage of that text:

- **"id":**

  REQUIRED, a string, unique in the page's list.

- **"exact":**

  REQUIRED, the passage.

- **"start":**

  REQUIRED, its position.

- **"prefix", "suffix":**

  REQUIRED, the text just before and after it, at most 32 code units each ("" at an end of the text).

- **"color":**

  OPTIONAL, "yellow" (the default), "green", "blue" or "pink".

- **"note":**

  OPTIONAL, a string about the passage.

- **"frame":**

  OPTIONAL, as in [Section 8.8.3](#state-fields).

The passage is the one at "start" when the text there is "exact", with "prefix" before and "suffix" after it; else the only place where the three follow each other; else the highlight is not placed. An object of "notes" is a note about the page as a whole: "id" and "text", both REQUIRED strings.

A reader MAY offer highlighting and notes. One that does not show them, or cannot place one, MUST keep them when it saves the state.

<a id="state-data"></a>

#### 8.8.5. Data Written by an Application

"data/" belongs to the original and never changes through use. What "data.write" gets for the path "data/x" is kept in the state as the entry "state/data/x", listed in the "files" of "state.json", and "data.read" then returns it instead of the file of "data/". It reaches the file when the state is saved. "data.write" fails with "too large" when the file would break a limit of [Section 2](#container). A reader MUST NOT serve an entry under "state/" as a file of the page.

<a id="state-validation"></a>

#### 8.8.6. Checking the State

Before it applies any part of the state, a reader MUST check that:

<a id="state-steps"></a>

- **S1** "state/state.json" is present, at most 16 MiB, valid JSON with a major "state\_version" the reader knows and the required members with the right types.

- **S2** "manifest\_sha256" is the SHA-256 of "manifest.json".

- **S3** Every entry under "state/data/" is listed in "files", and every file listed is there, with the same size and SHA-256.

- **S4** "state/signature.json", if present, checks ([Section 8.8.7](#state-signature)).

When a check fails, the reader MUST NOT apply any of the state or give it to the application, and MUST tell the user that the saved changes are damaged or belong to another file. It MUST still open the original: a bad state never makes the original or its signature invalid. It MUST NOT discard or overwrite that state without the user's consent. The rules for entry names and the limits of [Section 2](#container) hold for every entry of the archive, those of "state/" included, and a file that breaks them is refused.

<a id="state-signature"></a>

#### 8.8.7. Signing the State

A state MAY be signed. "state/signature.json" is the object of [Section 12.1](#signature-file) with "signed" "state/state.json" and, in place of "manifest\_sha256", "state\_sha256", the SHA-256 of the bytes of "state.json"; "signature" is made over those bytes. It is checked as in [Section 12.3](#checking), with "state.json" in place of the manifest and "state\_sha256" in place of "manifest\_sha256". Since "state.json" holds the hashes of the written files and of the manifest, the signature says that this key saved this state for this original. The signer of a state need not be the signer of the original: a reader shows them apart. A program that changes the state MUST NOT keep the old "state/signature.json".

<a id="state-writing"></a>

#### 8.8.8. Writing and Sharing

- A reader MUST NOT write the state into a file unless the user asked for it, confirmed it or turned on automatic saving.

- A program that saves the state MUST NOT change the bytes of "manifest.json", "signature.json" or any entry listed in "files".

- It MUST write an archive that holds only the current entries: no byte of an earlier state may remain in the file, for instance in an entry that was only dropped from the ZIP's central directory.

- So the original can always be taken out as it was, without rewriting anything that is signed or hashed: every entry outside "state/" has the content it had before any state was saved, "manifest.json" and "signature.json" byte for byte. The one entry that differs between a filled-in ".wsnp" and the ".wsnp" it came from is "mimetype", which neither the manifest nor the signature covers.

- A program that can save or share a ".wsnpx" that has state MUST offer to share the original only: a copy with no entry under "state/" and, when the manifest's "format" is "wsnp", with the ".wsnp" media type in "mimetype". The original's signature stays valid. The same rule about remaining bytes applies to the copy.

- It SHOULD tell the user, before a file with state is shared, that it holds what was typed and written.

- A program that writes a file again with another "manifest.json" (an update of an application) MAY keep the state: it then writes the new "manifest\_sha256" in "state.json", removes "state/signature.json" and tells the user.

<a id="stored-data"></a>

### 8.9. Application Identity and Stored Data

What "storage.\*" keeps is held by the reader, not in the file, and a reader MUST give it only to an application with the same identity:

- for a file whose "signature.json" checks: the pair of "app.id" and the signer's fingerprint ([Section 12.2](#signer)). A newer version of a signed application, signed with the same key, keeps its data;

- for an unsigned file: the SHA-256 of the bytes of its "manifest.json". The data belongs to that file only, so another file with the same name or "app.id" cannot read it.

Here "that file" is every file with the same "manifest.json", and so, by its hashes, the same original and application. Saving, replacing or removing the state, renaming the file, compressing it again or protecting it with a password keeps the identity. A hash of the whole archive would not, and a reader MUST NOT use one.

A signature of the state plays no part in the identity. A reader SHOULD let the user see and delete what is stored, and MAY limit its size, answering "too large".

<a id="password"></a>

## 9. Password Protection

A ".wsnp" or a ".wsnpx" can be protected with a password, like an encrypted PDF, so it can be sent to someone and read only by who knows the password. Only standard algorithms available in every browser (Web Crypto [\[WEBCRYPTO\]](#ref-WEBCRYPTO)) and in Node.js are used, so any reader can do it without a library.

<a id="protected-layout"></a>

### 9.1. Layout of a Protected File

A protected file is still a ZIP, still of the same profile, and still starts with the same "mimetype" entry. It holds exactly three entries, in this order, all stored:

1. "mimetype", as in [Section 3](#identification);

2. "encryption.json", readable, with the parameters only ([Figure 8](#ex-figure-encryption));

3. "\_wsnp/encrypted": the *whole open file* (its own "mimetype", manifest, pages, files and, in a ".wsnpx", state), encrypted. Decrypting it gives back an ordinary open file of the same media type, to which everything else in this document applies.

<a id="ex-figure-encryption"></a>

```json
{
  "encryption_version": "1.0",
  "kdf": {
    "name": "PBKDF2",
    "hash": "SHA-256",
    "iterations": 600000,
    "salt": "<16 bytes, base64>"
  },
  "cipher": {
    "name": "AES-256-GCM",
    "chunk_size": 1048576,
    "nonce_prefix": "<8 bytes, base64>"
  },
  "payload": "_wsnp/encrypted",
  "payload_bytes": 1532871
}
```

*Figure 8: An "encryption.json"*

<a id="encryption"></a>

### 9.2. Encryption

- **Key:**

  PBKDF2 [\[RFC8018\]](#ref-RFC8018) with SHA-256 over the password (UTF-8, Unicode Normalization Form C [\[UAX15\]](#ref-UAX15)), the random 16-byte "salt" and "iterations" rounds, giving a 256-bit AES key. Writers MUST use at least 600 000 rounds (the OWASP figure in 2026 [\[OWASP\]](#ref-OWASP)); the number is in the file so it can grow. Writers MUST NOT use more than 10 000 000. Readers MUST refuse fewer than 100 000 or more than 10 000 000.

- **Chunks:**

  The open file is cut into chunks of "chunk\_size" bytes (1 MiB; between 1 KiB and 16 MiB), the last one shorter (an empty file is one empty chunk). Chunk i (from 0) is encrypted with AES-256-GCM [\[SP800-38D\]](#ref-SP800-38D), a 128-bit tag, the nonce "nonce\_prefix" (8 random bytes) followed by i as a 4-byte big-endian number, and as additional data i (4 bytes, big-endian) followed by one byte, 1 for the last chunk and 0 for the others. "\_wsnp/encrypted" is the encrypted chunks one after the other, each "chunk\_size + 16" bytes long except the last.

- **Integrity:**

  Because of the additional data, chunks cannot be reordered, dropped or the file cut short without the reader noticing. "payload\_bytes", the size of the open file, is checked after decryption. Before allocating memory for it, a reader MUST also check that the size of "\_wsnp/encrypted" is "payload\_bytes" plus 16 bytes for each chunk.

- **Wrong password:**

  A wrong password makes the first chunk fail; readers SHOULD then say "wrong password" rather than "damaged file".

<a id="protected-rules"></a>

### 9.3. Rules

- Nothing about the page is readable in a protected file: title, description, address, preview and file names are all inside the encrypted content. A reader can only say that the file is protected until the password is given.

- A forgotten password cannot be recovered. Programs that protect files MUST say so, and MUST NOT store the password.

- A reader that does not support protection MUST say "this snapshot is password-protected", never "broken file".

- Readers SHOULD decrypt in memory and never write the open content to disk unless the user asks for an unprotected copy.

<a id="protected-state"></a>

### 9.4. State and Protected Files

- The state of a protected ".wsnpx" is inside the encrypted content. Each time a protected file is written, to save its state or for any other reason, the writer MUST take a new random "salt" and a new random "nonce\_prefix": two writings with the same key and nonces would give away their contents.

- A reader MUST NOT write the state, or any other content of a protected file, to disk unencrypted, in automatic saving and temporary files too, unless the user asks for an unprotected copy.

- What an application of a protected file keeps with "storage.\*" MUST NOT be stored unencrypted: a reader either refuses the "storage" permission for protected files or encrypts what it stores with a key derived from the password.

<a id="readers"></a>

## 10. Readers and Web Apps

A reader, whether a desktop program, an installable web app or a web site, SHOULD read entries straight from the archive by its central directory, without unzipping to disk, and serve each file with the "media\_type" of the manifest (subject to [Section 8.2](#x-scripts)).

A reader MUST keep a snapshot inside its own frame:

- It shows the page in a sandboxed frame without "allow-same-origin" (or on an origin of its own), so a snapshot can never reach the reader or other snapshots.

- It applies a Content Security Policy that keeps everything inside the snapshot, at least as strict as this one (where "'self'" is wherever the reader serves the snapshot's files from):

  ```text
  default-src 'self' data:; script-src 'self';
  style-src 'self' 'unsafe-inline' data:
  ```

  A valid ".wsnp" works under it. Since no script of a ".wsnp" may run ([Section 7.1](#file-scripts)), a reader can narrow "script-src" to its own script, for instance with a nonce.

- It serves the snapshot's files to the frame with an "Access-Control-Allow-Origin" header [\[FETCH\]](#ref-FETCH) that admits the frame's opaque origin ("\*" or "null"). Without it, module scripts, web fonts and "fetch" of the snapshot's own files fail there. A reader that serves over HTTP SHOULD use addresses that cannot be guessed, since the header lets other pages read what is at them.

- It blocks every navigation of the frame, and of the frames inside it, to anything that is not a file of the same snapshot, whatever the scheme ("http", "https", "data", "blob", "file", a scheme of the reader's own user interface or any other) and whatever starts it: a script, a "meta" element, a link or a form. A navigation that a script starts is blocked even right after an action of the user. The initial and "srcdoc" documents of frames, and moving to a fragment of the same page, do not leave the snapshot.

  The Content Security Policy above does not do this, so the reader does it by other means. A desktop reader can cancel the navigation before any request is made. A web page that embeds the frame can set on itself a "frame-src" directive that lists only where the snapshot's files are served from; the blocked frame then shows the browser's error page, and the reader loads the snapshot again. Such a directive still allows the address it lists, which therefore serves the snapshot's files and nothing that records or passes on what it is asked.

- It MAY open, outside itself, the address of a link ("a" or "area" element) that the user clicks. It MUST NOT open an address because a script navigates, opens a window, clicks a link or asks for it in a message, even right after an action of the user; it opens no scheme but "http", "https" and, if it wishes, "mailto"; and while scripts of the file run, it MUST first show the address and have the user confirm it.

- It MUST block every way for scripts of the file to reach the network that the Content Security Policy does not govern. Navigation is one, above. WebRTC [\[WEBRTC\]](#ref-WEBRTC) is another: a reader MUST NOT let a script of the file cause any WebRTC traffic, that to STUN and TURN servers included, in any frame of the snapshot, those that scripts create included. A reader that cannot block these MUST NOT run the scripts of an application.

  For WebRTC, one way for a reader that serves the files itself is to have every script file it serves remove the WebRTC constructors of the global object before anything else in it runs; removing them once, from the first document only, does not meet the requirement. The result is what is required, not this way of getting it.

An installable web app can register the file types in its web app manifest [\[FILEHANDLING\]](#ref-FILEHANDLING):

```json
{
  "file_handlers": [{
    "action": "/open",
    "accept": {
      "application/vnd.wsnp+zip": [".wsnp"],
      "application/vnd.wsnp.x+zip": [".wsnpx"]
    }
  }]
}
```

(the second line of "accept" for readers that support ".wsnpx").

<a id="validation"></a>

### 10.1. Validation

A reader MUST check the following, and refuse the file if any check fails (saying why):

<a id="validation-steps"></a>

1. It is a ZIP, and its first entry is "mimetype", stored, with no extra field.

2. The media type is application/vnd.wsnp+zip or application/vnd.wsnp.x+zip (a ".wsnpx" is refused as in [Section 8](#profiles) by readers that do not support it; anything else is not a WSNP file).

3. If "encryption.json" is present: the protected layout of [Section 9](#password), then, with the password, the decrypted file from step 1, whose media type is the same.

4. "manifest.json" is present and valid JSON, "format" is "wsnp" (in a ".wsnpx": "wsnpx" or "wsnp") and the major version of "format\_version" is one the reader knows.

5. The required fields are present with the right types ([Section 6](#manifest); [Section 8.1](#x-layout) says which are optional in a ".wsnpx"), and "source.url", where there is a "source", is an address.

6. Every entry name follows [Section 5](#paths); no entry is compressed with another method than stored or DEFLATE; no ZIP-level encryption; the size limits of [Section 2](#container) are kept.

7. Every entry (except "mimetype", "manifest.json", from 1.1 "signature.json", and in a ".wsnpx" the entries under "state/") is listed in "files", and every file listed is present, with the same size, the same SHA-256 and a "media\_type".

8. The page ("pages\[0\].entry") and the "preview", when declared, are present.

If "signature.json" is present (1.1 and later), a reader that knows it MUST also check it as [Section 12](#signing) says, and a file whose signature does not check is *not valid*. A file with no "signature.json" is valid: every file written before 1.1 is such a file. A reader that knows signatures MUST tell its user that the file is unsigned and that its metadata is not protected, and MUST NOT present it as signed or as coming from a trusted signer.

A reader SHOULD also check that no page contains inline script or a reference that would load from the network, and treat a file that fails as unsafe to show with scripts.

<a id="x-validation"></a>

### 10.2. Additional Checks for ".wsnpx"

For a ".wsnpx", step 8 checks every page of "pages" and "app.entry", and a reader also checks that:

9. in a manifest whose "format" is "wsnpx", "app" is there when any entry is under "app/", and, when there, its members are as [Section 8.1](#x-layout) says, those of each permission included.

10. Every script the pages load is a file of the archive, listed in "files", under "app/" or "\_wsnp/"; none comes from elsewhere, not even with the "network" permission.

The state is checked apart ([Section 8.8.6](#state-validation)) and never makes the file invalid.

<a id="versions"></a>

## 11. Versions

"format\_version" is "major.minor". A reader opens any file whose major version it knows and ignores fields and entries it does not know; a new minor version only adds. A new major version may change anything, and readers refuse majors they do not know. "encryption\_version" follows the same rule for [Section 9](#password), and "state\_version" for [Section 8.8](#state).

Version 1.1 adds the signature of [Section 12](#signing) and nothing else. Version 1.2 is the manifest of a ".wsnpx" as this document defines it ([Section 8](#profiles)). A ".wsnp" stays at 1.0 or 1.1, and every ".wsnp" file that was valid before is still valid. A new standard behaviour ([Section 7.2](#behaviour-set)), the optional member "behaviors", the attributes of the basic actions ([Section 7.3](#basic-actions)) and the entries under "\_wsnp/original/" ([Section 12.6](#upgrading)) need no new version, since a reader ignores what it does not know. Possible additions in a later 1.x: several pages in ".wsnp", text extracted for search, workers for applications.

<a id="signing"></a>

## 12. Signing the Manifest (1.1)

The hashes of [Section 6](#manifest) protect the files, but a ".wsnp" is a ZIP: anyone can unzip it, change the manifest (its title, the address the page came from, the date) and zip it again, and nothing in the file tells. A signature does, because it can be made only by someone who holds a key that is not in the file. The design, the reasons and what it does not cover are in [\[SIGNING-DESIGN\]](#ref-SIGNING-DESIGN).

<a id="signature-file"></a>

### 12.1. The File

"signature.json" is at the root, beside "manifest.json", and like "manifest.json" it is *not listed in "files"* (it signs the manifest that would list it). It is UTF-8 JSON:

<a id="ex-figure-signature"></a>

```json
=============== NOTE: '\' line wrapping per RFC 8792 ================

{
  "signature_version": "1.0",
  "algorithm": "Ed25519",
  "public_key": "A6EHv/POEL4dcN0Y50vAmWfk1jCbpQ1fHdyGZBJVMbg=",
  "signed": "manifest.json",
  "manifest_sha256": "5d7ad4fd156257bf10d2772ee5a6c2f4\
    1e7cb835e0732c3d3fc0f7e765db9c60",
  "signature": "wVPgpLe7+q5VYI58HQ2USJbELBdfrPo1hkQzauk0lzTLLo5V\
    0jL/2fumEDdo+rjgdFKAf6SM5Bei8Tx7VY33AA=="
}
```

*Figure 9: A "signature.json"*

- **"signature\_version"**

  "1.0".

- **"algorithm"**

  "Ed25519" [\[RFC8032\]](#ref-RFC8032) (the key is 32 bytes, the signature 64) or "ECDSA-P256-SHA256" [\[FIPS186-5\]](#ref-FIPS186-5) (the key is the 65-byte uncompressed point, the signature the 64 bytes r || s that Web Crypto gives).

- **"public\_key"**

  The writer's public key, raw, in base64 [\[RFC4648\]](#ref-RFC4648).

- **"signed"**

  Always "manifest.json".

- **"manifest\_sha256"**

  The SHA-256 of the exact bytes of "manifest.json" that were signed, in hex: a reader says "the manifest was edited" from this before it checks the signature.

- **"signature"**

  The signature over the exact bytes of "manifest.json" as stored in the archive (for ECDSA, over their SHA-256), in base64.

Because the manifest holds the SHA-256 of every other file, the signature covers the whole archive. The signature is made *after* the manifest is final: any later change to the manifest's bytes, even of spacing, breaks it. In a protected file ([Section 9](#password)) "signature.json" is inside the encrypted content, part of the open file.

<a id="signer"></a>

### 12.2. The Signer

The signer is identified by the *fingerprint*: the SHA-256 of the raw public key, in lowercase hex. To show it to people, the first 128 bits, in groups of four hex digits, upper case: "5647-5AA7-5463-474C-0285-DF5D-BF2B-CAB7". A fingerprint says *which key* signed, not who the person is: a reader keeps the fingerprints its user has chosen to trust (trust on first use) and tells a key it does not know from one it does.

A writer SHOULD make its key with the private part not extractable (Web Crypto "extractable: false") and keep it in its own storage, and MUST NOT write the private key into any file.

<a id="checking"></a>

### 12.3. Checking

A reader that knows 1.1:

1. finds no "signature.json": the file is *unsigned* (valid; the metadata is not protected);

2. cannot read it (not JSON, a field missing, a "signed" other than "manifest.json", a key or a signature of the wrong size, bytes that are not base64): *not valid*;

3. does not know the "algorithm": *not valid* (a reader cannot tell a signature it cannot check from one that would fail);

4. finds that the SHA-256 of "manifest.json" is not "manifest\_sha256": *not valid*, the manifest was edited after it was signed;

5. finds that the signature does not check with "public\_key": *not valid*;

6. otherwise the file is *signed* by that fingerprint, and the manifest is what they signed.

<a id="known-answer"></a>

### 12.4. Known Answer

An implementation can check itself against this: the Ed25519 key made from the seed 00 01 02 ... 1f (32 bytes) signs the manifest bytes of [Figure 10](#ex-figure-known) followed by a line feed (0a), and gives exactly the "public\_key", "manifest\_sha256" and "signature" of [Figure 9](#ex-figure-signature).

<a id="ex-figure-known"></a>

```text
=============== NOTE: '\' line wrapping per RFC 8792 ================

{"format":"wsnp","format_version":"1.1","title":"Known answer"\
}
```

*Figure 10: Signed Bytes, Without the Final Line Feed*

The fingerprint of that key is:

```text
56475aa75463474c0285df5dbf2bcab73da651358839e9b77481b2eab107708c
```

(Ed25519 is deterministic: the same key and bytes always give the same signature.)

<a id="resigning"></a>

### 12.5. Changing a Signed File

A signature holds for one exact "manifest.json". A program that writes a signed file again with another manifest (an update of an application, or a conversion of [Section 8.7](#x-conversion) that changes it) MUST NOT keep the old "signature.json" as the signature of the file. It either signs the new manifest with its own key or writes the file unsigned, with "format\_version" "1.0" (or "1.2" when "format" is "wsnpx"), and it MUST tell the user that the original signature no longer signs the file. An upgrade ([Section 12.6](#upgrading)) always signs, and keeps a copy of the earlier manifest and signature as a record. Saving the state of a ".wsnpx" does not change the manifest, so its signature stays ([Section 8.8.8](#state-writing)). The state has a signature of its own ([Section 8.8.7](#state-signature)).

<a id="upgrading"></a>

### 12.6. Upgrading a Snapshot

A tool upgrades a snapshot when it writes the same captured page again with what a newer writer would put in it, such as new scripts for the standard behaviours or new recorded options ([Section 7.2](#behaviour-set)). The manifest changes, so the signature the file had no longer signs it. What it had is kept as a record, in two entries:

- **"\_wsnp/original/manifest.json"**

  The "manifest.json" of the file before it was first upgraded, byte for byte.

- **"\_wsnp/original/signature.json"**

  Its "signature.json", byte for byte; there only when the file had one.

A tool that upgrades a snapshot:

- MUST NOT upgrade a file that does not verify: the file has to pass the checks of [Section 10.1](#validation) and, when it has a "signature.json", that signature has to check ([Section 12.3](#checking)). An unsigned file that passes those checks verifies.

- MUST NOT upgrade a ".wsnpx" that has an application (a manifest whose "format" is "wsnpx" and that has an "app"): what an application stored is tied to its signer ([Section 8.9](#stored-data)), and the tool's key would change that identity and could give the application what another one with the same "app.id" stored.

- On the first upgrade, that of a file with no "\_wsnp/original/manifest.json", MUST store the two entries above from the file's own manifest and signature, and remove a "\_wsnp/original/signature.json" that is not that signature.

- On a later upgrade, MUST keep both as they are: the manifest and signature of an earlier upgrade do not take their place. Any other program that writes the file again ([Section 8.7](#x-conversion)) MUST keep them too.

- MUST list them in "files" of the new manifest like any other file, with the "media\_type" "application/json" and the "source" "generated".

- MUST sign the new manifest with its own key, with "format\_version" "1.1" (or "1.2" when "format" is "wsnpx"), and MUST tell the user that the file is now signed with that key and no longer with any it had before.

The new manifest still describes the capture: "created" and "source" do not change, and "generator" names the tool. A state is carried over, or not, as [Section 8.8.8](#state-writing) says.

Only the "manifest.json" and "signature.json" at the root describe and sign a file. The two under "\_wsnp/original/" are ordinary files: step 7 of the checklist of [Section 10.1](#validation) lists and checks them like any other, and nothing in them changes how the file is validated, shown or served.

A reader MAY report two things from them:

- who signed the original: the fingerprint ([Section 12.2](#signer)), only when "\_wsnp/original/signature.json" checks as [Section 12.3](#checking) says, with the bytes of "\_wsnp/original/manifest.json" in the place of those of "manifest.json" (its "signed" member still reads "manifest.json");

- which files still have the hash the original manifest records: those whose "path" it lists in "files" with the "sha256" of the bytes the file has now.

It MUST NOT claim more. The original manifest vouches only for those files, and it can be copied, with its signature, into an unrelated archive: it says nothing about the other files or about the new manifest, and not that whoever signed it made, saw or approved this file. A reader MUST NOT present that signer as the signer of this file. When the earlier signature is absent or does not check, a reader names no signer of the original: the record is then only what whoever wrote the new file put in it. A record that cannot be read or does not check does not make the file invalid: a file is valid or not by its own manifest and signature.

<a id="security"></a>

## 13. Security Considerations

<a id="security-content"></a>

### 13.1. Untrusted Content

A WSNP file received from someone else is untrusted input. The protections of this document are the path rules ([Section 5](#paths)), which keep entry names inside the folder they are unzipped into; the removal of the original page's scripts ([Section 7](#page)); the rule that a reader runs no script of a ".wsnp" ([Section 7.1](#file-scripts)); the isolation of [Section 10](#readers); the validation of [Section 10.1](#validation); and, for ".wsnpx", scripts that stay off until the user enables them ([Section 8.3](#x-opening)).

Standard behaviours and basic actions let whoever wrote a file change what is shown after a click and, for basic actions, after a change of a control, a key press, or the pointer or the focus entering an element. They move and show only what the file already holds, under the same sandbox and policy, and a signature covers that content; but what is on screen after such an event need not be what was on screen when the page was captured.

The triggers of [Section 7.3](#basic-actions) add no way to run script, to load or send anything, or to navigate: every one applies the same closed actions, reads the list whole and applies none of it unless it can apply all ([Section 7.3.3](#action-applying)), and "swap" gives it only the copy of a recorded "template" with its scripts, "base", "meta", "object" and "embed" elements and "on" attributes removed, whichever trigger asks. The value of a control reaches a list only inside one name of a "data-wsnp-change" list, after the list has been read, so what a user types cannot add an action or a separator: it can only pick, among the elements the file already holds, one whose "id" it spells. A hover cannot be used for more than the CSS ":hover" of the page can do, and it leaves the changes that something else made in the meantime as they are. A key binding is for the document of the frame only: it never takes a key with a modifier, never one typed into a field (except "Escape"), and the reader's own keys, outside the frame, are not seen by it. Because these triggers fire without a click, a page that lays an element over the whole window can change its view as soon as the pointer moves; the change is still one of what is shown.

A ".wsnp" unzipped and opened in a browser is outside the reader's sandbox and policy, and the scripts it carries then run like those of any local page. The size limits of [Section 2](#container) bound what an archive can expand to, but that bound is still large, so implementations need to read entries as streams where they can.

<a id="security-integrity"></a>

### 13.2. Integrity and Signatures

The hashes in the manifest detect changes to files only as long as the manifest itself is not changed. A signature protects against editing, not against a dishonest writer: it says that a key with a given fingerprint signed exactly this manifest, not who the person is, nor that the page was true when it was captured.

Anyone can edit a file and sign it again with a key of their own; the result verifies, with another fingerprint. Anyone can also remove "signature.json" and set "format\_version" back to "1.0"; the result is a valid unsigned file. The format cannot prevent this while unsigned files remain valid, which they do so that files written before 1.1 still open. Readers therefore show who signed a file, or that it is unsigned ([Section 10.1](#validation)), and a user who expects a file from a known signer needs to treat an unsigned copy as altered. A signature does not protect against software able to make the writer sign arbitrary content, nor against a page faked before it was captured.

The signature of the manifest says nothing about the state. The hashes in "state.json" find damage, not a change made on purpose: anyone can change an unsigned state, and can remove a state or its signature, leaving a file whose original still checks. A reader therefore never shows state as covered by the signature of the original.

An upgraded file ([Section 12.6](#upgrading)) carries the manifest it had before and, perhaps, its signature. The pair still checks wherever it is copied, so anyone can put it in an unrelated archive and sign that archive with a key of their own. It vouches for the files whose bytes match its hashes and for nothing else: a matching logo says nothing about the page, and as an upgrade commonly writes "index.html" again, the page itself may well not match.

The new signature says only that the tool's key signed the file. A file whose signature was removed, after being altered or not, verifies as unsigned, and a tool can upgrade it: it comes out signed with the tool's key, with a record that names no signer. A user who trusts the key of an upgrading tool therefore does not learn from it that the content is that of a capture.

<a id="security-password"></a>

### 13.3. Password Protection

The protection is only as strong as the password. "encryption.json" and the size of the encrypted payload are readable without the password. The number of PBKDF2 iterations is read from the file, so [Section 9.2](#encryption) bounds it on both sides: too few weakens the key, and too many would make a reader spend a long time deriving it. A ".wsnpx" that is saved often is encrypted often; [Section 9.4](#protected-state) requires new random values each time.

<a id="security-privacy"></a>

### 13.4. Privacy

A snapshot holds what was on screen, including anything personal the page showed, and the manifest records the page's address, the capture time and the size of the browser window. The same writer key is in every file it signs, so whoever holds several files can tell that they came from one installation. The same is true of the key that signs a state.

An upgraded file ([Section 12.6](#upgrading)) keeps the manifest it had before, with the page's address and the list of its files and where they came from, those the upgrade changed or left out included, and the signature, which shows the key that signed it then.

The state of a ".wsnpx" holds what its user typed, marked and noted, and sharing the file shares it. That is why a program offers to share the original only and warns before a file with state is shared, and why saving leaves no bytes of earlier states in the file ([Section 8.8.8](#state-writing)). What an application keeps with "storage.\*" stays in the reader and is not in the file.

<a id="security-network"></a>

### 13.5. Scripts and the Network

The scripts of an application see what the user types into it, and what they read may be worth sending away. A Content Security Policy limits what a page loads and connects to; it is not a complete barrier against sending data. [Section 10](#readers) therefore requires a reader to block navigation out of the snapshot and WebRTC traffic as well, and to block any other way past the policy that it learns of; browsers change, and a reader needs to check these rules against each engine it runs on. Name lookups that a browser makes ahead of use can carry data in the name looked up: a reader SHOULD turn prefetching off where it can.

Granting "network" lets an application send anything it sees to the origins listed, so a reader shows them. The "name", "description" and "reason" strings are written by the author of the file and prove nothing: a reader shows them as what the file says, apart from its own words, and as text only.

<a id="security-state"></a>

### 13.6. State and Stored Data

The state is input from whoever had the file last. A reader applies it through the DOM as text and values only ([Section 8.8.3](#state-fields)), and an application treats what "data.read" returns as untrusted: an application that puts it into its page as markup, or uses it as an address, can be turned against its user by a changed file.

Stored data is tied to a signing key or to one file ([Section 8.9](#stored-data)), so that a file cannot reach another application's data by taking its name or identifier. The identifier alone protects nothing.

<a id="iana"></a>

## 14. IANA Considerations

This document requests the registration of two media types in the vendor tree, following [\[RFC6838\]](#ref-RFC6838). Both use the "+zip" structured syntax suffix [\[RFC6839\]](#ref-RFC6839). Neither is registered yet. It also requests a new registry ([Section 14.3](#iana-behaviours)).

<a id="iana-wsnp"></a>

### 14.1. application/vnd.wsnp+zip

- **Type name:**

  application

- **Subtype name:**

  vnd.wsnp+zip

- **Required parameters:**

  N/A

- **Optional parameters:**

  N/A

- **Encoding considerations:**

  binary

- **Security considerations:**

  see [Section 13](#security) of this document

- **Interoperability considerations:**

  see Sections [2](#container) and [11](#versions) of this document

- **Published specification:**

  this document

- **Applications that use this media type:**

  PageKeep (writer), WSNP Viewer (reader)

- **Fragment identifier considerations:**

  N/A

- **Additional information:**

  - **Deprecated alias names for this type:**

    N/A

  - **Magic number(s):**

    50 4B 03 04 at offset 0, "mimetype" at offset 30, "application/vnd.wsnp+zip" at offset 38

  - **File extension(s):**

    .wsnp

  - **Macintosh file type code(s):**

    N/A

- **Person and email address to contact for further information:**

  Anderson Santos \<asantos35@gmail.com\>

- **Intended usage:**

  COMMON

- **Restrictions on usage:**

  N/A

- **Author:**

  Anderson Santos

- **Change controller:**

  Anderson Santos

<a id="iana-wsnpx"></a>

### 14.2. application/vnd.wsnp.x+zip

- **Type name:**

  application

- **Subtype name:**

  vnd.wsnp.x+zip

- **Required parameters:**

  N/A

- **Optional parameters:**

  N/A

- **Encoding considerations:**

  binary

- **Security considerations:**

  this type may carry executable content, and data its user typed; see Sections [8](#profiles) and [13](#security) of this document

- **Interoperability considerations:**

  see Sections [8](#profiles) and [11](#versions) of this document

- **Published specification:**

  this document

- **Applications that use this media type:**

  none yet

- **Fragment identifier considerations:**

  N/A

- **Additional information:**

  - **Deprecated alias names for this type:**

    N/A

  - **Magic number(s):**

    50 4B 03 04 at offset 0, "mimetype" at offset 30, "application/vnd.wsnp.x+zip" at offset 38

  - **File extension(s):**

    .wsnpx

  - **Macintosh file type code(s):**

    N/A

- **Person and email address to contact for further information:**

  Anderson Santos \<asantos35@gmail.com\>

- **Intended usage:**

  COMMON

- **Restrictions on usage:**

  N/A

- **Author:**

  Anderson Santos

- **Change controller:**

  Anderson Santos

<a id="iana-behaviours"></a>

### 14.3. WSNP Standard Behaviours Registry

IANA is requested to create a registry named "WSNP Standard Behaviours". Each entry has a name, a description and a reference to the document that defines the behaviour. A name is made of lowercase ASCII letters, digits and hyphens, starts with a letter and has at most 64 characters; once registered, it is not given another meaning.

The registration policy is Specification Required [\[RFC8126\]](#ref-RFC8126). The designated expert checks that the document gives the markup contract and says what the behaviour does, that the behaviour meets the requirements of [Section 7.2](#behaviour-set), and that a change to the document of a registered behaviour only adds to it. [Table 8](#ex-table-behaviours) gives the initial contents.

<a id="ex-table-behaviours"></a>

| Name | Description | Reference |
| --- | --- | --- |
| tabs | tabs and their panels | "tabs.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| disclosure | parts that open and close, and links to a fragment | "disclosure.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| toggles | Bootstrap dropdowns, collapses and tabs | "toggles.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| modal | modal windows | "modal.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| choices | questions that change the page | "choices.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| pager | carousels with one item in the page | "pager.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| slider | sliding carousels | "slider.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| sequence | picture sequences | "sequence.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| lightbox | lightbox galleries | "lightbox.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| editors | code editors: copying and word wrap | "editors.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |
| splitter | split views | "splitter.md" of [\[BEHAVIOURS\]](#ref-BEHAVIOURS) |

*Table 8: Initial Contents of the Registry*

<a id="section-15"></a>

## 15. References

<a id="section-15.1"></a>

### 15.1. Normative References

- <a id="ref-BEHAVIOURS"></a> **\[BEHAVIOURS\]** Santos, A., "WSNP Standard Behaviours", 2026, <https://github.com/asantos43/wsnp-format/tree/main/behaviors>.

- <a id="ref-CSP3"></a> **\[CSP3\]** W3C, "Content Security Policy Level 3", <https://www.w3.org/TR/CSP3/>.

- <a id="ref-FETCH"></a> **\[FETCH\]** WHATWG, "Fetch Standard", <https://fetch.spec.whatwg.org/>.

- <a id="ref-FIPS180-4"></a> **\[FIPS180-4\]** National Institute of Standards and Technology, "Secure Hash Standard (SHS)", FIPS PUB 180-4, August 2015, <https://doi.org/10.6028/NIST.FIPS.180-4>.

- <a id="ref-FIPS186-5"></a> **\[FIPS186-5\]** National Institute of Standards and Technology, "Digital Signature Standard (DSS)", FIPS PUB 186-5, February 2023, <https://doi.org/10.6028/NIST.FIPS.186-5>.

- <a id="ref-HTML"></a> **\[HTML\]** WHATWG, "HTML Living Standard", <https://html.spec.whatwg.org/>.

- <a id="ref-ISO8601"></a> **\[ISO8601\]** International Organization for Standardization, "Date and time - Representations for information interchange", ISO 8601, 2019, <https://www.iso.org/iso-8601-date-and-time-format.html>.

- <a id="ref-POINTEREVENTS"></a> **\[POINTEREVENTS\]** W3C, "Pointer Events", <https://www.w3.org/TR/pointerevents/>.

- <a id="ref-RFC1951"></a> **\[RFC1951\]** Deutsch, P., "DEFLATE Compressed Data Format Specification version 1.3", RFC 1951, DOI 10.17487/RFC1951, May 1996, <https://www.rfc-editor.org/info/rfc1951>.

- <a id="ref-RFC2119"></a> **\[RFC2119\]** Bradner, S., "Key words for use in RFCs to Indicate Requirement Levels", BCP 14, RFC 2119, DOI 10.17487/RFC2119, March 1997, <https://www.rfc-editor.org/info/rfc2119>.

- <a id="ref-RFC4648"></a> **\[RFC4648\]** Josefsson, S., "The Base16, Base32, and Base64 Data Encodings", RFC 4648, DOI 10.17487/RFC4648, October 2006, <https://www.rfc-editor.org/info/rfc4648>.

- <a id="ref-RFC5234"></a> **\[RFC5234\]** Crocker, D., Ed. and P. Overell, "Augmented BNF for Syntax Specifications: ABNF", STD 68, RFC 5234, DOI 10.17487/RFC5234, January 2008, <https://www.rfc-editor.org/info/rfc5234>.

- <a id="ref-RFC7405"></a> **\[RFC7405\]** Kyzivat, P., "Case-Sensitive String Support in ABNF", STD 68, RFC 7405, DOI 10.17487/RFC7405, December 2014, <https://www.rfc-editor.org/info/rfc7405>.

- <a id="ref-RFC8018"></a> **\[RFC8018\]** Moriarty, K., Ed., Kaliski, B., and A. Rusch, "PKCS #5: Password-Based Cryptography Specification Version 2.1", RFC 8018, DOI 10.17487/RFC8018, January 2017, <https://www.rfc-editor.org/info/rfc8018>.

- <a id="ref-RFC8032"></a> **\[RFC8032\]** Josefsson, S. and I. Liusvaara, "Edwards-Curve Digital Signature Algorithm (EdDSA)", RFC 8032, DOI 10.17487/RFC8032, January 2017, <https://www.rfc-editor.org/info/rfc8032>.

- <a id="ref-RFC8126"></a> **\[RFC8126\]** Cotton, M., Leiba, B., and T. Narten, "Guidelines for Writing an IANA Considerations Section in RFCs", BCP 26, RFC 8126, DOI 10.17487/RFC8126, June 2017, <https://www.rfc-editor.org/info/rfc8126>.

- <a id="ref-RFC8174"></a> **\[RFC8174\]** Leiba, B., "Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words", BCP 14, RFC 8174, DOI 10.17487/RFC8174, May 2017, <https://www.rfc-editor.org/info/rfc8174>.

- <a id="ref-RFC8259"></a> **\[RFC8259\]** Bray, T., Ed., "The JavaScript Object Notation (JSON) Data Interchange Format", STD 90, RFC 8259, DOI 10.17487/RFC8259, December 2017, <https://www.rfc-editor.org/info/rfc8259>.

- <a id="ref-SELECTORS4"></a> **\[SELECTORS4\]** W3C, "Selectors Level 4", <https://www.w3.org/TR/selectors-4/>.

- <a id="ref-SP800-38D"></a> **\[SP800-38D\]** National Institute of Standards and Technology, "Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC", NIST SP 800-38D, November 2007, <https://doi.org/10.6028/NIST.SP.800-38D>.

- <a id="ref-UAX15"></a> **\[UAX15\]** Unicode Consortium, "Unicode Normalization Forms", Unicode Standard Annex #15, <https://www.unicode.org/reports/tr15/>.

- <a id="ref-UIEVENTS"></a> **\[UIEVENTS\]** W3C, "UI Events", <https://www.w3.org/TR/uievents/>.

- <a id="ref-UNICODE"></a> **\[UNICODE\]** The Unicode Consortium, "The Unicode Standard", <https://www.unicode.org/versions/latest/>.

- <a id="ref-WEBCRYPTO"></a> **\[WEBCRYPTO\]** W3C, "Web Cryptography API", <https://www.w3.org/TR/WebCryptoAPI/>.

- <a id="ref-WEBRTC"></a> **\[WEBRTC\]** W3C, "WebRTC: Real-Time Communication in Browsers", <https://www.w3.org/TR/webrtc/>.

- <a id="ref-ZIP"></a> **\[ZIP\]** PKWARE Inc., "APPNOTE.TXT - .ZIP File Format Specification", <https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT>.

<a id="section-15.2"></a>

### 15.2. Informative References

- <a id="ref-COMPRESSION"></a> **\[COMPRESSION\]** WHATWG, "Compression Standard", <https://compression.spec.whatwg.org/>.

- <a id="ref-EPUB"></a> **\[EPUB\]** W3C, "EPUB 3.3", <https://www.w3.org/TR/epub-33/>.

- <a id="ref-FILEAPI"></a> **\[FILEAPI\]** W3C, "File API", <https://www.w3.org/TR/FileAPI/>.

- <a id="ref-FILEHANDLING"></a> **\[FILEHANDLING\]** WICG, "Manifest Incubations", <https://wicg.github.io/manifest-incubations/>.

- <a id="ref-ODF"></a> **\[ODF\]** OASIS, "Open Document Format for Office Applications (OpenDocument) Version 1.3", <https://docs.oasis-open.org/office/OpenDocument/v1.3/>.

- <a id="ref-OWASP"></a> **\[OWASP\]** OWASP, "Password Storage Cheat Sheet", <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html>.

- <a id="ref-PAGEKEEP"></a> **\[PAGEKEEP\]** Santos, A., "PageKeep: the offline library of a browser extension", 2026, <https://github.com/asantos43/webpage-snapshot>.

- <a id="ref-RFC6838"></a> **\[RFC6838\]** Freed, N., Klensin, J., and T. Hansen, "Media Type Specifications and Registration Procedures", BCP 13, RFC 6838, DOI 10.17487/RFC6838, January 2013, <https://www.rfc-editor.org/info/rfc6838>.

- <a id="ref-RFC6839"></a> **\[RFC6839\]** Hansen, T. and A. Melnikov, "Additional Media Type Structured Syntax Suffixes", RFC 6839, DOI 10.17487/RFC6839, January 2013, <https://www.rfc-editor.org/info/rfc6839>.

- <a id="ref-RFC7942"></a> **\[RFC7942\]** Sheffer, Y. and A. Farrel, "Improving Awareness of Running Code: The Implementation Status Section", BCP 205, RFC 7942, DOI 10.17487/RFC7942, July 2016, <https://www.rfc-editor.org/info/rfc7942>.

- <a id="ref-RFC9110"></a> **\[RFC9110\]** Fielding, R., Ed., Nottingham, M., Ed., and J. Reschke, Ed., "HTTP Semantics", STD 97, RFC 9110, DOI 10.17487/RFC9110, June 2022, <https://www.rfc-editor.org/info/rfc9110>.

- <a id="ref-SIGNING-DESIGN"></a> **\[SIGNING-DESIGN\]** Santos, A., "Protecting the metadata: a signed manifest", 2026, <https://github.com/asantos43/wsnp-format/blob/main/MANIFEST-SIGNING.md>.

- <a id="ref-WASM"></a> **\[WASM\]** W3C, "WebAssembly Core Specification", <https://www.w3.org/TR/wasm-core/>.

<a id="behaviours"></a>

## Appendix A. Standard Behaviours: Markup Contract

The markup contract of each standard behaviour, and what a reader does with it, are in a document of its own [\[BEHAVIOURS\]](#ref-BEHAVIOURS), listed by the registry of [Section 14.3](#iana-behaviours). Those documents are normative ([Section 7.2](#behaviour-set)).

<a id="changes"></a>

## Appendix B. Changes from -00

- A reader no longer runs any script of a ".wsnp"; it runs its own implementation of the standard behaviours, whose markup contracts are now published with this document ([Section 7.1](#file-scripts), [Section 7.2](#behaviour-set)). Files are unchanged. What a file loses in a reader is only behaviour that its own scripts had and that no standard behaviour describes.

- The standard behaviours are a set that can be extended through an IANA registry that gives each a name, each in a document of its own; the manifest has a new OPTIONAL member, "behaviors" ([Section 7.2](#behaviour-set), [Section 14.3](#iana-behaviours)).

- Basic actions are new: a page can ask, with the attributes "data-wsnp-click", "data-wsnp-change", "data-wsnp-key" and "data-wsnp-hover", for simple changes of what is shown (showing and hiding, classes, the next and previous item, a recorded fragment) after a click, a change of a control, a key press, or the pointer or the keyboard focus entering an element ([Section 7.3](#basic-actions)). The change trigger can use the value of the control in a name; a hover is put back when it ends; a reader that does not know a trigger ignores its attribute.

- A ".wsnpx" is redefined (no program implemented the earlier definition): three layers, with a state kept apart from the original ([Section 8.8](#state)); the application is optional, and so are "created", "source", "viewport" and "failed"; a filled-in ".wsnp" keeps its manifest and signature ([Section 8.7](#x-conversion)).

- "app" has an "id"; "permissions" are objects with "required", "reason" and, for "network", "origins", which replace "app.origins"; "own\_fields" is new ([Section 8.1](#x-layout)).

- Data written by an application goes to "state/data/", no longer to "data/"; the "save" permission writes the state, so it no longer breaks a signature ([Section 8.8.5](#state-data)).

- Stored data is tied to "app.id" and the signer's key, or to the one file when unsigned ([Section 8.9](#stored-data)).

- The reader API gains "data.list", "file.open" and "print", "info" lists the calls, and the results of all calls are defined ([Section 8.5](#x-api)).

- Application scripts live in "app/" only; "allow-downloads" is gone from the sandbox ([Section 8.2](#x-scripts), [Section 8.6](#x-policy)).

- Readers now MUST isolate the frame: sandbox and policy (before, SHOULD), "Access-Control-Allow-Origin", no navigation out of the snapshot, no WebRTC from the file's scripts ([Section 10](#readers)).

- Password protection covers ".wsnpx" and its state ([Section 9.4](#protected-state)); the media type inside a protected file is the same as outside.

- A tool that upgrades a snapshot keeps the manifest and signature it had before under "\_wsnp/original/" and signs with its own key; a reader may report who signed the original and which files still match, and no more ([Section 12.6](#upgrading)).

- Security considerations for scripts, network, navigation, state, stored data and upgraded files.

<a id="implementation-status"></a>

## Appendix C. Implementation Status

This section is to be removed before publishing as an RFC.

This section follows the practice of [\[RFC7942\]](#ref-RFC7942).

- PageKeep, a browser extension (https://github.com/asantos43/webpage-snapshot), writes ".wsnp" files: popup, "Save as", ".wsnp". It writes only open ".wsnp" files, not ".wsnpx" or protected ones, and writes neither "behaviors" nor "data-wsnp-click". Its offline library is the source of the first behaviour documents [\[BEHAVIOURS\]](#ref-BEHAVIOURS).

- WSNP Viewer, a desktop application (https://github.com/asantos43/wsnp-viewer), reads ".wsnp" files. It opens protected files and adds or removes the password ([Section 9](#password)), runs no script of a file, and carries its own standard behaviours and the "data-wsnp-click" basic actions ([Section 7.3](#basic-actions)). It refuses ".wsnpx" files. It does not yet support the other triggers of [Section 7.3](#basic-actions) and does not meet every requirement of this revision.

- No program implements ".wsnpx", the state or the basic actions yet.

- Reference tools are in the "tests" folder of the PageKeep repository: "wsnp-check.mjs" validates a ".wsnp" file, and "wsnp-crypt.mjs" implements password protection. Both are plain Node.js modules with no dependency, for readers to reuse.

- The size limits of [Section 2](#container), the maximum number of iterations and the check of "payload\_bytes" before allocation ([Section 9.2](#encryption)) are newer than these implementations, which do not all enforce them yet.

<a id="authors-addresses"></a>

## Author's Address

Anderson Santos\
Email: asantos35@gmail.com\
URI: <https://github.com/asantos43/wsnp-format>
