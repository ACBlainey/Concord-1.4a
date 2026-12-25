# GOV-INC-028 — BTA field mapping and host validation

**Source:** `02_Domains/04_Governance/V2.1/Completed/G05_BTA_Full_Contract_Field_Mapping_and_Conformance_Gates_068.md`, reduced live blob `f8134637f798db83c5ed9e5e619489e215b1b800`; full same-path Concord-1.3 original `1bc613de929729bf7c75e59c709d7dc9d556abba`. Published incorporation pending.

**Destination:** `02_Domains/04_Governance/V2.2/Section_06_Chapters_051-060.md`, Chapter 54 §54.26, **BTA Complete Field Contract and Legacy Mapping Safeguards**. Insert the actual field list and candidate mapping pairs after the existing contract-description sentence and before legacy conversion guidance; extend the final host-validation sentence with the specific validation requirements below. Cross-reference Chapter 28 §28.10 rather than duplicating the field-level interface there.

## Material for incorporation

For the BTA transition interface already described, the 28 named fields are:

`TransitionID`, `ObjectOrFunctionRefs`, `Scope`, `TransitionClass`, `ObjectCardinality`, `ParticipatingOwnerRefs`, `PriorValidStateRefs`, `TransitionBasisRefs`, `TransitionPhaseRefs`, `TransitionStateRefs`, `PendingStateRefs`, `CompletionConditionRefs`, `ProtectedUnresolvedStateRefs`, `NonPropagationRules`, `ValidationRefs`, `RelationalEffectRefs`, `ExternalConsequenceRefs`, `SurvivingDutyRefs`, `SurvivingValueRefs`, `TerminatedAuthorityRefs`, `ReleasedResourceRefs`, `DependencyRefs`, `TemporalRelationRefs`, `RecoveryRefs`, `NextStateRefs`, `ReversibilityState`, `UncertaintyOrDisputeState`, `Provenance`.

The six concrete legacy-to-current comparisons requiring semantic validation are:

| Historical YAML key | Current counterpart for comparison |
|---|---|
| `ParticipatingStateSystemRefs` | `ParticipatingOwnerRefs` |
| `TransitionEpochOrPhaseRefs` | `TransitionPhaseRefs` |
| `ScopedValidationRefs` | `ValidationRefs` |
| `ExternalityReviewRefs` | `ExternalConsequenceRefs` |
| `ClockTransitionRelationRefs` | `TemporalRelationRefs` |
| `RollbackOrRecoveryRefs` | `RecoveryRefs` |

They are proposed comparisons, not established equivalences. **Architecture to be designed — field-level host validation:** require versioned lossless round-trip including nested state values and unmatched original keys; validate mapping against actual source-object semantics and preserve ambiguous cases for competent review. Explicitly terminated authority must remain non-active even if another represented field claims it is active. Validate dependency and temporal fields within their owner-system semantics: unknown material temporal ordering remains unresolved rather than artificially serialised. Explicitly flag malformed or absent provenance for high-consequence transitions. Explicitly include owner-verified current resource state in the existing queued-action prerequisite recheck.

## Placement boundaries

Field names are verified against the current existing BTA interface §23, blob `3e3b4846e0ecefe37489d7deb16b909c740d50f6`; legacy keys against historical machine-readable Transfer Test 003, blob `70285b91c7d198c3039e478f4938cce97b7f2994`, path `02_Domains/03_Research/Development_Archive/Portable_Modules/Bounded_Transition_Architecture/03_Pre_PMEDG_Testing/BTA Machine-Readable Transfer Test 003 — Blind Test Brief and Transition Object.md`. The existing §54.26 states 28 fields and six comparisons but does not enumerate their names. Do not create a second governing architecture or cite the portable extract as granting authority. Material optionality, independent transition dimensions, preservation of original keys and values, quarantine, owner proof, no inferred permission/restoration, partial closure and affected-step-only withholding already survive in §§28.10–12 and 54.26. Stage GOV-INC-025 already adds duplicate YAML-key rejection. Adapter 067's limited fixture is archival evidence, not deployed conformance.