# GOV-INC-048 — Substitute draw implementation and failure gates

**Source:** `02_Domains/04_Governance/V2.1/Completed/Vertex_Adjacent_Substitute_Selection_Operational_Candidate_027.md`, reduced blob `dad99adbd8a0bdc3c10b11d75f86ad8b795891bc`; complete same-path Concord-1.3 `0537ce97bac091db1f9868f4ecc8406bc5affbc7`. Operational Candidate 027; proposed engineering requirements, not an adopted randomness implementation.

## Section 14, Chapter 132 §132.0d — Candidate selection integrity and topology neutrality

**Destination:** `02_Domains/04_Governance/V2.2/Section_14_Chapters_131-140.md`. Insert after the first paragraph's fair-selection and neutral failure-route rules:

**Architecture to be designed — auditable selection implementation:** Canonicalise and commit a hash of the order-independent eligible-holder set and its applicable eligibility evidence for this draw before observing its outcome. Define an independently verifiable randomness source/procedure that cannot be biased by a requester, recusing holder or convening authority. Evaluate candidate approaches such as a publicly verifiable randomness beacon or multiparty commit/reveal without assuming one is already chosen. When at least two eligible holders remain, use an unbiased index over the distinct eligible people (e.g. rejection sampling rather than biased modulo reduction). Record draw identity, seed/randomness evidence, eligible-set commitment, selection result and protected reason-coded exclusions; publish only the authorised privacy-preserving audit projection. Preserve the same event identity and immutable attempt history through any predefined neutral retry. Specify the treatment of a selected holder who declines, separately from a post-selection eligibility failure.

## Section 02, Chapter 12 §12.9.0a — Cause-specific recusal and context-controlled node-ring substitution

**Destination:** `02_Domains/04_Governance/V2.2/Section_02_Chapters_011-020.md`. Extend the paragraph beginning “Every substitute occupies”:

At the lawful replacement transition, ensure that the original holder's unconsumed authority for that decision position is suspended before the substitute can exercise it. Bind the substitute authorisation to original triad and position identity, selected participant, originating node, decision event, authority basis, scope and termination condition. This is not simultaneous occupancy or a technical credential that stores authority.

Extend the concluding implementation-specification paragraph:

Preserve distinct diagnostics for an incomplete/unverifiable candidate pool versus a verified exhausted pool, invalid or biased draw evidence, and selected holder subsequently becoming ineligible or declining; distinguish these from a missing lawful vacancy, ineligibility and expired commitment authority. Use existing valid-event, quorum, identity and non-operative tally diagnostics rather than duplicating them.

## Placement boundaries

Published §§12.9.0a, 132.0c–d specify lawful vacancy, candidate eligibility, deterministic default for one eligible person, uniform draw for two or more, independent authority revalidation, finite bounded authority and neutral no-redraw rule. GOV-INC-014/019/039/042 stage exceptional threat review, topology/identity and mapping details. Do not restore the source's superseded undecided minimum of two candidates, duplicate its probability illustration, infer authority from a draw or mandate a specific randomness technology. This adds only the unimplemented cryptographic selection/audit contract and specific failure handling.