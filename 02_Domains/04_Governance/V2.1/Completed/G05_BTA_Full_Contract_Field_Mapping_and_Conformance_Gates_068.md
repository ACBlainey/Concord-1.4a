# G-05 — BTA Full Contract Field Mapping and Conformance Gates 068

Residual field-level interface detail for Governance V2.2 §§28.10–28.12 and 54.26. The controlling portable contract remains BTA v1.0; this note does not establish complete conformance.

## Actual portable contract

BTA Portable Module v1.0 §23 defines **28 named fields**:
`TransitionID`, `ObjectOrFunctionRefs`, `Scope`, `TransitionClass`, `ObjectCardinality`, `ParticipatingOwnerRefs`, `PriorValidStateRefs`, `TransitionBasisRefs`, `TransitionPhaseRefs`, `TransitionStateRefs`, `PendingStateRefs`, `CompletionConditionRefs`, `ProtectedUnresolvedStateRefs`, `NonPropagationRules`, `ValidationRefs`, `RelationalEffectRefs`, `ExternalConsequenceRefs`, `SurvivingDutyRefs`, `SurvivingValueRefs`, `TerminatedAuthorityRefs`, `ReleasedResourceRefs`, `DependencyRefs`, `TemporalRelationRefs`, `RecoveryRefs`, `NextStateRefs`, `ReversibilityState`, `UncertaintyOrDisputeState`, `Provenance`.

## Legacy machine-readable mapping

`02_Domains/03_Research/Development_Archive/Portable_Modules/Bounded_Transition_Architecture/03_Pre_PMEDG_Testing/BTA Machine-Readable Transfer Test 003 — Blind Test Brief and Transition Object.md` includes a concrete YAML `BoundedTransitionContract` object. Some names differ from graduated v1.0: `ParticipatingStateSystemRefs` vs `ParticipatingOwnerRefs`, `TransitionEpochOrPhaseRefs` vs `TransitionPhaseRefs`, `ScopedValidationRefs` vs `ValidationRefs`, `ExternalityReviewRefs` vs `ExternalConsequenceRefs`, `ClockTransitionRelationRefs` vs `TemporalRelationRefs`, `RollbackOrRecoveryRefs` vs `RecoveryRefs`.

These are proposed semantic comparisons, not proven synonyms. Externality review is not necessarily external consequence. Apply the legacy preservation and material-optional-field rules in §54.26.

## Remaining host conformance requirements

- Preserve nested state values and unmatched original keys through lossless round-trip and versioned mapping; retain original semantics and provenance.
- Verify consequential basis and represented owners where materially necessary. A transition basis reference cannot establish authority, and conflicting active-authority claims cannot override explicit terminated authority.
- Preserve independent pending dimensions and completion conditions without forcing synchronous closure. Validate dependency and temporal relations only within their owner-system meanings; unknown material temporal ordering remains unresolved, not artificially serialised.
- Verify current resource state and queued-action eligibility through competent owners; flag malformed or absent provenance for high-consequence transitions.
- Full field-level host conformance remains to be designed. Adapter 067 covers only a subset; use the source YAML for implementation checks and report mapping ambiguities explicitly.

Sources: BTA Portable Module v1.0 §§5–27; BTA Machine-Readable Transfer Test 003; Governance G-05 059–067.
