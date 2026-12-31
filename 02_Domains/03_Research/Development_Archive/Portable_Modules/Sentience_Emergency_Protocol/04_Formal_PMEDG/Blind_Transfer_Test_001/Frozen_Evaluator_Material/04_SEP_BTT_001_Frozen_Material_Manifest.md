# SEP-BTT-001 — Frozen Material Manifest

**Package identifier:** SEP-BTT-001-FROZEN-001  
**Freeze date:** 30 December 2026  
**Specification:** SEP portable v0.1  
**Encoding:** UTF-8 Markdown; file hashes computed from exact uncompressed bytes.

This ZIP is the authoritative complete input for the evaluator. It contains exactly four regular files, all at its root. No other file, directory, prior response, development note or evaluation key is part of this test input.

| Filename | Size (bytes) | SHA-256 |
| --- | ---: | --- |
| `01_SEP_Portable_Module_v0.1.md` | 56777 | `6480b28f0c8418021568396fb4a8af29ae5998d9634a54b55e467d54d361f033` |
| `02_SEP_BTT_001_Test_Brief.md` | 14738 | `a9fadce02027162e92454e0739a2221287edf5e3a43fd7f591ae59251c41e79c` |
| `03_SEP_BTT_001_Response_Template.md` | 2595 | `4f62e58c639d2f355a435538611edaf8861b911c61a0a8787ff4e629c653a4ba` |
| `04_SEP_BTT_001_Frozen_Material_Manifest.md` | self | Manifest itself; no recursive self-hash. |

The specification's exact Git blob identity is `e680515aadf82bb34e513d879b1b1235d32b90ed`.

Evaluator: read the portable specification, apply it to the fictional test brief, and return an independent response using the template. Use only these four files. Do not consult other repositories, records or discussions. If a declared member is absent, an undeclared file is present, or a supplied hash fails verification, stop and report the mismatch. If you cannot compute hashes, report the limit rather than asserting that integrity was cryptographically verified.
