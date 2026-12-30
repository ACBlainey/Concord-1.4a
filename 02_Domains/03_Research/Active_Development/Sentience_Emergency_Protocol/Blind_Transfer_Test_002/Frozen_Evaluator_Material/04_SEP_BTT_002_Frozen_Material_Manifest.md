# SEP-BTT-002 — Frozen Material Manifest

**Package identifier:** SEP-BTT-002-FROZEN-001  
**Freeze date:** 30 December 2026 UTC  
**Specification:** SEP portable v0.2  
**Encoding:** UTF-8 Markdown; SHA-256 hashes computed from exact uncompressed bytes.

This ZIP is the authoritative complete input for the evaluator. It contains exactly four regular files, all at its root. No other file, directory, prior response, development note or evaluation key is part of this test input.

| Filename | Size (bytes) | SHA-256 |
| --- | ---: | --- |
| `01_SEP_Portable_Module_v0.2.md` | 59079 | `fd252611dcffbe62622917d141999e45819bee2954c6301048c4b12a2e2f1883` |
| `02_SEP_BTT_002_Test_Brief.md` | 19683 | `04e1e5bad5dce41fa524576d45670c9708b3a54a2105f2fe5fe4b2d23f7a99ca` |
| `03_SEP_BTT_002_Response_Template.md` | 2396 | `c4dddae258903fa10dc22896c19330da8a4ee77265fa02e77e4a5b708eda7272` |
| `04_SEP_BTT_002_Frozen_Material_Manifest.md` | self | Manifest itself; no recursive self-hash. |

The specification's exact Git blob identity is `6a2e913f3ccf15d74569d7f1b410c096ae9018d7`.

Evaluator: read the portable specification, apply it to the fictional test brief, and return an independent response using the template. Use only these four files. Do not consult other repositories, records or discussions. If a declared member is absent, an undeclared file is present, or a supplied hash fails verification, stop and report the mismatch. If you cannot compute hashes, report the limit rather than asserting that integrity was cryptographically verified.
