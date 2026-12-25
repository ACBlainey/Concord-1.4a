# GOV-INC-019 — GTP substitute topology constraints

**Source:** `02_Domains/04_Governance/V2.1/Completed/Fractal_GTP_Substitute_Candidate_Topology_Formalisation_033.md`, reduced blob `a51f2b3f1617fd2f27c70172c52378ead8c24944`; full same-path [Concord-1.3 original](https://github.com/ACBlainey/Concord-1.3/blob/main/02_Domains/04_Governance/V2.1/Completed/Fractal_GTP_Substitute_Candidate_Topology_Formalisation_033.md), blob `4d999034411e3dce8a0de0bea76ff279677297e3`, Formalisation 033 §§1, 3, 4, 6.

## Section 14, Chapter 132 §132.0d — Candidate selection integrity and topology neutrality

**Destination:** `02_Domains/04_Governance/V2.2/Section_14_Chapters_131-140.md`. Extend **Architecture to be designed — outer-ring topology** with:

Use a stable triangle-ID ordering for reproducible enumeration and audit only; candidate traversal or sorting order must not bias the uniform holder selection. Record the ring number and candidate-position-to-verified-holder mapping within the protected selection record. Mixed-resolution traversal or change of resolution within a candidate event requires an explicit, independently authorised resolution-transition mapping; do not silently merge triangles or candidate graphs at different scales. Validate this mapping alongside existing topology revision and seam requirements.

## Section 02, Chapter 12 §12.29.10 — Steward appointment: settled constraints and unresolved founding mechanism

Extend the existing **Architecture to be designed — stewardship appointment and founding legitimacy** paragraph:

Determine with the existing Stewardship Selection and Allocation owner whether and under what conditions the same participant may hold multiple underlying office appointments across distinct legitimate contexts, and how temporary position occupancy is constrained. This is an unresolved appointment question separate from the settled prohibition on multiple voting positions in the same decision-event graph and the requirement for equal selection weight per distinct eligible person.

## Placement boundaries

The ordinary ring sets, irregular-node geometry, node-centred frontier over all incident triangles, deduplication, independently lawful vacancy and mandate, unbiased draw, fixed mesh snapshot, eligibility recheck and single-position authority already survive in §§12.9.0a, 132.0c–d. Origin triangle's other positions are not included in the ordinary first/second sets or the proposed outward new-triangle frontier. Do not restore the superseded origin-excluded discovery method in 033. Higher-ring adoption and validation remain open; 041 provides the later proposed node-centred pseudocode, while 037 and 034 retain implementation/validation context. Exceptional security threshold and single-versus-combined ring selection are already staged in GOV-INC-014. No automatic appointment, weighting formula or new authority is established.