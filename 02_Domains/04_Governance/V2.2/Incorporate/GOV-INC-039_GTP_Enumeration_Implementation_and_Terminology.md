# GOV-INC-039 / 040 / 041 — GTP enumeration implementation and terminology

**Sources:** `02_Domains/04_Governance/V2.1/Completed/GTP_Node_Centred_Ring_Enumeration_Provisional_Revision_041.md` (live `d8f8dab943c2fd0a80a43b98331c77c338fdd530`; exact same-path Concord-1.3 `a9b8dff85f93243c386ecde177efddac4be1f90b`); `02_Domains/04_Governance/V2.1/Completed/GTP_Node_Ring_Enumeration_Proposed_Implementation_037.md` (live `8ad868550a31b3397098834bfd2027921949aabe`; exact same-path Concord-1.3 `c70964603fec2055689e406655ec8588c995f66e`); `02_Domains/04_Governance/V2.1/Completed/GTP_Node_Terminology_Authorial_Standardisation_035.md` (live `3eeb8c4d9797f76ea27343be5f9a95e62fe4f5f2`; exact same-path Concord-1.3 `b9080ca24243b4d033b0f00394f8e586a000003f`). Revised engineering proposal 041 supersedes the origin-excluded discovery frontier from 037; terminology decision 035 is authorial. Published incorporation pending.

## Section 14, Chapter 132 §132.0d — Candidate selection integrity and topology neutrality

**Destination:** `02_Domains/04_Governance/V2.2/Section_14_Chapters_131-140.md`. Extend **Architecture to be designed — outer-ring topology** with the specific proposed implementation constraints:

- Validate that the originating node belongs to the originating triangle before enumeration. For the proposed third-and-later-ring traversal, initialise both visited triangles and frontier to the entire incident-triangle set. At each breadth-first step, derive the next frontier as the union of **full-edge-adjacent** triangles of the current frontier minus the visited set; stop when empty. Yield all three triangle-owned positions of each newly reached triangle, then add those triangles to visited and advance the frontier. Validate that the geometric outward-ring memberships beyond the second ring are origin-independent for different starting triangles at the same node, with mesh revision/resolution fixed. Candidate eligibility and authority remain per event. This is a proposed detailed implementation, not a claim that an unvalidated ring topology is adopted.
- Use distinct types for triangle ID, node ID and verified participant/holder ID. Identify a Steward position by the ordered pair `(triangle_id,node_id)`, not holder identity. Resolve a verified holder separately from the position identifier.

## Section 14, Chapter 132 §132.0c — Node-associated Steward positions and bounded substitution rings

Extend the opening terminology paragraph:

Use **node** in new Governance prose, mechanisms, interfaces and file titles. For new mathematical formulas/code, prefer `node_id`, `nodes(triangle)`, `triangles_at_node` and `origin_node`; retain *vertex* when quoting historical sources or interfacing with a geometry library requiring that term. Do not silently rename or rewrite historical quotations, filenames, hashes or archived source text.

## Placement boundaries

The first two ring sets, six regular positions, distinct-holder deduplication, no extra authority, full-node incident discovery, exclusion of previously visited triangles, irregular-node and seam validation, selection and emergency separation already survive in §§12.9.0a and 132.0c–d. GOV-INC-019 stages stable audit ordering, protected holder mapping, authorised resolution transition and underlying appointment multiplicity; GOV-INC-014 stages lawful exceptional widening. Do not reintroduce 037's superseded origin-excluded frontier, an arbitrary fixed third-ring size or repeat the covered full selection pseudocode. The source 041 reference algorithm remains archived; the above captures the additional executable frontier/termination, neutrality check and typed representation details rather than duplicating the first/second ring rules. No new appointment mechanism or change to geometry.