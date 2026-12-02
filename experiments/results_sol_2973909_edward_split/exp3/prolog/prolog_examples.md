# Rules lowered to Prolog — worked examples (from held-out issues)

## A writ petition seeking to invalidate registered property documents may be declined where the petitioner has already pursued an efficacious alternative remedy for the same dispute, particularly when the petition would require resolution of disputed facts and the petitioner has pursued multiple proceedings.

```prolog
% Q: Should a writ proceeding under Articles 226/227 (or Article 32) be entertained when the relief sought depends on a material factual dispute that requires evidentiary proof?
% THEN writ_relief_inappropriate: The court should refuse to grant the writ or decline to decide the merits, directing the parties to pursue their claim in an appropriate civil forum where evidence can be adduced.
fires('81.0', Case) :- ( c_writ_proceeding(Case), c_disputed_factual_issue_requires_evidence(Case) ).

c_writ_proceeding(k0_0).
c_disputed_factual_issue_requires_evidence(k0_0).

?- fires('81.0', k0_0).   % true
```

**Derived:** writ_relief_inappropriate  
**Court's conclusion:** The High Court was justified in dismissing the writ petition. The appellant remained free to pursue the statutory remedy already invoked or another remedy available in law, and the issues were to be decided there on their merits.

## A writ petition seeking to invalidate registered property documents may be declined where the petitioner has already pursued an efficacious alternative remedy for the same dispute, particularly when the petition would require resolution of disputed facts and the petitioner has pursued multiple proceedings.

```prolog
% Q: When can a writ petition under Article 226 be entertained to challenge a contractual matter if alternative statutory or contractual remedies are available?
% THEN writ_should_not_be_entertained: The court should refuse to entertain the writ petition and direct the party to pursue the available alternative remedy.
fires('675.0', Case) :- ( c_contractual_writ_challenge(Case), c_alternative_remedy_available(Case) ).

c_contractual_writ_challenge(k0_2).
c_alternative_remedy_available(k0_2).

?- fires('675.0', k0_2).   % true
```

**Derived:** writ_should_not_be_entertained  
**Court's conclusion:** The High Court was justified in dismissing the writ petition. The appellant remained free to pursue the statutory remedy already invoked or another remedy available in law, and the issues were to be decided there on their merits.

## The supported sale evidence, rather than an unsupported earlier transaction, determines the compensation in this case.

```prolog
% Q: In land acquisition compensation proceedings, when can sale‑related or valuation‑register evidence be rejected for determining market value?
% THEN market_value_evidence_rejected: The court will not accept the challenged evidence for determining the market value of the acquired land, and the valuation must be based on other admissible, reliable, comparable‑sale or expert evidence.
fires('2.4', Case) :- ( c_land_acquisition_compensation_proceeding(Case), ( c_sale_evidence_unproved(Case) ; c_sale_evidence_noncomparable(Case) ; c_valuation_register_without_statutory_basis(Case) ) ).

c_land_acquisition_compensation_proceeding(k1_0).
% c_sale_evidence_unproved(k1_0).   % UNKNOWN - no fact
c_sale_evidence_noncomparable(k1_0).
% c_valuation_register_without_statutory_basis(k1_0).   % FALSE - no fact

?- fires('2.4', k1_0).   % true
```

**Derived:** market_value_evidence_rejected  
**Court's conclusion:** The claimants were entitled to compensation at Rs. 3,250 per bigha, and the unsupported 1958 transaction was not a basis for a higher valuation.

