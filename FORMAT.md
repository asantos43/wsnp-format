# WSNP — Web SNaPshot file format

The technical definition of the format is now written as an IETF Internet-Draft (RFC proposal):

- **Read it:** [`draft-santos-wsnp-format-01.md`](draft-santos-wsnp-format-01.md), or as Internet-Draft text,
  [`draft-santos-wsnp-format-01.txt`](draft-santos-wsnp-format-01.txt)
- **Source (RFCXML v3), the file to edit:** [`draft-santos-wsnp-format-01.xml`](draft-santos-wsnp-format-01.xml)
- **Previous revision:** [`draft-santos-wsnp-format-00.txt`](draft-santos-wsnp-format-00.txt)

A citation such as "`FORMAT.md` section 10" means section 10 of the draft. Sections 1 to 14, with the
subsections that revision -00 had, keep their numbers in -01; what is new has numbers of its own.

The standard behaviours, each with its markup contract, are the documents of
[`behaviors/`](behaviors/README.md). They are part of the format.

| Section | Subject |
| --- | --- |
| 1 | Introduction and summary |
| 2 | Container |
| 3 | Identification |
| 4 | Layout |
| 5 | Paths |
| 6 | The manifest |
| 7 | The page (7.1 scripts of the file and standard behaviours, 7.2 the set of standard behaviours and how it is extended, 7.3 basic actions: the click, change, key and hover triggers) |
| 8 | Profiles: `.wsnp` and `.wsnpx` |
| 8.1 | Layout and manifest of a `.wsnpx` |
| 8.2 | Scripts (8.2.1 what may be executed) |
| 8.3 | Opening: the user decides |
| 8.4 | Permissions |
| 8.5 | The reader API |
| 8.6 | Security policy of a `.wsnpx` |
| 8.7 | From one to the other |
| 8.8 | The state: what the user changed |
| 8.9 | Application identity and stored data |
| 9 | Password protection (9.4 state and protected files) |
| 10 | Readers and web apps (10.1 validation, 10.2 additional checks for `.wsnpx`) |
| 11 | Versions |
| 12 | Signing the manifest (1.1) (12.5 changing a signed file, 12.6 upgrading a snapshot) |
| 13 | Security considerations |
| 14 | IANA considerations (14.3 registry of standard behaviours) |
| 15 | References |
| Appendix A | Standard behaviours: markup contract (a pointer to [`behaviors/`](behaviors/README.md)) |
| Appendix B | Changes from -00 |
| Appendix C | Implementation status |
