# Triadic Decision Making — Authority-Conserving Substitution Interface 007

**Status:** PMEDG candidate, developmental specification, not a graduated portable module or constitutional amendment.

## 1. Core invariant

An independently authorised expanded triad supplies **one resultant** for **one original decision position** (one of three), preserving its voting weight and bounded mandate. No fourth position or extra original-level votes are created. For P=(P1,P2,P3), let Q=(Q1,Q2,Q3) substitute for P2; P1 and P3 remain unchanged.

**Authority conservation:** Authority(resultant(Q)) ≤ Authority(P2), and weight(resultant(Q) at original level) = weight(P2). Any substantive restriction on P2 persists through the substitution. The equality of weight does not imply automatic eligibility or jurisdiction; a substitution must be authorised separately.

## 2. Resolution interface

- Input: an existing legally valid decision position, question, bounded mandate, an independently authorised substitute forum and valid internal participation.
- Internal resolution: F/F/A → F, A/A/U → A, F/A/U → U, subject to separately valid quorum and procedural rules.
- Output: **one** F/A/U resultant attached to the original position's identity and provenance, not the internal ballots as original-level votes.
- Final resolution: combine the three original-level positions or resultants as three equally weighted positions. Never flatten a nested structure into pooled ballots.

A member's one-third **voting position** is not a grant of one-third of all constitutional jurisdiction or an independently divisible quantum of executive power.

## 3. Recursive substitution (formal design invariant, not authorisation)

If Q2 is itself lawfully substituted by triad T1, T2, T3, the T resultant occupies Q2; Q's resultant still occupies P2. The original P2 weight is unchanged. Thus the maximum original-level contribution from any nested subtree remains **one position**. This is a mathematical conservation property, not permission for repeated expansion. Each actual substitution requires its own authority and stopping rule.

## 4. Distinguish two arrangements

**Single-position substitution:** An internal extended triad occupies one position of an original triad; the other two positions may remain individual Stewards.

**Three-position virtual triad:** Three authorised constituent triads each supply one resultant; their three resultants together occupy the three positions of the final triad. The three constituent triads do not form a nine-position voting body.

Neither arrangement makes an advisory Steward an automatic voter or bypasses lawful quorum.

## 5. Worked examples

1. Original P1=F, P3=A, substituted P2 is Q=[F,F,A] → F. Original-level result F/F/A → F. Q's three internal ballots are not counted alongside P1 and P3.
2. The anti-pooling counterexample is preserved in Governance V2.2 §12.9.4 and portable companion 008, C-008-04.
3. P2=Q where Q1=F, Q3=A, Q2=T=[F,F,A]→F. Q=F/F/A→F. Original P1=F, P3=A → original F/F/A→F. T adds no new original-level vote.
4. Internal triad unresolved: Q=[F,A,U]→U. The original-level position becomes U, not an automatic Against or vacancy.
5. One original-level position's substitution lacks lawful appointment: even if Q=[F,F,F], Q has no valid resultant for legal effect. Do not treat its mathematical F as authorised.

## 6. Required provenance

Original position identifier; source of authority; question and scope; substitution authorisation; each internal position's identity and eligibility; quorum; conflict/recusal and abstention codes; internal ballots; internal resultant; original-level position resultant; timestamps, expiry, review and termination. For recursive cases, preserve the complete path of substitutions and the one-position mapping at every interface.

## 7. Unresolved interfaces

Six-Steward vertex-to-office mapping; independent eligibility and quorum; common-competence authorisation; exceptional expansion stopping conditions. Governance V2.2 §§12.0i and 12.9.2–3a prohibit repeated participation within a decision event; implementing the distinct-holder mapping remains unresolved. These are design requirements, not grounds to invent authority.

## 8. PMEDG development status

Retained for portable-module integration and independent validation: the current `04_Portable_Modules/Triadic Decision Making Module.md` does not explicitly contain this substitution interface. Companion 008 preserves the source comparison and generic amendment constraints. Governance V2.2 §§12.0i and 12.9.1–4 cover the governance-specific mechanism.

**Concord source interface:** Governance V2.1 Chapter 12 Reconciled Candidate 007, §12.9.3. Other relevant interfaces: Chapters 9, 28–30, 54, 100, 132, 149–151 and 198.
