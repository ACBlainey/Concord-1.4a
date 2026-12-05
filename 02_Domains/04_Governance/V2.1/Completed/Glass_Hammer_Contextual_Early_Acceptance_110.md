# Glass Hammer — Contextual Early Acceptance 110

Residual implementation interface for Governance V2.2 §§12.0g–12.0l.

## Acceptance and late-ballot reconciliation

Stage 093 retained late-third-ballot provenance, whereas Stage 108 closed ballot acceptance immediately. Stage 110 separated arithmetic determination from acceptance and retained a separately context-guarded, single-use third-ballot submission route. Its adapter was kept separate from Stage 108. Production reconciliation of those incompatible behaviours and source-owned timing/eligibility policies remains unresolved.

Under the current Chapter 12 rule, all three official ballots are mandatory for ordinary progression and effect. Only separately authorised emergency action may proceed after two matching official ballots; the third ballot remains mandatory and cannot reverse the determined mathematical result. Preserve the distinction between determination, acceptance and independent execution authority.

Require documented contextual justification, an identifiable authorised evaluator and a review/challenge route. Bind evidence through the owner verification requirements in Integration 111. A supplied `basis` string or `early_context_justified` boolean is not authority evidence.

Stage 110's broader early-acceptance fixture does not validate the current ordinary voting rule. The explanatory analogy imposes neither a literal hammer nor a six-digit state-code implementation requirement.
