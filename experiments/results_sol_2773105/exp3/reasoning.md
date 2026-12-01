# Issue-level IRAC reasoning (generator: openai/gpt-oss-120b)

### Issue
The Supreme Court may dissolve a marriage under its constitutional power when the marriage is emotionally and practically dead, even though the asserted statutory ground of cruelty was not proved, and may make dissolution conditional on property being transferred to the other spouse.

**Rule** (M0, sim 0.837): Can a High Court exercising second‑appellate or statutory revisional jurisdiction overturn concurrent factual findings of lower courts when those findings are supported by the record, not perverse, and no substantial question of law is raised?
`IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law THEN high_court_may_not_interfere_with_concurrent_findings`

**Application**
```
IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law
  second_appeal = unknown
  revisional_jurisdiction = unknown
  concurrent_factual_findings = unknown
  findings_supported_by_evidence = unknown
  findings_not_perverse = unknown
  no_substantial_question_of_law = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The trial court and the first appellate court (or equivalent lower authority) have arrived at the same factual conclusions.; The concurrent factual findings are backed by material evidence in the record and are not based on speculation or lack of proof.; The findings are not perverse; i.e., they are not contrary to logic, the evidence, or established law.; No substantial question of law, as defined by Section 100 CPC, is raised that warrants the High Court’s intervention.

**Rule** (12.7, sim 0.836): Does a court decree (including a compromise decree or a decree incorporating a family settlement) relating to immovable property require compulsory registration under the Registration Act, 1908?
`IF (decree_is_court_decree_or_order and ((property_is_subject_matter_of_original_suit and decree_merely_recognizes_preexisting_right_or_settles_competing_titles) or (decree_predates_narrowing_amendment and decree_deals_with_property_outside_suit))) and not collusion_alleged and not gift_lease_or_decree_transfer_alleged THEN decree_exempt_from_compulsory_registration`

**Application**
```
IF (decree_is_court_decree_or_order and ((property_is_subject_matter_of_original_suit and decree_merely_recognizes_preexisting_right_or_settles_competing_titles) or (decree_predates_narrowing_amendment and decree_deals_with_property_outside_suit))) and not collusion_alleged and not gift_lease_or_decree_transfer_alleged
  decree_is_court_decree_or_order = True
  property_is_subject_matter_of_original_suit = unknown
  decree_merely_recognizes_preexisting_right_or_settles_competing_titles = unknown
  decree_predates_narrowing_amendment = unknown
  decree_deals_with_property_outside_suit = unknown
  collusion_alleged = unknown
  gift_lease_or_decree_transfer_alleged = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (51.0, sim 0.835): Can a statutory revisional court under rent‑control legislation examine and correct factual findings of the lower authority, or is its power limited to jurisdictional errors?
`IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order THEN revisional_court_may_examine_and_correct_factual_finding`

**Application**
```
IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order
  rent_control_revision = unknown
  statutory_revision_authorizes_examination_of_legality_or_propriety = unknown
  factual_finding_is_material_to_order = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a revision filed under a rent‑control or urban rent restriction statute.; The statute that confers revisional jurisdiction expressly empowers the revisional court to examine the legality, correctness, regularity, or propriety of the order or proceeding.; The factual finding under review is essential to determining whether the order is legal, correct, regular or proper.

**Court's actual conclusion:** The Court exercised its power under Article 142 to dissolve the marriage, subject to the husband transferring the house to his wife and handing over possession; the dissolution would take effect upon both acts.

---
### Issue
The compensation for restricted land must reflect the relevant valuation date and the difference between that land and unrestricted land with development potential.

**Rule** (4.2, sim 0.937): When a land acquisition involves multiple parcels, may the compensation rates differ for parcels that differ in material characteristics such as location, quality, category or development potential?
`IF land_acquisition_compensation_appeal and lands_share_acquisition and lands_have_material_differences and evidence_supports_differences THEN different_compensation_rates_may_be_set`

**Application**
```
IF land_acquisition_compensation_appeal and lands_share_acquisition and lands_have_material_differences and evidence_supports_differences
  land_acquisition_compensation_appeal = True
  lands_share_acquisition = False
  lands_have_material_differences = True
  evidence_supports_differences = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (4.7, sim 0.917): In a compulsory land acquisition, how must the market value for compensation be determined?
`IF land_acquisition_compensation_case THEN market_value_assessment_requires_reliable_comparable_evidence`

**Application**
```
IF land_acquisition_compensation_case
  land_acquisition_compensation_case = True
=> condition True; THEN market_value_assessment_requires_reliable_comparable_evidence
```
**Conclusion:** market_value_assessment_requires_reliable_comparable_evidence
Would change if: land_acquisition_compensation_case

**Rule** (4.4, sim 0.911): When a party seeks enhanced compensation in a land‑acquisition proceeding, what evidentiary requirement must be satisfied for the court to increase the award?
`IF compensation_enhancement_claim and evidence_of_inadequacy THEN enhancement_upheld`

**Application**
```
IF compensation_enhancement_claim and evidence_of_inadequacy
  compensation_enhancement_claim = True
  evidence_of_inadequacy = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant has adduced material, admissible evidence – such as comparable sale transactions, expert valuation reports, demonstrated development potential, documented price escalation, income‑capitalisation calculations, or other reliable proof – that shows the existing award does not reflect the market value of the land.

**Court's actual conclusion:** The compensation was reduced to Rs.55 per square metre for the land acquired under the later notification and to Rs.45 per square metre for the land acquired under the earlier notification, with the statutory benefits specified by the Court.

---
### Issue
A shorter period stated in an agreement between the original holder and an assignee does not defeat the assignee’s timely enforcement of an assigned repurchase right merely because the original contract allowed a longer period.

**Rule** (16.2, sim 0.873): When a suit for specific performance is filed within the statutory limitation period, does mere delay in filing or in performance, absent any third‑party rights, waiver, inequity or plaintiff’s own default, justify refusing the specific performance?
`IF specific_performance_suit and suit_filed_within_applicable_limitation and not(third_party_rights_acquired or waiver_or_inequity or plaintiff_default) THEN delay_alone_does_not_justify_refusal_of_specific_performance`

**Application**
```
IF specific_performance_suit and suit_filed_within_applicable_limitation and not (third_party_rights_acquired or waiver_or_inequity or plaintiff_default)
  specific_performance_suit = True
  suit_filed_within_applicable_limitation = unknown
  third_party_rights_acquired = unknown
  waiver_or_inequity = False
  plaintiff_default = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The suit was instituted before the period prescribed by Article 54 of the Limitation Act, 1963 (or the equivalent provision) expires.; The delay has resulted in a third person acquiring a legal right in the subject matter of the contract.; The plaintiff’s own conduct (e.g., failure to be ready, failure to pay a substantial part of the price, or substantial delay after the contractual performance date) makes granting specific performance inequitable.

**Rule** (M27, sim 0.864): Does a later‑enacted statute or amendment affect a transfer, right or liability that arose before its commencement when the later law contains no express or necessarily implied retroactive provision?
`IF (later_law_enacted_after_event and event_preceded_later_law and later_law_lacks_express_or_necessary_retroactive_intent) THEN earlier_event_remains_valid`

**Application**
```
IF later_law_enacted_after_event and event_preceded_later_law and later_law_lacks_express_or_necessary_retroactive_intent
  later_law_enacted_after_event = unknown
  event_preceded_later_law = unknown
  later_law_lacks_express_or_necessary_retroactive_intent = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The statute or amendment was enacted or came into force after the date on which the transfer, right, or liability in question arose.; The transfer, right, or liability was created, vested, or completed before the later law became effective.; The later law does not contain language expressly stating that it operates retrospectively, nor is there a necessary implication that it was intended to apply to past events.

**Rule** (2.7, sim 0.860): Does a tenant's or lessee's acquisition of only a part of the landlord's interest, or the holding of lease and mortgage interests by the same person, automatically merge the tenancy/lease and extinguish the landlord‑tenant relationship?
`IF (partial_acquisition_of_landlord_interest) or (lease_and_mortgage_held_by_same_person_without_higher_lower_relation) or (acquisition_of_subordinate_interest_without_intent_to_merge) THEN tenancy_continues_without_merger`

**Application**
```
IF partial_acquisition_of_landlord_interest or lease_and_mortgage_held_by_same_person_without_higher_lower_relation or acquisition_of_subordinate_interest_without_intent_to_merge
  partial_acquisition_of_landlord_interest = unknown
  lease_and_mortgage_held_by_same_person_without_higher_lower_relation = unknown
  acquisition_of_subordinate_interest_without_intent_to_merge = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The tenant or lessee has acquired only some co‑owners' shares or only a portion of the landlord's reversionary interest, not the entire landlord interest in the whole property.; A single person holds both a leasehold interest and a mortgage (or usufructuary mortgage) over the same property, and the lease and mortgage are not in a hierarchical (higher‑lower) relationship as defined under the Transfer of Property Act.; The holder possesses both a superior landlord interest and a subordinate raiyati (or similar) interest in the same land, but there is no clear, express intention to merge the two interests into a single estate.

**Court's actual conclusion:** The shorter period did not deprive the plaintiff of the right to enforce the assigned repurchase agreements, because the plaintiff exercised that right within the stipulated two-year period.

---
### Issue
A written agreement specifying a sale, consideration, payment terms, and consequences for breach remains an agreement for sale rather than a loan merely because it includes quantified remedies for breach.

**Rule** (293.0, sim 0.880): When a written agreement expressly records a sale of land and its price, can oral evidence or a claim of a loan/security arrangement override the written terms?
`IF (written_document_describes_sale and written_document_specifies_price and not written_document_mentions_loan_security and not oral_evidence_supported_by_independent_proof) THEN transaction_is_sale_agreement_and_written_price_is_binding`

**Application**
```
IF written_document_describes_sale and written_document_specifies_price and not written_document_mentions_loan_security and not oral_evidence_supported_by_independent_proof
  written_document_describes_sale = True
  written_document_specifies_price = True
  written_document_mentions_loan_security = False
  oral_evidence_supported_by_independent_proof = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: Oral statements offered to vary, contradict, or add to the written price are backed by independent documentary evidence (e.g., receipts, bank statements, third‑party testimony) that substantively proves a different consideration.

**Rule** (16.1, sim 0.876): When does a plaintiff seeking specific performance of a sale agreement for immovable property obtain the relief?
`IF specific_performance_suit and valid_contract and plaintiff_continuously_ready_and_willing and not (equitable_ground_exists or contract_terms_uncertain) THEN specific_performance_granted`

**Application**
```
IF specific_performance_suit and valid_contract and plaintiff_continuously_ready_and_willing and not (equitable_ground_exists or contract_terms_uncertain)
  specific_performance_suit = unknown
  valid_contract = True
  plaintiff_continuously_ready_and_willing = unknown
  equitable_ground_exists = False
  contract_terms_uncertain = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The suit is filed for specific performance of a contract for sale of immovable property.; From the date of the contract through the hearing, the plaintiff has shown readiness and willingness to perform his part (e.g., has sufficient funds, has made payments, has taken steps required by the contract).

**Rule** (76.0, sim 0.873): When does a transfer of property, effected by a single instrument containing a repayment‑and‑reconveyance condition, constitute a mortgage by conditional sale rather than an outright sale with a right of repurchase?
`IF single_document_contains_repurchase_condition and condition_embodied_in_same_document and parties_intended_transfer_as_security and debtor_creditor_relationship THEN transaction_is_mortgage_by_conditional_sale`

**Application**
```
IF single_document_contains_repurchase_condition and condition_embodied_in_same_document and parties_intended_transfer_as_security and debtor_creditor_relationship
  single_document_contains_repurchase_condition = False
  condition_embodied_in_same_document = False
  parties_intended_transfer_as_security = False
  debtor_creditor_relationship = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The document was an agreement for sale, not a loan transaction, and its breach clauses did not prevent specific performance.

---
### Issue
A prior direction to deliver possession cannot be enforced through writ relief after later events have displaced its practical basis and the claimant has accepted the process for resolving the intervening dispute.

**Rule** (56.0, sim 0.890): Can a constitutional writ under Article 226/227 be entertained when the relief sought depends on disputed material facts that require evidentiary determination?
`IF constitutional_writ_proceeding and disputed_material_facts and relief_requires_factual_determination THEN writ_relief_not_granted`

**Application**
```
IF constitutional_writ_proceeding and disputed_material_facts and relief_requires_factual_determination
  constitutional_writ_proceeding = unknown
  disputed_material_facts = unknown
  relief_requires_factual_determination = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The petition is filed under Article 226 or Article 227 of the Constitution seeking a writ, mandamus, or order in the nature of mandamus.; The core factual issues (e.g., title, possession, valuation, purity, fraud, prior possession) are contested and there is no conclusive documentary or testimonial proof establishing them.

**Rule** (M29, sim 0.880): Does a later suit or claim for relief that was omitted from an earlier suit, without the court’s leave, and arising from the same cause of action, get barred under Order II Rule 2 of the CPC (or the constructive‑res‑judicata principle of Section 11(Explanation IV) CPC)?
`IF (later_suit_for_omitted_relief or later_claim_for_omitted_ground) and same_cause_of_action and plaintiff_entitled_to_relief and relief_omitted_without_leave THEN later_suit_or_claim_barred`

**Application**
```
IF (later_suit_for_omitted_relief or later_claim_for_omitted_ground) and same_cause_of_action and plaintiff_entitled_to_relief and relief_omitted_without_leave
  later_suit_for_omitted_relief = False
  later_claim_for_omitted_ground = False
  same_cause_of_action = False
  plaintiff_entitled_to_relief = False
  relief_omitted_without_leave = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (M19, sim 0.880): Does a prior decision operate as a bar under res judicata when the earlier proceeding did not directly and substantially decide the issue, lacked jurisdiction, involved different parties, or concerned a different subject‑matter?
`IF (prior_proceeding and later_suit_directly_addresses_issue) and (issue_not_directly_substantial or prior_court_lacked_jurisdiction or parties_different or subject_matter_different) THEN prior_decision_not_res_judicata_bar`

**Application**
```
IF (prior_proceeding and later_suit_directly_addresses_issue) and (issue_not_directly_substantial or prior_court_lacked_jurisdiction or parties_different or subject_matter_different)
  prior_proceeding = True
  later_suit_directly_addresses_issue = False
  issue_not_directly_substantial = False
  prior_court_lacked_jurisdiction = unknown
  parties_different = False
  subject_matter_different = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: later_suit_directly_addresses_issue + issue_not_directly_substantial; later_suit_directly_addresses_issue + parties_different; later_suit_directly_addresses_issue + subject_matter_different

**Court's actual conclusion:** The Court would not direct enforcement of the earlier possession order after the land had been returned to the landowner authority; the earlier order could not be implemented in the circumstances.

---
### Issue
An appellate court may set aside an acquittal when a proper assessment of the evidence supports guilt and the trial court’s rejection of the evidence overlooked material features.

**Rule** (M7, sim 0.961): When may an appellate court lawfully reverse an acquittal on appeal?
`IF appeal_against_acquittal and (trial_court_assessment_perverse or trial_court_misread_evidence or trial_court_overlooked_material_evidence or trial_court_reasoning_unreasonable) and (no_reasonable_alternative_view or evidence_establishes_guilt_beyond_reasonable_doubt) THEN reversal_of_acquittal_upheld`

**Application**
```
IF appeal_against_acquittal and (trial_court_assessment_perverse or trial_court_misread_evidence or trial_court_overlooked_material_evidence or trial_court_reasoning_unreasonable) and (no_reasonable_alternative_view or evidence_establishes_guilt_beyond_reasonable_doubt)
  appeal_against_acquittal = True
  trial_court_assessment_perverse = True
  trial_court_misread_evidence = True
  trial_court_overlooked_material_evidence = False
  trial_court_reasoning_unreasonable = True
  no_reasonable_alternative_view = True
  evidence_establishes_guilt_beyond_reasonable_doubt = True
=> condition True; THEN reversal_of_acquittal_upheld
```
**Conclusion:** reversal_of_acquittal_upheld
Would change if: appeal_against_acquittal

**Rule** (5.5, sim 0.952): When a State appeals a trial court's acquittal, may the appellate court review the entire evidentiary record, give due weight to the trial court's credibility assessment and the presumption of innocence, and reverse the acquittal if the evidence, on such review, establishes guilt?
`IF appeal_against_acquittal and appellate_court_reviews_evidence and trial_court_assessment_given_weight and evidence_supports_guilt and reversal_explained THEN appellate_court_may_reverse_acquittal`

**Application**
```
IF appeal_against_acquittal and appellate_court_reviews_evidence and trial_court_assessment_given_weight and evidence_supports_guilt and reversal_explained
  appeal_against_acquittal = True
  appellate_court_reviews_evidence = True
  trial_court_assessment_given_weight = unknown
  evidence_supports_guilt = unknown
  reversal_explained = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appellate court accords proper weight to the trial judge’s assessment of witness credibility, the statutory presumption of innocence, the accused’s entitlement to the benefit of reasonable doubt, and the advantage the trial judge had in observing the witnesses.; When the evidentiary record is examined afresh, it establishes the guilt of the accused beyond reasonable doubt.

**Rule** (5.10, sim 0.942): When may a higher court set aside or reverse an acquittal – on appeal or in a private revision – and what conditions must be satisfied?
`IF (appeal_against_acquittal and appellate_court_reappraised_evidence and appellate_court_addressed_acquittal_reasons) or (private_revision_against_acquittal and manifest_illegality_or_gross_miscarriage_or_glaring_defect) THEN set_aside_acquittal_is_permissible`

**Application**
```
IF (appeal_against_acquittal and appellate_court_reappraised_evidence and appellate_court_addressed_acquittal_reasons) or (private_revision_against_acquittal and manifest_illegality_or_gross_miscarriage_or_glaring_defect)
  appeal_against_acquittal = True
  appellate_court_reappraised_evidence = True
  appellate_court_addressed_acquittal_reasons = True
  private_revision_against_acquittal = False
  manifest_illegality_or_gross_miscarriage_or_glaring_defect = unknown
=> condition True; THEN set_aside_acquittal_is_permissible
```
**Conclusion:** set_aside_acquittal_is_permissible
Would change if: appeal_against_acquittal; appellate_court_reappraised_evidence; appellate_court_addressed_acquittal_reasons

**Court's actual conclusion:** The High Court was justified in interfering with the acquittal of the six appellants in relation to the assault on the victim.

---
### Issue
A High Court is bound by a Supreme Court Constitution Bench’s declared law and cannot decide inconsistently with it.

**Rule** (38.0, sim 0.927): Must a court follow a prior decision of a higher or the same court when that decision directly decides the same legal issue and the facts or law are not distinguishable?
`IF (later_case_before_court) and (prior_decision_binding_on_issue) and (same_facts_and_law or prior_decision_directly_decides_issue) THEN must_follow_prior_decision`

**Application**
```
IF later_case_before_court and prior_decision_binding_on_issue and (same_facts_and_law or prior_decision_directly_decides_issue)
  later_case_before_court = True
  prior_decision_binding_on_issue = True
  same_facts_and_law = unknown
  prior_decision_directly_decides_issue = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The material facts and the applicable legal provisions in the later case are indistinguishable from those in the prior decision.; The prior decision expressly addressed and resolved the precise legal issue that arises in the later case.

**Rule** (38.4, sim 0.906): When a bench of the Supreme Court encounters a prior decision of the same Court that is binding and issued by a bench of equal or greater strength, must the later bench follow that decision or refer the matter to a larger bench rather than overrule it?
`IF later_bench and earlier_decision_is_binding and earlier_bench_has_equal_or_greater_strength and not subsequent_change_in_law THEN later_bench_must_follow_or_refer_to_larger_bench`

**Application**
```
IF later_bench and earlier_decision_is_binding and earlier_bench_has_equal_or_greater_strength and not subsequent_change_in_law
  later_bench = unknown
  earlier_decision_is_binding = True
  earlier_bench_has_equal_or_greater_strength = unknown
  subsequent_change_in_law = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The bench currently hearing the matter is a Supreme Court bench of any size.; The earlier decision was delivered by a bench that has the same number of judges as, or more judges than, the later bench.; A valid change in law (e.g., a decision of a larger bench, a per incuriam finding, or a statutory amendment) has occurred after the earlier decision, rendering it no longer the correct law.

**Rule** (38.2, sim 0.905): Must a single judge of a High Court follow an applicable precedent of a higher, coordinate, or same‑court bench, and if he disagrees, must he refer the matter to a larger bench rather than disregard the precedent?
`IF single_judge_and_applicable_precedent_from_higher_or_coordinate_bench and no_larger_bench_has_overturned THEN judge_must_follow_precedent_or_refer_to_larger_bench`

**Application**
```
IF single_judge_and_applicable_precedent_from_higher_or_coordinate_bench and no_larger_bench_has_overturned
  single_judge_and_applicable_precedent_from_higher_or_coordinate_bench = unknown
  no_larger_bench_has_overturned = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The judge hearing the matter is a single judge and there exists a decision of a higher bench (e.g., Division Bench, Full Bench) or a coordinate bench of the same High Court (or a superior court such as the Supreme Court) that is directly applicable to the issue at hand.; No subsequent decision of a larger bench of the same High Court (or a superior court) has expressly overruled or displaced the applicable precedent.

**Court's actual conclusion:** The Constitution Bench’s relevant opinion and directions were law declared under Article 141, binding on the High Court; the inconsistent findings and directions had to be set aside.

---
### Issue
A family or community pardon does not determine criminal responsibility for a heinous offence against society.

**Rule** (9.1, sim 0.827): Can a conviction that relies on joint liability under Section 34 of the Indian Penal Code be sustained when the prosecution evidence does not establish a shared intention or the accused's participation in the criminal act?
`IF conviction_based_on_common_intention and (evidence_fails_to_establish_shared_intention or evidence_fails_to_establish_participation) THEN conviction_set_aside`

**Application**
```
IF conviction_based_on_common_intention and (evidence_fails_to_establish_shared_intention or evidence_fails_to_establish_participation)
  conviction_based_on_common_intention = unknown
  evidence_fails_to_establish_shared_intention = unknown
  evidence_fails_to_establish_participation = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The conviction (or charge) is premised on joint liability under Section 34 IPC or an equivalent provision that requires a common intention among the accused.

**Rule** (M33, sim 0.827): Does a procedural irregularity in a criminal trial automatically invalidate the trial or conviction, or is the trial only vitiated when the irregularity causes material prejudice to the accused?
`IF (criminal_trial or criminal_appeal) and procedural_irregularity and no_material_prejudice_shown THEN trial_or_conviction_not_invalidated`

**Application**
```
IF (criminal_trial or criminal_appeal) and procedural_irregularity and no_material_prejudice_shown
  criminal_trial = unknown
  criminal_appeal = unknown
  procedural_irregularity = unknown
  no_material_prejudice_shown = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An omission, variation, or failure to comply with a procedural requirement (e.g., omission of a question to the accused, failure to examine a witness, failure to supply statements or documents, variation in a local inspection) occurred during the trial or investigation.; The accused has not demonstrated that the irregularity caused material prejudice to the defence or resulted in a failure of justice.

**Rule** (759.0, sim 0.827): Does a premeditated attack intended to cause more harm than necessary defeat the private‑defence exception under Explanation 2 to Section 300 IPC, thereby preventing reduction of a murder charge?
`IF private_defence_claim and attack_premeditated and intended_excessive_harm THEN murder_not_reduced_by_private_defence_exception`

**Application**
```
IF private_defence_claim and attack_premeditated and intended_excessive_harm
  private_defence_claim = unknown
  attack_premeditated = unknown
  intended_excessive_harm = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The accused relies on the defence of private defence to justify the lethal act.; The accused planned the attack in advance, showing deliberation before the act.; The accused intended to inflict injury or death beyond what was necessary to repel the alleged threat.

**Court's actual conclusion:** The Court held that the family and Panchayat pardon had no significance to the prosecution of the alleged heinous crime against society.

---
### Issue
A secretly received payment that is omitted from the assessee’s accounts may be treated as taxable interest when the circumstances show that it was concealed to evade tax, and the assessee’s accounting system does not determine its appropriation when the receipt was never entered in the accounts.

**Rule** (24.2, sim 0.850): Is interest awarded for delayed payment of compensation (or refund) taxable as income (a revenue receipt) rather than part of capital compensation?
`IF (interest_awarded_for_delay_in_payment_of_compensation_or_refund) and (interest_separately_identified_from_principal_compensation) and (interest_compensates_for_loss_of_use_of_money) THEN interest_is_taxable_income`

**Application**
```
IF interest_awarded_for_delay_in_payment_of_compensation_or_refund and interest_separately_identified_from_principal_compensation and interest_compensates_for_loss_of_use_of_money
  interest_awarded_for_delay_in_payment_of_compensation_or_refund = unknown
  interest_separately_identified_from_principal_compensation = unknown
  interest_compensates_for_loss_of_use_of_money = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: Interest is granted because the statutory or contractual compensation/refund was paid later than the date it became due.; The award or judgment lists interest as a distinct component, not merged into the capital compensation amount.; The purpose of the interest is to compensate the claimant for being deprived of the use of the money that constitutes the compensation/refund.

**Rule** (930.0, sim 0.846): In a reassessment proceeding, does the concealment penalty apply according to the law in force at the time of the original return and may it be based on concealment in that original return?
`IF concealment_penalty_proceeding_in_reassessment and original_return_contained_concealment THEN penalty_applicable_based_on_original_return`

**Application**
```
IF concealment_penalty_proceeding_in_reassessment and original_return_contained_concealment
  concealment_penalty_proceeding_in_reassessment = unknown
  original_return_contained_concealment = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A penalty proceeding under section 271(1)(c) is initiated in a reassessment proceeding.; The original income‑tax return filed by the assessee omitted or concealed income.

**Rule** (63.0, sim 0.835): When may a court draw an adverse inference against a party for failing to produce or testify to relevant evidence that is in the party's possession?
`IF (party_possesses_relevant_evidence and party_failed_to_produce_or_testify and failure_unexplained and evidence_material_to_issue) THEN adverse_inference_may_be_drawn_against_party`

**Application**
```
IF party_possesses_relevant_evidence and party_failed_to_produce_or_testify and failure_unexplained and evidence_material_to_issue
  party_possesses_relevant_evidence = True
  party_failed_to_produce_or_testify = unknown
  failure_unexplained = unknown
  evidence_material_to_issue = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The party neither produced the evidence/document nor appeared as a witness to give testimony on the issue.; The party gave no satisfactory explanation for the failure to produce the evidence or to testify.

**Court's actual conclusion:** The payment was taxable as income for the year of account. The Chetty accounting system was irrelevant because the receipt had not been entered in the accounts, and the circumstances showed that it had been concealed as interest income.

---
### Issue
A court hearing an appeal from a rioting conviction must make a definite finding on possession when the charged common object includes dispossessing a person and possession is material to determining the assembly's object, the aggressor, or the availability of private defence.

**Rule** (5.5, sim 0.892): When a State appeals a trial court's acquittal, may the appellate court review the entire evidentiary record, give due weight to the trial court's credibility assessment and the presumption of innocence, and reverse the acquittal if the evidence, on such review, establishes guilt?
`IF appeal_against_acquittal and appellate_court_reviews_evidence and trial_court_assessment_given_weight and evidence_supports_guilt and reversal_explained THEN appellate_court_may_reverse_acquittal`

**Application**
```
IF appeal_against_acquittal and appellate_court_reviews_evidence and trial_court_assessment_given_weight and evidence_supports_guilt and reversal_explained
  appeal_against_acquittal = unknown
  appellate_court_reviews_evidence = unknown
  trial_court_assessment_given_weight = unknown
  evidence_supports_guilt = unknown
  reversal_explained = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An appeal is filed (by the State or any aggrieved party) against a trial court's order of acquittal of the accused.; The appellate court conducts a full, independent review of the entire evidentiary record, including eyewitness, medical and other material testimony, rather than limiting its enquiry to the trial court's reasons.; The appellate court accords proper weight to the trial judge’s assessment of witness credibility, the statutory presumption of innocence, the accused’s entitlement to the benefit of reasonable doubt, and the advantage the trial judge had in observing the witnesses.; When the evidentiary record is examined afresh, it establishes the guilt of the accused beyond reasonable doubt.; The appellate court sets out clear reasons why the acquittal was unjustified, addressing the trial court’s findings and the evidential basis for reversal.

**Rule** (5.0, sim 0.892): Does a first appellate court that fails to independently assess the evidence, address the material issues/points for determination, and give reasoned findings render its judgment unsustainable?
`IF first_appeal and appellate_court_fails_to_address_issues_or_evidence_or_give_reasons THEN appellate_judgment_unsustainable`

**Application**
```
IF first_appeal and appellate_court_fails_to_address_issues_or_evidence_or_give_reasons
  first_appeal = unknown
  appellate_court_fails_to_address_issues_or_evidence_or_give_reasons = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appeal is a first appeal under Section 96 of the Code of Civil Procedure (or the equivalent provision for the relevant statute) from an original decree or trial judgment.

**Rule** (26.6, sim 0.884): Can an appellate court dispose of an appeal without first considering an application for additional evidence?
`IF (appeal_pending or appeal_decided) and additional_evidence_application_filed and (court_disposes_without_hearing or court_disposes_without_consideration) THEN appellate_court_must_consider_application_before_decision`

**Application**
```
IF (appeal_pending or appeal_decided) and additional_evidence_application_filed and (court_disposes_without_hearing or court_disposes_without_consideration)
  appeal_pending = True
  appeal_decided = False
  additional_evidence_application_filed = unknown
  court_disposes_without_hearing = unknown
  court_disposes_without_consideration = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party has filed an application seeking to adduce or recall evidence that was not part of the original record.

**Court's actual conclusion:** The conviction and sentence were set aside, and the appeal was remanded to the High Court for rehearing and a definite finding on possession.

---
### Issue
The period for executing a granted mining lease runs from the grantee’s receipt of the sanction, and an application for the same area made before that period expires is premature.

**Rule** (368.0, sim 0.887): Does a timely renewal or continuation application for a mining lease that remains undecided result in a statutory deemed extension of the lease?
`IF lease_extension_dispute and timely_application_pending and application_undecided THEN lease_receives_deemed_extension`

**Application**
```
IF lease_extension_dispute and timely_application_pending and application_undecided
  lease_extension_dispute = True
  timely_application_pending = False
  application_undecided = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (31.1, sim 0.880): When does a renewal (second or further) of a mining lease violate Indian mining law and become invalid?
`IF renewal_requested and (prior_judgment_requires_fresh_grant or renewal_hasty_without_material_consideration or reasons_not_recorded_or_relevant_factors_ignored) THEN renewal_is_invalid`

**Application**
```
IF renewal_requested and (prior_judgment_requires_fresh_grant or renewal_hasty_without_material_consideration or reasons_not_recorded_or_relevant_factors_ignored)
  renewal_requested = unknown
  prior_judgment_requires_fresh_grant = unknown
  renewal_hasty_without_material_consideration = unknown
  reasons_not_recorded_or_relevant_factors_ignored = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The State or a competent authority attempts to grant a second or subsequent renewal of an existing mining lease.

**Rule** (31.2, sim 0.879): Does a mining lease that is deemed a new lease created after the vesting of an estate in the State fall within the scope of modification/termination rules that are limited to leases granted before a statutory cutoff?
`IF (appeal_from_lease_modification_or_termination) and (lease_granted_before_cutoff) and (lease_subsisted_before_vesting) and (lease_deemed_new_state_lease_after_vesting) and (modification_rules_limited_to_pre_cutoff_grants) THEN controller_lacks_authority_to_modify_or_terminate_lease`

**Application**
```
IF appeal_from_lease_modification_or_termination and lease_granted_before_cutoff and lease_subsisted_before_vesting and lease_deemed_new_state_lease_after_vesting and modification_rules_limited_to_pre_cutoff_grants
  appeal_from_lease_modification_or_termination = unknown
  lease_granted_before_cutoff = unknown
  lease_subsisted_before_vesting = False
  lease_deemed_new_state_lease_after_vesting = unknown
  modification_rules_limited_to_pre_cutoff_grants = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The application made before the prescribed period expired was premature and was rightly rejected.

---
### Issue
A second appellate court should not reopen the opportunity to present evidence merely out of sympathy when a party has failed to use repeated opportunities and gives no justifiable explanation.

**Rule** (M34, sim 0.919): When may an appellate court admit additional evidence that was not part of the trial record?
`IF (appellate_proceeding and additional_evidence_requested and (appellate_court_requires_evidence_to_pronounce_judgment or trial_court_refused_evidence or evidence_unavailable_despite_due_diligence) and not (evidence_intended_to_fill_gap or evidence_available_earlier_without_preventing_circumstances)) THEN additional_evidence_may_be_admitted`

**Application**
```
IF appellate_proceeding and additional_evidence_requested and (appellate_court_requires_evidence_to_pronounce_judgment or trial_court_refused_evidence or evidence_unavailable_despite_due_diligence) and not (evidence_intended_to_fill_gap or evidence_available_earlier_without_preventing_circumstances)
  appellate_proceeding = True
  additional_evidence_requested = True
  appellate_court_requires_evidence_to_pronounce_judgment = unknown
  trial_court_refused_evidence = False
  evidence_unavailable_despite_due_diligence = False
  evidence_intended_to_fill_gap = unknown
  evidence_available_earlier_without_preventing_circumstances = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appellate court states that the requested evidence is necessary for it to render its judgment or for another substantial cause.; The requested evidence is sought merely to patch a weakness or fill a lacuna in the party’s case.; The evidence was available and could have been produced earlier, and the party was not prevented from doing so.

**Rule** (7.12, sim 0.908): When can a court refuse to condone a substantial delay in filing an appeal or related application under Section 5 of the Limitation Act?
`IF (substantial_delay) and (applicant_had_prior_knowledge or applicant_negligent) and (explanation_implausible or explanation_false) THEN condonation_denied`

**Application**
```
IF substantial_delay and (applicant_had_prior_knowledge or applicant_negligent) and (explanation_implausible or explanation_false)
  substantial_delay = unknown
  applicant_had_prior_knowledge = unknown
  applicant_negligent = True
  explanation_implausible = unknown
  explanation_false = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The delay in filing the appeal, substitution, or other application exceeds a period that can be considered short or reasonable (generally more than several months to years).

**Rule** (M2, sim 0.904): Can a party raise a defence, claim, or factual contention for the first time on appeal when it was not pleaded, raised, or investigated in any court below?
`IF appellate_proceeding and issue_not_raised_in_lower_courts THEN new_issue_not_open_on_appeal`

**Application**
```
IF appellate_proceeding and issue_not_raised_in_lower_courts
  appellate_proceeding = True
  issue_not_raised_in_lower_courts = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: issue_not_raised_in_lower_courts

**Court's actual conclusion:** The High Court had no justification for remanding the suit to give the plaintiff another opportunity to produce evidence, and its decision was set aside.

---
### Issue
The circumstances did not establish that the insolvency proceeding had been initiated maliciously to obstruct the creditor’s enforcement action.

**Rule** (318.0, sim 0.868): When is a transfer of a debtor's property not voidable or annullable despite a challenge under creditor protection statutes?
`IF (transfer_challenge) and (adequate_consideration) and (debtor_retained_no_benefit) and (transfer_made_honestly) THEN transfer_not_voidable_or_annullable`

**Application**
```
IF transfer_challenge and adequate_consideration and debtor_retained_no_benefit and transfer_made_honestly
  transfer_challenge = unknown
  adequate_consideration = unknown
  debtor_retained_no_benefit = unknown
  transfer_made_honestly = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A creditor or a statutory authority seeks to set aside the transfer on the ground that it was made to defeat or delay creditors.; The consideration received by the debtor for the transfer is of sufficient value and is not inadequate or nominal.; After the transfer the debtor does not retain any direct or indirect benefit, advantage, or control over the transferred property.; The transferee acted in good faith, without knowledge of the debtor's intent to shield assets and without participation in a scheme to defeat creditors.

**Rule** (730.0, sim 0.855): When may a court refuse or reject a creditor's winding‑up petition on the ground that the petition is not bona‑fide or not in the interests of creditors generally?
`IF creditor_winding_up_petition and (substantial_creditors_opposition_reasonable or claims_disputed_or_groundless or petition_used_to_coerce_payment) THEN winding_up_petition_may_be_refused`

**Application**
```
IF creditor_winding_up_petition and (substantial_creditors_opposition_reasonable or claims_disputed_or_groundless or petition_used_to_coerce_payment)
  creditor_winding_up_petition = unknown
  substantial_creditors_opposition_reasonable = unknown
  claims_disputed_or_groundless = unknown
  petition_used_to_coerce_payment = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A petition for winding up of the company has been filed by a creditor.

**Rule** (92.0, sim 0.849): When does a contempt petition fail for lack of an independent basis of contempt?
`IF contempt_petition_filed and not (wilful_or_intentional_violation_of_order_found or contemptuous_conduct_found or underlying_appeal_leaves_contempt_issue) THEN contempt_petition_dismissed`

**Application**
```
IF contempt_petition_filed and not (wilful_or_intentional_violation_of_order_found or contemptuous_conduct_found or underlying_appeal_leaves_contempt_issue)
  contempt_petition_filed = unknown
  wilful_or_intentional_violation_of_order_found = unknown
  contemptuous_conduct_found = unknown
  underlying_appeal_leaves_contempt_issue = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A petition for contempt of court has been instituted.; The record shows that the respondent(s) deliberately or intentionally disobeyed a specific court order.; The alleged act amounts to conduct that the court defines as contemptuous (e.g., willful breach of a condition, disobedience of a direction).; The order in the related civil or appellate proceeding does not finally resolve the alleged contempt matter, leaving a live issue of contempt.

**Court's actual conclusion:** The Court found no merit in the allegation that the insolvency proceeding was initiated maliciously and made no observation on the liquidation order because it was under challenge.

---
### Issue
A state agricultural land ceiling law is not wholly beyond legislative competence merely because it covers land in areas that may later be designated as urban agglomerations, and it cannot govern land already within urban agglomerations covered by the parliamentary ceiling regime.

**Rule** (872.0, sim 0.946): Does an urban land ceiling law displace an agricultural land ceiling law (or a State land‑ceiling provision) with respect to land that is agricultural or where the ceiling subject has been transferred to Parliament?
`IF (land_is_agricultural and urban_ceiling_law_excludes_agricultural_land) or (land_is_urban_agglomeration and urban_ceiling_subject_was_transferred_to_parliament) THEN urban_ceiling_law_does_not_displace_other_ceiling_law`

**Application**
```
IF (land_is_agricultural and urban_ceiling_law_excludes_agricultural_land) or (land_is_urban_agglomeration and urban_ceiling_subject_was_transferred_to_parliament)
  land_is_agricultural = unknown
  urban_ceiling_law_excludes_agricultural_land = unknown
  land_is_urban_agglomeration = unknown
  urban_ceiling_subject_was_transferred_to_parliament = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land is situated within an area designated as an urban agglomeration under the urban land ceiling legislation.

**Rule** (10.12, sim 0.889): Does a constitutional protection (e.g., Article 31A/31B or inclusion in the Ninth Schedule) that bars property‑rights challenges also bar a judicial review of the adequacy or illusory nature of compensation fixed under the acquisition law?
`IF law_protected_from_property_rights_challenge and challenge_is_about_compensation_adequacy_or_illusoriness THEN compensation_challenge_barred`

**Application**
```
IF law_protected_from_property_rights_challenge and challenge_is_about_compensation_adequacy_or_illusoriness
  law_protected_from_property_rights_challenge = unknown
  challenge_is_about_compensation_adequacy_or_illusoriness = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The acquisition law is placed in the Ninth Schedule or is protected by Article 31A, Article 31B, or a similar constitutional amendment that expressly bars challenges based on fundamental‑rights (property) provisions.; The plaintiff’s grievance concerns the amount of compensation, alleging that it is inadequate, illusory, or otherwise fails to reflect the property's value.

**Rule** (2.17, sim 0.889): Does the urban land ceiling law apply to a covered urban agglomeration when the master plan is absent or does not designate land for compulsory acquisition?
`IF urban_land_ceiling_law and urban_agglomeration_covered_by_law and (master_plan_absent or master_plan_not_designating_land_for_acquisition) THEN ceiling_law_applies_to_qualifying_land`

**Application**
```
IF urban_land_ceiling_law and urban_agglomeration_covered_by_law and (master_plan_absent or master_plan_not_designating_land_for_acquisition)
  urban_land_ceiling_law = True
  urban_agglomeration_covered_by_law = unknown
  master_plan_absent = unknown
  master_plan_not_designating_land_for_acquisition = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The urban agglomeration in question is listed in the schedule of the urban land ceiling law as a covered agglomeration.

**Court's actual conclusion:** The state law was not wholly invalid. It did not apply to land in the urban agglomerations already covered by the parliamentary law, but remained within the state legislature’s competence for other areas until they were designated as urban agglomerations; the parliamentary law would then govern land remaining there.

---
### Issue
A prior user who seeks an interim injunction against another user of a widely used name must establish a prima facie basis for restraining that use, and the relief remains subject to equitable considerations.

**Rule** (67.0, sim 0.915): When may a court grant an interim or temporary injunction (including mandatory injunctions) in civil proceedings?
`IF injunction_application and prima_facie_case and balance_of_convenience_favors_applicant and irreparable_injury_possible THEN interim_injunction_may_be_granted`

**Application**
```
IF injunction_application and prima_facie_case and balance_of_convenience_favors_applicant and irreparable_injury_possible
  injunction_application = True
  prima_facie_case = False
  balance_of_convenience_favors_applicant = False
  irreparable_injury_possible = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: prima_facie_case + balance_of_convenience_favors_applicant + irreparable_injury_possible

**Rule** (1070.0, sim 0.886): When should a High Court grant far‑reaching interim relief in a writ proceeding that involves public interest and may effectively provide the main relief sought?
`IF interim_writ_proceeding and public_interest_at_stake and (relief_effectively_grants_main_relief or affected_party_not_heard) and (balance_of_convenience_not_assessed or irreparable_injury_not_evaluated) THEN court_must_exercise_restraint_and_assess_balance_before_granting_interim_relief`

**Application**
```
IF interim_writ_proceeding and public_interest_at_stake and (relief_effectively_grants_main_relief or affected_party_not_heard) and (balance_of_convenience_not_assessed or irreparable_injury_not_evaluated)
  interim_writ_proceeding = unknown
  public_interest_at_stake = unknown
  relief_effectively_grants_main_relief = True
  affected_party_not_heard = unknown
  balance_of_convenience_not_assessed = False
  irreparable_injury_not_evaluated = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The relief sought is an interim order issued under the court's writ jurisdiction (e.g., under Article 226).; The matter involves issues that affect the public at large or a substantial segment of the community.; The court has not considered whether either side would suffer irreparable injury if the interim relief is granted or denied.

**Rule** (509.0, sim 0.879): Should a court grant interim relief without first assessing the necessity and balancing the potential harms to the parties and public interest?
`IF interim_relief_application THEN court_must_assess_necessity_and_balance_consequences_before_granting_interim_relief`

**Application**
```
IF interim_relief_application
  interim_relief_application = True
=> condition True; THEN court_must_assess_necessity_and_balance_consequences_before_granting_interim_relief
```
**Conclusion:** court_must_assess_necessity_and_balance_consequences_before_granting_interim_relief
Would change if: interim_relief_application

**Court's actual conclusion:** The refusal to restrain use of the word as part of the respondents’ institutional name was upheld, and the later registration alone did not justify interim relief.

---
### Issue
An administrative circular cannot alter or displace a binding rule when the issuing authority lacks power to amend that rule.

**Rule** (83.0, sim 0.892): Can a statutory, administrative or quasi‑judicial authority review or alter its own final order when the governing law does not expressly confer a power of review?
`IF final_quasi_judicial_order_by_authority and later_action_attempts_to_modify_or_rescind_that_order and not review_power_conferred_by_statute THEN later_action_is_without_jurisdiction`

**Application**
```
IF final_quasi_judicial_order_by_authority and later_action_attempts_to_modify_or_rescind_that_order and not review_power_conferred_by_statute
  final_quasi_judicial_order_by_authority = unknown
  later_action_attempts_to_modify_or_rescind_that_order = unknown
  review_power_conferred_by_statute = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The authority that made the original decision exercised quasi‑judicial functions and the decision was final under the applicable statute (no appeal or revision pending).; The same authority later takes an action that seeks to overturn, rescind, alter, or otherwise change the effect of its earlier final decision.

**Rule** (8.15, sim 0.881): Can a delegated executive or rule‑making authority give a policy or rule retrospective effect in the absence of express or necessary‑implication authority in the enabling statute?
`IF delegated_authority_action and rule_or_policy_created_after_event and rule_or_policy_applies_to_preexisting_rights and enabling_law_lacks_retroactive_authority THEN retroactive_application_invalid`

**Application**
```
IF delegated_authority_action and rule_or_policy_created_after_event and rule_or_policy_applies_to_preexisting_rights and enabling_law_lacks_retroactive_authority
  delegated_authority_action = unknown
  rule_or_policy_created_after_event = unknown
  rule_or_policy_applies_to_preexisting_rights = unknown
  enabling_law_lacks_retroactive_authority = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The body or official implementing the measure is exercising power that has been delegated to it by a parent statute.; The rule, policy, or order was issued after the factual circumstance (e.g., default, land allotment, contribution period) to which it is sought to be applied.; The measure seeks to alter or impose obligations on rights or liabilities that arose before the measure was made.

**Rule** (50.0, sim 0.877): When does promissory estoppel bind a public authority to a representation it has made?
`IF public_authority_made_representation and representation_within_authority and promisee_relied_and_changed_position THEN promissory_estoppel_binds_public_authority`

**Application**
```
IF public_authority_made_representation and representation_within_authority and promisee_relied_and_changed_position
  public_authority_made_representation = True
  representation_within_authority = False
  promisee_relied_and_changed_position = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The circular was ineffective to the extent that it attempted to modify the rules.

---
### Issue
A purchaser of only part of an undertaking’s assets, who was not its successor-in-interest and was not involved when the workers’ services were terminated or the dispute was referred, is not liable for the workers’ claims against the former management.

**Rule** (785.0, sim 0.899): Is a purchaser of specified assets, who does not acquire the whole business as an ongoing concern, liable for the former owner's excise duties arising from its manufacturing activity?
`IF appeal_against_demand_to_asset_buyer and buyer_acquired_specified_assets and not buyer_acquired_ongoing_business and excise_dues_arose_from_former_owner_manufacturing and no_tax_first_charge THEN asset_buyer_not_liable_for_former_owner_excise_dues`

**Application**
```
IF appeal_against_demand_to_asset_buyer and buyer_acquired_specified_assets and not buyer_acquired_ongoing_business and excise_dues_arose_from_former_owner_manufacturing and no_tax_first_charge
  appeal_against_demand_to_asset_buyer = unknown
  buyer_acquired_specified_assets = True
  buyer_acquired_ongoing_business = False
  excise_dues_arose_from_former_owner_manufacturing = unknown
  no_tax_first_charge = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The former owner’s excise department issued a demand for excise dues against the purchaser and the purchaser filed an appeal against that demand.; The excise duties and penalties were imposed on the former owner for manufacturing excisable goods, not for the ownership or use of the physical assets themselves.; The applicable excise law and related statutes do not create a first charge or statutory lien in favour of the tax authority over the transferred assets.

**Rule** (246.0, sim 0.883): Is a purchaser of premises liable for the electricity arrears of the prior consumer when seeking a fresh electricity supply?
`IF purchaser_seeks_new_electricity_supply and purchaser_is_not_prior_consumer and purchaser_has_not_assumed_prior_debt and no_authorizing_statutory_rule_or_binding_term THEN purchaser_not_liable_for_prior_consumer_arrears`

**Application**
```
IF purchaser_seeks_new_electricity_supply and purchaser_is_not_prior_consumer and purchaser_has_not_assumed_prior_debt and no_authorizing_statutory_rule_or_binding_term
  purchaser_seeks_new_electricity_supply = unknown
  purchaser_is_not_prior_consumer = unknown
  purchaser_has_not_assumed_prior_debt = unknown
  no_authorizing_statutory_rule_or_binding_term = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The purchaser has applied for, or is seeking, a fresh or new electricity connection for the premises.; The purchaser is a distinct third party who was not the former consumer or occupier of the premises.; The purchaser has not contractually undertaken to pay the electricity arrears of the prior consumer.; There is no statutory provision, rule, or binding term of supply that authorises the electricity supplier to recover the prior consumer’s arrears from the purchaser.

**Rule** (2.12, sim 0.883): Does a person who was not a party to a prior successful quashing of an acquisition declaration, who filed no objections, or who has no interest in the land, obtain the benefit of that quashing or have standing to challenge the acquisition?
`IF (challenge_made_by_person) and (person_not_party_to_prior_quashing or person_filed_no_objections or person_has_no_interest_in_property) and (prior_quashing_exists and prior_quashing_limited_to_other_petitioners) THEN challenge_unavailable_or_benefit_not_extended`

**Application**
```
IF challenge_made_by_person and (person_not_party_to_prior_quashing or person_filed_no_objections or person_has_no_interest_in_property) and (prior_quashing_exists and prior_quashing_limited_to_other_petitioners)
  challenge_made_by_person = unknown
  person_not_party_to_prior_quashing = unknown
  person_filed_no_objections = unknown
  person_has_no_interest_in_property = unknown
  prior_quashing_exists = unknown
  prior_quashing_limited_to_other_petitioners = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is instituted by a person seeking to set aside or limit an acquisition declaration or related order.; A court has previously issued an order quashing, in whole or in part, the acquisition declaration.; The earlier quashing order was confined to the specific petitioners in that case and did not expressly annul the declaration for all landowners.

**Court's actual conclusion:** The purchaser was not liable for the workers’ claims, and the workers could not obtain reinstatement against it.

---
### Issue
A validating law sufficiently gives retrospective effect to listed provisions and connected actions when its language, read in context, shows that legislative intention.

**Rule** (8.11, sim 0.915): Does a retrospectively enacted validation statute that applies to earlier land acquisitions, provided the earlier acquisitions satisfy the substantive conditions of the validating law and the legislature has authority over acquisition, render those acquisitions constitutionally valid and free from unreasonable discrimination?
`IF validation_law_applies_retrospectively and earlier_acquisition_satisfies_substantive_conditions and legislature_has_acquisition_authority THEN earlier_acquisition_is_validated_and_not_unconstitutionally_discriminatory`

**Application**
```
IF validation_law_applies_retrospectively and earlier_acquisition_satisfies_substantive_conditions and legislature_has_acquisition_authority
  validation_law_applies_retrospectively = True
  earlier_acquisition_satisfies_substantive_conditions = unknown
  legislature_has_acquisition_authority = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The earlier acquisition or action meets the substantive public‑purpose or other conditions required by the validating statute (or would have been valid under the earlier law on those same grounds).; The legislature that passed the validating statute possesses constitutional competence to legislate on matters of land acquisition or related public‑purpose projects.

**Rule** (8.3, sim 0.905): When can a legislature retrospectively validate a law, levy or action that a court has held invalid?
`IF challenge_to_retrospective_validation and legislature_has_competence and defect_removed_or_basis_changed and conforms_to_constitution and no_prior_judgment_invalidated THEN validation_is_effective`

**Application**
```
IF challenge_to_retrospective_validation and legislature_has_competence and defect_removed_or_basis_changed and conforms_to_constitution and no_prior_judgment_invalidated
  challenge_to_retrospective_validation = unknown
  legislature_has_competence = unknown
  defect_removed_or_basis_changed = True
  conforms_to_constitution = unknown
  no_prior_judgment_invalidated = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A court or other authority is hearing a challenge to a law that seeks to validate past actions or levies retrospectively.; The legislature that enacted the validating law has constitutional authority over the subject matter of the law (e.g., taxation, land acquisition, acquisition of property, etc.).; The validating law complies with all constitutional limitations, including fundamental‑rights provisions and any other relevant constitutional provisions.

**Rule** (8.12, sim 0.901): Does a legislative amendment that is clarificatory/declaratory or expressly retroactive apply to a proceeding that was pending when the amendment came into force, absent an express saving for such proceedings?
`IF pending_proceeding and (amendment_is_clarificatory or amendment_is_expressly_retroactive) and no_express_saving_for_pending_cases THEN amendment_applies_to_pending_proceeding`

**Application**
```
IF pending_proceeding and (amendment_is_clarificatory or amendment_is_expressly_retroactive) and no_express_saving_for_pending_cases
  pending_proceeding = unknown
  amendment_is_clarificatory = False
  amendment_is_expressly_retroactive = unknown
  no_express_saving_for_pending_cases = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A suit, appeal, or other adjudicative proceeding was already instituted and was still pending at the time the amendment was enacted.; The amendment contains language that expressly states it is to be deemed effective from a date prior to its enactment.

**Court's actual conclusion:** The validating law's language was sufficient to validate the listed provisions and connected actions retrospectively, and the consequential levy was valid.

---
### Issue
A proceeding for summary recovery of railway property does not empower the court to award mesne profits.

**Rule** (11.9, sim 0.891): Can a civil court entertain a suit that challenges the validity, legality, or seeks injunction/compensation related to a land acquisition that is governed by a comprehensive statutory acquisition scheme?
`IF civil_suit_challenges_acquisition and acquisition_governed_by_comprehensive_statute THEN civil_court_lacks_jurisdiction`

**Application**
```
IF civil_suit_challenges_acquisition and acquisition_governed_by_comprehensive_statute
  civil_suit_challenges_acquisition = False
  acquisition_governed_by_comprehensive_statute = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (11.7, sim 0.880): Does a civil court have jurisdiction to decide a question that a statute expressly assigns to a designated authority whose decision is final or whose decision‑making power is exclusive?
`IF civil_suit_seeks_statutory_question and statutory_authority_has_exclusive_final_decision_power THEN civil_court_lacks_jurisdiction`

**Application**
```
IF civil_suit_seeks_statutory_question and statutory_authority_has_exclusive_final_decision_power
  civil_suit_seeks_statutory_question = unknown
  statutory_authority_has_exclusive_final_decision_power = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The civil suit requires the court to determine a matter (e.g., title, status, succession, classification of property) that the governing statute assigns to a specific authority for decision.; The statute confers exclusive jurisdiction on that authority to decide the question and either makes its decision final (no further judicial review) or expressly bars civil courts from entertaining the question.

**Rule** (2.1, sim 0.877): Does a former owner, intermediary or claimant have any right to obtain restitution, possession, injunction or execution of a decree based on pre‑acquisition rights after the land has been compulsorily acquired, possession taken and the estate vested in the State?
`IF (land_acquisition_completed and possession_taken and land_vested_in_state and claim_seeks_restoration_or_possession_or_injunction_or_execution) THEN claim_unavailable`

**Application**
```
IF land_acquisition_completed and possession_taken and land_vested_in_state and claim_seeks_restoration_or_possession_or_injunction_or_execution
  land_acquisition_completed = unknown
  possession_taken = unknown
  land_vested_in_state = unknown
  claim_seeks_restoration_or_possession_or_injunction_or_execution = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The mesne-profits claim could not be decided in the summary recovery proceeding, and the railway administration remained free to pursue another remedy available under law.

---
### Issue
Rent accrued under a pre-partition lease for the exclusive purposes of a successor province is allocated under the rule governing contracts made for a predecessor province, rather than the exception for other financial obligations.

**Rule** (165.0, sim 0.866): When does the limitation period for a landlord's suit to recover possession from a tenant begin, and which limitation provision governs the suit?
`IF landlord_suit_to_recover_possession_from_tenant and tenancy_determined_by_notice_or_expiry and suit_filed_within_applicable_limitation_period THEN suit_is_timely_under_specific_limitation_provision`

**Application**
```
IF landlord_suit_to_recover_possession_from_tenant and tenancy_determined_by_notice_or_expiry and suit_filed_within_applicable_limitation_period
  landlord_suit_to_recover_possession_from_tenant = unknown
  tenancy_determined_by_notice_or_expiry = unknown
  suit_filed_within_applicable_limitation_period = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A civil action filed by a landlord seeking a court order for possession of land or premises occupied by a tenant.; The tenancy has been lawfully terminated either by a valid notice given by the landlord or by the natural expiry of a fixed‑term lease.; The suit is instituted within the time limit prescribed by the specific provision of the Limitation Act (e.g., Article 67, Article 139, or the period fixed under a rent‑control statute) that governs landlord‑tenant possession suits.

**Rule** (11.13, sim 0.865): Does a civil court have jurisdiction to adjudicate an eviction or possession suit when the premises are excluded from the scope of the applicable rent‑control legislation?
`IF civil_eviction_or_possession_suit and premises_excluded_from_rent_control THEN civil_court_has_jurisdiction`

**Application**
```
IF civil_eviction_or_possession_suit and premises_excluded_from_rent_control
  civil_eviction_or_possession_suit = False
  premises_excluded_from_rent_control = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (31.2, sim 0.864): Does a mining lease that is deemed a new lease created after the vesting of an estate in the State fall within the scope of modification/termination rules that are limited to leases granted before a statutory cutoff?
`IF (appeal_from_lease_modification_or_termination) and (lease_granted_before_cutoff) and (lease_subsisted_before_vesting) and (lease_deemed_new_state_lease_after_vesting) and (modification_rules_limited_to_pre_cutoff_grants) THEN controller_lacks_authority_to_modify_or_terminate_lease`

**Application**
```
IF appeal_from_lease_modification_or_termination and lease_granted_before_cutoff and lease_subsisted_before_vesting and lease_deemed_new_state_lease_after_vesting and modification_rules_limited_to_pre_cutoff_grants
  appeal_from_lease_modification_or_termination = unknown
  lease_granted_before_cutoff = unknown
  lease_subsisted_before_vesting = unknown
  lease_deemed_new_state_lease_after_vesting = unknown
  modification_rules_limited_to_pre_cutoff_grants = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The case is an appeal challenging a order of the Controller of Mining Leases that seeks to modify or terminate the lease.; The original lease was granted before the statutory cutoff date that defines the category of leases covered by the modification/termination rules.; The lease was still in force immediately before the estate vested in the State.; Upon vesting, the statute deemed the lease to be a lease from the State to the lessee, creating a new lease for the remainder of the term.; The applicable Mining Leases (Modification of Terms) Rules restrict their operation to leases that were granted before the statutory cutoff.

**Court's actual conclusion:** The liability to pay rent under the lease was not an “other financial obligation” within Article 9. The successor province was liable under Article 8(2)(a) for rent accrued before partition, and the appeal was dismissed.

---
### Issue
A decision to dispense with an objection inquiry on grounds of urgency is an administrative decision based on the government’s subjective satisfaction and does not require a reasoned order.

**Rule** (22.0/0, sim 0.918): When may the government lawfully dispense with the objection inquiry under Sections 5‑A and 17(4) of the Land Acquisition Act, 1894 despite delays or merely prospective need?
`IF acquisition_for_urgent_public_purpose and government_considered_immediate_possession_necessary and no_bad_faith_or_colourable_exercise and (delay_occurred or likelihood_of_future_need) THEN dispensing_with_objection_inquiry_is_lawful`

**Application**
```
IF acquisition_for_urgent_public_purpose and government_considered_immediate_possession_necessary and no_bad_faith_or_colourable_exercise and (delay_occurred or likelihood_of_future_need)
  acquisition_for_urgent_public_purpose = unknown
  government_considered_immediate_possession_necessary = unknown
  no_bad_faith_or_colourable_exercise = unknown
  delay_occurred = unknown
  likelihood_of_future_need = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land is being acquired for a public purpose that is identified as urgent, such as housing for disadvantaged groups or essential public‑health infrastructure.; The competent authority, after applying its mind, recorded that immediate possession of the land is required to meet the urgent purpose.; There is no evidence that the urgency power was exercised mala fide, with an ulterior motive, or in a colourable manner.

**Rule** (22.0/1, sim 0.903): Does a declaration of urgency in a land acquisition automatically permit the government to dispense with the statutory hearing/inquiry, or must the government separately consider and record a decision to do so?
`IF land_acquisition_case and urgency_invoked and hearing_dispensed_with and not government_considered_need_to_dispense THEN dispensation_invalid`

**Application**
```
IF land_acquisition_case and urgency_invoked and hearing_dispensed_with and not government_considered_need_to_dispense
  land_acquisition_case = unknown
  urgency_invoked = True
  hearing_dispensed_with = True
  government_considered_need_to_dispense = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter involves acquisition of land under the Land Acquisition Act, 1894.; The decision‑maker has recorded that it has applied its mind to, and formed an opinion on, whether the circumstances warrant dispensing with the hearing/inquiry.

**Rule** (22.1, sim 0.882): Can the government validly dispense with the statutory objection hearing in a land acquisition by invoking urgency when no genuine, time‑critical urgency is demonstrated?
`IF land_acquisition_proceeding and urgency_power_invoked and objection_hearing_dispensed and no_genuine_urgency_shown THEN dispensing_with_objection_hearing_is_invalid`

**Application**
```
IF land_acquisition_proceeding and urgency_power_invoked and objection_hearing_dispensed and no_genuine_urgency_shown
  land_acquisition_proceeding = unknown
  urgency_power_invoked = True
  objection_hearing_dispensed = True
  no_genuine_urgency_shown = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The acquisition process has been initiated under the Land Acquisition Act (e.g., preliminary or final notification issued).; The record lacks material evidence that the time required for the objection inquiry would probably frustrate the public purpose, and the authority has not applied its mind to justify dispensing with the hearing; this includes situations of prolonged pre‑ or post‑notification delay, planned industrial/residential/jail projects, or mere generalized claims of investment, employment or public benefit.

**Court's actual conclusion:** The government was not required to pass a reasoned order to dispense with the inquiry.

---
### Issue
A merits-related variation in an award of interest prevents an appellate decree from being treated as a decree of affirmance.

**Rule** (17.0, sim 0.886): When may a higher court lawfully interfere with a lower court's discretionary decision?
`IF lower_court_exercised_discretion and not (discretion_based_on_wrong_principle or discretion_erroneous_law or discretion_arbitrary or discretion_capricious or discretion_perverse or relevant_matters_not_considered or jurisdictional_error) THEN higher_court_interference_is_unjustified`

**Application**
```
IF lower_court_exercised_discretion and not (discretion_based_on_wrong_principle or discretion_erroneous_law or discretion_arbitrary or discretion_capricious or discretion_perverse or relevant_matters_not_considered or jurisdictional_error)
  lower_court_exercised_discretion = unknown
  discretion_based_on_wrong_principle = unknown
  discretion_erroneous_law = unknown
  discretion_arbitrary = unknown
  discretion_capricious = unknown
  discretion_perverse = unknown
  relevant_matters_not_considered = unknown
  jurisdictional_error = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The lower court made a decision that was discretionary in nature (e.g., granting/denying injunction, specific performance, condoning delay, confirming sale, imposing sentence).; The discretionary decision was founded on an incorrect legal principle or a principle that the law does not permit.; The decision involved a clear error of law (misinterpretation or misapplication of a statutory provision or binding precedent).; The decision was made without a rational basis, showing arbitrariness.; The decision was made in a whimsical or unpredictable manner, lacking consistency with the facts or law.; The decision was contrary to logic or to the purpose of the relevant legal provision, effectively defeating its object.; The lower court failed to take into account material facts, evidence, or legal considerations that it was required to consider.; The lower court acted beyond its jurisdiction, lacked jurisdiction, or committed a material procedural error that affected the exercise of its jurisdiction.

**Rule** (116.0, sim 0.882): In a mortgage recovery suit, how should interest that is subject to a statutory ceiling be calculated with respect to the decree date, and how is interest accruing after the decree to be determined?
`IF mortgage_suit and interest_arrears_subject_to_statutory_ceiling and decree_issued THEN interest_computed_according_to_decree_and_mortgage_procedure`

**Application**
```
IF mortgage_suit and interest_arrears_subject_to_statutory_ceiling and decree_issued
  mortgage_suit = unknown
  interest_arrears_subject_to_statutory_ceiling = unknown
  decree_issued = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a suit to enforce, foreclose, sell, or redeem a mortgage and seeks recovery of the principal amount secured by that mortgage.; The interest claimed as arrears is governed by a statutory provision that caps the amount of interest that may be awarded.; The trial court has passed a decree (preliminary or final) fixing the principal amount due under the mortgage.

**Rule** (91.0, sim 0.879): When the Supreme Court exercises its discretionary appellate jurisdiction under Article 136, may it refuse to grant relief or interfere with a lower court's decision even though it has identified an error, if the surrounding circumstances do not justify intervention?
`IF supreme_court_discretionary_appeal and lower_court_error_found and circumstances_do_not_warrant_interference THEN supreme_court_may_refuse_appellate_relief`

**Application**
```
IF supreme_court_discretionary_appeal and lower_court_error_found and circumstances_do_not_warrant_interference
  supreme_court_discretionary_appeal = unknown
  lower_court_error_found = unknown
  circumstances_do_not_warrant_interference = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appeal is before the Supreme Court under its discretionary power (e.g., Article 136 special leave or a special appellate power).; The Supreme Court has identified a legal or procedural error in the decision of the lower court.; The factual or procedural context—such as a trivial amount in dispute, disproportionate litigation costs, long delay or laches, failure to raise the issue timely, or other exceptional factors—makes appellate interference unnecessary or unjustified.

**Court's actual conclusion:** A variation concerning interest that forms part of the dispute between the parties affects the character of the appellate decree and means it is not one of affirmance.

---
### Issue
Compensation for deaths and environmental restoration is justified where a highway authority and a person responsible for nearby hill damage knew of a foreseeable drainage danger and failed to take remedial measures, subject to independent determination of final liability in a civil suit.

**Rule** (94.0, sim 0.879): Does a party that causes environmental damage in a public‑interest proceeding have to pay for restoration of the environment and compensate affected persons?
`IF public_interest_environment_proceeding and actor_causes_environmental_damage and loss_to_ecology_or_affected_people THEN actor_must_pay_environmental_restoration_and_compensatory_damages`

**Application**
```
IF public_interest_environment_proceeding and actor_causes_environmental_damage and loss_to_ecology_or_affected_people
  public_interest_environment_proceeding = False
  actor_causes_environmental_damage = True
  loss_to_ecology_or_affected_people = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: public_interest_environment_proceeding

**Rule** (167.0, sim 0.869): Can a consumer forum award compensation for loss and mental or emotional suffering caused by deficient service or misfeasance of a public authority, and must the authority pay such compensation (with possible recovery from responsible officials for oppressive conduct)?
`IF consumer_complaint_about_deficient_service_by_public_authority and consumer_suffered_loss_or_mental_agony THEN consumer_forum_may_award_compensation_for_loss_and_agony`

**Application**
```
IF consumer_complaint_about_deficient_service_by_public_authority and consumer_suffered_loss_or_mental_agony
  consumer_complaint_about_deficient_service_by_public_authority = unknown
  consumer_suffered_loss_or_mental_agony = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A consumer has filed a complaint before a consumer forum alleging that a public authority failed to provide a service properly, e.g., delayed possession, incomplete construction, or arbitrary denial of benefits.; The consumer has experienced either a quantifiable economic loss or mental, emotional, or psychological suffering (harassment, anxiety, humiliation) as a result of the deficient service.

**Rule** (22.4, sim 0.856): Does an inordinate or unexplained delay in appointing an arbitrator (or otherwise determining compensation) justify the award or upholding of equitable extra compensation such as solatium or interest, even when the governing statute provides no express provision for such awards?
`IF arbitration_compensation_proceeding and arbitrator_appointment_delayed THEN equitable_extra_compensation_awarded`

**Application**
```
IF arbitration_compensation_proceeding and arbitrator_appointment_delayed
  arbitration_compensation_proceeding = True
  arbitrator_appointment_delayed = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appointment of the arbitrator (or the commencement of the compensation determination) was postponed for a substantial period (typically several years) without adequate justification.

**Court's actual conclusion:** The compensation and environmental-restoration directions against the highway authority and the mineral extractor were upheld as a prima facie determination. The civil suit must proceed, and its court must independently decide final liability and apportionment.

---
### Issue
An alleged relinquishment of a mutwalli’s office and interest cannot establish a transfer to successors when the letter relied on to prove that relinquishment is not genuine.

**Rule** (15.11, sim 0.888): Does a claim of title or transfer based on a disputed document fail when the document's authenticity or reliability is successfully challenged?
`IF claim_of_title_or_transfer_relies_on_documents and documents_unreliable_or_authenticity_questioned THEN title_or_transfer_not_established`

**Application**
```
IF claim_of_title_or_transfer_relies_on_documents and documents_unreliable_or_authenticity_questioned
  claim_of_title_or_transfer_relies_on_documents = True
  documents_unreliable_or_authenticity_questioned = True
=> condition True; THEN title_or_transfer_not_established
```
**Conclusion:** title_or_transfer_not_established
Would change if: claim_of_title_or_transfer_relies_on_documents; documents_unreliable_or_authenticity_questioned

**Rule** (15.0, sim 0.874): When is a will or other attested document not proved because the required attesting witnesses have not been examined and no specific denial of execution exists?
`IF testamentary_proceeding and attesting_witness_examined and examined_witness_fails_due_attestation and another_attesting_witness_available and not another_attesting_witness_examined and not execution_specifically_denied THEN document_not_proved`

**Application**
```
IF testamentary_proceeding and attesting_witness_examined and examined_witness_fails_due_attestation and another_attesting_witness_available and not another_attesting_witness_examined and not execution_specifically_denied
  testamentary_proceeding = False
  attesting_witness_examined = unknown
  examined_witness_fails_due_attestation = unknown
  another_attesting_witness_available = unknown
  another_attesting_witness_examined = unknown
  execution_specifically_denied = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (M9, sim 0.872): When a will is propounded, must the propounder dispel any material suspicious circumstances surrounding its execution before the court can accept it as genuine or grant probate?
`IF will_propounded and suspicious_circumstances and propounder_failed_to_remove_suspicion THEN will_not_accepted_as_genuine`

**Application**
```
IF will_propounded and suspicious_circumstances and propounder_failed_to_remove_suspicion
  will_propounded = False
  suspicious_circumstances = False
  propounder_failed_to_remove_suspicion = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: will_propounded + suspicious_circumstances + propounder_failed_to_remove_suspicion

**Court's actual conclusion:** The alleged relinquishment was not established, and the contention that the sons had become joint mutwallis and owners of the beneficial interest on that basis failed.

---
### Issue
A grant expressed to be of a named village does not by itself create a presumption that the land constitutes an estate when some lands within the village were separately granted.

**Rule** (192.0, sim 0.931): Does an inam grant expressed to be of a named village create a presumption that the grant area is an estate under Section 3(2)(d) of the Madras Estates Land Act, and when can that presumption be rebutted?
`IF named_village_inam_grant and not challenger_proved_exception THEN grant_area_is_estate`

**Application**
```
IF named_village_inam_grant and not challenger_proved_exception
  named_village_inam_grant = True
  challenger_proved_exception = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The party contesting the estate status has produced satisfactory evidence that the grant excludes lands that were previously granted on a tenure other than inam, were reserved for communal purposes, or that minor inams were created contemporaneously with or after the village grant, thereby falling within the statutory exception.

**Rule** (964.0, sim 0.884): Does a grant of a village that mentions "water" but does not expressly refer to a river or flowing water convey ownership of the river's flowing water?
`IF grant_mentions_water_but_not_river_or_flow and river_continues_beyond_granted_land THEN grantee_did_not_acquire_ownership_of_flowing_water`

**Application**
```
IF grant_mentions_water_but_not_river_or_flow and river_continues_beyond_granted_land
  grant_mentions_water_but_not_river_or_flow = unknown
  river_continues_beyond_granted_land = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The grant uses a generic term "water" without expressly mentioning a river, its bed, or the flowing water of a river.; The river passes through the granted village land and flows beyond the boundaries of that land, where other riparian owners exist.

**Rule** (863.0, sim 0.882): Does an inam grant include subsoil mineral rights when the grant document or other admissible evidence does not expressly confer or allow inference of such rights?
`IF inam_grant_dispute and not grant_evidence_establishes_subsoil_rights THEN subsoil_rights_not_included`

**Application**
```
IF inam_grant_dispute and not grant_evidence_establishes_subsoil_rights
  inam_grant_dispute = unknown
  grant_evidence_establishes_subsoil_rights = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: There is a dispute concerning the scope of rights granted under an inam (land grant).; The grant document, or any other admissible evidence, expressly confers subsoil mineral rights or such rights can be reasonably inferred from the language and surrounding circumstances of the grant.

**Court's actual conclusion:** The legislature created no presumption either that the land was, or that it was not, an estate. A named-village grant can fall within the Explanation where the excluded minor inams had been granted before the grant of the rest of the village as a named village; the named-village description alone does not establish that fact.

---
### Issue
The definition of evacuee property includes an evacuee’s interest in wakf property, including an interest held as trustee or beneficiary, and prior vesting in the Custodian continues through the relevant repeals.

**Rule** (742.0, sim 0.899): Does a property that was vested as evacuee property under a repealed or provincial law continue to be vested under a successor central law without requiring a fresh declaration?
`IF property_vested_as_evacuee_under_repealed_or_provincial_law and property_remained_with_custodian_when_successor_law_commenced and successor_law_contains_deeming_or_savings_provision_validating_prior_vesting THEN no_fresh_declaration_required`

**Application**
```
IF property_vested_as_evacuee_under_repealed_or_provincial_law and property_remained_with_custodian_when_successor_law_commenced and successor_law_contains_deeming_or_savings_provision_validating_prior_vesting
  property_vested_as_evacuee_under_repealed_or_provincial_law = True
  property_remained_with_custodian_when_successor_law_commenced = unknown
  successor_law_contains_deeming_or_savings_provision_validating_prior_vesting = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The property continued to be in the custodian's possession at the moment the successor central legislation came into effect.

**Rule** (10.0, sim 0.872): Does a law that is part of agrarian reform or that effects the acquisition, vesting, or modification of estate rights (including grants, shares, portions, or community resources) enjoy constitutional protection under Article 31A/31C, thereby rendering challenges under Articles 14, 19, 31, or related fundamental‑right provisions ineffective?
`IF (constitutional_challenge_to_law) and (law_acquires_or_modifies_estate_rights or law_distributes_community_resources) and (law_has_dominant_purpose_agrarian_reform) and (law_is_protected_by_article_31A or law_is_protected_by_article_31C) THEN challenge_fails_and_law_is_constitutionally_valid`

**Application**
```
IF constitutional_challenge_to_law and (law_acquires_or_modifies_estate_rights or law_distributes_community_resources) and law_has_dominant_purpose_agrarian_reform and (law_is_protected_by_article_31A or law_is_protected_by_article_31C)
  constitutional_challenge_to_law = unknown
  law_acquires_or_modifies_estate_rights = True
  law_distributes_community_resources = False
  law_has_dominant_purpose_agrarian_reform = False
  law_is_protected_by_article_31A = False
  law_is_protected_by_article_31C = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (8.2, sim 0.869): Does a proceeding, action or administrative step that was lawfully initiated under a statute that is later repealed continue to be effective, or is it deemed to have been taken under the successor statute, when the repealing legislation does not express an intention to extinguish it?
`IF (proceeding_initiated_under_repealed_law and proceeding_pending_at_repeal) and (saving_provision_exists or successor_law_continues_prior_actions) and no_contrary_intention_in_successor_law THEN proceeding_continues_under_original_or_deemed_under_successor_law`

**Application**
```
IF (proceeding_initiated_under_repealed_law and proceeding_pending_at_repeal) and (saving_provision_exists or successor_law_continues_prior_actions) and no_contrary_intention_in_successor_law
  proceeding_initiated_under_repealed_law = True
  proceeding_pending_at_repeal = unknown
  saving_provision_exists = True
  successor_law_continues_prior_actions = True
  no_contrary_intention_in_successor_law = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding had not been finally decided at the moment the earlier statute was repealed.

**Court's actual conclusion:** The Bihar definition encompassed the wakf property and interests in it; the successive enactments confirmed that the property remained vested in the Custodian. The challenge to the vesting therefore failed.

---
### Issue
A payment calculated by reference to commercial sales under a conveyance that transfers less than all property rights and imposes continuing restrictions is a revenue receipt rather than repayment of capital.

**Rule** (96.0, sim 0.886): When is a payment made by a mining or related business treated as revenue expenditure deductible under the Income Tax Act?
`IF tax_deduction_claim and payment_related_to_continuing_business_operation and not new_capital_asset_acquired and not acquisition_of_enduring_right THEN expenditure_is_revenue_and_deductible`

**Application**
```
IF tax_deduction_claim and payment_related_to_continuing_business_operation and not new_capital_asset_acquired and not acquisition_of_enduring_right
  tax_deduction_claim = False
  payment_related_to_continuing_business_operation = True
  new_capital_asset_acquired = False
  acquisition_of_enduring_right = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: tax_deduction_claim

**Rule** (1093.0, sim 0.885): Is a payment made in connection with a lease, described as a premium and distinct from periodic rent, to be treated as a capital receipt rather than a revenue receipt?
`IF premium_payment and separate_periodic_rent and payment_is_price_for_possession and not tax_authority_proved_revenue_character THEN receipt_is_capital`

**Application**
```
IF premium_payment and separate_periodic_rent and payment_is_price_for_possession and not tax_authority_proved_revenue_character
  premium_payment = unknown
  separate_periodic_rent = unknown
  payment_is_price_for_possession = False
  tax_authority_proved_revenue_character = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (24.2, sim 0.870): Is interest awarded for delayed payment of compensation (or refund) taxable as income (a revenue receipt) rather than part of capital compensation?
`IF (interest_awarded_for_delay_in_payment_of_compensation_or_refund) and (interest_separately_identified_from_principal_compensation) and (interest_compensates_for_loss_of_use_of_money) THEN interest_is_taxable_income`

**Application**
```
IF interest_awarded_for_delay_in_payment_of_compensation_or_refund and interest_separately_identified_from_principal_compensation and interest_compensates_for_loss_of_use_of_money
  interest_awarded_for_delay_in_payment_of_compensation_or_refund = unknown
  interest_separately_identified_from_principal_compensation = unknown
  interest_compensates_for_loss_of_use_of_money = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: Interest is granted because the statutory or contractual compensation/refund was paid later than the date it became due.; The award or judgment lists interest as a distinct component, not merged into the capital compensation amount.; The purpose of the interest is to compensate the claimant for being deprived of the use of the money that constitutes the compensation/refund.

**Court's actual conclusion:** The conveyance was a commercial transaction for sharing in the transferee’s commercial activities, and the payment calculated by reference to cement sold was income of a revenue nature and assessable to tax; the appeal was dismissed.

---
### Issue
A beneficiary that has paid allottees less than the increased compensation may recover the proportionate increase from them.

**Rule** (1009.0, sim 0.876): May a claimant seek a reference for enhanced compensation under Section 18 of the Land Acquisition Act, 1894, when a later determination (apportionment or supplementary award) fixes the claimant's entitlement and the claimant has not accepted the award and there is no waiver of further claims?
`IF entitlement_fixed_by_later_determination and claimant_has_not_accepted_award and no_waiver_of_further_claims THEN claimant_may_seek_enhancement_reference`

**Application**
```
IF entitlement_fixed_by_later_determination and claimant_has_not_accepted_award and no_waiver_of_further_claims
  entitlement_fixed_by_later_determination = False
  claimant_has_not_accepted_award = unknown
  no_waiver_of_further_claims = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (24.1, sim 0.870): In a land acquisition compensation appeal, when does a claimant become entitled to statutory ancillary benefits such as solatium, interest and additional compensation?
`IF land_acquisition_compensation_appeal and (enhanced_compensation_awarded or amendment_applies) THEN claimant_entitled_to_statutory_ancillary_benefits`

**Application**
```
IF land_acquisition_compensation_appeal and (enhanced_compensation_awarded or amendment_applies)
  land_acquisition_compensation_appeal = unknown
  enhanced_compensation_awarded = False
  amendment_applies = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The dispute is an appeal concerning compensation awarded under the Land Acquisition Act (or its amended version).; The compensation determination falls within the period or scope of the Land Acquisition (Amendment) Act, 1984 (or a similar amendment) that provides enhanced statutory benefits.

**Rule** (4.4, sim 0.866): When a party seeks enhanced compensation in a land‑acquisition proceeding, what evidentiary requirement must be satisfied for the court to increase the award?
`IF compensation_enhancement_claim and evidence_of_inadequacy THEN enhancement_upheld`

**Application**
```
IF compensation_enhancement_claim and evidence_of_inadequacy
  compensation_enhancement_claim = True
  evidence_of_inadequacy = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant has adduced material, admissible evidence – such as comparable sale transactions, expert valuation reports, demonstrated development potential, documented price escalation, income‑capitalisation calculations, or other reliable proof – that shows the existing award does not reflect the market value of the land.

**Court's actual conclusion:** If higher compensation was paid for the land, the beneficiary was entitled to recover the proportionate increase in compensation from the allottees.

---
### Issue
A claimant relying on comparable sale transactions must prove that the sold land and acquired land have similar potentialities or advantageous features, and a small parcel’s price cannot alone determine the value of a large tract.

**Rule** (4.3, sim 0.929): When a large tract of land is acquired, may sale evidence of smaller plots be used to determine market value, and if so, what adjustments are required?
`IF land_acquisition_compensation_appeal and large_acquired_tract and small_plot_sales_used_as_comparables and appropriate_adjustments_required THEN compensation_determined_using_small_plot_comparables_with_adjustments_upheld`

**Application**
```
IF land_acquisition_compensation_appeal and large_acquired_tract and small_plot_sales_used_as_comparables and appropriate_adjustments_required
  land_acquisition_compensation_appeal = unknown
  large_acquired_tract = unknown
  small_plot_sales_used_as_comparables = True
  appropriate_adjustments_required = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter before the court is an appeal challenging the compensation awarded for land acquired under the Land Acquisition Act, 1894 (or a similar acquisition statute).; The parcel of land acquired by the authority is substantially larger than the parcels sold in the sale evidence relied upon (e.g., a bulk or multi‑acre tract versus plot‑size sales).; The court requires adjustments to the small‑plot sale prices to reflect material differences such as (a) the size differential between the small plot and the large tract, (b) development costs or amenities that must be provided for the large tract, (c) location, time‑lag, or other relevant factors, and the adjustments are reflected in a deduction or other modification of the comparable price.

**Rule** (4.6, sim 0.925): In a compulsory land acquisition, can the market value of a large tract be determined solely on the basis of sales of small plots without appropriate adjustments?
`IF land_acquisition_compensation_proceeding and acquired_land_is_large and valuation_relies_on_small_plot_sales and (no_comparable_large_area_sales or small_plot_sales_used_without_adjustments) THEN small_plot_sales_cannot_be_sole_basis_for_market_value`

**Application**
```
IF land_acquisition_compensation_proceeding and acquired_land_is_large and valuation_relies_on_small_plot_sales and (no_comparable_large_area_sales or small_plot_sales_used_without_adjustments)
  land_acquisition_compensation_proceeding = unknown
  acquired_land_is_large = unknown
  valuation_relies_on_small_plot_sales = True
  no_comparable_large_area_sales = unknown
  small_plot_sales_used_without_adjustments = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is seeking compensation under the Land Acquisition Act (or its successor statutes) for land that has been compulsorily acquired.; The land that has been acquired is a tract of considerable size (e.g., several acres, hectares, or thousands of square yards) as opposed to a single residential or retail plot.

**Rule** (4.10, sim 0.920): How should market value be determined for compensation in a land acquisition proceeding?
`IF land_acquisition_compensation_case and genuine_comparable_sales_exist and comparable_sales_are_proximate_to_notification THEN market_value_determined_from_adjusted_comparable_sales`

**Application**
```
IF land_acquisition_compensation_case and genuine_comparable_sales_exist and comparable_sales_are_proximate_to_notification
  land_acquisition_compensation_case = True
  genuine_comparable_sales_exist = unknown
  comparable_sales_are_proximate_to_notification = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: There are one or more sale transactions of land that are bona‑fide, involving willing parties, and not collusive or fictitious.; The sale(s) occurred within a reasonable period before (or, if post‑notification, with evidence of price stability) the Section 4 acquisition notification and relate to land having similar location, use, and advantages as the acquired land.

**Court's actual conclusion:** Comparable sale transactions must be assessed in their proper context; the claimant must prove relevant similarity, and the price of a small parcel cannot by itself establish the value of a large tract.

---
### Issue
Relief cannot be granted in an application when its principal target is not a party to the proceeding.

**Rule** (6.9, sim 0.883): Can a court grant relief or entertain a claim based on a factual or legal ground that was not pleaded (or raised) in the original proceeding and is not supported by evidence?
`IF (unpleaded_ground) and (no_supporting_evidence) THEN relief_cannot_be_granted_on_unpleaded_ground`

**Application**
```
IF unpleaded_ground and no_supporting_evidence
  unpleaded_ground = unknown
  no_supporting_evidence = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The factual or legal ground/claim was not included in the pleadings of the original petition (or any amendment thereof) and no amendment was sought to introduce it at a later stage.; The record does not contain evidence that establishes the alleged fact, prejudice, or damage required to sustain that ground.

**Rule** (969.0, sim 0.881): Can a decree be executed against a person who is not bound by the operative decree?
`IF execution_proceeding and person_not_bound_by_decree THEN execution_not_allowed_against_person`

**Application**
```
IF execution_proceeding and person_not_bound_by_decree
  execution_proceeding = unknown
  person_not_bound_by_decree = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding for execution of a decree has been instituted.

**Rule** (194.0, sim 0.876): Does a suit seeking relief that affects the property or interests of a person/entity become defective or produce a non‑binding decree if that person/entity, who is a necessary party, is not joined to the suit?
`IF relief_affects_property_of_nonjoined_party and nonjoined_party_is_necessary_party THEN suit_defective_or_decree_not_binding`

**Application**
```
IF relief_affects_property_of_nonjoined_party and nonjoined_party_is_necessary_party
  relief_affects_property_of_nonjoined_party = unknown
  nonjoined_party_is_necessary_party = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The relief claimed in the suit (e.g., declaration, decree, partition, compromise) would alter the legal status, ownership, or enjoyment of property or other rights that belong to a particular person or entity.; The person or entity whose property or interests are affected is a necessary party under the Code of Civil Procedure because the suit cannot be fully and effectively decided without that party being present.

**Court's actual conclusion:** The application was dismissed because the requested relief could not be granted against a nonparty.

---
### Issue
Semi-digested food in a deceased person’s stomach does not, by itself, discredit eyewitness testimony about the time of an attack when stomach contents cannot reliably establish the time of death or eating.

**Rule** (1.2, sim 0.900): Do minor, collateral or explainable discrepancies, omissions or delays in eyewitness testimony automatically render the testimony unreliable or warrant its rejection?
`IF criminal_proceeding and testimony_contains_discrepancies and discrepancies_are_minor_or_explainable and core_account_is_consistent and (corroboration_present or supporting_evidence_present) THEN testimony_is_not_rejected`

**Application**
```
IF criminal_proceeding and testimony_contains_discrepancies and discrepancies_are_minor_or_explainable and core_account_is_consistent and (corroboration_present or supporting_evidence_present)
  criminal_proceeding = True
  testimony_contains_discrepancies = unknown
  discrepancies_are_minor_or_explainable = unknown
  core_account_is_consistent = unknown
  corroboration_present = True
  supporting_evidence_present = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The eyewitness statement shows differences in details such as timing, sequence, number of persons, or other peripheral facts.; The differences are limited to trivial, collateral, or explainable matters (e.g., memory lapse, shock, delay in recording, omission of non‑contradictory details, or lack of familiarity).; All witnesses agree on the essential substance of the prosecution’s case (e.g., identity of accused, occurrence of the crime, principal act, and result).

**Rule** (1.10, sim 0.897): When can a court rely on a credible eyewitness account despite the presence of medical evidence that is inconsistent or conflicting?
`IF credible_eyewitness_account and medical_evidence_not_totally_inconsistent_with_account THEN eyewitness_account_upheld`

**Application**
```
IF credible_eyewitness_account and medical_evidence_not_totally_inconsistent_with_account
  credible_eyewitness_account = unknown
  medical_evidence_not_totally_inconsistent_with_account = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The eyewitness testimony is found reliable, consistent, and not undermined by other evidence.

**Rule** (1078.0, sim 0.891): Does the mere absence of physical evidence of involvement (e.g., bloodstains) or the witness's failure to intervene or give perfectly accurate injury details automatically invalidate or disallow eyewitness testimony?
`IF challenge_to_eyewitness_testimony and witness_present_at_scene and ( (witness_handled_or_seized_weapons and weapons_are_bloodstained and not witness_bloodstains_proved) or ( (witness_failed_to_intervene or witness_inaccurate_injury_description) and (armed_assailants_present or attack_fast_moving) ) ) THEN eyewitness_credibility_not_invalidated_by_these_factors`

**Application**
```
IF challenge_to_eyewitness_testimony and witness_present_at_scene and ((witness_handled_or_seized_weapons and weapons_are_bloodstained and not witness_bloodstains_proved) or ((witness_failed_to_intervene or witness_inaccurate_injury_description) and (armed_assailants_present or attack_fast_moving)))
  challenge_to_eyewitness_testimony = unknown
  witness_present_at_scene = unknown
  witness_handled_or_seized_weapons = unknown
  weapons_are_bloodstained = unknown
  witness_bloodstains_proved = unknown
  witness_failed_to_intervene = unknown
  witness_inaccurate_injury_description = unknown
  armed_assailants_present = unknown
  attack_fast_moving = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The case involves a legal challenge (e.g., appeal or trial) to the credibility or admissibility of an eyewitness's testimony.; The eyewitness was physically present at the scene of the alleged crime or incident.

**Court's actual conclusion:** The medical observation did not contradict the eyewitness account strongly enough to discredit it.

---
### Issue
A previous proceeding dismissed for default or withdrawn does not bar a current suit where the earlier proceeding has been restored and the suits concern different properties.

**Rule** (12.0, sim 0.931): Does a later civil suit get barred by the rule against splitting claims (Order 2 Rule 2 CPC) or res judicata when it is founded on a cause of action different from that of an earlier suit?
`IF earlier_suit_exists and later_suit_exists and causes_of_action_are_distinct THEN later_suit_not_barred_by_order_2_rule_2`

**Application**
```
IF earlier_suit_exists and later_suit_exists and causes_of_action_are_distinct
  earlier_suit_exists = True
  later_suit_exists = False
  causes_of_action_are_distinct = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: later_suit_exists

**Rule** (12.4, sim 0.928): Does an earlier eviction proceeding bar a later eviction proceeding when the earlier proceeding did not finally decide the same issue or the later proceeding is based on a distinct cause, period, or requirement, or when the procedural bar conditions are not satisfied?
`IF (later_eviction_proceeding and earlier_proceeding_exists) and (not earlier_proceeding_final_decision or cause_of_action_distinct or period_distinct or requirement_assessed_at_later_date or procedural_bar_not_applicable) THEN later_eviction_proceeding_not_barred_by_res_judicata_or_procedural_bar`

**Application**
```
IF (later_eviction_proceeding and earlier_proceeding_exists) and (not earlier_proceeding_final_decision or cause_of_action_distinct or period_distinct or requirement_assessed_at_later_date or procedural_bar_not_applicable)
  later_eviction_proceeding = False
  earlier_proceeding_exists = True
  earlier_proceeding_final_decision = False
  cause_of_action_distinct = True
  period_distinct = unknown
  requirement_assessed_at_later_date = unknown
  procedural_bar_not_applicable = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: later_eviction_proceeding

**Rule** (12.12, sim 0.923): Does an earlier civil suit (including representative, dissolution, partition or compromise proceedings) bar a later suit concerning a right, title or claim when the earlier suit did not conclusively decide that specific issue or did not bind the parties or property involved in the later suit?
`IF earlier_suit_exists and later_suit_concerns_right_not_fully_decided_in_earlier and (later_suit_parties_not_bound_by_earlier or subject_property_not_included_in_earlier) THEN later_suit_not_barred_by_res_judicata`

**Application**
```
IF earlier_suit_exists and later_suit_concerns_right_not_fully_decided_in_earlier and (later_suit_parties_not_bound_by_earlier or subject_property_not_included_in_earlier)
  earlier_suit_exists = True
  later_suit_concerns_right_not_fully_decided_in_earlier = True
  later_suit_parties_not_bound_by_earlier = unknown
  subject_property_not_included_in_earlier = True
=> condition True; THEN later_suit_not_barred_by_res_judicata
```
**Conclusion:** later_suit_not_barred_by_res_judicata
Would change if: earlier_suit_exists; later_suit_concerns_right_not_fully_decided_in_earlier

**Court's actual conclusion:** The provisions concerning dismissal for default and withdrawal did not bar the current suit on these facts. The case was properly remitted for the trial court to consider all issues.

---
### Issue
Mining operations at quarries assessed as unsuitable because of serious environmental or safety concerns must cease, and the associated mining rights cannot continue.

**Rule** (31.0, sim 0.878): Does the use of land recorded or treated as forest for mining, quarrying or related activities (including renewal of leases) require prior approval of the Central Government under the Forest (Conservation) Act, 1980, and is such use invalid without that approval?
`IF (land_is_forest) and (activity_is_non_forest_use) and (grant_or_renewal_requested) and not (prior_central_approval_obtained) THEN activity_or_renewal_invalid`

**Application**
```
IF land_is_forest and activity_is_non_forest_use and grant_or_renewal_requested and not prior_central_approval_obtained
  land_is_forest = unknown
  activity_is_non_forest_use = True
  grant_or_renewal_requested = unknown
  prior_central_approval_obtained = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land is recorded in government records, treated in affidavits, or otherwise classified as forest land (including protected forest) for the purposes of the Forest (Conservation) Act, 1980.; The party seeks either an initial grant/assignment of a lease/license or a renewal/extension of an existing lease/license for the activity.; The Central Government has given its prior approval under Section 2 of the Forest (Conservation) Act, 1980 for the specific non‑forest use of the forest land.

**Rule** (31.1, sim 0.872): When does a renewal (second or further) of a mining lease violate Indian mining law and become invalid?
`IF renewal_requested and (prior_judgment_requires_fresh_grant or renewal_hasty_without_material_consideration or reasons_not_recorded_or_relevant_factors_ignored) THEN renewal_is_invalid`

**Application**
```
IF renewal_requested and (prior_judgment_requires_fresh_grant or renewal_hasty_without_material_consideration or reasons_not_recorded_or_relevant_factors_ignored)
  renewal_requested = unknown
  prior_judgment_requires_fresh_grant = unknown
  renewal_hasty_without_material_consideration = unknown
  reasons_not_recorded_or_relevant_factors_ignored = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The State or a competent authority attempts to grant a second or subsequent renewal of an existing mining lease.

**Rule** (584.0, sim 0.871): When a mining project is proposed, must it satisfy both statutory mine‑safety requirements and environmental‑clearance requirements before it can be lawfully carried out?
`IF mining_is_proposed and applicable_mine_safety_requirements_apply and applicable_environmental_clearance_requirements_apply THEN mining_operation_requires_compliance_with_safety_and_environmental_requirements`

**Application**
```
IF mining_is_proposed and applicable_mine_safety_requirements_apply and applicable_environmental_clearance_requirements_apply
  mining_is_proposed = True
  applicable_mine_safety_requirements_apply = unknown
  applicable_environmental_clearance_requirements_apply = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The mining activity falls within the scope of the Mines Act, 1952 and any related mining safety regulations (e.g., Coal Mines Regulations, 2017) that prescribe safety standards, inspections and management obligations.; The mining activity is subject to the Environment (Protection) Act, 1986 and any specific environmental‑clearance notification or rule that mandates prior environmental clearance for the type of mineral and area involved.

**Court's actual conclusion:** The specified unsuitable quarries were ordered closed; relevant stay orders were dissolved, subsisting leases were terminated, and pending proceedings seeking continuation of those leases were dismissed.

---
### Issue
Whether the evidence established that the person executing a surrender deed was a minor, making the deed invalid.

**Rule** (780.0, sim 0.862): In a suit challenging the alienation of a minor's property, does the party asserting the minority or the guardian's authority bear the burden of proving the minor's minority and the validity of the transaction, and does failure to meet that burden defeat the claim?
`IF claim_challenges_minor_property_alienation and claimant_bears_burden_of_proving_minority_and_transaction and claimant_fails_to_meet_burden THEN claim_fails`

**Application**
```
IF claim_challenges_minor_property_alienation and claimant_bears_burden_of_proving_minority_and_transaction and claimant_fails_to_meet_burden
  claim_challenges_minor_property_alienation = True
  claimant_bears_burden_of_proving_minority_and_transaction = unknown
  claimant_fails_to_meet_burden = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The party bringing the challenge must prove both that the owner was a minor when the alienation occurred and that the alleged guardian or seller had the legal authority and bona‑fides to effect the transaction.; The claimant does not produce competent evidence establishing the minor's minority at the time of the alienation, or does not establish the genuineness, authority, or necessity of the transaction, or both.

**Rule** (99.0, sim 0.854): Does the rule barring oral evidence to vary the terms of a written document apply when a party alleges that the document was a sham, fictitious, or never intended to operate as an agreement?
`IF dispute_over_written_document and party_alleges_document_sham THEN oral_evidence_admissible_to_prove_sham`

**Application**
```
IF dispute_over_written_document and party_alleges_document_sham
  dispute_over_written_document = True
  party_alleges_document_sham = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: party_alleges_document_sham

**Rule** (237.0, sim 0.854): Does a transfer of a minor's immovable property made by a natural guardian without prior court permission constitute a voidable transfer, and is a suit to set aside such a transfer governed by the limitation rule for guardian transfers?
`IF transfer_by_natural_guardian_without_court_permission and suit_challenges_transfer THEN transfer_is_voidable_and_guardian_transfer_limitation_rule_applies`

**Application**
```
IF transfer_by_natural_guardian_without_court_permission and suit_challenges_transfer
  transfer_by_natural_guardian_without_court_permission = unknown
  suit_challenges_transfer = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A natural guardian (e.g., mother) transferred the minor's immovable property by sale, gift or release without obtaining the prior permission of a competent court as required under Sections 6 and 8 of the Hindu Minority and Guardianship Act, 1956.; A civil suit is filed by the minor, a former minor, or a person claiming under the minor, seeking to set aside the said transfer and/or recover possession of the property.

**Court's actual conclusion:** The appellate court was right to find that the plaintiff was an adult when she executed the deed. The adverse inference from her failure to call her father was fatal to her case on age; the challenge to that factual finding failed, and the appeal was dismissed.

---
### Issue
A non-statutory tenant whose lease has expired and who remains in possession against the landlord’s wishes is not in lawful possession for the purpose of establishing eligibility for a licence as a non-owner.

**Rule** (14.12, sim 0.943): Does a person who remains in possession after a lease or tenancy has expired, without the landlord's consent or assent, retain any continuing tenancy right or statutory protection against termination?
`IF (lease_or_tenancy_has_expired and landlord_has_not_given_consent_or_assent_to_continued_possession and occupant_is_in_possession_without_valid_continuing_lease) THEN occupant_has_no_continuing_tenancy_right`

**Application**
```
IF lease_or_tenancy_has_expired and landlord_has_not_given_consent_or_assent_to_continued_possession and occupant_is_in_possession_without_valid_continuing_lease
  lease_or_tenancy_has_expired = True
  landlord_has_not_given_consent_or_assent_to_continued_possession = True
  occupant_is_in_possession_without_valid_continuing_lease = True
=> condition True; THEN occupant_has_no_continuing_tenancy_right
```
**Conclusion:** occupant_has_no_continuing_tenancy_right
Would change if: lease_or_tenancy_has_expired; landlord_has_not_given_consent_or_assent_to_continued_possession; occupant_is_in_possession_without_valid_continuing_lease

**Rule** (14.3, sim 0.909): Can a person who is in actual or settled possession be dispossessed by force without a court order or other legally authorised process?
`IF person_in_possession and dispossession_attempted_by_force and not due_process_followed THEN forcible_dispossession_is_unlawful`

**Application**
```
IF person_in_possession and dispossession_attempted_by_force and not due_process_followed
  person_in_possession = True
  dispossession_attempted_by_force = unknown
  due_process_followed = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The alleged dispossession was carried out by self‑help, physical entry, intimidation, or any extra‑judicial means rather than by a court decree or statutory authority.

**Rule** (95.0, sim 0.908): Does a claimant obtain statutory tenant/sub‑tenant protection when the relevant statute expressly excludes the claimant’s status or the statute does not apply to the land or is no longer in force?
`IF claim_for_statutory_protection and (claimant_status_excluded_by_statute or statute_not_in_force_or_applicable) THEN statutory_protection_unavailable`

**Application**
```
IF claim_for_statutory_protection and (claimant_status_excluded_by_statute or statute_not_in_force_or_applicable)
  claim_for_statutory_protection = True
  claimant_status_excluded_by_statute = unknown
  statute_not_in_force_or_applicable = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The statute expressly excludes persons with the claimant’s legal status (e.g., trespasser, prohibited sub‑lessee, tenant of a government‑owned company, tenant of a local‑authority lease) or excludes the particular category of land from its operation.; The protective statute has ceased to be in force at the relevant time, or the land in question falls outside the territorial or subject‑matter scope of the statute.

**Court's actual conclusion:** The tenant’s possession after expiry of the lease was not lawful possession under Rule 13, and the Board of Revenue was right to set aside the renewal.

---
### Issue
A person in de facto possession and management of a public trust may maintain protective proceedings for the trust even though that person’s legal title remains unresolved.

**Rule** (M25, sim 0.903): When can a plaintiff obtain possession or an injunction based on (prior) possession without proving a documentary title, and what must the defendant show to defeat such a claim?
`IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and (defendant_fails_to_establish_better_title) and (claim_not_time_barred) THEN relief_in_possession_claim_granted`

**Application**
```
IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and defendant_fails_to_establish_better_title and claim_not_time_barred
  plaintiff_seeks_possession_or_injunction = unknown
  plaintiff_established_possession = True
  defendant_fails_to_establish_better_title = True
  claim_not_time_barred = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The plaintiff has filed a suit for possession of land or an injunction to protect possession.; The plaintiff’s claim is within the limitation period applicable to a possession suit or injunction (e.g., the 12‑year period under the Limitation Act for prior‑possession suits).

**Rule** (14.3, sim 0.868): Can a person who is in actual or settled possession be dispossessed by force without a court order or other legally authorised process?
`IF person_in_possession and dispossession_attempted_by_force and not due_process_followed THEN forcible_dispossession_is_unlawful`

**Application**
```
IF person_in_possession and dispossession_attempted_by_force and not due_process_followed
  person_in_possession = unknown
  dispossession_attempted_by_force = unknown
  due_process_followed = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The party claimed to be in actual, settled or juridical possession of the property at the time of the alleged dispossession.; The alleged dispossession was carried out by self‑help, physical entry, intimidation, or any extra‑judicial means rather than by a court decree or statutory authority.; A valid court decree, statutory order or other legally prescribed procedure authorising eviction or recovery of possession was obtained before the dispossession took place.

**Rule** (1048.0, sim 0.866): Can a person who is in possession of immovable property sue to protect or recover that possession when their rights are infringed or they are dispossessed without due process, irrespective of whether title by adverse possession is perfected?
`IF claimant_was_in_possession and claimant_rights_infringed THEN claimant_may_sue_to_protect_or_restore_possession`

**Application**
```
IF claimant_was_in_possession and claimant_rights_infringed
  claimant_was_in_possession = True
  claimant_rights_infringed = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: claimant_rights_infringed

**Court's actual conclusion:** The Court permitted the respondent to continue acting for the trust and granted relief for the trust’s benefit, without deciding his title under the earlier decree.

---
### Issue
The authority to prescribe a lower maximum rent for agricultural tenancies is constitutionally valid when it forms part of a law regulating landlord–tenant relations and providing relief to agricultural tenants.

**Rule** (10.0, sim 0.905): Does a law that is part of agrarian reform or that effects the acquisition, vesting, or modification of estate rights (including grants, shares, portions, or community resources) enjoy constitutional protection under Article 31A/31C, thereby rendering challenges under Articles 14, 19, 31, or related fundamental‑right provisions ineffective?
`IF (constitutional_challenge_to_law) and (law_acquires_or_modifies_estate_rights or law_distributes_community_resources) and (law_has_dominant_purpose_agrarian_reform) and (law_is_protected_by_article_31A or law_is_protected_by_article_31C) THEN challenge_fails_and_law_is_constitutionally_valid`

**Application**
```
IF constitutional_challenge_to_law and (law_acquires_or_modifies_estate_rights or law_distributes_community_resources) and law_has_dominant_purpose_agrarian_reform and (law_is_protected_by_article_31A or law_is_protected_by_article_31C)
  constitutional_challenge_to_law = True
  law_acquires_or_modifies_estate_rights = False
  law_distributes_community_resources = False
  law_has_dominant_purpose_agrarian_reform = unknown
  law_is_protected_by_article_31A = False
  law_is_protected_by_article_31C = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (33.4, sim 0.900): Does a State legislature have constitutional competence to enact legislation relating to agricultural land, land tenure, landlord‑tenant relations, or agricultural debt relief under List II entries?
`IF challenge_to_state_legislative_competence and law_relates_to_agricultural_land_or_debt THEN state_legislative_competence_exists`

**Application**
```
IF challenge_to_state_legislative_competence and law_relates_to_agricultural_land_or_debt
  challenge_to_state_legislative_competence = True
  law_relates_to_agricultural_land_or_debt = True
=> condition True; THEN state_legislative_competence_exists
```
**Conclusion:** state_legislative_competence_exists
Would change if: challenge_to_state_legislative_competence; law_relates_to_agricultural_land_or_debt

**Rule** (10.7, sim 0.891): Does a statute that defines a family unit and aggregates the land holdings of its members for the purpose of an agricultural land‑ceiling, as part of an agrarian‑reform scheme, enjoy constitutional protection from challenges under Articles 14, 19, 31 (or Article 31C) of the Indian Constitution?
`IF (constitutional_challenge_to_land_ceiling_or_agrarian_reform) and (law_defines_family_unit) and (law_aggregates_family_members_holdings_for_ceiling) and (measure_is_part_of_agrarian_reform_scheme) THEN law_is_protected_from_constitutional_challenge_under_articles_14_19_31_or_31C`

**Application**
```
IF constitutional_challenge_to_land_ceiling_or_agrarian_reform and law_defines_family_unit and law_aggregates_family_members_holdings_for_ceiling and measure_is_part_of_agrarian_reform_scheme
  constitutional_challenge_to_land_ceiling_or_agrarian_reform = True
  law_defines_family_unit = unknown
  law_aggregates_family_members_holdings_for_ceiling = unknown
  measure_is_part_of_agrarian_reform_scheme = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The statutory authority to prescribe a lower maximum rent was valid and constitutional; the asserted differences did not materially distinguish it from the substantially similar provision previously upheld.

---
### Issue
A plaintiff who succeeds in a suit for possession may receive mesne profits from the filing of the suit when no mesne profits for an earlier period were claimed.

**Rule** (93.0/0, sim 0.912): In a suit for possession of immovable property, when the claimant succeeds and the defendant continues to occupy the property, may the court order an inquiry into mesne profits (past and future) even if future profits are not specifically pleaded?
`IF suit_for_possession and claimant_obtains_decree_for_possession and defendant_occupies_property THEN court_may_order_inquiry_into_mesne_profits_for_period_up_to_possession_delivery`

**Application**
```
IF suit_for_possession and claimant_obtains_decree_for_possession and defendant_occupies_property
  suit_for_possession = True
  claimant_obtains_decree_for_possession = unknown
  defendant_occupies_property = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The plaintiff (claimant) succeeds on the issue of title and a decree for possession is granted.; The defendant (or other occupying party) continues to occupy the property after the decree is passed or during the pendency of the appeal.

**Rule** (93.0/1, sim 0.889): Is a claimant entitled to recover mesne profits for the period of a defendant's wrongful possession of land that later vested in the State, subject to the limitation period?
`IF mesne_profits_claim and wrongful_possession and land_vested_in_state and claim_within_limitation_period THEN mesne_profits_recoverable_for_wrongful_possession_before_vesting`

**Application**
```
IF mesne_profits_claim and wrongful_possession and land_vested_in_state and claim_within_limitation_period
  mesne_profits_claim = False
  wrongful_possession = unknown
  land_vested_in_state = unknown
  claim_within_limitation_period = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (13.4, sim 0.882): In a title‑based suit for possession filed under the post‑1963 limitation framework, does the plaintiff need to prove possession within the limitation period or does the defendant bear the burden of proving adverse possession?
`IF title_based_possession_suit and suit_filed_under_later_limitation_framework and plaintiff_proves_title THEN defendant_must_prove_adverse_possession`

**Application**
```
IF title_based_possession_suit and suit_filed_under_later_limitation_framework and plaintiff_proves_title
  title_based_possession_suit = unknown
  suit_filed_under_later_limitation_framework = unknown
  plaintiff_proves_title = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The suit seeks possession of immovable property on the basis of a claim to title over that property.; The suit was instituted after the Limitation Act, 1963 came into force and therefore the limitation provisions of that Act (e.g., Articles 64‑65) apply.; The plaintiff has established a subsisting legal title to the property (e.g., by deed, inheritance, court decree).

**Court's actual conclusion:** The plaintiffs were entitled to mesne profits from the date the suit was filed, subject to payment of the appropriate stamp.

---
### Issue
A timely execution proceeding does not abate when a decree holder or judgment debtor dies during its pendency.

**Rule** (20.4, sim 0.908): Does a pending appeal or criminal proceeding abate when a party to it dies during its pendency?
`IF (proceeding_pending and deceased_party_involved) and (claim_survives_against_subject_matter or deceased_party_is_formal_or_managerial or interest_already_represented_by_surviving_or_transferee or statute_excludes_abatement_on_deceased_party) THEN proceeding_does_not_abate`

**Application**
```
IF (proceeding_pending and deceased_party_involved) and (claim_survives_against_subject_matter or deceased_party_is_formal_or_managerial or interest_already_represented_by_surviving_or_transferee or statute_excludes_abatement_on_deceased_party)
  proceeding_pending = True
  deceased_party_involved = True
  claim_survives_against_subject_matter = unknown
  deceased_party_is_formal_or_managerial = unknown
  interest_already_represented_by_surviving_or_transferee = False
  statute_excludes_abatement_on_deceased_party = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The substantive right or claim in the proceeding continues against the subject matter (e.g., property, firm) as a whole and does not depend on the personal capacity of the deceased party.; The deceased party was joined only as a formal, pro‑forma, or managerial representative and no personal relief is sought against that party.; The applicable statute or rule expressly provides that the particular type of appeal or proceeding does not abate on the death of the appellant, complainant, or other party.

**Rule** (14.4, sim 0.900): Does the right to sue in an eviction/possession proceeding survive the death of the landlord before a final decree, and under what conditions can the landlord’s legal representatives continue the suit?
`IF eviction_proceeding and landlord_died_before_final_decree and claim_includes_family_requirement_or_nonpersonal_cause THEN right_to_sue_survives`

**Application**
```
IF eviction_proceeding and landlord_died_before_final_decree and claim_includes_family_requirement_or_nonpersonal_cause
  eviction_proceeding = unknown
  landlord_died_before_final_decree = False
  claim_includes_family_requirement_or_nonpersonal_cause = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (20.2, sim 0.899): Does the death of a party during a pending appeal or proceeding cause the appeal/proceeding to abate, and under what conditions can the appeal/proceeding continue?
`IF (appeal_pending_after_death and legal_representative_on_record and estate_sufficiently_represented and not_fraud_or_collusion and not_unfair_or_unreal_trial and not_untried_special_defence) THEN appeal_does_not_abate`

**Application**
```
IF appeal_pending_after_death and legal_representative_on_record and estate_sufficiently_represented and not_fraud_or_collusion and not_unfair_or_unreal_trial and not_untried_special_defence
  appeal_pending_after_death = True
  legal_representative_on_record = unknown
  estate_sufficiently_represented = unknown
  not_fraud_or_collusion = unknown
  not_unfair_or_unreal_trial = unknown
  not_untried_special_defence = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: At least one legal representative of the deceased party has been formally brought on the court record.; The representative(s) on record are capable of binding the entire estate or rights of the deceased, i.e., they adequately represent all heirs or successors.; There is no evidence that the omission of any other heirs or representatives was due to fraud, collusion, or bad faith.; No circumstance shows that the proceeding would be unfair, unreal, or impossible to conduct against the absent heirs.; No special defence of an absent heir exists that could not be raised or tried in the pending proceeding.

**Court's actual conclusion:** The pending execution proceeding did not abate on the death. In the case of a deceased decree holder, the legal representatives may come on record while it remains pending; in the case of a deceased judgment debtor, the court may set a reasonable time for bringing that person’s legal representatives on record and may dismiss for default if they are not brought on record within that time, but not as abated.

---
### Issue
A finding in earlier litigation that a joint family had disrupted and its business had become a partnership barred a later suit seeking a declaration of continuing joint-family status and a share in the family business and property.

**Rule** (M30, sim 0.885): Does a final decision of a competent court on an issue that was directly and substantially in issue between the same parties (or their privies) preclude relitigation of that issue in a later proceeding?
`IF later_proceeding and same_parties_or_privies and issue_directly_and_substantially_in_issue_in_prior_proceeding and prior_decision_final_by_competent_court THEN prior_decision_bars_relitigation`

**Application**
```
IF later_proceeding and same_parties_or_privies and issue_directly_and_substantially_in_issue_in_prior_proceeding and prior_decision_final_by_competent_court
  later_proceeding = True
  same_parties_or_privies = True
  issue_directly_and_substantially_in_issue_in_prior_proceeding = True
  prior_decision_final_by_competent_court = True
=> condition True; THEN prior_decision_bars_relitigation
```
**Conclusion:** prior_decision_bars_relitigation
Would change if: later_proceeding; same_parties_or_privies; issue_directly_and_substantially_in_issue_in_prior_proceeding; prior_decision_final_by_competent_court

**Rule** (44.0, sim 0.883): When a Hindu joint family member acquires property in his/her name, is the property presumed to be joint‑family property, and who bears the burden of proof to show it is separate?
`IF property_acquisition_claimed_joint_family and family_had_adequate_nucleus_at_acquisition and not separate_source_of_funds_proven THEN property_is_joint_family_property`

**Application**
```
IF property_acquisition_claimed_joint_family and family_had_adequate_nucleus_at_acquisition and not separate_source_of_funds_proven
  property_acquisition_claimed_joint_family = unknown
  family_had_adequate_nucleus_at_acquisition = unknown
  separate_source_of_funds_proven = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The dispute concerns whether a particular piece of property acquired in the name of a family member should be treated as belonging to the Hindu joint family.; At the time of the acquisition the joint family possessed a sufficient financial nucleus (e.g., ancestral land, income, savings) capable of funding the purchase.; The party asserting that the property was acquired with the member’s own independent funds has produced credible evidence (documents, accounts, testimony) establishing such a source.

**Rule** (M29, sim 0.878): Does a later suit or claim for relief that was omitted from an earlier suit, without the court’s leave, and arising from the same cause of action, get barred under Order II Rule 2 of the CPC (or the constructive‑res‑judicata principle of Section 11(Explanation IV) CPC)?
`IF (later_suit_for_omitted_relief or later_claim_for_omitted_ground) and same_cause_of_action and plaintiff_entitled_to_relief and relief_omitted_without_leave THEN later_suit_or_claim_barred`

**Application**
```
IF (later_suit_for_omitted_relief or later_claim_for_omitted_ground) and same_cause_of_action and plaintiff_entitled_to_relief and relief_omitted_without_leave
  later_suit_for_omitted_relief = True
  later_claim_for_omitted_ground = False
  same_cause_of_action = True
  plaintiff_entitled_to_relief = False
  relief_omitted_without_leave = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: plaintiff_entitled_to_relief

**Court's actual conclusion:** The earlier finding operated as res judicata and barred the later suit against the parties to the earlier litigation or their predecessors; the appeal was dismissed. The claimant remained free to proceed with the suit against his own father.

---
### Issue
The Supreme Court will not disturb concurrent factual findings supported by proved facts merely by re-evaluating the evidence in an appeal under Article 136.

**Rule** (M0, sim 0.929): Can a High Court exercising second‑appellate or statutory revisional jurisdiction overturn concurrent factual findings of lower courts when those findings are supported by the record, not perverse, and no substantial question of law is raised?
`IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law THEN high_court_may_not_interfere_with_concurrent_findings`

**Application**
```
IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law
  second_appeal = False
  revisional_jurisdiction = unknown
  concurrent_factual_findings = True
  findings_supported_by_evidence = unknown
  findings_not_perverse = unknown
  no_substantial_question_of_law = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a statutory revisional proceeding (e.g., under rent‑control legislation) where the High Court’s power is limited to correcting errors of law or material infirmities.; The concurrent factual findings are backed by material evidence in the record and are not based on speculation or lack of proof.; The findings are not perverse; i.e., they are not contrary to logic, the evidence, or established law.; No substantial question of law, as defined by Section 100 CPC, is raised that warrants the High Court’s intervention.

**Rule** (M5, sim 0.901): When may an appellate court reverse an acquittal on appeal?
`IF appeal_against_acquittal and trial_court_view_reasonably_possible and not compelling_reason_to_reverse THEN acquittal_upheld`

**Application**
```
IF appeal_against_acquittal and trial_court_view_reasonably_possible and not compelling_reason_to_reverse
  appeal_against_acquittal = False
  trial_court_view_reasonably_possible = unknown
  compelling_reason_to_reverse = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (4.1, sim 0.899): When may an appellate court lawfully interfere with a lower court's valuation or compensation determination in a land acquisition or related statutory valuation proceeding?
`IF appeal_in_valuation_context and lower_court_valuation_based_on_relevant_evidence and not error_of_principle and not material_evidence_misapplied and not procedural_defect THEN appellate_interference_unwarranted`

**Application**
```
IF appeal_in_valuation_context and lower_court_valuation_based_on_relevant_evidence and not error_of_principle and not material_evidence_misapplied and not procedural_defect
  appeal_in_valuation_context = True
  lower_court_valuation_based_on_relevant_evidence = unknown
  error_of_principle = False
  material_evidence_misapplied = False
  procedural_defect = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The lower court’s valuation relied on evidence that is admissible, material and comparable (e.g., genuine sale transactions, expert reports, enquiry‑committee findings) and considered the statutory factors relevant to market value.; A substantial procedural irregularity occurred that could affect the merits of the valuation, such as bias, lack of opportunity to be heard, or an unlawful reconstitution of an enquiry committee without showing prejudice.

**Court's actual conclusion:** The concurrent finding was a finding of fact supported by the evidence, and the Court would not re-evaluate the evidence and set it aside.

---
### Issue
A later challenge to detention is not barred as constructively res judicata merely because an earlier court refused to allow the detainee to raise the contention that he was not personally liable for the debt.

**Rule** (12.3, sim 0.909): Does a prior judgment bar a later suit when the earlier proceeding did not finally adjudicate the specific issue or cause of action sought in the later suit?
`IF later_proceeding and prior_proceeding_exists and same_parties_or_in_privity and issue_not_decided_in_prior THEN later_proceeding_not_barred_by_res_judicata`

**Application**
```
IF later_proceeding and prior_proceeding_exists and same_parties_or_in_privity and issue_not_decided_in_prior
  later_proceeding = True
  prior_proceeding_exists = True
  same_parties_or_in_privity = True
  issue_not_decided_in_prior = True
=> condition True; THEN later_proceeding_not_barred_by_res_judicata
```
**Conclusion:** later_proceeding_not_barred_by_res_judicata
Would change if: later_proceeding; prior_proceeding_exists; same_parties_or_in_privity; issue_not_decided_in_prior

**Rule** (M29, sim 0.902): Does a later suit or claim for relief that was omitted from an earlier suit, without the court’s leave, and arising from the same cause of action, get barred under Order II Rule 2 of the CPC (or the constructive‑res‑judicata principle of Section 11(Explanation IV) CPC)?
`IF (later_suit_for_omitted_relief or later_claim_for_omitted_ground) and same_cause_of_action and plaintiff_entitled_to_relief and relief_omitted_without_leave THEN later_suit_or_claim_barred`

**Application**
```
IF (later_suit_for_omitted_relief or later_claim_for_omitted_ground) and same_cause_of_action and plaintiff_entitled_to_relief and relief_omitted_without_leave
  later_suit_for_omitted_relief = False
  later_claim_for_omitted_ground = True
  same_cause_of_action = True
  plaintiff_entitled_to_relief = False
  relief_omitted_without_leave = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: plaintiff_entitled_to_relief

**Rule** (M19, sim 0.902): Does a prior decision operate as a bar under res judicata when the earlier proceeding did not directly and substantially decide the issue, lacked jurisdiction, involved different parties, or concerned a different subject‑matter?
`IF (prior_proceeding and later_suit_directly_addresses_issue) and (issue_not_directly_substantial or prior_court_lacked_jurisdiction or parties_different or subject_matter_different) THEN prior_decision_not_res_judicata_bar`

**Application**
```
IF (prior_proceeding and later_suit_directly_addresses_issue) and (issue_not_directly_substantial or prior_court_lacked_jurisdiction or parties_different or subject_matter_different)
  prior_proceeding = True
  later_suit_directly_addresses_issue = True
  issue_not_directly_substantial = False
  prior_court_lacked_jurisdiction = unknown
  parties_different = False
  subject_matter_different = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The court or authority that rendered the prior decision did not have statutory competence to decide the issue that is now raised.

**Court's actual conclusion:** The High Court took a technical and incorrect view in refusing to consider the contention and treating its earlier judgment as constructively barring the later challenge.

---
### Issue
A public body may be bound in equity by a promise on which a person relied to that person's prejudice, even when statutory requirements prevent the promise from forming an enforceable contract.

**Rule** (50.0, sim 0.908): When does promissory estoppel bind a public authority to a representation it has made?
`IF public_authority_made_representation and representation_within_authority and promisee_relied_and_changed_position THEN promissory_estoppel_binds_public_authority`

**Application**
```
IF public_authority_made_representation and representation_within_authority and promisee_relied_and_changed_position
  public_authority_made_representation = True
  representation_within_authority = unknown
  promisee_relied_and_changed_position = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The promise or representation was within the legal powers granted to the public authority by the relevant statute or rule.

**Rule** (16.3, sim 0.874): When may a court refuse to grant specific performance of a contract despite the claim being timely and the contract being lawful?
`IF suit_for_specific_performance and (claimant_conduct_makes_relief_inequitable or enforcement_impracticable or public_purpose_unachievable or substantial_hardship_to_other_party or unfair_advantage_to_claimant) THEN specific_performance_relief_refused`

**Application**
```
IF suit_for_specific_performance and (claimant_conduct_makes_relief_inequitable or enforcement_impracticable or public_purpose_unachievable or substantial_hardship_to_other_party or unfair_advantage_to_claimant)
  suit_for_specific_performance = False
  claimant_conduct_makes_relief_inequitable = unknown
  enforcement_impracticable = False
  public_purpose_unachievable = False
  substantial_hardship_to_other_party = unknown
  unfair_advantage_to_claimant = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: suit_for_specific_performance + enforcement_impracticable; suit_for_specific_performance + public_purpose_unachievable

**Rule** (260.0, sim 0.864): Can a reasoned government policy adopted in the public interest override a private contractual right or legitimate expectation, provided the policy is non‑arbitrary and not an abuse of power?
`IF (government_policy_changed and policy_serves_public_interest and policy_is_reasoned and policy_is_non_arbitrary) and (contract_grants_future_right or claimant_relies_on_legitimate_expectation) THEN government_policy_overrides_private_right`

**Application**
```
IF (government_policy_changed and policy_serves_public_interest and policy_is_reasoned and policy_is_non_arbitrary) and (contract_grants_future_right or claimant_relies_on_legitimate_expectation)
  government_policy_changed = True
  policy_serves_public_interest = unknown
  policy_is_reasoned = unknown
  policy_is_non_arbitrary = unknown
  contract_grants_future_right = True
  claimant_relies_on_legitimate_expectation = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The policy is aimed at a general public purpose such as preventing monopoly, promoting competition, or addressing broader social/economic concerns.; The policy is supported by a rational explanation or factual basis and is not arbitrary, irrational, biased or malicious.; The policy satisfies the Wednesbury standard of reasonableness and is not an abuse of power.

**Court's actual conclusion:** A public body is not exempt from an equitable obligation arising from a representation or promise relied on to a person's prejudice; in an appropriate case, equity may compel performance even if statutory form requirements prevent a contract enforceable at law. The Court did not finally decide whether the company was entitled to the exemption and remanded the petition for hearing.

---
### Issue
The intestate-succession provision applies when a male Hindu dies without a valid will, even if he lacked power to make a valid will of the property.

**Rule** (721.0, sim 0.881): When a female Hindu dies intestate without descendants, does property she inherited from her husband devolve to the husband's heirs as if the husband had died immediately after her?
`IF female_intestate_inherited_from_husband and no_descendants THEN husbands_heirs_determined_as_if_husband_died_immediately_after_female`

**Application**
```
IF female_intestate_inherited_from_husband and no_descendants
  female_intestate_inherited_from_husband = unknown
  no_descendants = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The female Hindu died intestate and the property in dispute was acquired by her through inheritance from her husband.; The female Hindu left no son, daughter, or any descendants of such children.

**Rule** (252.0, sim 0.875): When does succession to a Hindu male's estate open and which law governs it if the estate is held by a female life or limited owner who dies after a succession reform has come into force?
`IF (male_owner_died_intestate_before_reform and female_estate_held_property and female_estate_ended_after_reform and succession_reform_in_force_at_termination) THEN succession_governed_by_reform_law_at_termination`

**Application**
```
IF male_owner_died_intestate_before_reform and female_estate_held_property and female_estate_ended_after_reform and succession_reform_in_force_at_termination
  male_owner_died_intestate_before_reform = unknown
  female_estate_held_property = unknown
  female_estate_ended_after_reform = unknown
  succession_reform_in_force_at_termination = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The last male owner of the property died intestate before the relevant Hindu succession reform became effective.; A female (e.g., widow, mother, sister) held a life estate or limited ownership over the same property after the male owner's death.; The female's life estate or limited ownership terminated after the succession reform had become effective.; The Hindu Succession Act, 1956 or the Hindu Law of Inheritance (Amendment) Act, 1929 (as applicable) was in force at the moment the female estate terminated.

**Rule** (1018.0, sim 0.869): Does a limited life interest created under Aliyasantana law become an absolute or transferable interest upon the holder's death when the Hindu Succession Act governs succession?
`IF aliyasantana_life_interest_limited and joint_status_severed_before_death and hsa_governs_succession and no_statutory_enlargement_applies THEN life_interest_ends_at_death_and_is_not_bequeathable`

**Application**
```
IF aliyasantana_life_interest_limited and joint_status_severed_before_death and hsa_governs_succession and no_statutory_enlargement_applies
  aliyasantana_life_interest_limited = unknown
  joint_status_severed_before_death = unknown
  hsa_governs_succession = unknown
  no_statutory_enlargement_applies = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The holder possesses a life interest in property that is limited by the Aliyasantana custom (e.g., nissanthathi or santhathi) and does not constitute an absolute ownership.; The joint or undivided status of the family property was severed (partitioned) before the death of the interest holder, so the holder owned a separate, limited interest at death.; The Hindu Succession Act (or its equivalent succession‑reform legislation) is the applicable law for determining succession of the property at the time of the holder's death.; There is no provision in the Hindu Succession Act or any other statute that enlarges or converts the male (or general) limited life interest into an absolute or transferable estate.

**Court's actual conclusion:** The intestate-succession provision applied because the owner died intestate; the inability to make a valid will did not exclude its application.

---
### Issue
A deed creating a charitable endowment that permits benefits without religious, caste, or creed restrictions creates a secular public charitable trust rather than a wakf.

**Rule** (698.0, sim 0.881): Does the presence of substantial family or secular benefits prevent a trust from qualifying for a statutory exemption or being treated as a public charitable/religious trust?
`IF claim_under_retention_exemption and charitable_or_religious_purposes_present and continuing_substantial_family_or_secular_purposes and family_or_secular_purposes_not_inoperative THEN property_does_not_qualify_for_exclusive_purpose_exemption`

**Application**
```
IF claim_under_retention_exemption and charitable_or_religious_purposes_present and continuing_substantial_family_or_secular_purposes and family_or_secular_purposes_not_inoperative
  claim_under_retention_exemption = unknown
  charitable_or_religious_purposes_present = True
  continuing_substantial_family_or_secular_purposes = unknown
  family_or_secular_purposes_not_inoperative = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The property or trust is claimed to be exempt under a statutory provision that grants exemption only when the holding is exclusively for charitable or religious purposes.; The trust or property also provides ongoing, substantial benefits to the settlor’s family or to secular (non‑charitable) purposes.; The family or secular benefits have not been exhausted, terminated, or rendered ineffective at the time of the claim.

**Rule** (57.0/2, sim 0.871): Does a tax or contribution used solely for the secular administration of religious trusts and institutions violate Article 27's prohibition on appropriating tax proceeds for the promotion or maintenance of a particular religion?
`IF challenge_to_fund_for_secular_administration_of_religious_institutions and fund_is_for_secular_administration_of_religious_institutions and proceeds_do_not_promote_or_maintain_a_particular_religion THEN article_27_prohibition_not_triggered`

**Application**
```
IF challenge_to_fund_for_secular_administration_of_religious_institutions and fund_is_for_secular_administration_of_religious_institutions and proceeds_do_not_promote_or_maintain_a_particular_religion
  challenge_to_fund_for_secular_administration_of_religious_institutions = unknown
  fund_is_for_secular_administration_of_religious_institutions = unknown
  proceeds_do_not_promote_or_maintain_a_particular_religion = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (54.0, sim 0.865): When does a temple or religious endowment qualify as a public temple/public trust under Indian law?
`IF (evidence_shows_public_worship_as_of_right) and (dedication_to_public_or_section_shown or public_funds_or_endowments_present or official_records_indicate_public_status or presumption_of_public_trust_applies) THEN temple_is_public`

**Application**
```
IF evidence_shows_public_worship_as_of_right and (dedication_to_public_or_section_shown or public_funds_or_endowments_present or official_records_indicate_public_status or presumption_of_public_trust_applies)
  evidence_shows_public_worship_as_of_right = unknown
  dedication_to_public_or_section_shown = True
  public_funds_or_endowments_present = unknown
  official_records_indicate_public_status = unknown
  presumption_of_public_trust_applies = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The facts demonstrate that members of the public (or a section of the public) were able to worship at the place without restriction, exclusion or interference, i.e., worship was as of right.

**Court's actual conclusion:** The deed created a secular, comprehensive public charitable trust, not a wakf.

---
### Issue
The rules preserving agricultural tenancy devolution and preventing fragmentation do not justify denying a female heir succession where male heirs may inherit or divide the land.

**Rule** (M22, sim 0.892): In land‑ceiling or agricultural‑holding proceedings, when must land held by a member of the statutory family/unit (including spouses, minor children, adult sons, or a transferee) be aggregated into the family’s/ unit’s holding for the purpose of determining the ceiling, and what exceptions prevent such aggregation?
`IF (land_ceiling_proceeding and member_of_statutory_family and land_held_by_member) and not (transfer_pre_cutoff and transfer_excluded_by_statute) and not (transfer_post_cutoff and qualifying_protected_transfer) THEN land_included_in_family_holding_for_ceiling`

**Application**
```
IF (land_ceiling_proceeding and member_of_statutory_family and land_held_by_member) and not (transfer_pre_cutoff and transfer_excluded_by_statute) and not (transfer_post_cutoff and qualifying_protected_transfer)
  land_ceiling_proceeding = unknown
  member_of_statutory_family = unknown
  land_held_by_member = unknown
  transfer_pre_cutoff = unknown
  transfer_excluded_by_statute = unknown
  transfer_post_cutoff = unknown
  qualifying_protected_transfer = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is being conducted under a land‑ceiling, agricultural‑holding or similar statutory scheme to determine the permissible area of land for a family or unit.; The person who holds the land is a member of the family or unit defined by the relevant statute (e.g., spouse, minor child, adult son, or any other person falling within the statutory definition of family/person).; The land in question is owned, possessed or otherwise held by that family member, whether as separate property, by purchase, gift, inheritance, or under a contract of sale.

**Rule** (683.0, sim 0.884): Does a statutory scheme that grants an additional land allowance to adult sons, while excluding adult daughters, constitute unconstitutional sex discrimination under Articles 14 and 15 when no woman's property is taken and no property right is conferred on the son?
`IF sex_discrimination_challenge_under_article_14_or_15 and adult_son_based_allowance and adult_daughters_excluded_from_benefit and not property_taken_from_women and not property_conferred_on_sons THEN challenge_fails`

**Application**
```
IF sex_discrimination_challenge_under_article_14_or_15 and adult_son_based_allowance and adult_daughters_excluded_from_benefit and not property_taken_from_women and not property_conferred_on_sons
  sex_discrimination_challenge_under_article_14_or_15 = unknown
  adult_son_based_allowance = False
  adult_daughters_excluded_from_benefit = False
  property_taken_from_women = unknown
  property_conferred_on_sons = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (23.0, sim 0.878): Does a State action concerning land acquisition that treats similarly situated landowners differently without a rational basis violate the equality guarantee under Article 14 of the Constitution?
`IF state_action_in_land_acquisition and similarly_situated_landowners_receive_different_treatment and no_rational_basis_for_distinction THEN state_action_violates_equality_under_article_14`

**Application**
```
IF state_action_in_land_acquisition and similarly_situated_landowners_receive_different_treatment and no_rational_basis_for_distinction
  state_action_in_land_acquisition = unknown
  similarly_situated_landowners_receive_different_treatment = unknown
  no_rational_basis_for_distinction = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The State has taken an action that affects land – such as acquisition, compensation, withdrawal, release, exemption, or imposition of a ceiling – under any statute or scheme.; Two or more landowners who are alike with respect to the relevant criteria (e.g., type of land, use, valuation, ownership status) are subjected to different legal consequences (e.g., acquisition, compensation amount, solatium, withdrawal, exemption, ceiling) by the same State action.; The State provides no intelligible differentia that is reasonably related to the purpose of the law or scheme governing the action.

**Court's actual conclusion:** The Court held that the preservation of tenancy rules and prevention of fragmentation do not, by themselves, prevent a daughter from inheriting agricultural land where male heirs may obtain separate shares; it also held that the Hindu Succession Act's general succession provisions extend to agricultural land, subject to the statutory exception for specified laws.

---
### Issue
A recital that vacant possession was given does not necessarily establish that a property was physically vacant, and evidence may explain what possession the recital conveyed.

**Rule** (2.10, sim 0.883): Do entries in revenue, mutation, settlement, patta or municipal tax records by themselves confer or establish title to immovable property?
`IF (claim_to_title_based_on_revenue_entry) and (revenue_entry_type_mutation or revenue_entry_type_patta or revenue_entry_type_settlement or revenue_entry_type_municipal_tax) THEN entry_does_not_establish_title`

**Application**
```
IF claim_to_title_based_on_revenue_entry and (revenue_entry_type_mutation or revenue_entry_type_patta or revenue_entry_type_settlement or revenue_entry_type_municipal_tax)
  claim_to_title_based_on_revenue_entry = unknown
  revenue_entry_type_mutation = unknown
  revenue_entry_type_patta = unknown
  revenue_entry_type_settlement = unknown
  revenue_entry_type_municipal_tax = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant seeks to prove ownership of the land primarily on the basis of an entry in a revenue, mutation, settlement, patta or municipal tax record.

**Rule** (14.1, sim 0.875): Does the mere use of rented premises by another person or entity, without the tenant transferring legal possession or exclusive possession, constitute subletting/parting with possession for the purpose of an eviction ground?
`IF eviction_claim_for_subletting and tenant_retains_legal_possession and not other_entity_has_exclusive_possession THEN subletting_ground_not_established`

**Application**
```
IF eviction_claim_for_subletting and tenant_retains_legal_possession and not other_entity_has_exclusive_possession
  eviction_claim_for_subletting = unknown
  tenant_retains_legal_possession = False
  other_entity_has_exclusive_possession = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (85.0, sim 0.874): Does mere admission, identification, or permission to tender a document (or its signature) automatically prove the document's existence, authenticity, execution, or the truth of its contents?
`IF (additional_documents_received_for_consideration or document_admitted or secondary_evidence_offered or party_identifies_signature_on_disputed_document or no_replication_filed or the_opposing_party_does_not_produce_rebuttal_evidence) THEN document_contents_authenticity_or_execution_must_be_proved`

**Application**
```
IF additional_documents_received_for_consideration or document_admitted or secondary_evidence_offered or party_identifies_signature_on_disputed_document or no_replication_filed or the_opposing_party_does_not_produce_rebuttal_evidence
  additional_documents_received_for_consideration = unknown
  document_admitted = unknown
  secondary_evidence_offered = unknown
  party_identifies_signature_on_disputed_document = unknown
  no_replication_filed = unknown
  the_opposing_party_does_not_produce_rebuttal_evidence = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An order under Order XLI Rule 27 of the CPC allowed the party to tender extra documents for the court's consideration.; A document (or a copy of it) was formally admitted into evidence, e.g., by a party acknowledging its signature.; The party was permitted to lead secondary evidence, such as a copy, of a document.; During examination, a party positively identified a signature on a disputed document as his/her own.; In a civil suit, the party who could have filed a replication under Order VI Rule 1 of the CPC did not do so.

**Court's actual conclusion:** The recital could refer to transfer of the legal right to possession rather than actual physical possession, and oral evidence was admissible to explain it.

---
### Issue
A person in settled possession who is dispossessed otherwise than in due course of law may sue to recover possession notwithstanding the title asserted against that person.

**Rule** (1048.0, sim 0.948): Can a person who is in possession of immovable property sue to protect or recover that possession when their rights are infringed or they are dispossessed without due process, irrespective of whether title by adverse possession is perfected?
`IF claimant_was_in_possession and claimant_rights_infringed THEN claimant_may_sue_to_protect_or_restore_possession`

**Application**
```
IF claimant_was_in_possession and claimant_rights_infringed
  claimant_was_in_possession = unknown
  claimant_rights_infringed = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant was physically occupying the immovable property at the relevant time.; The claimant's right to continue possession was violated, either by unlawful dispossession, forcible ouster, or any other act without due legal process.

**Rule** (M25, sim 0.927): When can a plaintiff obtain possession or an injunction based on (prior) possession without proving a documentary title, and what must the defendant show to defeat such a claim?
`IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and (defendant_fails_to_establish_better_title) and (claim_not_time_barred) THEN relief_in_possession_claim_granted`

**Application**
```
IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and defendant_fails_to_establish_better_title and claim_not_time_barred
  plaintiff_seeks_possession_or_injunction = True
  plaintiff_established_possession = False
  defendant_fails_to_establish_better_title = unknown
  claim_not_time_barred = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (14.3, sim 0.925): Can a person who is in actual or settled possession be dispossessed by force without a court order or other legally authorised process?
`IF person_in_possession and dispossession_attempted_by_force and not due_process_followed THEN forcible_dispossession_is_unlawful`

**Application**
```
IF person_in_possession and dispossession_attempted_by_force and not due_process_followed
  person_in_possession = True
  dispossession_attempted_by_force = unknown
  due_process_followed = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The alleged dispossession was carried out by self‑help, physical entry, intimidation, or any extra‑judicial means rather than by a court decree or statutory authority.; A valid court decree, statutory order or other legally prescribed procedure authorising eviction or recovery of possession was obtained before the dispossession took place.

**Court's actual conclusion:** A claimant who proves settled possession and dispossession otherwise than in due course of law may seek recovery of possession; whether the plaintiffs were forcibly dispossessed was left for the trial court to decide.

---
### Issue
Acquisition for a company need not proceed under the statutory provisions governing company acquisitions when the State contributes toward the acquisition cost.

**Rule** (2.2, sim 0.900): Does the omission of details that are not expressly mandated by the Land Acquisition statutes (such as the executing instrumentality, a development scheme, land type, urgency statement, individual notice, or prescribed form) invalidate a land acquisition notification or proceeding when the statutory minimum notice requirements are satisfied?
`IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute THEN proceeding_valid_despite_omission`

**Application**
```
IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute
  land_acquisition_proceeding = unknown
  statutory_minimum_notice_given = unknown
  omitted_detail_not_required_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding that seeks to acquire land under any provision of the Land Acquisition Act, a state urban‑improvement law, a housing‑board law, or a similar statutory scheme.; The authority has published the acquisition notice in the Official Gazette (or equivalent official publication) and has displayed public notice of the substance of the acquisition at a convenient place in the locality, as required by Section 4(1) of the Land Acquisition Act or the equivalent provision in the applicable statute.; Any of the following particulars is omitted from the notice or from the proceeding, and the relevant statute does not expressly make that particularity mandatory: (a) the instrumentality (government department or company) that will execute the public purpose; (b) a detailed development or use scheme prepared before the notice; (c) a description of whether the land is arable, waste or non‑arable; (d) an explicit statement of the existence or nature of urgency; (e) individual personal notice to each interested person when a public notice suffices; (f) compliance with a prescribed form (e.g., Form 15 award, contract format) when the substantive requirements of the award or agreement are met.

**Rule** (2.5, sim 0.884): When an acquisition covers a large area comprising many plots owned by different persons, is a public purpose described in general terms (e.g., planned development, industrial/residential or housing scheme) sufficiently specific to satisfy the public‑purpose requirement?
`IF acquisition_covers_large_area and purpose_described_in_general_terms and purpose_is_public_purpose THEN stated_purpose_is_sufficiently_specific`

**Application**
```
IF acquisition_covers_large_area and purpose_described_in_general_terms and purpose_is_public_purpose
  acquisition_covers_large_area = unknown
  purpose_described_in_general_terms = unknown
  purpose_is_public_purpose = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land to be acquired consists of a sizable contiguous or defined area that includes multiple plots owned by different owners.; The acquisition notice or notification states the purpose using broad categories such as planned development, industrial and residential development, housing scheme, or an interim development plan, without detailing the exact use of each individual plot.; The stated purpose falls within the definition of a public purpose under the Land Acquisition Act (e.g., planned development, provision of housing, industrial or commercial infrastructure, prevention of unplanned growth).

**Rule** (2.11, sim 0.876): Do the procedural time limits and lapse provisions of the general Land Acquisition Act apply to acquisitions governed by a self‑contained special statute that provides its own acquisition scheme?
`IF acquisition_under_self_contained_special_statute and statute_has_its_own_acquisition_scheme and not statute_adopts_general_time_limits THEN general_acquisition_time_limits_not_applicable`

**Application**
```
IF acquisition_under_self_contained_special_statute and statute_has_its_own_acquisition_scheme and not statute_adopts_general_time_limits
  acquisition_under_self_contained_special_statute = unknown
  statute_has_its_own_acquisition_scheme = unknown
  statute_adopts_general_time_limits = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The acquisition is conducted under a statute that is a special, self‑contained code (e.g., a development‑authority act, industrial‑areas development act, town‑improvement act) rather than the general Land Acquisition Act.; The special statute prescribes its own procedures for notification, declaration, award (if any), vesting and the consequences of default or lapse.; The special statute expressly incorporates or adopts the procedural time limits (such as award deadline, declaration deadline, or lapse provisions) of the general Land Acquisition Act or its later amendments.

**Court's actual conclusion:** It was not necessary to conduct the acquisition under Part VII of the Act.

---
### Issue
A claimant seeking beneficial ownership of property purchased in another person's name bears the initial burden of displacing the ostensible owner's title.

**Rule** (15.4, sim 0.916): When a party alleges a defect (e.g., undue influence, fraud, benami ownership, forgery, false consideration, lack of capacity) in a will, deed, or other instrument, who bears the burden of proving that defect?
`IF proceeding_involves_document_or_transaction and challenger_alleges_defect THEN challenger_bears_burden_of_proof`

**Application**
```
IF proceeding_involves_document_or_transaction and challenger_alleges_defect
  proceeding_involves_document_or_transaction = True
  challenger_alleges_defect = True
=> condition True; THEN challenger_bears_burden_of_proof
```
**Conclusion:** challenger_bears_burden_of_proof
Would change if: proceeding_involves_document_or_transaction; challenger_alleges_defect

**Rule** (M15, sim 0.914): In a civil suit seeking possession, title, or declaratory relief, does the claimant bear the burden of proving their own title/possession even if the opponent fails to prove a competing claim?
`IF civil_suit_for_possession_or_title and claimant_seeks_relief and not claimant_proves_own_title_or_possession THEN relief_denied_even_if_opponent_fails_to_prove_title`

**Application**
```
IF civil_suit_for_possession_or_title and claimant_seeks_relief and not claimant_proves_own_title_or_possession
  civil_suit_for_possession_or_title = True
  claimant_seeks_relief = True
  claimant_proves_own_title_or_possession = False
=> condition True; THEN relief_denied_even_if_opponent_fails_to_prove_title
```
**Conclusion:** relief_denied_even_if_opponent_fails_to_prove_title
Would change if: civil_suit_for_possession_or_title; claimant_seeks_relief; claimant_proves_own_title_or_possession

**Rule** (183.0, sim 0.884): When purchase money for a property is supplied by a person other than the one in whose name the property is transferred, does the beneficial ownership vest in the contributor or the named transferee?
`IF benami_ownership_dispute and purchase_money_supplied_by_someone_other_than_named_claimant and claimant_did_not_contribute_to_purchase and not evidence_shows_contributor_intended_to_benefit_claimant THEN beneficial_ownership_remains_with_purchase_money_contributor`

**Application**
```
IF benami_ownership_dispute and purchase_money_supplied_by_someone_other_than_named_claimant and claimant_did_not_contribute_to_purchase and not evidence_shows_contributor_intended_to_benefit_claimant
  benami_ownership_dispute = True
  purchase_money_supplied_by_someone_other_than_named_claimant = unknown
  claimant_did_not_contribute_to_purchase = unknown
  evidence_shows_contributor_intended_to_benefit_claimant = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The consideration for the purchase was paid by a person who is not the claimant whose name appears on the title.; The claimant did not provide any part of the purchase price, either directly or through proven sources.

**Court's actual conclusion:** The claimant did not prove that the properties were held benami or that he was their beneficial owner; the ostensible owner's title stood.

---
### Issue
Interim directions in a liquidation proceeding should not dispossess a claimant or recast the claimant’s possession before the claimant’s asserted tenancy rights have been adjudicated when those rights have prima facie support.

**Rule** (M25, sim 0.897): When can a plaintiff obtain possession or an injunction based on (prior) possession without proving a documentary title, and what must the defendant show to defeat such a claim?
`IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and (defendant_fails_to_establish_better_title) and (claim_not_time_barred) THEN relief_in_possession_claim_granted`

**Application**
```
IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and defendant_fails_to_establish_better_title and claim_not_time_barred
  plaintiff_seeks_possession_or_injunction = True
  plaintiff_established_possession = True
  defendant_fails_to_establish_better_title = unknown
  claim_not_time_barred = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The defendant has not proved a subsisting, superior title or any other legal right that would outweigh the plaintiff's possession.; The plaintiff’s claim is within the limitation period applicable to a possession suit or injunction (e.g., the 12‑year period under the Limitation Act for prior‑possession suits).

**Rule** (3.7, sim 0.893): When must a tenant be granted leave to contest an eviction or special recovery application?
`IF (eviction_or_special_recovery_proceeding) and tenant_affidavit_discloses_material_facts_defeating_landlord_claim THEN leave_to_contest_granted`

**Application**
```
IF eviction_or_special_recovery_proceeding and tenant_affidavit_discloses_material_facts_defeating_landlord_claim
  eviction_or_special_recovery_proceeding = unknown
  tenant_affidavit_discloses_material_facts_defeating_landlord_claim = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is an application for possession of premises under a landlord‑tenant statute (e.g., a summary eviction, a special recovery under Section 25B, or a bona‑fide‑requirement petition).

**Rule** (14.7, sim 0.892): May a non‑party who claims an independent right to property resist delivery of possession in an execution proceeding and have that claim adjudicated before any dispossession?
`IF execution_proceeding and third_party_claims_independent_right and third_party_resists_delivery THEN objection_adjudicated_before_dispossession`

**Application**
```
IF execution_proceeding and third_party_claims_independent_right and third_party_resists_delivery
  execution_proceeding = unknown
  third_party_claims_independent_right = unknown
  third_party_resists_delivery = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An execution proceeding is underway to deliver possession of property under a decree.; A person who is not a party to the decree claims an independent right, title, or interest in the property.; The third party actively resists or obstructs the delivery of possession in the execution proceeding.

**Court's actual conclusion:** The directions dispossessing the claimant and changing the character of her possession were not warranted at the interlocutory stage. The Court substituted an interim arrangement under which she could remain pending the suit, subject to furnishing security; if she failed to do so, the challenged directions would revive. The merits of the suit remained undecided.

---
### Issue
Special leave should be refused where the challenged interlocutory order arose from repeated and unrepentant abuse of court process through sham litigation.

**Rule** (79.0, sim 0.889): When may a court impose costs on a litigant for abusing the judicial process to delay, obstruct, or gain an unfair advantage?
`IF court_proceeding and litigant_engages_in_abusive_process and abuse_causes_delay_or_unfair_advantage THEN costs_imposed_for_abuse_of_process`

**Application**
```
IF court_proceeding and litigant_engages_in_abusive_process and abuse_causes_delay_or_unfair_advantage
  court_proceeding = True
  litigant_engages_in_abusive_process = True
  abuse_causes_delay_or_unfair_advantage = True
=> condition True; THEN costs_imposed_for_abuse_of_process
```
**Conclusion:** costs_imposed_for_abuse_of_process
Would change if: court_proceeding; litigant_engages_in_abusive_process; abuse_causes_delay_or_unfair_advantage

**Rule** (181.0, sim 0.871): Is a party who seeks equitable relief denied that relief when the party has not come to court with clean hands (e.g., by making false allegations, pursuing inconsistent pleadings, or participating in a fraudulent transaction)?
`IF equitable_relief_claim and claimant_lacks_clean_hands THEN equitable_relief_denied`

**Application**
```
IF equitable_relief_claim and claimant_lacks_clean_hands
  equitable_relief_claim = True
  claimant_lacks_clean_hands = True
=> condition True; THEN equitable_relief_denied
```
**Conclusion:** equitable_relief_denied
Would change if: equitable_relief_claim; claimant_lacks_clean_hands

**Rule** (17.0, sim 0.870): When may a higher court lawfully interfere with a lower court's discretionary decision?
`IF lower_court_exercised_discretion and not (discretion_based_on_wrong_principle or discretion_erroneous_law or discretion_arbitrary or discretion_capricious or discretion_perverse or relevant_matters_not_considered or jurisdictional_error) THEN higher_court_interference_is_unjustified`

**Application**
```
IF lower_court_exercised_discretion and not (discretion_based_on_wrong_principle or discretion_erroneous_law or discretion_arbitrary or discretion_capricious or discretion_perverse or relevant_matters_not_considered or jurisdictional_error)
  lower_court_exercised_discretion = True
  discretion_based_on_wrong_principle = unknown
  discretion_erroneous_law = unknown
  discretion_arbitrary = unknown
  discretion_capricious = unknown
  discretion_perverse = unknown
  relevant_matters_not_considered = unknown
  jurisdictional_error = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The discretionary decision was founded on an incorrect legal principle or a principle that the law does not permit.; The decision involved a clear error of law (misinterpretation or misapplication of a statutory provision or binding precedent).; The decision was made without a rational basis, showing arbitrariness.; The decision was made in a whimsical or unpredictable manner, lacking consistency with the facts or law.; The decision was contrary to logic or to the purpose of the relevant legal provision, effectively defeating its object.; The lower court failed to take into account material facts, evidence, or legal considerations that it was required to consider.; The lower court acted beyond its jurisdiction, lacked jurisdiction, or committed a material procedural error that affected the exercise of its jurisdiction.

**Court's actual conclusion:** The special leave petition was dismissed.

---
### Issue
A lease of a building and land is not divisible into separate leases when its terms and the property do not identify a distinct, separately demised area of land.

**Rule** (154.0, sim 0.891): Does a rent‑control or rent‑restriction statute apply to a lease of vacant land when the lease does not establish that the land is let principally for one of the purposes enumerated in the statute?
`IF lease_of_vacant_land and lease_not_principally_for_specified_purpose THEN rent_control_provisions_do_not_apply`

**Application**
```
IF lease_of_vacant_land and lease_not_principally_for_specified_purpose
  lease_of_vacant_land = False
  lease_not_principally_for_specified_purpose = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: lease_of_vacant_land

**Rule** (322.0, sim 0.888): Is a land acquisition proceeding invalid when the notice or agreement fails to describe with sufficient specificity the purpose or the exact portion of land to be acquired, thereby preventing owners from identifying the land or making effective objections?
`IF acquisition_proceeding and description_insufficient_to_identify_acquired_portion THEN acquisition_is_invalid`

**Application**
```
IF acquisition_proceeding and description_insufficient_to_identify_acquired_portion
  acquisition_proceeding = unknown
  description_insufficient_to_identify_acquired_portion = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The government has initiated a land acquisition process under a statutory scheme (e.g., Land Acquisition Act, National Highways Act).; The acquisition notice, agreement, or related document either (a) states a vague or indefinite public purpose, or (b) identifies only an unspecified part of a parcel without a linked plan or clear demarcation, such that the affected owner cannot determine which land is to be taken.

**Rule** (29.4, sim 0.881): Can an unregistered lease instrument that is required to be registered under the Registration Act be used as evidence to prove the lease or to enforce lease rights?
`IF lease_document_unregistered and lease_requires_registration THEN lease_document_cannot_prove_lease`

**Application**
```
IF lease_document_unregistered and lease_requires_registration
  lease_document_unregistered = unknown
  lease_requires_registration = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The lease instrument (deed, memorandum, or other document) has not been registered under the Registration Act.; The lease is for a term exceeding one year, is from year to year, or reserves yearly rent, thereby falling within the categories that mandatorily require registration under Section 17 of the Registration Act.

**Court's actual conclusion:** The deed created one indivisible composite lease of the building and its appurtenant land, not two separate leases.

---
### Issue
A supervisory court may not reappreciate evidence to overturn concurrent lower-court findings on a pure question of fact.

**Rule** (M0, sim 0.941): Can a High Court exercising second‑appellate or statutory revisional jurisdiction overturn concurrent factual findings of lower courts when those findings are supported by the record, not perverse, and no substantial question of law is raised?
`IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law THEN high_court_may_not_interfere_with_concurrent_findings`

**Application**
```
IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law
  second_appeal = unknown
  revisional_jurisdiction = True
  concurrent_factual_findings = True
  findings_supported_by_evidence = unknown
  findings_not_perverse = True
  no_substantial_question_of_law = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The concurrent factual findings are backed by material evidence in the record and are not based on speculation or lack of proof.; No substantial question of law, as defined by Section 100 CPC, is raised that warrants the High Court’s intervention.

**Rule** (0.14, sim 0.899): When may a higher court set aside a lower court's factual finding?
`IF higher_court_reverses_finding and lower_court_factual_finding and (not higher_court_conducts_detailed_evidence_assessment or not higher_court_provides_cogent_reasons) and not substantial_question_of_law_present and not perverse_or_unsupported_finding_shown THEN reversal_is_unsustainable`

**Application**
```
IF higher_court_reverses_finding and lower_court_factual_finding and (not higher_court_conducts_detailed_evidence_assessment or not higher_court_provides_cogent_reasons) and not substantial_question_of_law_present and not perverse_or_unsupported_finding_shown
  higher_court_reverses_finding = True
  lower_court_factual_finding = True
  higher_court_conducts_detailed_evidence_assessment = True
  higher_court_provides_cogent_reasons = unknown
  substantial_question_of_law_present = unknown
  perverse_or_unsupported_finding_shown = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The higher court explains, with clear reasoning, why it departs from the lower court's factual finding.; The appeal raises a substantial question of law that justifies a re‑examination of the factual finding.; The higher court demonstrates that the lower court's factual finding is perverse or is not supported by material evidence in the record.

**Rule** (17.0, sim 0.897): When may a higher court lawfully interfere with a lower court's discretionary decision?
`IF lower_court_exercised_discretion and not (discretion_based_on_wrong_principle or discretion_erroneous_law or discretion_arbitrary or discretion_capricious or discretion_perverse or relevant_matters_not_considered or jurisdictional_error) THEN higher_court_interference_is_unjustified`

**Application**
```
IF lower_court_exercised_discretion and not (discretion_based_on_wrong_principle or discretion_erroneous_law or discretion_arbitrary or discretion_capricious or discretion_perverse or relevant_matters_not_considered or jurisdictional_error)
  lower_court_exercised_discretion = False
  discretion_based_on_wrong_principle = False
  discretion_erroneous_law = False
  discretion_arbitrary = False
  discretion_capricious = False
  discretion_perverse = False
  relevant_matters_not_considered = unknown
  jurisdictional_error = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The High Court exceeded its supervisory jurisdiction by reappreciating the evidence and reversing the concurrent finding on the date of subletting; its order was set aside.

---
### Issue
Total failure to record prior narcotics information and communicate it to a superior officer invalidates the prosecution when no adequately explained delayed compliance occurs.

**Rule** (9.7, sim 0.874): Can a criminal conviction be sustained when the prosecution evidence is unreliable, contradictory, incomplete, or fails to establish the essential elements of the offence?
`IF criminal_appeal_or_prosecution and (essential_prosecution_elements_unproved or prosecution_evidence_unreliable or unexplained_fir_transmission_delay or charge_not_framed or evidence_lacks_key_elements_of_offence or material_witness_contradictions or investigative_gaps_or_inadequate_corrob or recovered_items_lacked_identifying_features or confession_not_voluntary or weapon_location_not_exclusively_known) THEN conviction_not_sustained_and_acquittal`

**Application**
```
IF criminal_appeal_or_prosecution and (essential_prosecution_elements_unproved or prosecution_evidence_unreliable or unexplained_fir_transmission_delay or charge_not_framed or evidence_lacks_key_elements_of_offence or material_witness_contradictions or investigative_gaps_or_inadequate_corrob or recovered_items_lacked_identifying_features or confession_not_voluntary or weapon_location_not_exclusively_known)
  criminal_appeal_or_prosecution = unknown
  essential_prosecution_elements_unproved = unknown
  prosecution_evidence_unreliable = unknown
  unexplained_fir_transmission_delay = unknown
  charge_not_framed = unknown
  evidence_lacks_key_elements_of_offence = unknown
  material_witness_contradictions = unknown
  investigative_gaps_or_inadequate_corrob = True
  recovered_items_lacked_identifying_features = unknown
  confession_not_voluntary = unknown
  weapon_location_not_exclusively_known = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter is a criminal appeal against a conviction, or a trial where a conviction is being sought.

**Rule** (7.12, sim 0.873): When can a court refuse to condone a substantial delay in filing an appeal or related application under Section 5 of the Limitation Act?
`IF (substantial_delay) and (applicant_had_prior_knowledge or applicant_negligent) and (explanation_implausible or explanation_false) THEN condonation_denied`

**Application**
```
IF substantial_delay and (applicant_had_prior_knowledge or applicant_negligent) and (explanation_implausible or explanation_false)
  substantial_delay = unknown
  applicant_had_prior_knowledge = unknown
  applicant_negligent = unknown
  explanation_implausible = unknown
  explanation_false = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The delay in filing the appeal, substitution, or other application exceeds a period that can be considered short or reasonable (generally more than several months to years).

**Rule** (M33, sim 0.860): Does a procedural irregularity in a criminal trial automatically invalidate the trial or conviction, or is the trial only vitiated when the irregularity causes material prejudice to the accused?
`IF (criminal_trial or criminal_appeal) and procedural_irregularity and no_material_prejudice_shown THEN trial_or_conviction_not_invalidated`

**Application**
```
IF (criminal_trial or criminal_appeal) and procedural_irregularity and no_material_prejudice_shown
  criminal_trial = unknown
  criminal_appeal = unknown
  procedural_irregularity = True
  no_material_prejudice_shown = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A criminal trial has been conducted and a conviction has been rendered.; An appeal has been filed against a conviction or the trial proceedings.

**Court's actual conclusion:** The requirements to record the information and communicate it to the superior officer were totally unmet. The later report and the claim that there was no prejudice did not cure the failure, so the prosecution case could not succeed.

---
### Issue
The constitutional allocation of agriculture and forests to separate legislative subjects does not make those subjects mutually exclusive for determining whether forest income falls within the definition of agricultural income.

**Rule** (758.0, sim 0.876): Does forest or waste land qualify as land held or let for agricultural purposes (or ancillary to agriculture) for the purpose of acquisition under Article 31A?
`IF acquisition_case_under_article_31A and forest_or_waste_land and not held_or_let_for_agricultural_or_ancillary_purposes THEN forest_or_waste_land_not_acquirable_as_agricultural_estate`

**Application**
```
IF acquisition_case_under_article_31A and forest_or_waste_land and not held_or_let_for_agricultural_or_ancillary_purposes
  acquisition_case_under_article_31A = unknown
  forest_or_waste_land = unknown
  held_or_let_for_agricultural_or_ancillary_purposes = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The case involves a land acquisition or constitutional challenge to acquisition that is governed by Article 31A of the Constitution.; The land in question is classified as forest land or waste land.; The forest or waste land is being held or let for agricultural cultivation or for purposes ancillary to agriculture (e.g., grazing, timber for agricultural use).

**Rule** (10.7, sim 0.870): Does a statute that defines a family unit and aggregates the land holdings of its members for the purpose of an agricultural land‑ceiling, as part of an agrarian‑reform scheme, enjoy constitutional protection from challenges under Articles 14, 19, 31 (or Article 31C) of the Indian Constitution?
`IF (constitutional_challenge_to_land_ceiling_or_agrarian_reform) and (law_defines_family_unit) and (law_aggregates_family_members_holdings_for_ceiling) and (measure_is_part_of_agrarian_reform_scheme) THEN law_is_protected_from_constitutional_challenge_under_articles_14_19_31_or_31C`

**Application**
```
IF constitutional_challenge_to_land_ceiling_or_agrarian_reform and law_defines_family_unit and law_aggregates_family_members_holdings_for_ceiling and measure_is_part_of_agrarian_reform_scheme
  constitutional_challenge_to_land_ceiling_or_agrarian_reform = unknown
  law_defines_family_unit = unknown
  law_aggregates_family_members_holdings_for_ceiling = unknown
  measure_is_part_of_agrarian_reform_scheme = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party has filed a petition alleging that the statute violates fundamental rights such as equality (Art.14), freedom of trade (Art.19(1)(f)) or property rights (Art.31).; The statute contains a definition of a ‘family’ (or ‘person’) that specifies which relatives – e.g., spouse, minor children, unmarried children, etc. – are to be treated as a single unit for the purpose of the ceiling.; The statute requires that the land owned individually by the members identified in the family definition be added together and treated as a single holding when determining whether the ceiling limit is exceeded.; The ceiling provision is enacted as a component of a broader agrarian‑reform programme that seeks to acquire, redistribute, or otherwise re‑allocate surplus agricultural land for the common‑good objectives of the State (e.g., distribution to landless tillers, protection of cultivators, village‑planning, etc.).

**Rule** (33.3, sim 0.869): When does a State law not become invalid for repugnancy with a Central law on a concurrent subject?
`IF state_law_exists and central_law_exists and dominant_purposes_are_distinct and overlap_is_incidental and laws_can_operate_without_irreconcilable_conflict THEN state_law_not_invalid_for_repugnancy`

**Application**
```
IF state_law_exists and central_law_exists and dominant_purposes_are_distinct and overlap_is_incidental and laws_can_operate_without_irreconcilable_conflict
  state_law_exists = unknown
  central_law_exists = True
  dominant_purposes_are_distinct = unknown
  overlap_is_incidental = unknown
  laws_can_operate_without_irreconcilable_conflict = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A law enacted by the State legislature that falls within a field listed in the State List or the Concurrent List.; The principal (pith‑and‑substance) purpose of the State law and the principal purpose of the Central law belong to different legislative fields and are not aimed at achieving the same substantive objective.; Any overlap between the two statutes is merely incidental to the dominant purpose of each law and does not constitute the main subject matter of either law.; The two statutes can be given effect simultaneously without creating an actual, irreconcilable conflict that makes compliance with both impossible.

**Court's actual conclusion:** The separate legislative entries for agriculture and forests do not exclude forestry income from the agricultural-income category when that income meets the statutory definition.

---
### Issue
A special family custom that modifies ordinary succession law must be proved by evidence confined to the custom pleaded and sufficient to establish that the custom was consistently followed and accepted as the governing rule.

**Rule** (294.0/0, sim 0.895): Does a proven family custom make a category of movable property impartible and therefore excluded from partition?
`IF partition_proceeding and movable_property_claimed_as_impartible and family_custom_proved THEN property_is_impartible`

**Application**
```
IF partition_proceeding and movable_property_claimed_as_impartible and family_custom_proved
  partition_proceeding = unknown
  movable_property_claimed_as_impartible = unknown
  family_custom_proved = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (98.0, sim 0.895): When a claimant seeks to displace natural succession by alleging an adoption, what evidential standards must be satisfied for the adoption to be legally established?
`IF adoption_claimed_to_displace_natural_succession and claimant_provides_consistent_and_probable_evidence and actual_giving_and_taking_proved and no_required_additional_ceremony_missing THEN adoption_established`

**Application**
```
IF adoption_claimed_to_displace_natural_succession and claimant_provides_consistent_and_probable_evidence and actual_giving_and_taking_proved and no_required_additional_ceremony_missing
  adoption_claimed_to_displace_natural_succession = False
  claimant_provides_consistent_and_probable_evidence = unknown
  actual_giving_and_taking_proved = unknown
  no_required_additional_ceremony_missing = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (100.0, sim 0.880): Does a daughter or sister (or her line) inherit non‑ancestral property ahead of collateral relatives under the applicable custom or, failing proof of such custom, under the parties' personal law?
`IF property_is_non_ancestral and female_claimant and (custom_proved_female_preference or (no_custom_proved and personal_law_gives_female_preference)) THEN female_preferred_to_collaterals`

**Application**
```
IF property_is_non_ancestral and female_claimant and (custom_proved_female_preference or (no_custom_proved and personal_law_gives_female_preference))
  property_is_non_ancestral = unknown
  female_claimant = unknown
  custom_proved_female_preference = False
  no_custom_proved = unknown
  personal_law_gives_female_preference = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The disputed property is classified as non‑ancestral (separate) property, not part of the ancestral holdings of the community or family.; The claimant is a daughter or a sister of the deceased, or the claimant is a son of such a sister (i.e., the female line of succession).; The party asserting a contrary custom (that excludes the female claimant) failed to prove that custom to the satisfaction of the court.; The personal law applicable to the parties (e.g., traditional Hindu law or the Hindu Law of Inheritance (Amendment) Act, 1929) provides that a daughter or sister inherits before collateral relatives in respect of non‑ancestral property.

**Court's actual conclusion:** The alleged custom was not established, and the claimants were not entitled to succeed on its basis.

---
### Issue
The property-disclosure and solvency/security requirements do not apply to a sale covering shops in multiple tehsils when the required assessment cannot be made through a single tehsildar.

**Rule** (32.0, sim 0.877): Does a statutory bar on civil suits relating to revenue or land transactions apply when the suit is based on grounds that fall outside the specific categories contemplated by the bar?
`IF civil_suit_challenges_revenue_or_land_transaction and statutory_bar_is_invoked and suit_ground_is_outside_prescribed_bar_category THEN civil_suit_is_not_barred_by_statutory_bar`

**Application**
```
IF civil_suit_challenges_revenue_or_land_transaction and statutory_bar_is_invoked and suit_ground_is_outside_prescribed_bar_category
  civil_suit_challenges_revenue_or_land_transaction = unknown
  statutory_bar_is_invoked = unknown
  suit_ground_is_outside_prescribed_bar_category = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The civil suit seeks relief (e.g., declaration, possession, recovery) concerning a revenue, land, or hereditary‑office transaction such as a sale, lease, or determination of property character.; The respondent relies on a specific statutory provision that bars civil court jurisdiction over suits concerning the type of transaction in question.; The ground on which the plaintiff relies is not one of the categories expressly covered by the statutory bar (e.g., it does not allege irregularity or mistake in publishing/conducting the sale, it does not allege a purchase certified by the court in the prescribed manner, it does not rely on the existence of a valid sale or title transfer, and it does not challenge a decision made within the authority’s jurisdiction).

**Rule** (4.6, sim 0.869): In a compulsory land acquisition, can the market value of a large tract be determined solely on the basis of sales of small plots without appropriate adjustments?
`IF land_acquisition_compensation_proceeding and acquired_land_is_large and valuation_relies_on_small_plot_sales and (no_comparable_large_area_sales or small_plot_sales_used_without_adjustments) THEN small_plot_sales_cannot_be_sole_basis_for_market_value`

**Application**
```
IF land_acquisition_compensation_proceeding and acquired_land_is_large and valuation_relies_on_small_plot_sales and (no_comparable_large_area_sales or small_plot_sales_used_without_adjustments)
  land_acquisition_compensation_proceeding = unknown
  acquired_land_is_large = unknown
  valuation_relies_on_small_plot_sales = unknown
  no_comparable_large_area_sales = unknown
  small_plot_sales_used_without_adjustments = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is seeking compensation under the Land Acquisition Act (or its successor statutes) for land that has been compulsorily acquired.; The land that has been acquired is a tract of considerable size (e.g., several acres, hectares, or thousands of square yards) as opposed to a single residential or retail plot.; The valuation of the acquired land is based, wholly or primarily, on sale deeds or price data of plots that are materially smaller than the acquired tract.

**Rule** (4.0, sim 0.862): In a land‑acquisition compensation proceeding, when can evidence such as sale agreements, registers, prior awards or post‑notice sales be relied upon to determine market value?
`IF land_acquisition_compensation_proceeding and evidence_used_for_market_value_is_unacceptable THEN valuation_based_on_unacceptable_evidence_is_invalid`

**Application**
```
IF land_acquisition_compensation_proceeding and evidence_used_for_market_value_is_unacceptable
  land_acquisition_compensation_proceeding = unknown
  evidence_used_for_market_value_is_unacceptable = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is for fixing compensation for land acquired under the Land Acquisition Act or a similar statutory scheme.; The evidence offered to fix market value (e.g., sale agreements, sale deeds, valuation registers, prior awards, post‑notice sales, newspaper price reports) is not proved to be genuine, is not comparable in location/quality/size, is not contemporaneous with the acquisition date, or lacks any statutory basis for being treated as a market‑value schedule.

**Court's actual conclusion:** The property-statement requirement and the related solvency and security-assessment requirements did not apply to this sale, so the purchaser was not required to comply with them.

---
### Issue
A claimant who did not appear before the land acquisition officer and put forward a specific compensation amount is not entitled to compensation above the officer’s award.

**Rule** (45.0, sim 0.918): Does acceptance of a land‑acquisition compensation award without protest (or by a written consent agreement that excludes further claims) preclude a later application for a reference or any claim for additional statutory benefits or enhancement?
`IF (compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)) THEN cannot_seek_reference_or_claim_additional_benefits`

**Application**
```
IF compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)
  compensation_award_accepted_without_protest = unknown
  consent_award_accepted = unknown
  agreement_excludes_further_claims = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The interested person received the compensation award and accepted it, and there is evidence that the acceptance was made without any protest, objection, or reservation at the time of receipt.

**Rule** (606.0, sim 0.905): Can a person who has not made a statutory application for a reference under the Land Acquisition Act join a reference proceeding to claim higher compensation or apportionment?
`IF land_acquisition_reference_proceeding and person_not_made_statutory_reference_application THEN person_cannot_claim_compensation_or_apportionment_via_reference`

**Application**
```
IF land_acquisition_reference_proceeding and person_not_made_statutory_reference_application
  land_acquisition_reference_proceeding = unknown
  person_not_made_statutory_reference_application = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A reference proceeding under the Land Acquisition Act has been initiated by the acquiring authority.; The person seeking relief has not filed an application for a reference with the land‑acquisition authority as required by the Act.

**Rule** (4.8, sim 0.901): In a land‑acquisition compensation appeal, when must the court leave the existing compensation award unchanged?
`IF land_acquisition_compensation_appeal and lands_materially_similar_to_comparables and no_material_difference_evidence and no_sufficient_basis_to_alter_award THEN existing_compensation_award_remains_unchanged`

**Application**
```
IF land_acquisition_compensation_appeal and lands_materially_similar_to_comparables and no_material_difference_evidence and no_sufficient_basis_to_alter_award
  land_acquisition_compensation_appeal = True
  lands_materially_similar_to_comparables = unknown
  no_material_difference_evidence = unknown
  no_sufficient_basis_to_alter_award = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land(s) whose compensation is under dispute are of the same nature, quality, and potential as other land(s) for which a compensation rate or award has already been fixed.; The appellant has not produced evidence showing a material difference in factors such as location, topography, development potential, or any other attribute that would affect market value.; There is no statutory, evidentiary, or factual justification presented that would warrant increasing or decreasing the already‑determined compensation.

**Court's actual conclusion:** In those appeals, the claimants would not have been entitled to compensation higher than the amount awarded by the Land Acquisition Officer.

---
### Issue
The rule governing transfers during pending litigation applies to Muslim parties when no contrary rule of Muslim law governing such transfers is established.

**Rule** (18.2, sim 0.878): When a transfer of immovable property is made during pending litigation concerning that property, does the transfer remain effective and, if so, is it subject to the outcome of the litigation?
`IF property_litigation_pending and transfer_during_litigation and transferor_is_party_to_litigation THEN transferee_title_subject_to_litigation_outcome`

**Application**
```
IF property_litigation_pending and transfer_during_litigation and transferor_is_party_to_litigation
  property_litigation_pending = unknown
  transfer_during_litigation = unknown
  transferor_is_party_to_litigation = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A suit, appeal, or other proceeding that directly concerns the ownership or rights in the immovable property is pending at the time of the transfer.; The conveyance, lease, sale or any other dealing with the property is executed while the above litigation is still pending.; The person who effects the transfer is a party (or has been impleaded) in the pending litigation concerning the property.

**Rule** (18.7, sim 0.863): Does a transfer or assignment of an interest in immovable property made during the pendency of a non‑collusive suit that directly concerns rights in that property, without the court’s permission, affect the rights determined by the suit or give the transferee an automatic right to be impleaded?
`IF non_collusive_property_rights_suit_pending and interest_transferred_during_suit_without_court_permission THEN transfer_subject_to_decree_rights`

**Application**
```
IF non_collusive_property_rights_suit_pending and interest_transferred_during_suit_without_court_permission
  non_collusive_property_rights_suit_pending = unknown
  interest_transferred_during_suit_without_court_permission = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A civil suit is pending that directly and specifically concerns rights in a particular immovable property, and the suit is not collusive.; An interest in the disputed immovable property is transferred, assigned, or otherwise dealt with while the suit is pending, and the transfer is made without obtaining leave or authority of the court.

**Rule** (11.3, sim 0.857): Does a civil court retain jurisdiction to entertain a suit concerning title, possession, injunction, management or related relief over land or property when the governing statute does not expressly or impliedly exclude its jurisdiction?
`IF civil_suit_relating_to_property_or_possession_or_management and no_express_or_implied_statutory_exclusion_of_civil_jurisdiction THEN civil_court_has_jurisdiction`

**Application**
```
IF civil_suit_relating_to_property_or_possession_or_management and no_express_or_implied_statutory_exclusion_of_civil_jurisdiction
  civil_suit_relating_to_property_or_possession_or_management = unknown
  no_express_or_implied_statutory_exclusion_of_civil_jurisdiction = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A suit is filed in a civil court seeking relief that involves title, possession, injunction, management, or any other right relating to land, tenancy, revenue, religious endowment, wakf or similar property interests.; The statute(s) that govern the subject matter contain neither an explicit provision barring civil‑court jurisdiction nor an implicit bar created by a complete and exclusive remedial scheme for the relief claimed.

**Court's actual conclusion:** The objection to applying the transfer-pendency rule was rejected, and the statutory rule applied.

---
### Issue
A defect in investigation does not by itself require acquittal when the remaining prosecution evidence is reliable and the defect does not undermine the case or prejudice the accused.

**Rule** (1.11, sim 0.958): Do investigative irregularities, omissions or defects alone invalidate a prosecution, conviction or trial when reliable evidence independently establishes the essential facts of the case?
`IF criminal_case_under_review and investigation_defect_present and reliable_evidence_establishes_core_facts THEN prosecution_valid_despite_investigation_defect`

**Application**
```
IF criminal_case_under_review and investigation_defect_present and reliable_evidence_establishes_core_facts
  criminal_case_under_review = unknown
  investigation_defect_present = True
  reliable_evidence_establishes_core_facts = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The case is being examined on appeal, revision or any other post‑trial review of a conviction or trial.

**Rule** (M33, sim 0.939): Does a procedural irregularity in a criminal trial automatically invalidate the trial or conviction, or is the trial only vitiated when the irregularity causes material prejudice to the accused?
`IF (criminal_trial or criminal_appeal) and procedural_irregularity and no_material_prejudice_shown THEN trial_or_conviction_not_invalidated`

**Application**
```
IF (criminal_trial or criminal_appeal) and procedural_irregularity and no_material_prejudice_shown
  criminal_trial = True
  criminal_appeal = unknown
  procedural_irregularity = True
  no_material_prejudice_shown = True
=> condition True; THEN trial_or_conviction_not_invalidated
```
**Conclusion:** trial_or_conviction_not_invalidated
Would change if: procedural_irregularity; no_material_prejudice_shown

**Rule** (1.9, sim 0.933): Does the acquittal of one or more co‑accused automatically preclude the conviction of another accused in the same criminal proceeding?
`IF multi_accused_criminal_case and some_coaccused_acquitted and credible_evidence_against_appellant and evidence_against_appellant_separable THEN coaccused_acquittal_not_automatic_bar_to_conviction`

**Application**
```
IF multi_accused_criminal_case and some_coaccused_acquitted and credible_evidence_against_appellant and evidence_against_appellant_separable
  multi_accused_criminal_case = unknown
  some_coaccused_acquitted = unknown
  credible_evidence_against_appellant = True
  evidence_against_appellant_separable = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The criminal proceeding involves two or more persons charged as accused.; At least one of the other accused persons has been acquitted by a lower court or in a separate trial.; The evidence that supports the appellant's conviction can be evaluated independently of the evidence (or lack thereof) concerning the acquitted co‑accused, i.e., it does not require the truth of the entire set of witness statements to be accepted.

**Court's actual conclusion:** The failure to obtain a serologist’s report was a serious investigative lapse but did not give the accused an advantage or justify acquittal on the evidence in this case.

---
### Issue
Industries causing pollution may be required to install effective pollution-control devices and obtain operating consent, and may be closed if they fail to do so.

**Rule** (711.0, sim 0.903): Can an industry that requires operating consent continue its operations when its primary effluent treatment plant is not functional or its operating consent is not in force?
`IF environmental_public_interest_writ and industry_requires_operating_consent and (not primary_treatment_functional or not operating_consent_valid) THEN industry_must_be_restrained_from_operating`

**Application**
```
IF environmental_public_interest_writ and industry_requires_operating_consent and (not primary_treatment_functional or not operating_consent_valid)
  environmental_public_interest_writ = unknown
  industry_requires_operating_consent = True
  primary_treatment_functional = False
  operating_consent_valid = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A writ petition has been filed under the environmental public interest litigation jurisdiction.

**Rule** (94.0, sim 0.877): Does a party that causes environmental damage in a public‑interest proceeding have to pay for restoration of the environment and compensate affected persons?
`IF public_interest_environment_proceeding and actor_causes_environmental_damage and loss_to_ecology_or_affected_people THEN actor_must_pay_environmental_restoration_and_compensatory_damages`

**Application**
```
IF public_interest_environment_proceeding and actor_causes_environmental_damage and loss_to_ecology_or_affected_people
  public_interest_environment_proceeding = True
  actor_causes_environmental_damage = True
  loss_to_ecology_or_affected_people = True
=> condition True; THEN actor_must_pay_environmental_restoration_and_compensatory_damages
```
**Conclusion:** actor_must_pay_environmental_restoration_and_compensatory_damages
Would change if: public_interest_environment_proceeding; actor_causes_environmental_damage; loss_to_ecology_or_affected_people

**Rule** (584.0, sim 0.853): When a mining project is proposed, must it satisfy both statutory mine‑safety requirements and environmental‑clearance requirements before it can be lawfully carried out?
`IF mining_is_proposed and applicable_mine_safety_requirements_apply and applicable_environmental_clearance_requirements_apply THEN mining_operation_requires_compliance_with_safety_and_environmental_requirements`

**Application**
```
IF mining_is_proposed and applicable_mine_safety_requirements_apply and applicable_environmental_clearance_requirements_apply
  mining_is_proposed = unknown
  applicable_mine_safety_requirements_apply = unknown
  applicable_environmental_clearance_requirements_apply = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proposal or plan to undertake mining operations has been submitted or is under consideration.; The mining activity falls within the scope of the Mines Act, 1952 and any related mining safety regulations (e.g., Coal Mines Regulations, 2017) that prescribe safety standards, inspections and management obligations.; The mining activity is subject to the Environment (Protection) Act, 1986 and any specific environmental‑clearance notification or rule that mandates prior environmental clearance for the type of mineral and area involved.

**Court's actual conclusion:** The tanneries were required to install the necessary pollution-control devices and obtain the Board’s consent to operate; those that failed to obtain consent were to be closed.

---
### Issue
A bid cannot be treated as below a binding reserve price when that price was not disclosed in the invitation to bid.

**Rule** (62.0, sim 0.889): Does a highest bid at a public auction that is expressly subject to acceptance or confirmation by a competent authority give the bidder any vested right or create a concluded contract before such acceptance/confirmation is given (or communicated)?
`IF public_auction and bid_subject_to_confirmation and not confirmation_given_or_communicated THEN no_vested_right_or_concluded_contract`

**Application**
```
IF public_auction and bid_subject_to_confirmation and not confirmation_given_or_communicated
  public_auction = unknown
  bid_subject_to_confirmation = unknown
  confirmation_given_or_communicated = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (M2, sim 0.854): Can a party raise a defence, claim, or factual contention for the first time on appeal when it was not pleaded, raised, or investigated in any court below?
`IF appellate_proceeding and issue_not_raised_in_lower_courts THEN new_issue_not_open_on_appeal`

**Application**
```
IF appellate_proceeding and issue_not_raised_in_lower_courts
  appellate_proceeding = unknown
  issue_not_raised_in_lower_courts = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is an appeal (civil appeal, special leave appeal, second appeal, final civil appeal, etc.) to a higher court.; The specific defence, claim, or factual contention was not pleaded, not framed as an issue, and not investigated or decided in any court below the appellate forum.

**Rule** (12.8, sim 0.851): Does a prior compromise, consent decree, or non‑precedential order that did not adjudicate a particular issue prevent a later suit from raising that same issue?
`IF (prior_proceeding_ended_with_compromise_or_consent_or_non_precedential_order) and (issue_not_adjudicated_in_prior_proceeding) THEN later_proceeding_on_issue_not_barred_by_prior_order`

**Application**
```
IF prior_proceeding_ended_with_compromise_or_consent_or_non_precedential_order and issue_not_adjudicated_in_prior_proceeding
  prior_proceeding_ended_with_compromise_or_consent_or_non_precedential_order = unknown
  issue_not_adjudicated_in_prior_proceeding = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The earlier proceeding concluded with a compromise decree, a consent decree, an order that expressly disclaimed any precedential effect, or a dismissal of a petition without reasons.; The specific legal question (e.g., title, lease, scaling‑down right, exemption entitlement, nature of agreement) was not finally decided by the court in that earlier proceeding.

**Court's actual conclusion:** The High Court erred in treating the accepted bid as below a binding reserve price; the committee’s undisclosed figure did not invalidate the sale.

---
### Issue
A breach of an undertaking incorporated into a final injunction decree must be pursued through execution rather than through proceedings for breach of an interim injunction or as a means of enforcing the decree through contempt.

**Rule** (88.0, sim 0.886): Does a wilful breach of an express undertaking given to a court constitute civil contempt?
`IF contempt_proceeding and clear_express_undertaking_given_to_court and wilful_breach_by_party THEN civil_contempt_established`

**Application**
```
IF contempt_proceeding and clear_express_undertaking_given_to_court and wilful_breach_by_party
  contempt_proceeding = True
  clear_express_undertaking_given_to_court = True
  wilful_breach_by_party = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The party intentionally and deliberately failed to perform the undertaking, with the purpose of disobeying the court’s direction.

**Rule** (21.3, sim 0.878): Can an executing court reopen or re‑examine a matter that was already finally decided in the proceeding that produced the decree?
`IF execution_proceeding and issue_previously_decided_in_decree_proceeding and same_issue_raised_in_execution THEN issue_cannot_be_reopened_in_execution`

**Application**
```
IF execution_proceeding and issue_previously_decided_in_decree_proceeding and same_issue_raised_in_execution
  execution_proceeding = False
  issue_previously_decided_in_decree_proceeding = False
  same_issue_raised_in_execution = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: execution_proceeding + issue_previously_decided_in_decree_proceeding + same_issue_raised_in_execution

**Rule** (11.0, sim 0.862): Can an executing court entertain an objection that a decree is a nullity for lack of inherent jurisdiction and refuse execution, and what evidentiary limits apply?
`IF execution_proceeding and decree_challenged_as_nullity and lack_of_inherent_jurisdiction_is_apparent_on_record THEN executing_court_may_refuse_execution_and_treat_decree_as_nullity`

**Application**
```
IF execution_proceeding and decree_challenged_as_nullity and lack_of_inherent_jurisdiction_is_apparent_on_record
  execution_proceeding = False
  decree_challenged_as_nullity = False
  lack_of_inherent_jurisdiction_is_apparent_on_record = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The post-decree application under Order XXXIX Rule 2A CPC was not maintainable; the remedy for breach of the decree was execution under Order XXI Rule 32 CPC, and contempt jurisdiction could not be used as a mode of executing the decree.

---
### Issue
When recovery proceeds are distributed in a company winding-up context, a secured creditor’s priority under the debt-recovery regime is limited to the priority recognized for workmen-related claims, and is available to an outside secured creditor only to the extent that workmen’s dues have been taken from its security.

**Rule** (953.0, sim 0.859): When a creditor seeks attachment of property that is already subject to a subsisting mortgage, what interest can the attachment reach?
`IF money_claim_attachment and prior_mortgage_subsisting and mortgagor_retains_equity_of_redemption THEN attachment_limited_to_equity_of_redemption_or_surplus`

**Application**
```
IF money_claim_attachment and prior_mortgage_subsisting and mortgagor_retains_equity_of_redemption
  money_claim_attachment = unknown
  prior_mortgage_subsisting = unknown
  mortgagor_retains_equity_of_redemption = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The attachment is made to enforce a monetary claim or decree against the property owner.; A mortgage over the property exists and has not been discharged or satisfied at the time the attachment is effected.; The mortgagor still holds the equity of redemption (the right to redeem the property) when the attachment is made.

**Rule** (1113.0, sim 0.853): Can a court‑appointed receiver, authorized to sue for a debt that forms part of the estate it administers, file a winding‑up petition against the debtor company as a creditor?
`IF receiver_is_court_appointed and receiver_authorized_to_sue_for_estate_debt and debt_is_part_of_estate and company_owes_debt THEN receiver_may_file_winding_up_petition`

**Application**
```
IF receiver_is_court_appointed and receiver_authorized_to_sue_for_estate_debt and debt_is_part_of_estate and company_owes_debt
  receiver_is_court_appointed = unknown
  receiver_authorized_to_sue_for_estate_debt = unknown
  debt_is_part_of_estate = unknown
  company_owes_debt = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A court has appointed the receiver to administer the estate of the plaintiff (e.g., a joint family, trust, or other fiduciary estate).; The receiver has been expressly empowered by the appointing order to institute legal proceedings to recover a specific debt owed to the estate.; The debt sought to be recovered is a liability of the debtor company that belongs to the assets or receivables of the estate under the receiver’s administration.

**Rule** (113.0, sim 0.848): When a court or a statutory financial corporation approves or conducts a sale of a company’s or charged assets, must it first be satisfied that the price is reasonable/best possible and that the sale process is fair and gives interested parties a meaningful opportunity to compete?
`IF (sale_subject_to_court_confirmation or sale_conducted_by_financial_corporation) and (price_not_reasonable or process_not_fair) THEN sale_confirmation_or_approval_invalid`

**Application**
```
IF (sale_subject_to_court_confirmation or sale_conducted_by_financial_corporation) and (price_not_reasonable or process_not_fair)
  sale_subject_to_court_confirmation = unknown
  sale_conducted_by_financial_corporation = False
  price_not_reasonable = unknown
  process_not_fair = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The sale involves assets of a company that is in liquidation or winding‑up and requires the court’s confirmation or approval before it can be completed.

**Court's actual conclusion:** The competing bank could not claim a share or priority merely because it asserted a security interest; the relevant priority is confined to the category and extent recognized for workmen-related claims.

---
### Issue
The redetermination mechanism available for certain land acquisitions does not apply to acquisitions governed by a separate requisitioning and acquisition statute.

**Rule** (2.11, sim 0.925): Do the procedural time limits and lapse provisions of the general Land Acquisition Act apply to acquisitions governed by a self‑contained special statute that provides its own acquisition scheme?
`IF acquisition_under_self_contained_special_statute and statute_has_its_own_acquisition_scheme and not statute_adopts_general_time_limits THEN general_acquisition_time_limits_not_applicable`

**Application**
```
IF acquisition_under_self_contained_special_statute and statute_has_its_own_acquisition_scheme and not statute_adopts_general_time_limits
  acquisition_under_self_contained_special_statute = True
  statute_has_its_own_acquisition_scheme = unknown
  statute_adopts_general_time_limits = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The special statute prescribes its own procedures for notification, declaration, award (if any), vesting and the consequences of default or lapse.; The special statute expressly incorporates or adopts the procedural time limits (such as award deadline, declaration deadline, or lapse provisions) of the general Land Acquisition Act or its later amendments.

**Rule** (4.11, sim 0.906): In land acquisition compensation proceedings, does reliance on an agreement, later award, post‑notification sale, purpose of acquisition, res judicata claim, restitutive compensation claim or any other external comparator control the statutory determination of market value?
`IF land_acquisition_compensation_proceeding and external_comparator_used THEN valuation_must_be_based_on_market_value_as_of_acquisition_date`

**Application**
```
IF land_acquisition_compensation_proceeding and external_comparator_used
  land_acquisition_compensation_proceeding = False
  external_comparator_used = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: land_acquisition_compensation_proceeding

**Rule** (11.9, sim 0.898): Can a civil court entertain a suit that challenges the validity, legality, or seeks injunction/compensation related to a land acquisition that is governed by a comprehensive statutory acquisition scheme?
`IF civil_suit_challenges_acquisition and acquisition_governed_by_comprehensive_statute THEN civil_court_lacks_jurisdiction`

**Application**
```
IF civil_suit_challenges_acquisition and acquisition_governed_by_comprehensive_statute
  civil_suit_challenges_acquisition = unknown
  acquisition_governed_by_comprehensive_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The civil suit seeks to contest the validity or legality of the acquisition, or seeks an injunction, or raises a compensation objection, without following the specific statutory remedy provided for such challenges.; The land acquisition is carried out under a statute that provides a complete code of procedure, remedies and appeal mechanisms (e.g., the Land Acquisition Act, 1894) and expressly or by necessary implication bars civil‑court intervention.

**Court's actual conclusion:** The statutory redetermination mechanism in Section 28A of the Land Acquisition Act does not apply to acquisitions under the separate statute, including the acquisition proceedings carried over from the defence law.

---
### Issue
A statutory termination of mining rights is an extinguishment rather than a compulsory acquisition when the terminated rights do not vest in the State and any new State interest requires a separate positive step.

**Rule** (33.1, sim 0.890): Does central legislation that regulates mining and mineral development invalidate a State law that vests ownership of, extinguishes private rights in, or reserves mineral‑bearing land for public‑sector exploitation?
`IF (state_law_vests_mineral_ownership or state_law_extinguishes_private_mineral_rights or state_law_reserves_mineral_land_for_public) and central_law_regulates_mining_development and central_law_does_not_acquire_ownership THEN state_ownership_or_reservation_is_valid_and_not_repugnant`

**Application**
```
IF (state_law_vests_mineral_ownership or state_law_extinguishes_private_mineral_rights or state_law_reserves_mineral_land_for_public) and central_law_regulates_mining_development and central_law_does_not_acquire_ownership
  state_law_vests_mineral_ownership = False
  state_law_extinguishes_private_mineral_rights = False
  state_law_reserves_mineral_land_for_public = True
  central_law_regulates_mining_development = unknown
  central_law_does_not_acquire_ownership = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The Union legislation (e.g., the Mines and Minerals (Development and Regulation) Act, 1957 and related rules) provides for the regulation and development of mines and minerals.; The Union legislation does not expressly transfer or acquire ownership of the mineral‑bearing land or the minerals themselves.

**Rule** (31.2, sim 0.888): Does a mining lease that is deemed a new lease created after the vesting of an estate in the State fall within the scope of modification/termination rules that are limited to leases granted before a statutory cutoff?
`IF (appeal_from_lease_modification_or_termination) and (lease_granted_before_cutoff) and (lease_subsisted_before_vesting) and (lease_deemed_new_state_lease_after_vesting) and (modification_rules_limited_to_pre_cutoff_grants) THEN controller_lacks_authority_to_modify_or_terminate_lease`

**Application**
```
IF appeal_from_lease_modification_or_termination and lease_granted_before_cutoff and lease_subsisted_before_vesting and lease_deemed_new_state_lease_after_vesting and modification_rules_limited_to_pre_cutoff_grants
  appeal_from_lease_modification_or_termination = unknown
  lease_granted_before_cutoff = unknown
  lease_subsisted_before_vesting = unknown
  lease_deemed_new_state_lease_after_vesting = unknown
  modification_rules_limited_to_pre_cutoff_grants = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The case is an appeal challenging a order of the Controller of Mining Leases that seeks to modify or terminate the lease.; The original lease was granted before the statutory cutoff date that defines the category of leases covered by the modification/termination rules.; The lease was still in force immediately before the estate vested in the State.; Upon vesting, the statute deemed the lease to be a lease from the State to the lessee, creating a new lease for the remainder of the term.; The applicable Mining Leases (Modification of Terms) Rules restrict their operation to leases that were granted before the statutory cutoff.

**Rule** (49.0, sim 0.886): When an agreement grants only the right to take forest produce and does not create any interest in the land or trees, how is the agreement characterised under Indian law?
`IF agreement_grants_right_to_harvest_forest_produce and does_not_confer_interest_in_land_or_trees THEN agreement_is_license_not_sale_or_lease`

**Application**
```
IF agreement_grants_right_to_harvest_forest_produce and does_not_confer_interest_in_land_or_trees
  agreement_grants_right_to_harvest_forest_produce = unknown
  does_not_confer_interest_in_land_or_trees = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The agreement gives the grantee a right to cut, collect, pluck, or otherwise take forest produce such as timber, leaves, bamboo, lac, etc., from land owned by another party.; The agreement does not create any estate, lease, easement, profit à prendre, or any other proprietary interest in the land itself or in the trees/plants; exclusive possession and control of the land remain with the owner.

**Court's actual conclusion:** The amendment extinguished the surviving mining rights rather than acquiring them for the State, and Article 31A(1)(e) protected it from being invalidated under Articles 14, 19 and 31; the challenges based on acquisition, property and business rights therefore failed.

---
### Issue
The government need not continue an acquisition or provide cogent reasons for abandoning it when it has not taken possession of the land.

**Rule** (2.2, sim 0.912): Does the omission of details that are not expressly mandated by the Land Acquisition statutes (such as the executing instrumentality, a development scheme, land type, urgency statement, individual notice, or prescribed form) invalidate a land acquisition notification or proceeding when the statutory minimum notice requirements are satisfied?
`IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute THEN proceeding_valid_despite_omission`

**Application**
```
IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute
  land_acquisition_proceeding = unknown
  statutory_minimum_notice_given = unknown
  omitted_detail_not_required_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding that seeks to acquire land under any provision of the Land Acquisition Act, a state urban‑improvement law, a housing‑board law, or a similar statutory scheme.; The authority has published the acquisition notice in the Official Gazette (or equivalent official publication) and has displayed public notice of the substance of the acquisition at a convenient place in the locality, as required by Section 4(1) of the Land Acquisition Act or the equivalent provision in the applicable statute.; Any of the following particulars is omitted from the notice or from the proceeding, and the relevant statute does not expressly make that particularity mandatory: (a) the instrumentality (government department or company) that will execute the public purpose; (b) a detailed development or use scheme prepared before the notice; (c) a description of whether the land is arable, waste or non‑arable; (d) an explicit statement of the existence or nature of urgency; (e) individual personal notice to each interested person when a public notice suffices; (f) compliance with a prescribed form (e.g., Form 15 award, contract format) when the substantive requirements of the award or agreement are met.

**Rule** (2.3, sim 0.907): Does a land acquisition that has been lawfully made for a public purpose remain valid despite subsequent changes, transfers, releases, or procedural omissions, absent evidence of mala fides or a colourable private purpose?
`IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object THEN acquisition_remains_valid`

**Application**
```
IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object
  acquisition_lawfully_made_for_public_purpose = unknown
  no_specific_mala_fides_evidence = unknown
  no_collateral_private_object = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land was acquired under the applicable statutory procedure and the acquiring authority declared that the acquisition was for a public purpose.; The challenger has not produced factual material showing that the acquiring authority acted with an improper motive or for a private benefit.; There is no material evidence that the acquisition was a colourable exercise of power intended to achieve a private or non‑public objective.

**Rule** (2.14, sim 0.904): Does a pending land‑ceiling proceeding abate and does the landholder retain the land when the Urban Land (Ceiling and Regulation) Repeal Act, 1999 comes into force and the State has not taken actual possession of the land before that date?
`IF repeal_operates and proceeding_pending and not actual_possession_taken_before_repeal THEN landholder_entitled_to_retain_land`

**Application**
```
IF repeal_operates and proceeding_pending and not actual_possession_taken_before_repeal
  repeal_operates = unknown
  proceeding_pending = unknown
  actual_possession_taken_before_repeal = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The Urban Land (Ceiling and Regulation) Repeal Act, 1999 has become effective for the State before the final determination of the land‑ceiling matter.; A land‑ceiling proceeding (e.g., challenge to a surplus/excess land order, vesting notice, or related appeal) concerning the land is still pending when the repeal becomes effective.

**Court's actual conclusion:** The government could not be compelled to continue the acquisition, and it was not required to give cogent reasons for deciding not to proceed.

---
### Issue
An order made by a custodian that is not covered by an intervening law's limited deeming provision does not pass through a chain of legislative fictions into later laws.

**Rule** (M27, sim 0.884): Does a later‑enacted statute or amendment affect a transfer, right or liability that arose before its commencement when the later law contains no express or necessarily implied retroactive provision?
`IF (later_law_enacted_after_event and event_preceded_later_law and later_law_lacks_express_or_necessary_retroactive_intent) THEN earlier_event_remains_valid`

**Application**
```
IF later_law_enacted_after_event and event_preceded_later_law and later_law_lacks_express_or_necessary_retroactive_intent
  later_law_enacted_after_event = True
  event_preceded_later_law = True
  later_law_lacks_express_or_necessary_retroactive_intent = True
=> condition True; THEN earlier_event_remains_valid
```
**Conclusion:** earlier_event_remains_valid
Would change if: later_law_enacted_after_event; event_preceded_later_law; later_law_lacks_express_or_necessary_retroactive_intent

**Rule** (23.5, sim 0.878): Can a law that was void at the time of its enactment be revived or validated by a later statute, amendment, certification, or extension?
`IF law_void_at_enactment and later_action_attempts_to_validate_or_extend THEN law_remains_void`

**Application**
```
IF law_void_at_enactment and later_action_attempts_to_validate_or_extend
  law_void_at_enactment = unknown
  later_action_attempts_to_validate_or_extend = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The law was invalid at the moment it was enacted because it lacked legislative competence, violated a constitutional condition (e.g., compensation requirement), or otherwise contravened a constitutional provision in force at that time.

**Rule** (8.8, sim 0.877): Can a legislature render a final judicial judgment ineffective merely by declaring it invalid, or must it alter the legal basis on which the judgment rests?
`IF legislature_enacts_law_targeting_final_judgment and not law_alters_legal_basis_of_judgment THEN law_is_unconstitutional_or_invalid`

**Application**
```
IF legislature_enacts_law_targeting_final_judgment and not law_alters_legal_basis_of_judgment
  legislature_enacts_law_targeting_final_judgment = False
  law_alters_legal_basis_of_judgment = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: legislature_enacts_law_targeting_final_judgment + law_alters_legal_basis_of_judgment

**Court's actual conclusion:** The original order was not deemed to have been made under the successive ordinances and the Act, so it could not be revised on that basis.

---
### Issue
Market value must be assessed from reliable evidence of what a prudent purchaser would pay in the open market, rather than from unrepresentative transactions or unsupported assumptions.

**Rule** (4.7, sim 0.900): In a compulsory land acquisition, how must the market value for compensation be determined?
`IF land_acquisition_compensation_case THEN market_value_assessment_requires_reliable_comparable_evidence`

**Application**
```
IF land_acquisition_compensation_case
  land_acquisition_compensation_case = True
=> condition True; THEN market_value_assessment_requires_reliable_comparable_evidence
```
**Conclusion:** market_value_assessment_requires_reliable_comparable_evidence
Would change if: land_acquisition_compensation_case

**Rule** (4.0, sim 0.898): In a land‑acquisition compensation proceeding, when can evidence such as sale agreements, registers, prior awards or post‑notice sales be relied upon to determine market value?
`IF land_acquisition_compensation_proceeding and evidence_used_for_market_value_is_unacceptable THEN valuation_based_on_unacceptable_evidence_is_invalid`

**Application**
```
IF land_acquisition_compensation_proceeding and evidence_used_for_market_value_is_unacceptable
  land_acquisition_compensation_proceeding = True
  evidence_used_for_market_value_is_unacceptable = True
=> condition True; THEN valuation_based_on_unacceptable_evidence_is_invalid
```
**Conclusion:** valuation_based_on_unacceptable_evidence_is_invalid
Would change if: land_acquisition_compensation_proceeding; evidence_used_for_market_value_is_unacceptable

**Rule** (4.10, sim 0.884): How should market value be determined for compensation in a land acquisition proceeding?
`IF land_acquisition_compensation_case and genuine_comparable_sales_exist and comparable_sales_are_proximate_to_notification THEN market_value_determined_from_adjusted_comparable_sales`

**Application**
```
IF land_acquisition_compensation_case and genuine_comparable_sales_exist and comparable_sales_are_proximate_to_notification
  land_acquisition_compensation_case = True
  genuine_comparable_sales_exist = unknown
  comparable_sales_are_proximate_to_notification = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The Court fixed market value at Rs. 35,000 per acre, treating the acquired land as agricultural land and assessing it on the totality of the evidence.

---
### Issue
Repeal of a restriction on receiving solatium applies to a compensation reference that remains pending when the restriction is repealed, absent a saving of pending proceedings.

**Rule** (8.6, sim 0.914): Do statutory amendments (procedural or expressly retrospective) govern legal proceedings that are pending at the time the amendment takes effect or that are instituted after the amendment, absent an express exclusion?
`IF (proceeding_pending_at_amendment or proceeding_initiated_after_amendment) and (amendment_is_procedural or amendment_expressly_applies_to_pending) and not amendment_excludes_pending THEN amendment_applies_to_proceeding`

**Application**
```
IF (proceeding_pending_at_amendment or proceeding_initiated_after_amendment) and (amendment_is_procedural or amendment_expressly_applies_to_pending) and not amendment_excludes_pending
  proceeding_pending_at_amendment = True
  proceeding_initiated_after_amendment = False
  amendment_is_procedural = False
  amendment_expressly_applies_to_pending = False
  amendment_excludes_pending = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (8.7, sim 0.894): Does a statutory amendment that alters or removes a substantive right, or omits a statutory remedy, apply to a proceeding (appeal, application or suit) that is pending when the amendment takes effect?
`IF (pending_proceeding) and (amendment_took_effect) and (amendment_applies_to_pending) and (amendment_alters_substantive_right_or_omits_remedy) THEN proceeding_decided_under_amended_law`

**Application**
```
IF pending_proceeding and amendment_took_effect and amendment_applies_to_pending and amendment_alters_substantive_right_or_omits_remedy
  pending_proceeding = True
  amendment_took_effect = unknown
  amendment_applies_to_pending = False
  amendment_alters_substantive_right_or_omits_remedy = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (8.2, sim 0.888): Does a proceeding, action or administrative step that was lawfully initiated under a statute that is later repealed continue to be effective, or is it deemed to have been taken under the successor statute, when the repealing legislation does not express an intention to extinguish it?
`IF (proceeding_initiated_under_repealed_law and proceeding_pending_at_repeal) and (saving_provision_exists or successor_law_continues_prior_actions) and no_contrary_intention_in_successor_law THEN proceeding_continues_under_original_or_deemed_under_successor_law`

**Application**
```
IF (proceeding_initiated_under_repealed_law and proceeding_pending_at_repeal) and (saving_provision_exists or successor_law_continues_prior_actions) and no_contrary_intention_in_successor_law
  proceeding_initiated_under_repealed_law = True
  proceeding_pending_at_repeal = True
  saving_provision_exists = False
  successor_law_continues_prior_actions = False
  no_contrary_intention_in_successor_law = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The Tribunal had to treat the repealed restriction as though it had never existed and could not deny solatium on the basis of that restriction.

---
### Issue
A conditional letter of intent that contemplates a later sale agreement does not create an enforceable right to specific performance when the purchaser has not fulfilled its conditions and no formal sale agreement has been executed.

**Rule** (768.0, sim 0.902): Does a letter of intent or preliminary decision that makes final allotment conditional on clearances, approvals, or unsettled terms create a concluded contract of allotment or sale?
`IF document_expresses_intention_to_allot and final_allotment_conditional_on_clearances_or_unsettled_terms and formal_allotment_not_completed THEN no_concluded_contract_exists`

**Application**
```
IF document_expresses_intention_to_allot and final_allotment_conditional_on_clearances_or_unsettled_terms and formal_allotment_not_completed
  document_expresses_intention_to_allot = True
  final_allotment_conditional_on_clearances_or_unsettled_terms = unknown
  formal_allotment_not_completed = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The document makes the final allotment dependent on obtaining regulatory clearances, board approvals, or on the later determination of material terms and conditions.

**Rule** (M23, sim 0.899): Does a contract or agreement for the sale of immovable property transfer any title, ownership interest, or charge in the property when the law requires a registered instrument and such registration has not been completed?
`IF immovable_property_sale_contract and transfer_requires_registration and not registered_conveyance_completed THEN no_title_or_interest_transferred`

**Application**
```
IF immovable_property_sale_contract and transfer_requires_registration and not registered_conveyance_completed
  immovable_property_sale_contract = False
  transfer_requires_registration = unknown
  registered_conveyance_completed = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (16.0, sim 0.893): Does a claimant seeking specific performance of an immovable‑property sale contract have to prove continuous readiness and willingness to perform the essential terms, and is specific performance denied if such proof is lacking?
`IF specific_performance_suit and claimant_failed_to_show_continuous_readiness_and_willingness THEN specific_performance_denied`

**Application**
```
IF specific_performance_suit and claimant_failed_to_show_continuous_readiness_and_willingness
  specific_performance_suit = unknown
  claimant_failed_to_show_continuous_readiness_and_willingness = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A suit has been filed requesting an order of specific performance of a contract for the sale of immovable property.; The claimant’s conduct, statements or pleadings do not demonstrate that he/she was ready and willing to perform the claimant’s obligations under the contract from the date of the contract through the date the suit was filed, and no satisfactory explanation for any delay or default is provided.

**Court's actual conclusion:** The letters of intent did not create a binding contract for sale, and the purchasers were not entitled to specific performance.

---
### Issue
Land acquired by a State-owned corporation for an industrial project may be acquired for a public purpose under the ordinary acquisition procedure when the State adopts the project as part of its industrial policy and the corporation pays the acquisition cost.

**Rule** (2.5, sim 0.922): When an acquisition covers a large area comprising many plots owned by different persons, is a public purpose described in general terms (e.g., planned development, industrial/residential or housing scheme) sufficiently specific to satisfy the public‑purpose requirement?
`IF acquisition_covers_large_area and purpose_described_in_general_terms and purpose_is_public_purpose THEN stated_purpose_is_sufficiently_specific`

**Application**
```
IF acquisition_covers_large_area and purpose_described_in_general_terms and purpose_is_public_purpose
  acquisition_covers_large_area = unknown
  purpose_described_in_general_terms = True
  purpose_is_public_purpose = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land to be acquired consists of a sizable contiguous or defined area that includes multiple plots owned by different owners.

**Rule** (145.0, sim 0.892): When a land acquisition is made under the company‑acquisition procedure (Part VII) and the company bears the entire cost, does the acquisition remain valid if the proposed work is not directly usable by the public and the agreement only permits access for business with the company?
`IF company_acquisition_challenge and company_pays_entire_acquisition_cost and work_is_not_directly_usable_by_public and public_access_is_only_for_business_with_company THEN acquisition_notification_invalid`

**Application**
```
IF company_acquisition_challenge and company_pays_entire_acquisition_cost and work_is_not_directly_usable_by_public and public_access_is_only_for_business_with_company
  company_acquisition_challenge = unknown
  company_pays_entire_acquisition_cost = False
  work_is_not_directly_usable_by_public = unknown
  public_access_is_only_for_business_with_company = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (73.0/0, sim 0.883): Does acquiring land for residential housing of workers that is part of a government‑sponsored or public scheme constitute a public purpose under the Land Acquisition Act?
`IF land_acquisition_for_residential_housing_of_workers_serving_public_scheme THEN acquisition_is_public_purpose`

**Application**
```
IF land_acquisition_for_residential_housing_of_workers_serving_public_scheme
  land_acquisition_for_residential_housing_of_workers_serving_public_scheme = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: land_acquisition_for_residential_housing_of_workers_serving_public_scheme

**Court's actual conclusion:** Justice Arun Mishra held that the acquisition was for a public purpose and that the ordinary acquisition procedure could be used; Justice V. Gopala Gowda disagreed. The opinions did not produce a common ruling on this issue.

---
### Issue
Acquiring a former ruler’s property as that ruler’s recognized private property, on the same basis as other owners’ property, does not contravene an assurance of private-property recognition in a merger covenant.

**Rule** (228.0, sim 0.932): Does a merger covenant that recognises a former ruler's property as private bar the State from acquiring that property under a general law, and is a dispute arising from such a covenant justiciable?
`IF (property_is_recognized_as_private_under_merger_covenant and acquisition_law_treats_property_as_private and dispute_relies_on_covenant) THEN acquisition_is_permissible_and_covenant_dispute_is_not_justiciable`

**Application**
```
IF property_is_recognized_as_private_under_merger_covenant and acquisition_law_treats_property_as_private and dispute_relies_on_covenant
  property_is_recognized_as_private_under_merger_covenant = True
  acquisition_law_treats_property_as_private = True
  dispute_relies_on_covenant = True
=> condition True; THEN acquisition_is_permissible_and_covenant_dispute_is_not_justiciable
```
**Conclusion:** acquisition_is_permissible_and_covenant_dispute_is_not_justiciable
Would change if: property_is_recognized_as_private_under_merger_covenant; acquisition_law_treats_property_as_private; dispute_relies_on_covenant

**Rule** (832.0, sim 0.902): Does acceptance by the parties to an integration covenant of a ruler's inventory classifying a property as private establish the ruler's private title to that property, even if the property had previously been treated as State property?
`IF property_was_treated_as_state_property_before_merger and ruler_included_property_in_private_inventory and covenant_authorities_accepted_private_classification THEN recognized_private_title_to_ruler`

**Application**
```
IF property_was_treated_as_state_property_before_merger and ruler_included_property_in_private_inventory and covenant_authorities_accepted_private_classification
  property_was_treated_as_state_property_before_merger = unknown
  ruler_included_property_in_private_inventory = unknown
  covenant_authorities_accepted_private_classification = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The property had been administered, recorded, or otherwise treated as belonging to the State prior to the merger or integration.; The ruler, after assuming rulership, listed the property in an inventory of assets he claimed to retain as private property under the merger covenant.

**Rule** (25.5, sim 0.886): Does a retrospective or time‑limited restriction on the transfer or possession of land, when applied to pending cases, violate the constitutional right to acquire, hold and dispose of property?
`IF constitutional_challenge_to_retroactive_restriction and restriction_is_reasonable_and_targeted and affected_interest_is_defeasible_or_subject_to_confirmation_or_transfer_limit and law_applies_to_pending_cases THEN restriction_is_valid_and_not_unconstitutional_deprivation`

**Application**
```
IF constitutional_challenge_to_retroactive_restriction and restriction_is_reasonable_and_targeted and affected_interest_is_defeasible_or_subject_to_confirmation_or_transfer_limit and law_applies_to_pending_cases
  constitutional_challenge_to_retroactive_restriction = unknown
  restriction_is_reasonable_and_targeted = unknown
  affected_interest_is_defeasible_or_subject_to_confirmation_or_transfer_limit = unknown
  law_applies_to_pending_cases = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party has filed a petition challenging a law that imposes a restriction on land transfer or possession and that restriction is applied retroactively to cases already pending.; The restriction serves a legitimate legislative purpose, is proportionate to that purpose, and is not arbitrary or over‑broad.; The interest held by the challenger is either a defeasible title, a transfer of evacuee property that requires statutory confirmation, or a landlord‑tenant possession right that is subject to statutory limits.; The statute or amendment expressly states that its restriction applies to suits, transfers or proceedings that were already pending at the time the law came into force.

**Court's actual conclusion:** The acquisition did not contravene the asserted guarantee or assurance.

---
### Issue
The presumption of correctness attaching to a later land-revenue entry can be rebutted by evidence that the entry was changed mistakenly or without authority and without material justifying the change.

**Rule** (157.0, sim 0.891): Does a revenue mutation entry or a duly registered instrument remain deemed correct or valid unless the party challenging it rebuts the presumption with reliable evidence?
`IF (document_is_official_revenue_entry or document_is_registered_instrument) and not challenger_provides_rebuttal_evidence THEN document_is_treated_as_correct`

**Application**
```
IF (document_is_official_revenue_entry or document_is_registered_instrument) and not challenger_provides_rebuttal_evidence
  document_is_official_revenue_entry = False
  document_is_registered_instrument = unknown
  challenger_provides_rebuttal_evidence = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: document_is_official_revenue_entry + challenger_provides_rebuttal_evidence

**Rule** (406.0, sim 0.882): Does a fraudulent, fictitious or otherwise irregular revenue/land‑record entry confer statutory occupancy or possessory title to the person named in it?
`IF (claim_based_on_record_entry) and (entry_is_fraudulent_or_fictitious_or_irregular) THEN entry_cannot_confer_statutory_occupancy_or_possessory_title`

**Application**
```
IF claim_based_on_record_entry and entry_is_fraudulent_or_fictitious_or_irregular
  claim_based_on_record_entry = unknown
  entry_is_fraudulent_or_fictitious_or_irregular = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant seeks occupancy, possessory title or any statutory right solely on the basis of a revenue or land‑record entry that records the claimant (or predecessor) as an occupant or owner.

**Rule** (99.0, sim 0.879): Does the rule barring oral evidence to vary the terms of a written document apply when a party alleges that the document was a sham, fictitious, or never intended to operate as an agreement?
`IF dispute_over_written_document and party_alleges_document_sham THEN oral_evidence_admissible_to_prove_sham`

**Application**
```
IF dispute_over_written_document and party_alleges_document_sham
  dispute_over_written_document = unknown
  party_alleges_document_sham = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A legal dispute is raised concerning the effect, validity, or operation of a written instrument such as an agreement, deed, lease, or mortgage.; A party (including a person who is not a party to the instrument) claims that the written instrument was never intended to operate as an agreement and was instead a sham, fictitious, collusive, nominal, or otherwise not binding.

**Court's actual conclusion:** The presumption in favour of the later entries was rebutted, and the High Court was right to uphold the decree based on the earlier entries.

---
### Issue
A preventive detention order cannot be sustained when its grounds disclose no material connecting the detainee to recovered smuggled goods or showing engagement in the relevant activity.

**Rule** (M8, sim 0.875): When does the prosecution’s evidence fail to establish an accused’s participation in a criminal offence beyond reasonable doubt, requiring the court to give the benefit of doubt and set aside the conviction or uphold an acquittal?
`IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld`

**Application**
```
IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation
  criminal_proceeding = True
  evidence_unreliable_and_insufficient_to_establish_participation = True
=> condition True; THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld
```
**Conclusion:** benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld
Would change if: criminal_proceeding; evidence_unreliable_and_insufficient_to_establish_participation

**Rule** (9.5, sim 0.868): Can a conviction based primarily on circumstantial evidence be sustained when the circumstances are not firmly established, are contradicted, or do not form a complete chain that excludes reasonable hypotheses of innocence?
`IF appeal_from_conviction and circumstantial_evidence_case and (essential_circumstances_unproved or material_contradictions_exist or circumstantial_chain_incomplete or reasonable_alternative_hypothesis_remains) THEN conviction_set_aside_or_acquittal`

**Application**
```
IF appeal_from_conviction and circumstantial_evidence_case and (essential_circumstances_unproved or material_contradictions_exist or circumstantial_chain_incomplete or reasonable_alternative_hypothesis_remains)
  appeal_from_conviction = unknown
  circumstantial_evidence_case = unknown
  essential_circumstances_unproved = True
  material_contradictions_exist = unknown
  circumstantial_chain_incomplete = True
  reasonable_alternative_hypothesis_remains = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is an appeal against a conviction and sentence imposed by a lower court.; The prosecution's case relies principally on circumstantial evidence rather than direct eyewitness testimony or a confessional statement.

**Rule** (664.0, sim 0.862): Can a disciplinary penalty be sustained when the employee was not given a reasonable opportunity to defend and the finding is based on material that was either unproved or obtained without the employee’s participation or disclosure?
`IF disciplinary_proceeding and (material_used_in_finding_not_proved or material_used_in_finding_obtained_via_private_enquiry_without_employee_participation) and employee_not_given_reasonable_opportunity_to_defend THEN disciplinary_finding_vitiated_and_penalty_set_aside`

**Application**
```
IF disciplinary_proceeding and (material_used_in_finding_not_proved or material_used_in_finding_obtained_via_private_enquiry_without_employee_participation) and employee_not_given_reasonable_opportunity_to_defend
  disciplinary_proceeding = unknown
  material_used_in_finding_not_proved = unknown
  material_used_in_finding_obtained_via_private_enquiry_without_employee_participation = unknown
  employee_not_given_reasonable_opportunity_to_defend = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding initiated under the employer’s disciplinary rules to determine liability of an employee for alleged misconduct.; The employee was not afforded a reasonable opportunity to know the case against him, to meet and cross‑examine the material, or to present his defence, including a personal hearing if required by the governing regulations.

**Court's actual conclusion:** The Court set aside the detention order and directed that the detainee be released forthwith.

---
### Issue
Waste land that can be brought under cultivation is cultivable land for determining whether it is ryoti land, absent a legal provision requiring it to be treated otherwise.

**Rule** (276.0, sim 0.885): Does land that is capable of cultivation or actually under cultivation qualify as arable land for the purpose of an urgent acquisition under the Land Acquisition Act, 1894, even if it is situated in an urban area or contains small structures?
`IF urgent_land_acquisition_case and (land_capable_of_cultivation or land_actually_cultivated) THEN land_is_arable`

**Application**
```
IF urgent_land_acquisition_case and (land_capable_of_cultivation or land_actually_cultivated)
  urgent_land_acquisition_case = unknown
  land_capable_of_cultivation = True
  land_actually_cultivated = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The acquisition is being carried out under the urgency provisions of the Land Acquisition Act, 1894 (e.g., sections 17(1), 17(3), 17(4), or 5‑A).

**Rule** (232.0, sim 0.879): Does a land parcel qualify as agricultural land for statutory exemptions/exclusions when it is recorded as agricultural but its actual condition, use, or intended purpose is not connected to agriculture?
`IF (land_recorded_as_agricultural) and not (land_has_substantial_agricultural_use or land_intended_for_agricultural_use) THEN land_is_not_agricultural_for_exemption`

**Application**
```
IF land_recorded_as_agricultural and not (land_has_substantial_agricultural_use or land_intended_for_agricultural_use)
  land_recorded_as_agricultural = unknown
  land_has_substantial_agricultural_use = True
  land_intended_for_agricultural_use = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (2.2, sim 0.873): Does the omission of details that are not expressly mandated by the Land Acquisition statutes (such as the executing instrumentality, a development scheme, land type, urgency statement, individual notice, or prescribed form) invalidate a land acquisition notification or proceeding when the statutory minimum notice requirements are satisfied?
`IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute THEN proceeding_valid_despite_omission`

**Application**
```
IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute
  land_acquisition_proceeding = unknown
  statutory_minimum_notice_given = unknown
  omitted_detail_not_required_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding that seeks to acquire land under any provision of the Land Acquisition Act, a state urban‑improvement law, a housing‑board law, or a similar statutory scheme.; The authority has published the acquisition notice in the Official Gazette (or equivalent official publication) and has displayed public notice of the substance of the acquisition at a convenient place in the locality, as required by Section 4(1) of the Land Acquisition Act or the equivalent provision in the applicable statute.; Any of the following particulars is omitted from the notice or from the proceeding, and the relevant statute does not expressly make that particularity mandatory: (a) the instrumentality (government department or company) that will execute the public purpose; (b) a detailed development or use scheme prepared before the notice; (c) a description of whether the land is arable, waste or non‑arable; (d) an explicit statement of the existence or nature of urgency; (e) individual personal notice to each interested person when a public notice suffices; (f) compliance with a prescribed form (e.g., Form 15 award, contract format) when the substantive requirements of the award or agreement are met.

**Court's actual conclusion:** The lands were cultivable and therefore were ryoti lands.

---
### Issue
A statutory compensation scheme for compulsory acquisition must use principles relevant to the value of the property at or about the time of acquisition.

**Rule** (10.1, sim 0.948): When a party challenges the compensation awarded in a compulsory acquisition, does the court dismiss the challenge if the statute or principle used to determine compensation is relevant to the property's value at the time of acquisition and the resulting amount is not illusory?
`IF challenge_to_compensation_in_acquisition_case and compensation_principles_are_relevant and compensation_is_not_illusory THEN compensation_challenge_fails`

**Application**
```
IF challenge_to_compensation_in_acquisition_case and compensation_principles_are_relevant and compensation_is_not_illusory
  challenge_to_compensation_in_acquisition_case = unknown
  compensation_principles_are_relevant = False
  compensation_is_not_illusory = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (4.2, sim 0.905): When a land acquisition involves multiple parcels, may the compensation rates differ for parcels that differ in material characteristics such as location, quality, category or development potential?
`IF land_acquisition_compensation_appeal and lands_share_acquisition and lands_have_material_differences and evidence_supports_differences THEN different_compensation_rates_may_be_set`

**Application**
```
IF land_acquisition_compensation_appeal and lands_share_acquisition and lands_have_material_differences and evidence_supports_differences
  land_acquisition_compensation_appeal = unknown
  lands_share_acquisition = unknown
  lands_have_material_differences = unknown
  evidence_supports_differences = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party is challenging the amount of compensation awarded for land acquired under the Land Acquisition Act.; The parcels of land under consideration were acquired in the same acquisition proceeding (same notification or same public purpose).; The parcels differ in at least one of the following material respects: physical location (e.g., proximity to road or highway), soil quality, existing use, category (agricultural vs. cultivated vs. waste), or development potential.; The record contains reliable evidence (e.g., sale deeds, expert reports, belt classifications, comparable awards) that demonstrates the existence of the material differences identified.

**Rule** (4.4, sim 0.894): When a party seeks enhanced compensation in a land‑acquisition proceeding, what evidentiary requirement must be satisfied for the court to increase the award?
`IF compensation_enhancement_claim and evidence_of_inadequacy THEN enhancement_upheld`

**Application**
```
IF compensation_enhancement_claim and evidence_of_inadequacy
  compensation_enhancement_claim = unknown
  evidence_of_inadequacy = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding involves a claimant asking the court to award a higher amount of compensation than that fixed by the acquiring authority or a lower court.; The claimant has adduced material, admissible evidence – such as comparable sale transactions, expert valuation reports, demonstrated development potential, documented price escalation, income‑capitalisation calculations, or other reliable proof – that shows the existing award does not reflect the market value of the land.

**Court's actual conclusion:** The machinery valuation rules were irrelevant to determining its value at acquisition and therefore did not provide compensation within the constitutional requirement; the acquisition law was unconstitutional.

---
### Issue
A land-acquisition scheme for slum clearance is not invalid merely because it does not provide solatium for compulsory acquisition.

**Rule** (10.6, sim 0.926): Does the omission of solatium, interest, rehabilitation or other ancillary compensation components in a statutory acquisition or related scheme, when the scheme provides its own compensation framework, render the scheme unconstitutional under Articles 14, 31 or related provisions?
`IF (statutory_compensation_scheme and omission_of_ancillary_compensation and scheme_is_self_contained_and_rational) THEN omission_not_unconstitutional`

**Application**
```
IF statutory_compensation_scheme and omission_of_ancillary_compensation and scheme_is_self_contained_and_rational
  statutory_compensation_scheme = unknown
  omission_of_ancillary_compensation = True
  scheme_is_self_contained_and_rational = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The acquisition, town‑planning, rehabilitation or related scheme is created by a specific statute that prescribes a compensation mechanism.; The scheme contains its own principles for valuation, vesting or redetermination, and the classification or valuation criteria are intelligible, relevant to the scheme’s purpose and have a reasonable nexus to that purpose.

**Rule** (2.2, sim 0.911): Does the omission of details that are not expressly mandated by the Land Acquisition statutes (such as the executing instrumentality, a development scheme, land type, urgency statement, individual notice, or prescribed form) invalidate a land acquisition notification or proceeding when the statutory minimum notice requirements are satisfied?
`IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute THEN proceeding_valid_despite_omission`

**Application**
```
IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute
  land_acquisition_proceeding = True
  statutory_minimum_notice_given = unknown
  omitted_detail_not_required_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The authority has published the acquisition notice in the Official Gazette (or equivalent official publication) and has displayed public notice of the substance of the acquisition at a convenient place in the locality, as required by Section 4(1) of the Land Acquisition Act or the equivalent provision in the applicable statute.; Any of the following particulars is omitted from the notice or from the proceeding, and the relevant statute does not expressly make that particularity mandatory: (a) the instrumentality (government department or company) that will execute the public purpose; (b) a detailed development or use scheme prepared before the notice; (c) a description of whether the land is arable, waste or non‑arable; (d) an explicit statement of the existence or nature of urgency; (e) individual personal notice to each interested person when a public notice suffices; (f) compliance with a prescribed form (e.g., Form 15 award, contract format) when the substantive requirements of the award or agreement are met.

**Rule** (2.3, sim 0.907): Does a land acquisition that has been lawfully made for a public purpose remain valid despite subsequent changes, transfers, releases, or procedural omissions, absent evidence of mala fides or a colourable private purpose?
`IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object THEN acquisition_remains_valid`

**Application**
```
IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object
  acquisition_lawfully_made_for_public_purpose = True
  no_specific_mala_fides_evidence = unknown
  no_collateral_private_object = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The challenger has not produced factual material showing that the acquiring authority acted with an improper motive or for a private benefit.

**Court's actual conclusion:** The slum-clearance acquisition provisions were intra vires the Constitution notwithstanding the absence of solatium.

---
### Issue
Abolition and vesting do not end the landlord–tenant relationship before the provisions extinguishing that relationship take effect when the governing law preserves mutual rights and those provisions commence later.

**Rule** (2.7, sim 0.912): Does a tenant's or lessee's acquisition of only a part of the landlord's interest, or the holding of lease and mortgage interests by the same person, automatically merge the tenancy/lease and extinguish the landlord‑tenant relationship?
`IF (partial_acquisition_of_landlord_interest) or (lease_and_mortgage_held_by_same_person_without_higher_lower_relation) or (acquisition_of_subordinate_interest_without_intent_to_merge) THEN tenancy_continues_without_merger`

**Application**
```
IF partial_acquisition_of_landlord_interest or lease_and_mortgage_held_by_same_person_without_higher_lower_relation or acquisition_of_subordinate_interest_without_intent_to_merge
  partial_acquisition_of_landlord_interest = unknown
  lease_and_mortgage_held_by_same_person_without_higher_lower_relation = unknown
  acquisition_of_subordinate_interest_without_intent_to_merge = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The tenant or lessee has acquired only some co‑owners' shares or only a portion of the landlord's reversionary interest, not the entire landlord interest in the whole property.; A single person holds both a leasehold interest and a mortgage (or usufructuary mortgage) over the same property, and the lease and mortgage are not in a hierarchical (higher‑lower) relationship as defined under the Transfer of Property Act.; The holder possesses both a superior landlord interest and a subordinate raiyati (or similar) interest in the same land, but there is no clear, express intention to merge the two interests into a single estate.

**Rule** (14.9, sim 0.895): Does a person who continues in possession of premises after the contractual tenancy has ended retain the status of tenant and the statutory protection against eviction under rent‑control legislation, and does that protection extend to the heirs in the absence of a statutory restriction?
`IF (rent_control_law_applies and statutory_definition_includes_continuing_possession and possession_continues_after_contractual_termination and not eviction_decree_or_valid_ground) THEN tenant_protection_applies`

**Application**
```
IF rent_control_law_applies and statutory_definition_includes_continuing_possession and possession_continues_after_contractual_termination and not eviction_decree_or_valid_ground
  rent_control_law_applies = unknown
  statutory_definition_includes_continuing_possession = unknown
  possession_continues_after_contractual_termination = unknown
  eviction_decree_or_valid_ground = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A rent‑control or rent‑restriction statute (e.g., Madhya Pradesh Accommodation Control Act, East Punjab Urban Rent Restriction Act, Rajasthan Premises (Control of Rent and Eviction) Act, Delhi Rent Control Act, etc.) governs the premises.; The statute defines ‘tenant’ to include a person who remains in possession of the premises after the contractual tenancy has been terminated, unless an eviction decree or specific statutory ground is made out.; The occupant remains in actual possession of the premises after the contractual lease or tenancy has been lawfully terminated.; A final decree of eviction has been passed against the occupant, or the landlord has established a ground for eviction that is expressly permitted by the rent‑control statute.

**Rule** (M27, sim 0.891): Does a later‑enacted statute or amendment affect a transfer, right or liability that arose before its commencement when the later law contains no express or necessarily implied retroactive provision?
`IF (later_law_enacted_after_event and event_preceded_later_law and later_law_lacks_express_or_necessary_retroactive_intent) THEN earlier_event_remains_valid`

**Application**
```
IF later_law_enacted_after_event and event_preceded_later_law and later_law_lacks_express_or_necessary_retroactive_intent
  later_law_enacted_after_event = unknown
  event_preceded_later_law = unknown
  later_law_lacks_express_or_necessary_retroactive_intent = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The statute or amendment was enacted or came into force after the date on which the transfer, right, or liability in question arose.; The transfer, right, or liability was created, vested, or completed before the later law became effective.

**Court's actual conclusion:** The landlord–tenant relationship continued after abolition and vesting until the delayed provisions took effect.

---
### Issue
An enhanced compensation valuation that has become final cannot be reopened through execution objections merely because it was reached on an incorrect principle.

**Rule** (45.0, sim 0.916): Does acceptance of a land‑acquisition compensation award without protest (or by a written consent agreement that excludes further claims) preclude a later application for a reference or any claim for additional statutory benefits or enhancement?
`IF (compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)) THEN cannot_seek_reference_or_claim_additional_benefits`

**Application**
```
IF compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)
  compensation_award_accepted_without_protest = False
  consent_award_accepted = unknown
  agreement_excludes_further_claims = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The compensation was determined by a written agreement between the acquiring authority and the landowner, and the award was executed in accordance with that agreement.; The written agreement expressly states that the landowner will not make any further claim for compensation, statutory additions, interest, or any other benefit beyond the amount agreed.

**Rule** (21.3, sim 0.905): Can an executing court reopen or re‑examine a matter that was already finally decided in the proceeding that produced the decree?
`IF execution_proceeding and issue_previously_decided_in_decree_proceeding and same_issue_raised_in_execution THEN issue_cannot_be_reopened_in_execution`

**Application**
```
IF execution_proceeding and issue_previously_decided_in_decree_proceeding and same_issue_raised_in_execution
  execution_proceeding = True
  issue_previously_decided_in_decree_proceeding = True
  same_issue_raised_in_execution = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: same_issue_raised_in_execution

**Rule** (32.5, sim 0.895): Can a confirmed or completed sale of property be set aside solely on the basis of a later higher offer or subsequent increase in value, absent proof of fraud, irregularity, illegality or an inadequate price?
`IF sale_confirmed_or_completed and court_finds_price_adequate and (later_higher_offer_made or later_value_increase) and no_proven_vitiating_defect THEN sale_not_set_aside_due_to_later_offer`

**Application**
```
IF sale_confirmed_or_completed and court_finds_price_adequate and (later_higher_offer_made or later_value_increase) and no_proven_vitiating_defect
  sale_confirmed_or_completed = unknown
  court_finds_price_adequate = unknown
  later_higher_offer_made = unknown
  later_value_increase = unknown
  no_proven_vitiating_defect = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The sale has been confirmed by the competent authority (e.g., court, recovery officer) and, where required, a sale certificate has been issued and the transaction completed.; The court or authority has examined the sale price and concluded that it is adequate in view of valuation material and the competitive process.; There is no evidence of fraud, collusion, material irregularity, illegality, or that the sale price was a throw‑away or otherwise wholly inadequate.

**Court's actual conclusion:** The appellant was bound by the final enhanced valuation, although the additional benefits awarded without jurisdiction could be challenged in execution.

---
### Issue
A deceased coparcener's share, after division from the coparcenary, devolves as separate property under intestate succession, and a widow's inherited share devolves to her heirs when she later dies.

**Rule** (58.0, sim 0.937): When a widow of a coparcener seeks partition of joint‑family property, what share is she entitled to under the statutory widow‑rights regime?
`IF widow_of_coparcener and statutory_widow_rights_apply and partition_proceeding THEN widow_receives_total_share_comprising_notional_partition_share_and_heir_share_if_applicable`

**Application**
```
IF widow_of_coparcener and statutory_widow_rights_apply and partition_proceeding
  widow_of_coparcener = unknown
  statutory_widow_rights_apply = False
  partition_proceeding = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (721.0, sim 0.901): When a female Hindu dies intestate without descendants, does property she inherited from her husband devolve to the husband's heirs as if the husband had died immediately after her?
`IF female_intestate_inherited_from_husband and no_descendants THEN husbands_heirs_determined_as_if_husband_died_immediately_after_female`

**Application**
```
IF female_intestate_inherited_from_husband and no_descendants
  female_intestate_inherited_from_husband = True
  no_descendants = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: no_descendants

**Rule** (135.0, sim 0.886): Does a property that is joint‑family (HUF) property continue to retain its joint‑family character when the family is reduced to a sole coparcener, when family status is severed, or after a partition, absent a legal conversion to individual ownership?
`IF (joint_family_property_exists) and (family_status_severed or sole_coparcener_remains or property_received_on_partition) and not property_converted_to_individual THEN property_retains_joint_family_character`

**Application**
```
IF joint_family_property_exists and (family_status_severed or sole_coparcener_remains or property_received_on_partition) and not property_converted_to_individual
  joint_family_property_exists = True
  family_status_severed = True
  sole_coparcener_remains = True
  property_received_on_partition = True
  property_converted_to_individual = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: property_converted_to_individual

**Court's actual conclusion:** Each daughter received one eighth of the father's half share and one twenty-fourth from the mother's share, for a total of one sixth each. The son received his original one-half share, one eighth from the father's estate and one twenty-fourth from the mother's estate, for a total of two thirds.

---
### Issue
Banks are bound by Reserve Bank directions governing the structure of interest on loans, and courts may disallow interest charged in contravention of those directions notwithstanding the restriction on reopening transactions merely because interest is excessive.

**Rule** (116.0, sim 0.859): In a mortgage recovery suit, how should interest that is subject to a statutory ceiling be calculated with respect to the decree date, and how is interest accruing after the decree to be determined?
`IF mortgage_suit and interest_arrears_subject_to_statutory_ceiling and decree_issued THEN interest_computed_according_to_decree_and_mortgage_procedure`

**Application**
```
IF mortgage_suit and interest_arrears_subject_to_statutory_ceiling and decree_issued
  mortgage_suit = unknown
  interest_arrears_subject_to_statutory_ceiling = True
  decree_issued = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a suit to enforce, foreclose, sell, or redeem a mortgage and seeks recovery of the principal amount secured by that mortgage.; The trial court has passed a decree (preliminary or final) fixing the principal amount due under the mortgage.

**Rule** (M0, sim 0.855): Can a High Court exercising second‑appellate or statutory revisional jurisdiction overturn concurrent factual findings of lower courts when those findings are supported by the record, not perverse, and no substantial question of law is raised?
`IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law THEN high_court_may_not_interfere_with_concurrent_findings`

**Application**
```
IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law
  second_appeal = unknown
  revisional_jurisdiction = unknown
  concurrent_factual_findings = unknown
  findings_supported_by_evidence = unknown
  findings_not_perverse = unknown
  no_substantial_question_of_law = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The trial court and the first appellate court (or equivalent lower authority) have arrived at the same factual conclusions.; The concurrent factual findings are backed by material evidence in the record and are not based on speculation or lack of proof.; The findings are not perverse; i.e., they are not contrary to logic, the evidence, or established law.; No substantial question of law, as defined by Section 100 CPC, is raised that warrants the High Court’s intervention.

**Rule** (0.6, sim 0.853): When may a higher court exercising supervisory, revisional or judicial‑review jurisdiction set aside or correct a decision of a lower court, tribunal or authority?
`IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction) THEN higher_court_may_set_aside_or_correct_decision`

**Application**
```
IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction)
  higher_court_review = unknown
  lower_authority_misapplied_law = unknown
  lower_authority_ignored_relevant_jurisdictional_fact = unknown
  lower_authority_exceeded_jurisdiction = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a supervisory, revisional, writ‑review or judicial‑review proceeding before a High Court, Supreme Court or other court with authority to examine the act of a subordinate authority.

**Court's actual conclusion:** Banks must follow applicable Reserve Bank directions, and a court may disallow interest charged contrary to them despite Section 21-A of the Banking Regulation Act, 1949.

---
### Issue
Court procedures should require reliable service, authentication, identification, and dating of documents filed in proceedings so as to reduce the risk of record tampering.

**Rule** (1096.0, sim 0.840): When is an affidavit's verification defective for the purpose of evidentiary admissibility?
`IF court_affidavit_evidence and (verification_not_distinguish_personal_knowledge or verification_not_disclose_information_source) THEN affidavit_defective`

**Application**
```
IF court_affidavit_evidence and (verification_not_distinguish_personal_knowledge or verification_not_disclose_information_source)
  court_affidavit_evidence = unknown
  verification_not_distinguish_personal_knowledge = unknown
  verification_not_disclose_information_source = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The document is an affidavit tendered as evidence before a court.

**Rule** (989.0, sim 0.839): In civil proceedings, when the dispute involves material facts and the pleadings or documents are central to the issue, must the court actively use its procedural powers to ascertain the truth?
`IF civil_proceeding and (material_factual_dispute or pleadings_or_documents_material_to_dispute) THEN court_must_actively_seek_truth_within_procedural_law`

**Application**
```
IF civil_proceeding and (material_factual_dispute or pleadings_or_documents_material_to_dispute)
  civil_proceeding = True
  material_factual_dispute = True
  pleadings_or_documents_material_to_dispute = True
=> condition True; THEN court_must_actively_seek_truth_within_procedural_law
```
**Conclusion:** court_must_actively_seek_truth_within_procedural_law
Would change if: civil_proceeding

**Rule** (1.6, sim 0.838): When can the testimony of an approver or accomplice be relied upon to sustain a conviction?
`IF approver_testimony_used and approver_reliable and material_corroboration_present THEN conviction_supported_by_approver_testimony`

**Application**
```
IF approver_testimony_used and approver_reliable and material_corroboration_present
  approver_testimony_used = unknown
  approver_reliable = unknown
  material_corroboration_present = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The prosecution relied on the testimony of an accomplice who has turned approver (i.e., admitted participation and testified against co‑accused).; The approver's account is found to be reliable – it is not inherently improbable, the approver has not been shown to have given false evidence, and the court is satisfied that the testimony is trustworthy.; Independent evidence (e.g., forensic, medical, recovered weapons, eyewitnesses, documentary proof) corroborates the approver's statements on material particulars that connect each accused with the crime.

**Court's actual conclusion:** The Court directed the Registry to send the judgment to the relevant government department and the High Court so that appropriate procedural rules could be made, and requested the High Court to give the matter immediate attention and arrange periodic inspection of subordinate courts.

---
### Issue
A subsequent transferee need not have the later transfer formally cancelled for a court to declare it not binding in a specific-performance suit when the transfer is directly in issue and the parties have litigated it.

**Rule** (41.0, sim 0.901): Can a court decide or grant relief on an issue or ground that was not specifically pleaded or formally framed when the parties were aware of the dispute, had a chance to present evidence, and suffered no prejudice?
`IF issue_not_specifically_pleaded_or_framed and parties_knew_issue_was_in_dispute and parties_had_opportunity_to_present_evidence and no_prejudice_to_any_party THEN unpleaded_issue_may_be_decided`

**Application**
```
IF issue_not_specifically_pleaded_or_framed and parties_knew_issue_was_in_dispute and parties_had_opportunity_to_present_evidence and no_prejudice_to_any_party
  issue_not_specifically_pleaded_or_framed = False
  parties_knew_issue_was_in_dispute = True
  parties_had_opportunity_to_present_evidence = True
  no_prejudice_to_any_party = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (18.2, sim 0.896): When a transfer of immovable property is made during pending litigation concerning that property, does the transfer remain effective and, if so, is it subject to the outcome of the litigation?
`IF property_litigation_pending and transfer_during_litigation and transferor_is_party_to_litigation THEN transferee_title_subject_to_litigation_outcome`

**Application**
```
IF property_litigation_pending and transfer_during_litigation and transferor_is_party_to_litigation
  property_litigation_pending = True
  transfer_during_litigation = True
  transferor_is_party_to_litigation = True
=> condition True; THEN transferee_title_subject_to_litigation_outcome
```
**Conclusion:** transferee_title_subject_to_litigation_outcome
Would change if: property_litigation_pending; transfer_during_litigation; transferor_is_party_to_litigation

**Rule** (18.7, sim 0.888): Does a transfer or assignment of an interest in immovable property made during the pendency of a non‑collusive suit that directly concerns rights in that property, without the court’s permission, affect the rights determined by the suit or give the transferee an automatic right to be impleaded?
`IF non_collusive_property_rights_suit_pending and interest_transferred_during_suit_without_court_permission THEN transfer_subject_to_decree_rights`

**Application**
```
IF non_collusive_property_rights_suit_pending and interest_transferred_during_suit_without_court_permission
  non_collusive_property_rights_suit_pending = unknown
  interest_transferred_during_suit_without_court_permission = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A civil suit is pending that directly and specifically concerns rights in a particular immovable property, and the suit is not collusive.; An interest in the disputed immovable property is transferred, assigned, or otherwise dealt with while the suit is pending, and the transfer is made without obtaining leave or authority of the court.

**Court's actual conclusion:** The High Court erred in holding that the trial court could not declare the later sale deeds not binding in the absence of a specific prayer for their cancellation; the trial court’s decree was restored.

---
### Issue
An award of an inter-State water disputes tribunal may be challenged before the Supreme Court by special leave.

**Rule** (720.0, sim 0.887): Can the Supreme Court adjudicate jurisdictional questions of a statutory tribunal while it lacks jurisdiction to decide the merits of a dispute referred to that tribunal?
`IF appeal_challenges_tribunal_jurisdiction and not challenge_merits_of_referred_dispute THEN supreme_court_may_determine_tribunal_jurisdiction`

**Application**
```
IF appeal_challenges_tribunal_jurisdiction and not challenge_merits_of_referred_dispute
  appeal_challenges_tribunal_jurisdiction = True
  challenge_merits_of_referred_dispute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appeal seeks a decision on the substantive merits of a dispute that has been referred to a tribunal under a statutory scheme (e.g., the Inter‑State Water Disputes Act).

**Rule** (7.8, sim 0.858): Can an interlocutory or remand order that does not terminate the proceedings be challenged in an appeal from the final judgment, even if no appeal was taken against that order earlier?
`IF appeal_from_final_judgment and earlier_interlocutory_order and order_did_not_terminate_proceedings and not challenge_precluded_by_merits_decision THEN earlier_interlocutory_order_may_be_challenged_in_final_appeal`

**Application**
```
IF appeal_from_final_judgment and earlier_interlocutory_order and order_did_not_terminate_proceedings and not challenge_precluded_by_merits_decision
  appeal_from_final_judgment = True
  earlier_interlocutory_order = unknown
  order_did_not_terminate_proceedings = unknown
  challenge_precluded_by_merits_decision = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: There exists a prior order (e.g., remand, remittal, condonation of delay, or other interlocutory determination) issued in the same litigation before the final judgment.; The interlocutory order did not finally dispose of or terminate the proceeding; further proceedings continued after it.

**Rule** (40.0, sim 0.856): May an appellate court entertain a new pure question of law that relies solely on facts already admitted or undisputed, without requiring additional factual investigation or causing prejudice to the opposite party?
`IF appeal_stage and pure_question_of_law and facts_admitted_or_undisputed and no_prejudice_to_opposing_party THEN appellate_court_may_consider_new_legal_ground`

**Application**
```
IF appeal_stage and pure_question_of_law and facts_admitted_or_undisputed and no_prejudice_to_opposing_party
  appeal_stage = True
  pure_question_of_law = unknown
  facts_admitted_or_undisputed = unknown
  no_prejudice_to_opposing_party = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The issue raised is a question of law that does not require any determination of disputed facts.; All factual premises on which the legal question depends have been admitted by the parties or are undisputed in the record.; Allowing the new legal point would not unfairly surprise or prejudice the opposite party.

**Court's actual conclusion:** The appeals by special leave were maintainable.

---
### Issue
A civil court may not determine whether compensation should be enhanced or award statutory benefits when no valid reference is available.

**Rule** (11.9, sim 0.914): Can a civil court entertain a suit that challenges the validity, legality, or seeks injunction/compensation related to a land acquisition that is governed by a comprehensive statutory acquisition scheme?
`IF civil_suit_challenges_acquisition and acquisition_governed_by_comprehensive_statute THEN civil_court_lacks_jurisdiction`

**Application**
```
IF civil_suit_challenges_acquisition and acquisition_governed_by_comprehensive_statute
  civil_suit_challenges_acquisition = False
  acquisition_governed_by_comprehensive_statute = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (45.0, sim 0.900): Does acceptance of a land‑acquisition compensation award without protest (or by a written consent agreement that excludes further claims) preclude a later application for a reference or any claim for additional statutory benefits or enhancement?
`IF (compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)) THEN cannot_seek_reference_or_claim_additional_benefits`

**Application**
```
IF compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)
  compensation_award_accepted_without_protest = True
  consent_award_accepted = True
  agreement_excludes_further_claims = unknown
=> condition True; THEN cannot_seek_reference_or_claim_additional_benefits
```
**Conclusion:** cannot_seek_reference_or_claim_additional_benefits
Would change if: compensation_award_accepted_without_protest + consent_award_accepted

**Rule** (11.7, sim 0.892): Does a civil court have jurisdiction to decide a question that a statute expressly assigns to a designated authority whose decision is final or whose decision‑making power is exclusive?
`IF civil_suit_seeks_statutory_question and statutory_authority_has_exclusive_final_decision_power THEN civil_court_lacks_jurisdiction`

**Application**
```
IF civil_suit_seeks_statutory_question and statutory_authority_has_exclusive_final_decision_power
  civil_suit_seeks_statutory_question = True
  statutory_authority_has_exclusive_final_decision_power = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The statute confers exclusive jurisdiction on that authority to decide the question and either makes its decision final (no further judicial review) or expressly bars civil courts from entertaining the question.

**Court's actual conclusion:** The civil court lacked jurisdiction to assess the adequacy of compensation, determine higher compensation, or award statutory benefits.

---
### Issue
Vesting an evacuee’s interest in village common land in a custodian does not enlarge that interest or permit the custodian to allot the land for separate or exclusive use.

**Rule** (255.0, sim 0.893): Does a statutory vesting of village/common land in the State or Government automatically extinguish pre‑existing community rights over that land?
`IF land_is_communal and land_has_longstanding_community_use and statutory_transfer_vests_title_to_state and not written_conversion_direction and community_rights_not_created_by_landholder THEN community_rights_survive`

**Application**
```
IF land_is_communal and land_has_longstanding_community_use and statutory_transfer_vests_title_to_state and not written_conversion_direction and community_rights_not_created_by_landholder
  land_is_communal = True
  land_has_longstanding_community_use = unknown
  statutory_transfer_vests_title_to_state = False
  written_conversion_direction = unknown
  community_rights_not_created_by_landholder = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (2.1, sim 0.893): Does a former owner, intermediary or claimant have any right to obtain restitution, possession, injunction or execution of a decree based on pre‑acquisition rights after the land has been compulsorily acquired, possession taken and the estate vested in the State?
`IF (land_acquisition_completed and possession_taken and land_vested_in_state and claim_seeks_restoration_or_possession_or_injunction_or_execution) THEN claim_unavailable`

**Application**
```
IF land_acquisition_completed and possession_taken and land_vested_in_state and claim_seeks_restoration_or_possession_or_injunction_or_execution
  land_acquisition_completed = unknown
  possession_taken = unknown
  land_vested_in_state = unknown
  claim_seeks_restoration_or_possession_or_injunction_or_execution = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The compulsory acquisition process, including notification and award, has been lawfully completed.; The acquiring authority has taken physical possession of the land and delivered it to the State or a public body.; By operation of the applicable land‑reform or acquisition statute, the estate and all rights in the land have vested in the State free from encumbrances.; The proceeding seeks either (a) restitution or return of the land, (b) a decree of possession in favour of the former owner/intermediary, (c) an injunction restraining the State or its agency, or (d) execution of a decree based on rights that existed before vesting.

**Rule** (M22, sim 0.885): In land‑ceiling or agricultural‑holding proceedings, when must land held by a member of the statutory family/unit (including spouses, minor children, adult sons, or a transferee) be aggregated into the family’s/ unit’s holding for the purpose of determining the ceiling, and what exceptions prevent such aggregation?
`IF (land_ceiling_proceeding and member_of_statutory_family and land_held_by_member) and not (transfer_pre_cutoff and transfer_excluded_by_statute) and not (transfer_post_cutoff and qualifying_protected_transfer) THEN land_included_in_family_holding_for_ceiling`

**Application**
```
IF (land_ceiling_proceeding and member_of_statutory_family and land_held_by_member) and not (transfer_pre_cutoff and transfer_excluded_by_statute) and not (transfer_post_cutoff and qualifying_protected_transfer)
  land_ceiling_proceeding = unknown
  member_of_statutory_family = unknown
  land_held_by_member = unknown
  transfer_pre_cutoff = unknown
  transfer_excluded_by_statute = unknown
  transfer_post_cutoff = unknown
  qualifying_protected_transfer = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is being conducted under a land‑ceiling, agricultural‑holding or similar statutory scheme to determine the permissible area of land for a family or unit.; The person who holds the land is a member of the family or unit defined by the relevant statute (e.g., spouse, minor child, adult son, or any other person falling within the statutory definition of family/person).; The land in question is owned, possessed or otherwise held by that family member, whether as separate property, by purchase, gift, inheritance, or under a contract of sale.

**Court's actual conclusion:** The custodian could not free the evacuee’s interest from its limitations or allot the common lands for the separate or exclusive use of displaced persons.

---
### Issue
An appellate court may decline to increase an interest rate reduced by the lower court where the reduction is reasonable in the circumstances of the case.

**Rule** (M5, sim 0.906): When may an appellate court reverse an acquittal on appeal?
`IF appeal_against_acquittal and trial_court_view_reasonably_possible and not compelling_reason_to_reverse THEN acquittal_upheld`

**Application**
```
IF appeal_against_acquittal and trial_court_view_reasonably_possible and not compelling_reason_to_reverse
  appeal_against_acquittal = False
  trial_court_view_reasonably_possible = False
  compelling_reason_to_reverse = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: appeal_against_acquittal + trial_court_view_reasonably_possible

**Rule** (17.0, sim 0.906): When may a higher court lawfully interfere with a lower court's discretionary decision?
`IF lower_court_exercised_discretion and not (discretion_based_on_wrong_principle or discretion_erroneous_law or discretion_arbitrary or discretion_capricious or discretion_perverse or relevant_matters_not_considered or jurisdictional_error) THEN higher_court_interference_is_unjustified`

**Application**
```
IF lower_court_exercised_discretion and not (discretion_based_on_wrong_principle or discretion_erroneous_law or discretion_arbitrary or discretion_capricious or discretion_perverse or relevant_matters_not_considered or jurisdictional_error)
  lower_court_exercised_discretion = True
  discretion_based_on_wrong_principle = unknown
  discretion_erroneous_law = unknown
  discretion_arbitrary = unknown
  discretion_capricious = unknown
  discretion_perverse = unknown
  relevant_matters_not_considered = unknown
  jurisdictional_error = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The discretionary decision was founded on an incorrect legal principle or a principle that the law does not permit.; The decision involved a clear error of law (misinterpretation or misapplication of a statutory provision or binding precedent).; The decision was made without a rational basis, showing arbitrariness.; The decision was made in a whimsical or unpredictable manner, lacking consistency with the facts or law.; The decision was contrary to logic or to the purpose of the relevant legal provision, effectively defeating its object.; The lower court failed to take into account material facts, evidence, or legal considerations that it was required to consider.; The lower court acted beyond its jurisdiction, lacked jurisdiction, or committed a material procedural error that affected the exercise of its jurisdiction.

**Rule** (91.0, sim 0.898): When the Supreme Court exercises its discretionary appellate jurisdiction under Article 136, may it refuse to grant relief or interfere with a lower court's decision even though it has identified an error, if the surrounding circumstances do not justify intervention?
`IF supreme_court_discretionary_appeal and lower_court_error_found and circumstances_do_not_warrant_interference THEN supreme_court_may_refuse_appellate_relief`

**Application**
```
IF supreme_court_discretionary_appeal and lower_court_error_found and circumstances_do_not_warrant_interference
  supreme_court_discretionary_appeal = unknown
  lower_court_error_found = unknown
  circumstances_do_not_warrant_interference = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appeal is before the Supreme Court under its discretionary power (e.g., Article 136 special leave or a special appellate power).; The Supreme Court has identified a legal or procedural error in the decision of the lower court.

**Court's actual conclusion:** The Court declined to interfere with the lower court's reduced rate in the exercise of its discretionary appellate jurisdiction, while making clear that this case-specific concession was not a precedent for overriding the governing rule.

---
### Issue
A breach of an undertaking or decree in a civil dispute concerning private rights does not, without sufficient public interest or obstruction of the administration of justice, constitute criminal contempt.

**Rule** (659.0, sim 0.884): Does a failure to comply with a court order amount to contempt when the party has not given a clear undertaking to the court?
`IF contempt_proceeding and order_not_complied and no_clear_undertaking THEN not_contempt`

**Application**
```
IF contempt_proceeding and order_not_complied and no_clear_undertaking
  contempt_proceeding = True
  order_not_complied = True
  no_clear_undertaking = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: no_clear_undertaking

**Rule** (88.0, sim 0.881): Does a wilful breach of an express undertaking given to a court constitute civil contempt?
`IF contempt_proceeding and clear_express_undertaking_given_to_court and wilful_breach_by_party THEN civil_contempt_established`

**Application**
```
IF contempt_proceeding and clear_express_undertaking_given_to_court and wilful_breach_by_party
  contempt_proceeding = True
  clear_express_undertaking_given_to_court = True
  wilful_breach_by_party = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The party intentionally and deliberately failed to perform the undertaking, with the purpose of disobeying the court’s direction.

**Rule** (92.0, sim 0.880): When does a contempt petition fail for lack of an independent basis of contempt?
`IF contempt_petition_filed and not (wilful_or_intentional_violation_of_order_found or contemptuous_conduct_found or underlying_appeal_leaves_contempt_issue) THEN contempt_petition_dismissed`

**Application**
```
IF contempt_petition_filed and not (wilful_or_intentional_violation_of_order_found or contemptuous_conduct_found or underlying_appeal_leaves_contempt_issue)
  contempt_petition_filed = unknown
  wilful_or_intentional_violation_of_order_found = True
  contemptuous_conduct_found = True
  underlying_appeal_leaves_contempt_issue = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The alleged breach could at most amount to civil contempt; it did not warrant criminal contempt proceedings on these facts.

---
### Issue
A person has no fundamental right to conduct street trading in a manner that obstructs public passage or creates insanitary conditions, and a municipal authority may prohibit that trade to prevent those harms.

**Rule** (605.0, sim 0.876): Can reasonable restrictions on the fundamental right to street vending be imposed through non‑statutory administrative schemes when no statutory law or subordinate legislation exists?
`IF vending_restrictions_imposed_by_nonstatutory_scheme and no_statutory_or_subordinate_vending_law_exists THEN restrictions_on_street_vending_are_invalid_without_statutory_authority`

**Application**
```
IF vending_restrictions_imposed_by_nonstatutory_scheme and no_statutory_or_subordinate_vending_law_exists
  vending_restrictions_imposed_by_nonstatutory_scheme = True
  no_statutory_or_subordinate_vending_law_exists = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: There is no enacted statute, municipal act provision, or delegated bye‑law that lawfully governs street vending in the concerned jurisdiction.

**Rule** (23.9, sim 0.856): Does a statutory or customary restriction on acquisition, holding, disposal or enjoyment of property that is based solely on geographic proximity or that applies to a broad area without individualized assessment and without a reasonable public‑interest justification constitute an unreasonable restriction under Article 19(1)(f) and 19(5) of the Constitution?
`IF (constitutional_challenge_to_property_right and ((restriction_based_on_geographic_proximity and not justified_by_general_public_interest) or (restriction_applies_without_individual_assessment and no_objection_process))) THEN property_restriction_is_unreasonable`

**Application**
```
IF constitutional_challenge_to_property_right and ((restriction_based_on_geographic_proximity and not justified_by_general_public_interest) or (restriction_applies_without_individual_assessment and no_objection_process))
  constitutional_challenge_to_property_right = unknown
  restriction_based_on_geographic_proximity = unknown
  justified_by_general_public_interest = True
  restriction_applies_without_individual_assessment = True
  no_objection_process = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party has challenged a law, regulation, or custom on the ground that it infringes the constitutional right to acquire, hold, dispose of or enjoy property under Article 19(1)(f).; The statute or regulation provides no mechanism for affected persons to object, present evidence, or demonstrate that their particular land is exempt.

**Rule** (790.0, sim 0.856): Does the fundamental right to carry on a trade under Article 19(1)(g) protect street vending on public streets, and does it include an unrestricted right to occupy a specific spot?
`IF public_street_vending_case and legitimate_trade THEN vending_right_is_protected_subject_to_reasonable_restrictions_without_fixed_spot`

**Application**
```
IF public_street_vending_case and legitimate_trade
  public_street_vending_case = True
  legitimate_trade = True
=> condition True; THEN vending_right_is_protected_subject_to_reasonable_restrictions_without_fixed_spot
```
**Conclusion:** vending_right_is_protected_subject_to_reasonable_restrictions_without_fixed_spot
Would change if: public_street_vending_case; legitimate_trade

**Court's actual conclusion:** The vendors had no fundamental right to conduct street trading in the manner at issue, and the committee could prohibit the trade under its street-control power.

---
### Issue
A second appellate court may not reverse a subordinate appellate judgment without formulating and deciding a substantial question of law.

**Rule** (0.4, sim 0.952): Does a High Court exercising second‑appellate jurisdiction under Section 100 of the Code of Civil Procedure have to formulate a substantial question of law before hearing the appeal and decide the appeal only on that formulated question?
`IF second_appeal and (not substantial_question_formulated_before_hearing or decision_on_facts_without_substantial_question) THEN second_appeal_judgment_invalid`

**Application**
```
IF second_appeal and (not substantial_question_formulated_before_hearing or decision_on_facts_without_substantial_question)
  second_appeal = unknown
  substantial_question_formulated_before_hearing = False
  decision_on_facts_without_substantial_question = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a second appeal under Section 100 of the Code of Civil Procedure.

**Rule** (0.8, sim 0.945): Does a second appeal under Section 100 of the Code of Civil Procedure involve a substantial question of law, or is it limited to mere factual appreciation, application of settled law, or a plainly untenable plea?
`IF second_appeal and (issue_is_only_factual_appreciation or issue_is_application_of_settled_law or issue_is_plainly_untenable) THEN substantial_question_of_law_is_false`

**Application**
```
IF second_appeal and (issue_is_only_factual_appreciation or issue_is_application_of_settled_law or issue_is_plainly_untenable)
  second_appeal = unknown
  issue_is_only_factual_appreciation = unknown
  issue_is_application_of_settled_law = unknown
  issue_is_plainly_untenable = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a second appeal filed under Section 100 of the Code of Civil Procedure (or the equivalent statutory provision).

**Rule** (5.0, sim 0.923): Does a first appellate court that fails to independently assess the evidence, address the material issues/points for determination, and give reasoned findings render its judgment unsustainable?
`IF first_appeal and appellate_court_fails_to_address_issues_or_evidence_or_give_reasons THEN appellate_judgment_unsustainable`

**Application**
```
IF first_appeal and appellate_court_fails_to_address_issues_or_evidence_or_give_reasons
  first_appeal = unknown
  appellate_court_fails_to_address_issues_or_evidence_or_give_reasons = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appeal is a first appeal under Section 96 of the Code of Civil Procedure (or the equivalent provision for the relevant statute) from an original decree or trial judgment.; The appellate court did not independently assess the material evidence, did not formulate and decide all points for determination or material issues raised by the parties, and/or did not provide a reasoned explanation for its findings or for reversing the trial court’s conclusions.

**Court's actual conclusion:** The High Court’s decision was vitiated because it reversed the concurrent judgments without first formulating and deciding a substantial question of law.

---
### Issue
Concurrent findings that a landlord has a bona fide personal requirement should not be disturbed without an appropriate basis for doing so.

**Rule** (48.0, sim 0.953): When may an appellate court disturb a lower‑court’s concurrent factual finding (e.g., landlord’s bona‑fide need, comparative hardship, rent default, acquiescence, etc.) in a landlord‑tenant eviction matter?
`IF appeal_challenges_concurrent_factual_finding and lower_court_finding_supported_by_evidence and not (finding_is_perverse or legal_error_or_misinterpretation or manifest_defect) THEN lower_court_finding_stands`

**Application**
```
IF appeal_challenges_concurrent_factual_finding and lower_court_finding_supported_by_evidence and not (finding_is_perverse or legal_error_or_misinterpretation or manifest_defect)
  appeal_challenges_concurrent_factual_finding = True
  lower_court_finding_supported_by_evidence = unknown
  finding_is_perverse = False
  legal_error_or_misinterpretation = False
  manifest_defect = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The factual finding was based on material evidence, inspections, commissions or statutory criteria and was not shown to be unsupported.

**Rule** (M1, sim 0.932): Does the existence of alternative accommodation defeat a landlord’s claim for eviction on the ground of a bona‑fide personal or business requirement?
`IF landlord_eviction_claim and landlord_claims_bona_fide_need and alternative_accommodation_exists and not (alternative_accommodation_owned_by_landlord and alternative_accommodation_reasonably_suitable) THEN eviction_claim_succeeds`

**Application**
```
IF landlord_eviction_claim and landlord_claims_bona_fide_need and alternative_accommodation_exists and not (alternative_accommodation_owned_by_landlord and alternative_accommodation_reasonably_suitable)
  landlord_eviction_claim = unknown
  landlord_claims_bona_fide_need = True
  alternative_accommodation_exists = unknown
  alternative_accommodation_owned_by_landlord = unknown
  alternative_accommodation_reasonably_suitable = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is brought by the landlord seeking possession of premises on the ground of personal occupation or business use.; There is at least one other premises that the landlord could potentially occupy instead of the premises sought.

**Rule** (3.6, sim 0.926): Does a landlord's claim of personal residential requirement remain a valid ground for eviction when the eviction order also cites demolition, reconstruction, or planned alterations?
`IF eviction_proceeding and landlord_bona_fide_personal_requirement_primary and (demolition_reconstruction_ground_mentioned or planned_alterations_before_occupation) and landlord_bona_fide_need_assessed THEN eviction_allowed_on_personal_requirement`

**Application**
```
IF eviction_proceeding and landlord_bona_fide_personal_requirement_primary and (demolition_reconstruction_ground_mentioned or planned_alterations_before_occupation) and landlord_bona_fide_need_assessed
  eviction_proceeding = unknown
  landlord_bona_fide_personal_requirement_primary = unknown
  demolition_reconstruction_ground_mentioned = unknown
  planned_alterations_before_occupation = unknown
  landlord_bona_fide_need_assessed = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The landlord has instituted a proceeding seeking possession of the premises under a rent‑control or accommodation‑control statute.; The landlord’s personal residential requirement is the substantive primary basis of the eviction order, not a subsidiary or secondary ground.; A rent‑control authority or court has examined the totality of relevant circumstances (e.g., landlord’s financial capacity, intention, building condition, lack of alternative accommodation) and found the landlord’s need to be bona‑fide.

**Court's actual conclusion:** The finding of bona fide personal requirement was left undisturbed, and the appeal was dismissed.

---
### Issue
A prosecution cannot rely on recovered weapons to establish their connection to an offence when the evidence does not link them to it, and withholding vital forensic evidence warrants an adverse inference.

**Rule** (M8, sim 0.898): When does the prosecution’s evidence fail to establish an accused’s participation in a criminal offence beyond reasonable doubt, requiring the court to give the benefit of doubt and set aside the conviction or uphold an acquittal?
`IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld`

**Application**
```
IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation
  criminal_proceeding = True
  evidence_unreliable_and_insufficient_to_establish_participation = True
=> condition True; THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld
```
**Conclusion:** benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld
Would change if: criminal_proceeding; evidence_unreliable_and_insufficient_to_establish_participation

**Rule** (9.7, sim 0.897): Can a criminal conviction be sustained when the prosecution evidence is unreliable, contradictory, incomplete, or fails to establish the essential elements of the offence?
`IF criminal_appeal_or_prosecution and (essential_prosecution_elements_unproved or prosecution_evidence_unreliable or unexplained_fir_transmission_delay or charge_not_framed or evidence_lacks_key_elements_of_offence or material_witness_contradictions or investigative_gaps_or_inadequate_corrob or recovered_items_lacked_identifying_features or confession_not_voluntary or weapon_location_not_exclusively_known) THEN conviction_not_sustained_and_acquittal`

**Application**
```
IF criminal_appeal_or_prosecution and (essential_prosecution_elements_unproved or prosecution_evidence_unreliable or unexplained_fir_transmission_delay or charge_not_framed or evidence_lacks_key_elements_of_offence or material_witness_contradictions or investigative_gaps_or_inadequate_corrob or recovered_items_lacked_identifying_features or confession_not_voluntary or weapon_location_not_exclusively_known)
  criminal_appeal_or_prosecution = unknown
  essential_prosecution_elements_unproved = unknown
  prosecution_evidence_unreliable = True
  unexplained_fir_transmission_delay = unknown
  charge_not_framed = unknown
  evidence_lacks_key_elements_of_offence = True
  material_witness_contradictions = unknown
  investigative_gaps_or_inadequate_corrob = True
  recovered_items_lacked_identifying_features = True
  confession_not_voluntary = unknown
  weapon_location_not_exclusively_known = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter is a criminal appeal against a conviction, or a trial where a conviction is being sought.

**Rule** (9.0, sim 0.887): Can a criminal conviction be sustained when the prosecution's case rests on witness testimony that is unreliable, uncorroborated, or materially contradicted and no independent evidence corroborates the material particulars of that testimony?
`IF conviction_relies_on_witness_testimony and witness_testimony_unreliable and not independent_corrobation_exists THEN conviction_unsustainable`

**Application**
```
IF conviction_relies_on_witness_testimony and witness_testimony_unreliable and not independent_corrobation_exists
  conviction_relies_on_witness_testimony = unknown
  witness_testimony_unreliable = unknown
  independent_corrobation_exists = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The prosecution's case for the conviction is based primarily or solely on the oral or written testimony of one or more witnesses (e.g., accomplice, eyewitness, dying declaration, child, interested or partisan witness) rather than on independent forensic, documentary or other reliable evidence.; The witness's account is found to be materially inconsistent, contradictory, improved, improbable, influenced by interest/hostility, made under doubtful circumstances (such as darkness, delay, possible tutoring, medical incapacity), or otherwise lacking credibility as assessed by the court.

**Court's actual conclusion:** The recovered weapons were not linked to the offence, and an adverse inference had to be drawn against the prosecution for withholding vital forensic evidence.

---
### Issue
A compensation officer’s authority to determine proprietary rights in property vested in the State does not extend to deciding competing private claims to the compensation based on rival titles.

**Rule** (2.1, sim 0.896): Does a former owner, intermediary or claimant have any right to obtain restitution, possession, injunction or execution of a decree based on pre‑acquisition rights after the land has been compulsorily acquired, possession taken and the estate vested in the State?
`IF (land_acquisition_completed and possession_taken and land_vested_in_state and claim_seeks_restoration_or_possession_or_injunction_or_execution) THEN claim_unavailable`

**Application**
```
IF land_acquisition_completed and possession_taken and land_vested_in_state and claim_seeks_restoration_or_possession_or_injunction_or_execution
  land_acquisition_completed = True
  possession_taken = unknown
  land_vested_in_state = True
  claim_seeks_restoration_or_possession_or_injunction_or_execution = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The acquiring authority has taken physical possession of the land and delivered it to the State or a public body.; The proceeding seeks either (a) restitution or return of the land, (b) a decree of possession in favour of the former owner/intermediary, (c) an injunction restraining the State or its agency, or (d) execution of a decree based on rights that existed before vesting.

**Rule** (11.4, sim 0.891): Does a civil court have jurisdiction to entertain a suit when the relief sought depends on a determination of rights, status or title that is expressly or impliedly assigned to a revenue court or other designated statutory authority?
`IF civil_suit and claim_requires_determination_of_rights_or_status_exclusively_by_revenue_or_designated_authority THEN civil_court_lacks_jurisdiction`

**Application**
```
IF civil_suit and claim_requires_determination_of_rights_or_status_exclusively_by_revenue_or_designated_authority
  civil_suit = False
  claim_requires_determination_of_rights_or_status_exclusively_by_revenue_or_designated_authority = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (11.7, sim 0.889): Does a civil court have jurisdiction to decide a question that a statute expressly assigns to a designated authority whose decision is final or whose decision‑making power is exclusive?
`IF civil_suit_seeks_statutory_question and statutory_authority_has_exclusive_final_decision_power THEN civil_court_lacks_jurisdiction`

**Application**
```
IF civil_suit_seeks_statutory_question and statutory_authority_has_exclusive_final_decision_power
  civil_suit_seeks_statutory_question = False
  statutory_authority_has_exclusive_final_decision_power = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The compensation officer’s order did not finally determine the competing private claims to compensation, and the civil court could decide which claimant was entitled to it.

---
### Issue
A person whose possession has matured into title by adverse possession may sue for possession after dispossession, but must clearly plead and prove adverse possession, including when the possession became adverse.

**Rule** (1048.0, sim 0.937): Can a person who is in possession of immovable property sue to protect or recover that possession when their rights are infringed or they are dispossessed without due process, irrespective of whether title by adverse possession is perfected?
`IF claimant_was_in_possession and claimant_rights_infringed THEN claimant_may_sue_to_protect_or_restore_possession`

**Application**
```
IF claimant_was_in_possession and claimant_rights_infringed
  claimant_was_in_possession = True
  claimant_rights_infringed = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant's right to continue possession was violated, either by unlawful dispossession, forcible ouster, or any other act without due legal process.

**Rule** (M3, sim 0.925): When does a claimant successfully establish title by adverse possession against the true owner?
`IF adverse_possession_claim and not adverse_possession_elements_proved THEN adverse_possession_claim_fails`

**Application**
```
IF adverse_possession_claim and not adverse_possession_elements_proved
  adverse_possession_claim = False
  adverse_possession_elements_proved = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: adverse_possession_claim

**Rule** (13.4, sim 0.924): In a title‑based suit for possession filed under the post‑1963 limitation framework, does the plaintiff need to prove possession within the limitation period or does the defendant bear the burden of proving adverse possession?
`IF title_based_possession_suit and suit_filed_under_later_limitation_framework and plaintiff_proves_title THEN defendant_must_prove_adverse_possession`

**Application**
```
IF title_based_possession_suit and suit_filed_under_later_limitation_framework and plaintiff_proves_title
  title_based_possession_suit = True
  suit_filed_under_later_limitation_framework = unknown
  plaintiff_proves_title = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** Although a person whose possession has matured into title may sue for possession after being dispossessed, the alternative claim failed because adverse possession was not adequately pleaded or proved.

---
### Issue
A divisional commissioner cannot revise his own order confirming a sale or exercise the authority assigned to the excise commissioner to order forfeiture.

**Rule** (83.0, sim 0.883): Can a statutory, administrative or quasi‑judicial authority review or alter its own final order when the governing law does not expressly confer a power of review?
`IF final_quasi_judicial_order_by_authority and later_action_attempts_to_modify_or_rescind_that_order and not review_power_conferred_by_statute THEN later_action_is_without_jurisdiction`

**Application**
```
IF final_quasi_judicial_order_by_authority and later_action_attempts_to_modify_or_rescind_that_order and not review_power_conferred_by_statute
  final_quasi_judicial_order_by_authority = True
  later_action_attempts_to_modify_or_rescind_that_order = True
  review_power_conferred_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The statute or rule that created the authority expressly provides a power to review, set aside, or modify its own final quasi‑judicial orders.

**Rule** (110.0, sim 0.857): Can a government or higher executive authority direct a statutory authority to act in a manner that is contrary to the authority's enabling statute or prescribed procedure?
`IF (statutory_authority_has_statutory_power_over_action) and (government_or_higher_authority_issues_direction_contrary_to_statutory_purpose_or_without_authorization) THEN direction_is_not_binding_and_action_invalid`

**Application**
```
IF statutory_authority_has_statutory_power_over_action and government_or_higher_authority_issues_direction_contrary_to_statutory_purpose_or_without_authorization
  statutory_authority_has_statutory_power_over_action = False
  government_or_higher_authority_issues_direction_contrary_to_statutory_purpose_or_without_authorization = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: statutory_authority_has_statutory_power_over_action

**Rule** (32.5, sim 0.856): Can a confirmed or completed sale of property be set aside solely on the basis of a later higher offer or subsequent increase in value, absent proof of fraud, irregularity, illegality or an inadequate price?
`IF sale_confirmed_or_completed and court_finds_price_adequate and (later_higher_offer_made or later_value_increase) and no_proven_vitiating_defect THEN sale_not_set_aside_due_to_later_offer`

**Application**
```
IF sale_confirmed_or_completed and court_finds_price_adequate and (later_higher_offer_made or later_value_increase) and no_proven_vitiating_defect
  sale_confirmed_or_completed = unknown
  court_finds_price_adequate = unknown
  later_higher_offer_made = unknown
  later_value_increase = unknown
  no_proven_vitiating_defect = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The sale has been confirmed by the competent authority (e.g., court, recovery officer) and, where required, a sale certificate has been issued and the transaction completed.; The court or authority has examined the sale price and concluded that it is adequate in view of valuation material and the competitive process.

**Court's actual conclusion:** The divisional commissioner lacked authority to cancel the confirmed sale or order forfeiture, and the cancellation was invalid.

---
### Issue
A son's pious obligation to discharge his father's personal debt depends on the debt being vyavaharik and not incurred for an illegal or immoral purpose.

**Rule** (55.0, sim 0.917): Does a joint Hindu family’s property or a son’s post‑partition share remain liable for a debt incurred by the father/manager before partition when the debt is not illegal or immoral and no adequate provision for its repayment was made at partition?
`IF debt_incurred_before_partition and debt_not_illegal_or_immoral and no_adequate_provision_at_partition THEN joint_family_property_or_son_share_liable_for_debt`

**Application**
```
IF debt_incurred_before_partition and debt_not_illegal_or_immoral and no_adequate_provision_at_partition
  debt_incurred_before_partition = unknown
  debt_not_illegal_or_immoral = True
  no_adequate_provision_at_partition = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The debt was incurred by the father or family manager prior to any legal partition of the joint family estate.; Either no partition took place, or the partition deed failed to make a proper and adequate arrangement for the repayment of the debt.

**Rule** (108.0, sim 0.879): When may a manager/father/karta of a joint Hindu family validly alienate joint family property without the express consent of other coparceners?
`IF joint_family_property_alienation_by_manager and (legal_necessity or family_benefit) and transaction_is_prudent and consideration_is_adequate and not_immoral_purpose THEN alienation_is_valid_and_binds_coparceners`

**Application**
```
IF joint_family_property_alienation_by_manager and (legal_necessity or family_benefit) and transaction_is_prudent and consideration_is_adequate and not_immoral_purpose
  joint_family_property_alienation_by_manager = unknown
  legal_necessity = unknown
  family_benefit = unknown
  transaction_is_prudent = unknown
  consideration_is_adequate = unknown
  not_immoral_purpose = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The alienation (sale, surrender, lease, etc.) concerns property that belongs to a joint Hindu family and is executed by the person who is the family’s manager, father or karta.; The manager acted prudently, i.e., the transaction is not a nominal transfer designed to evade creditors or sacrifice the family’s interest.; The price or other consideration received for the alienated property is at least equivalent to its market value or is otherwise sufficient to justify the alienation.

**Rule** (267.0, sim 0.853): Can property acquired by heirs through partition be executed against in a decree for a deceased ancestor's pre‑partition debt without filing a separate suit, and may the court order that execution first target the ancestor's separate property before the heirs' ancestral property?
`IF (decree_against_deceased_ancestor and debt_incurred_before_partition and heirs_are_legal_representatives and heirs_have_acquired_property_by_partition) THEN execution_may_prioritize_ancestor_separate_property_then_heirs_ancestral_property`

**Application**
```
IF decree_against_deceased_ancestor and debt_incurred_before_partition and heirs_are_legal_representatives and heirs_have_acquired_property_by_partition
  decree_against_deceased_ancestor = unknown
  debt_incurred_before_partition = unknown
  heirs_are_legal_representatives = unknown
  heirs_have_acquired_property_by_partition = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A civil decree has been passed against a deceased person (e.g., a father) for a monetary liability.; The liability arose before the estate of the deceased was partitioned among his heirs.; The heirs (e.g., sons) are parties to the execution proceeding as the legal representatives of the deceased.; The heirs have obtained one or more parcels of property as a result of the partition of the deceased’s estate.

**Court's actual conclusion:** The doctrine of pious obligation applies only to a father's debt that is vyavaharik; sons may be liable for their father's personal debt if it is not tainted by illegality or immorality.

---
### Issue
The statutory bar on benami-based title claims against a certified purchaser extends to persons claiming through that purchaser, and the exception for third-party claims does not cover transferees of the real purchaser.

**Rule** (18.3, sim 0.882): Does a transferee acquire enforceable title when the transferor does not possess a valid title at the time of the transfer?
`IF transfer_occurred and transferor_lacks_valid_title THEN transferee_acquires_no_title`

**Application**
```
IF transfer_occurred and transferor_lacks_valid_title
  transfer_occurred = unknown
  transferor_lacks_valid_title = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A conveyance of interest in immovable property (sale, deed, decree, or other transfer) was executed by the transferor in favor of the transferee.; At the time of the transfer, the transferor did not hold a legally enforceable title to the property, either because the transferor never acquired title, the title was void or defeasible under a statutory restriction, the transferor was subject to a pending litigation/lis pendens, or the transfer violated a specific grant or tenancy restriction that renders the conveyance null.

**Rule** (32.0, sim 0.879): Does a statutory bar on civil suits relating to revenue or land transactions apply when the suit is based on grounds that fall outside the specific categories contemplated by the bar?
`IF civil_suit_challenges_revenue_or_land_transaction and statutory_bar_is_invoked and suit_ground_is_outside_prescribed_bar_category THEN civil_suit_is_not_barred_by_statutory_bar`

**Application**
```
IF civil_suit_challenges_revenue_or_land_transaction and statutory_bar_is_invoked and suit_ground_is_outside_prescribed_bar_category
  civil_suit_challenges_revenue_or_land_transaction = True
  statutory_bar_is_invoked = unknown
  suit_ground_is_outside_prescribed_bar_category = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The respondent relies on a specific statutory provision that bars civil court jurisdiction over suits concerning the type of transaction in question.

**Rule** (29.1, sim 0.875): Does a subsequent purchaser who has notice of an earlier contract/agreement enjoy the protection of a bona‑fide purchaser defence (or part‑performance defence) against the enforcement of specific performance of the earlier contract?
`IF later_purchaser_claims_protection and later_purchaser_had_notice_of_earlier_agreement THEN protection_not_granted`

**Application**
```
IF later_purchaser_claims_protection and later_purchaser_had_notice_of_earlier_agreement
  later_purchaser_claims_protection = True
  later_purchaser_had_notice_of_earlier_agreement = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The later purchaser possessed actual or constructive notice (e.g., through direct communication, public notice, registered instruments, or circumstances that would put a reasonable person on inquiry) of a prior contract or agreement concerning the same immovable property.

**Court's actual conclusion:** The plaintiff’s benami-based claim was barred. The statutory protection extends to persons claiming through the certified purchaser, and the exception for third-party claims concerns creditors, not transferees.

---
### Issue
A party may be refused permission to raise on appeal a plea that was not pursued before the intermediate appellate court.

**Rule** (M2, sim 0.948): Can a party raise a defence, claim, or factual contention for the first time on appeal when it was not pleaded, raised, or investigated in any court below?
`IF appellate_proceeding and issue_not_raised_in_lower_courts THEN new_issue_not_open_on_appeal`

**Application**
```
IF appellate_proceeding and issue_not_raised_in_lower_courts
  appellate_proceeding = True
  issue_not_raised_in_lower_courts = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: issue_not_raised_in_lower_courts

**Rule** (6.4, sim 0.920): Can a party raise for the first time before the Supreme Court an issue, plea or argument that was not raised in any court below?
`IF supreme_court_appeal and issue_not_raised_in_lower_courts and not exceptional_ground_exists THEN new_issue_not_entertained`

**Application**
```
IF supreme_court_appeal and issue_not_raised_in_lower_courts and not exceptional_ground_exists
  supreme_court_appeal = unknown
  issue_not_raised_in_lower_courts = False
  exceptional_ground_exists = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (M34, sim 0.915): When may an appellate court admit additional evidence that was not part of the trial record?
`IF (appellate_proceeding and additional_evidence_requested and (appellate_court_requires_evidence_to_pronounce_judgment or trial_court_refused_evidence or evidence_unavailable_despite_due_diligence) and not (evidence_intended_to_fill_gap or evidence_available_earlier_without_preventing_circumstances)) THEN additional_evidence_may_be_admitted`

**Application**
```
IF appellate_proceeding and additional_evidence_requested and (appellate_court_requires_evidence_to_pronounce_judgment or trial_court_refused_evidence or evidence_unavailable_despite_due_diligence) and not (evidence_intended_to_fill_gap or evidence_available_earlier_without_preventing_circumstances)
  appellate_proceeding = True
  additional_evidence_requested = unknown
  appellate_court_requires_evidence_to_pronounce_judgment = unknown
  trial_court_refused_evidence = unknown
  evidence_unavailable_despite_due_diligence = unknown
  evidence_intended_to_fill_gap = unknown
  evidence_available_earlier_without_preventing_circumstances = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party has filed an application to introduce evidence that was not part of the record at the trial stage.; The requested evidence is sought merely to patch a weakness or fill a lacuna in the party’s case.; The evidence was available and could have been produced earlier, and the party was not prevented from doing so.

**Court's actual conclusion:** The Court declined to permit the plaintiff to raise the surety-discharge plea again because it had not been pursued before the High Court and there was no justification for reopening it.

---
### Issue
A party does not waive a property right or act inconsistently merely because another person asserted a different status in separate proceedings.

**Rule** (M19, sim 0.890): Does a prior decision operate as a bar under res judicata when the earlier proceeding did not directly and substantially decide the issue, lacked jurisdiction, involved different parties, or concerned a different subject‑matter?
`IF (prior_proceeding and later_suit_directly_addresses_issue) and (issue_not_directly_substantial or prior_court_lacked_jurisdiction or parties_different or subject_matter_different) THEN prior_decision_not_res_judicata_bar`

**Application**
```
IF (prior_proceeding and later_suit_directly_addresses_issue) and (issue_not_directly_substantial or prior_court_lacked_jurisdiction or parties_different or subject_matter_different)
  prior_proceeding = True
  later_suit_directly_addresses_issue = False
  issue_not_directly_substantial = True
  prior_court_lacked_jurisdiction = unknown
  parties_different = True
  subject_matter_different = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: later_suit_directly_addresses_issue

**Rule** (18.7, sim 0.890): Does a transfer or assignment of an interest in immovable property made during the pendency of a non‑collusive suit that directly concerns rights in that property, without the court’s permission, affect the rights determined by the suit or give the transferee an automatic right to be impleaded?
`IF non_collusive_property_rights_suit_pending and interest_transferred_during_suit_without_court_permission THEN transfer_subject_to_decree_rights`

**Application**
```
IF non_collusive_property_rights_suit_pending and interest_transferred_during_suit_without_court_permission
  non_collusive_property_rights_suit_pending = True
  interest_transferred_during_suit_without_court_permission = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An interest in the disputed immovable property is transferred, assigned, or otherwise dealt with while the suit is pending, and the transfer is made without obtaining leave or authority of the court.

**Rule** (12.12, sim 0.886): Does an earlier civil suit (including representative, dissolution, partition or compromise proceedings) bar a later suit concerning a right, title or claim when the earlier suit did not conclusively decide that specific issue or did not bind the parties or property involved in the later suit?
`IF earlier_suit_exists and later_suit_concerns_right_not_fully_decided_in_earlier and (later_suit_parties_not_bound_by_earlier or subject_property_not_included_in_earlier) THEN later_suit_not_barred_by_res_judicata`

**Application**
```
IF earlier_suit_exists and later_suit_concerns_right_not_fully_decided_in_earlier and (later_suit_parties_not_bound_by_earlier or subject_property_not_included_in_earlier)
  earlier_suit_exists = True
  later_suit_concerns_right_not_fully_decided_in_earlier = True
  later_suit_parties_not_bound_by_earlier = True
  subject_property_not_included_in_earlier = unknown
=> condition True; THEN later_suit_not_barred_by_res_judicata
```
**Conclusion:** later_suit_not_barred_by_res_judicata
Would change if: earlier_suit_exists; later_suit_concerns_right_not_fully_decided_in_earlier

**Court's actual conclusion:** The appellants had not waived their rights or approbated and reprobated; the argument was rejected.

---
### Issue
An unregistered agreement is admissible to evidence a personal covenant that does not create, declare, limit, or extinguish an interest in immovable property, but not to establish an alteration of the instrument’s terms concerning reconveyance.

**Rule** (M14, sim 0.928): Can an unregistered instrument that creates, transfers, or extinguishes rights in immovable property be admitted as evidence to prove the primary transaction it purports to effect?
`IF instrument_affects_immovable_property_rights and registration_required_for_instrument and instrument_is_unregistered THEN instrument_inadmissible_to_prove_primary_transaction`

**Application**
```
IF instrument_affects_immovable_property_rights and registration_required_for_instrument and instrument_is_unregistered
  instrument_affects_immovable_property_rights = True
  registration_required_for_instrument = True
  instrument_is_unregistered = True
=> condition True; THEN instrument_inadmissible_to_prove_primary_transaction
```
**Conclusion:** instrument_inadmissible_to_prove_primary_transaction
Would change if: instrument_affects_immovable_property_rights; registration_required_for_instrument; instrument_is_unregistered

**Rule** (29.8, sim 0.928): Can an unregistered instrument relating to the transfer of immovable property be admitted as evidence of the contract in a suit for specific performance, and if so, for what purpose?
`IF specific_performance_suit and unregistered_transfer_instrument_offered_as_contract_evidence THEN instrument_admissible_as_evidence_of_contract_only`

**Application**
```
IF specific_performance_suit and unregistered_transfer_instrument_offered_as_contract_evidence
  specific_performance_suit = unknown
  unregistered_transfer_instrument_offered_as_contract_evidence = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a suit for specific performance of a contract to transfer immovable property.

**Rule** (29.3, sim 0.918): Can an unregistered document that records a family arrangement concerning partition or severance of joint status be admitted as evidence, and if so, for what purpose?
`IF (unregistered_document and relates_to_partition_or_severance and not allocates_specific_immovable_property) or (unregistered_document and relates_to_partition_or_severance and purpose_is_collateral_possession) THEN document_admissible_only_for_severance_or_collateral_purpose`

**Application**
```
IF (unregistered_document and relates_to_partition_or_severance and not allocates_specific_immovable_property) or (unregistered_document and relates_to_partition_or_severance and purpose_is_collateral_possession)
  unregistered_document = True
  relates_to_partition_or_severance = unknown
  allocates_specific_immovable_property = unknown
  purpose_is_collateral_possession = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The document records an arrangement concerning the division of joint family property or the severance of joint status among co‑parceners.

**Court's actual conclusion:** The agreement was admissible insofar as it evidenced the personal covenant to pay interest, but it could not be used without registration to establish an alteration of the reconveyance terms in the registered instrument.

---
### Issue
The governments should report to the Court on action taken to implement their decisions and the Court's directions.

**Rule** (130.0, sim 0.843): When must a court or tribunal provide reasons for its decision, and what is the consequence of failing to do so?
`IF decision_on_application_or_challenge and material_objection_or_contention_raised and order_without_reasons_addressing_objection THEN order_unsustainable_or_set_aside`

**Application**
```
IF decision_on_application_or_challenge and material_objection_or_contention_raised and order_without_reasons_addressing_objection
  decision_on_application_or_challenge = True
  material_objection_or_contention_raised = unknown
  order_without_reasons_addressing_objection = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The affected party raised a specific, material objection or contention concerning the decision or the facts on which it is based.; The decision was delivered without recorded reasons that explain how the material objection or the material findings were considered.

**Rule** (2.0, sim 0.840): Must an affected person be given notice and a reasonable opportunity to be heard before an administrative, quasi‑judicial or revisional decision that may prejudice his rights is finalized, unless the statute expressly dispenses with such a hearing?
`IF (proceeding_is_administrative_or_quasi_judicial) and (decision_is_adverse) and (person_is_affected) and (statutory_provision_allows_hearing) and (hearing_not_given) THEN affected_person_must_be_given_notice_and_hearing`

**Application**
```
IF proceeding_is_administrative_or_quasi_judicial and decision_is_adverse and person_is_affected and statutory_provision_allows_hearing and hearing_not_given
  proceeding_is_administrative_or_quasi_judicial = True
  decision_is_adverse = unknown
  person_is_affected = unknown
  statutory_provision_allows_hearing = unknown
  hearing_not_given = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The contemplated decision or order would prejudice the legal rights, interests, property, tenancy, lease, or other substantive entitlement of a person.; The person has a sufficient interest (legal, equitable, beneficial or possessory) that may be adversely impacted by the decision.; The statute governing the proceeding does not contain an express provision that dispenses with the requirement of notice and hearing (e.g., no urgency or exemption clause).; The authority made or intended to make the decision without giving the affected person prior notice and a reasonable opportunity to be heard, either orally or in writing.

**Rule** (572.0, sim 0.837): Does a superior court exercising supervisory jurisdiction over a tribunal bind the tribunal to obey its directions?
`IF superior_court_has_supervisory_jurisdiction_over_tribunal and tribunal_receives_direction_from_superior_court THEN tribunal_must_comply_with_direction`

**Application**
```
IF superior_court_has_supervisory_jurisdiction_over_tribunal and tribunal_receives_direction_from_superior_court
  superior_court_has_supervisory_jurisdiction_over_tribunal = unknown
  tribunal_receives_direction_from_superior_court = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A higher court (e.g., a High Court or a territorial superior court) possesses supervisory power over a tribunal under the Constitution or statutory provisions.; The tribunal is issued a clear direction, order, or instruction by that superior court in the course of exercising its supervisory jurisdiction.

**Court's actual conclusion:** The Central Government and the State Government were directed to file affidavits indicating the action taken pursuant to the inter-ministerial decisions and the Court's directions.

---
### Issue
One-sided and unreasonable terms in a standard-form flat-purchase agreement are not binding on a purchaser who had no meaningful choice but to accept them.

**Rule** (16.0, sim 0.863): Does a claimant seeking specific performance of an immovable‑property sale contract have to prove continuous readiness and willingness to perform the essential terms, and is specific performance denied if such proof is lacking?
`IF specific_performance_suit and claimant_failed_to_show_continuous_readiness_and_willingness THEN specific_performance_denied`

**Application**
```
IF specific_performance_suit and claimant_failed_to_show_continuous_readiness_and_willingness
  specific_performance_suit = unknown
  claimant_failed_to_show_continuous_readiness_and_willingness = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A suit has been filed requesting an order of specific performance of a contract for the sale of immovable property.; The claimant’s conduct, statements or pleadings do not demonstrate that he/she was ready and willing to perform the claimant’s obligations under the contract from the date of the contract through the date the suit was filed, and no satisfactory explanation for any delay or default is provided.

**Rule** (473.0, sim 0.860): Does an unconsented material alteration to a deed render the deed ineffective or unenforceable against the party who did not consent?
`IF deed_was_materially_altered and alteration_made_without_consent_of_bound_party THEN deed_is_void_against_nonconsenting_party`

**Application**
```
IF deed_was_materially_altered and alteration_made_without_consent_of_bound_party
  deed_was_materially_altered = unknown
  alteration_made_without_consent_of_bound_party = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The deed contains changes that vary the parties' rights, liabilities, or legal position, or otherwise prejudice a party bound by the deed as originally executed.; The party against whom the deed is to be enforced did not give consent to the alteration, and the alteration was effected after execution without the party's knowledge or approval.

**Rule** (18.3, sim 0.859): Does a transferee acquire enforceable title when the transferor does not possess a valid title at the time of the transfer?
`IF transfer_occurred and transferor_lacks_valid_title THEN transferee_acquires_no_title`

**Application**
```
IF transfer_occurred and transferor_lacks_valid_title
  transfer_occurred = unknown
  transferor_lacks_valid_title = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A conveyance of interest in immovable property (sale, deed, decree, or other transfer) was executed by the transferor in favor of the transferee.; At the time of the transfer, the transferor did not hold a legally enforceable title to the property, either because the transferor never acquired title, the title was void or defeasible under a statutory restriction, the transferor was subject to a pending litigation/lis pendens, or the transfer violated a specific grant or tenancy restriction that renders the conveyance null.

**Court's actual conclusion:** The builder could not rely on the one-sided contractual terms to bind the purchaser; incorporating such terms in the circumstances constituted an unfair trade practice.

---
### Issue
A lessee who remains in possession with the lessor’s assent after the lease expires, without agreeing to different rent or terms and without a valid termination notice, holds over on the prior lease terms.

**Rule** (14.0, sim 0.927): Does a landlord’s acceptance of rent (or other payment) after a notice of termination or after lease expiry, by itself, waive the termination notice or create a new tenancy/holding‑over when there is no other evidence of the landlord’s assent to continued possession?
`IF (acceptance_of_rent_after_termination_notice or acceptance_of_rent_after_lease_expiry) and landlord_continues_eviction_proceeding and not landlord_shows_assent_to_continued_possession THEN acceptance_of_rent_alone_does_not_waive_notice_or_create_new_tenancy`

**Application**
```
IF (acceptance_of_rent_after_termination_notice or acceptance_of_rent_after_lease_expiry) and landlord_continues_eviction_proceeding and not landlord_shows_assent_to_continued_possession
  acceptance_of_rent_after_termination_notice = False
  acceptance_of_rent_after_lease_expiry = unknown
  landlord_continues_eviction_proceeding = unknown
  landlord_shows_assent_to_continued_possession = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The landlord received and accepted rent after the fixed term of the lease had ended.; The landlord, after accepting the rent, either filed an eviction suit, pursued the suit, or otherwise acted to enforce possession.; The landlord, by any act or communication (e.g., written renewal, explicit statement, conduct that a reasonable person would interpret as consent), indicates agreement to let the tenant remain in possession after the termination notice or lease expiry.

**Rule** (14.12, sim 0.912): Does a person who remains in possession after a lease or tenancy has expired, without the landlord's consent or assent, retain any continuing tenancy right or statutory protection against termination?
`IF (lease_or_tenancy_has_expired and landlord_has_not_given_consent_or_assent_to_continued_possession and occupant_is_in_possession_without_valid_continuing_lease) THEN occupant_has_no_continuing_tenancy_right`

**Application**
```
IF lease_or_tenancy_has_expired and landlord_has_not_given_consent_or_assent_to_continued_possession and occupant_is_in_possession_without_valid_continuing_lease
  lease_or_tenancy_has_expired = True
  landlord_has_not_given_consent_or_assent_to_continued_possession = True
  occupant_is_in_possession_without_valid_continuing_lease = True
=> condition True; THEN occupant_has_no_continuing_tenancy_right
```
**Conclusion:** occupant_has_no_continuing_tenancy_right
Would change if: lease_or_tenancy_has_expired; landlord_has_not_given_consent_or_assent_to_continued_possession; occupant_is_in_possession_without_valid_continuing_lease

**Rule** (14.5, sim 0.910): Does a person who continues in possession of land after a lease term (or without a formal allotment) retain statutory tenant protection against eviction unless the landlord follows the prescribed eviction procedure?
`IF (tenant_status and (possession_continues_after_lease_expiry or holding_over_with_consent or lease_without_allotment_order or tenant_at_will)) and proper_eviction_process_not_followed THEN tenant_protected_from_eviction`

**Application**
```
IF (tenant_status and (possession_continues_after_lease_expiry or holding_over_with_consent or lease_without_allotment_order or tenant_at_will)) and proper_eviction_process_not_followed
  tenant_status = True
  possession_continues_after_lease_expiry = True
  holding_over_with_consent = True
  lease_without_allotment_order = unknown
  tenant_at_will = False
  proper_eviction_process_not_followed = True
=> condition True; THEN tenant_protected_from_eviction
```
**Conclusion:** tenant_protected_from_eviction
Would change if: tenant_status; proper_eviction_process_not_followed

**Court's actual conclusion:** The lessee held over under section 116 of the Transfer of Property Act; the tenancy continued on the prior terms, and the government was entitled to rent at the prior annual rate for the period in dispute.

---
### Issue
A party may approach the company court to enforce its own subsisting order when a recovery sale is alleged to violate that order, notwithstanding an available statutory appeal against the recovery officer’s action.

**Rule** (11.8, sim 0.888): Does an order alleged to be invalid, void or a nullity continue to have legal effect until a competent court sets it aside or declares it invalid?
`IF order_alleged_invalid and order_has_not_been_set_aside THEN order_remains_effective_until_set_aside`

**Application**
```
IF order_alleged_invalid and order_has_not_been_set_aside
  order_alleged_invalid = False
  order_has_not_been_set_aside = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: order_alleged_invalid

**Rule** (81.0, sim 0.883): May a person who was not a party to the original suit or proceeding be granted leave to appeal a decree or order that affects his legal rights?
`IF nonparty_seeks_appeal and decree_or_order_affects_their_legal_rights THEN appeal_with_leave_permissible`

**Application**
```
IF nonparty_seeks_appeal and decree_or_order_affects_their_legal_rights
  nonparty_seeks_appeal = unknown
  decree_or_order_affects_their_legal_rights = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appeal is filed by a person who was not a party to the original suit, proceeding, winding‑up order or original decree.

**Rule** (645.0, sim 0.881): Can a third party who claims an interest in assets or property that are subject to a retention or sale order invoke the statutory objection procedure to challenge that order?
`IF third_party_claims_interest_in_assets and order_made_against_assets THEN third_party_may_object_to_order`

**Application**
```
IF third_party_claims_interest_in_assets and order_made_against_assets
  third_party_claims_interest_in_assets = unknown
  order_made_against_assets = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A person other than the primary party to the proceeding asserts a legal right, title, or beneficial interest in the seized assets or property.

**Court's actual conclusion:** The parties were justified in approaching the company court to seek enforcement of its own order, and the availability of a statutory appeal did not defeat that course in these circumstances.

---
### Issue
A handwriting opinion linking a person to an old hotel-register entry does not, without evidence connecting the entry to an agreement to commit a crime, establish that the person participated in a conspiracy.

**Rule** (9.5, sim 0.885): Can a conviction based primarily on circumstantial evidence be sustained when the circumstances are not firmly established, are contradicted, or do not form a complete chain that excludes reasonable hypotheses of innocence?
`IF appeal_from_conviction and circumstantial_evidence_case and (essential_circumstances_unproved or material_contradictions_exist or circumstantial_chain_incomplete or reasonable_alternative_hypothesis_remains) THEN conviction_set_aside_or_acquittal`

**Application**
```
IF appeal_from_conviction and circumstantial_evidence_case and (essential_circumstances_unproved or material_contradictions_exist or circumstantial_chain_incomplete or reasonable_alternative_hypothesis_remains)
  appeal_from_conviction = unknown
  circumstantial_evidence_case = True
  essential_circumstances_unproved = True
  material_contradictions_exist = True
  circumstantial_chain_incomplete = True
  reasonable_alternative_hypothesis_remains = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is an appeal against a conviction and sentence imposed by a lower court.

**Rule** (M8, sim 0.881): When does the prosecution’s evidence fail to establish an accused’s participation in a criminal offence beyond reasonable doubt, requiring the court to give the benefit of doubt and set aside the conviction or uphold an acquittal?
`IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld`

**Application**
```
IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation
  criminal_proceeding = True
  evidence_unreliable_and_insufficient_to_establish_participation = True
=> condition True; THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld
```
**Conclusion:** benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld
Would change if: criminal_proceeding; evidence_unreliable_and_insufficient_to_establish_participation

**Rule** (9.1, sim 0.873): Can a conviction that relies on joint liability under Section 34 of the Indian Penal Code be sustained when the prosecution evidence does not establish a shared intention or the accused's participation in the criminal act?
`IF conviction_based_on_common_intention and (evidence_fails_to_establish_shared_intention or evidence_fails_to_establish_participation) THEN conviction_set_aside`

**Application**
```
IF conviction_based_on_common_intention and (evidence_fails_to_establish_shared_intention or evidence_fails_to_establish_participation)
  conviction_based_on_common_intention = unknown
  evidence_fails_to_establish_shared_intention = True
  evidence_fails_to_establish_participation = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The conviction (or charge) is premised on joint liability under Section 34 IPC or an equivalent provision that requires a common intention among the accused.

**Court's actual conclusion:** The handwriting evidence did not prove the alleged conspiracy; at most, it connected one accused to a hotel visit.

---
### Issue
Findings that construction exceeded a sanctioned two-floor plan may be upheld where the record supports the conclusion that additional floors were unauthorized.

**Rule** (M0, sim 0.872): Can a High Court exercising second‑appellate or statutory revisional jurisdiction overturn concurrent factual findings of lower courts when those findings are supported by the record, not perverse, and no substantial question of law is raised?
`IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law THEN high_court_may_not_interfere_with_concurrent_findings`

**Application**
```
IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law
  second_appeal = unknown
  revisional_jurisdiction = unknown
  concurrent_factual_findings = unknown
  findings_supported_by_evidence = unknown
  findings_not_perverse = True
  no_substantial_question_of_law = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The trial court and the first appellate court (or equivalent lower authority) have arrived at the same factual conclusions.; The concurrent factual findings are backed by material evidence in the record and are not based on speculation or lack of proof.; No substantial question of law, as defined by Section 100 CPC, is raised that warrants the High Court’s intervention.

**Rule** (1043.0, sim 0.870): Should a court disturb a municipal or rent‑control authority's demolition/reconstruction order when the challenger fails to show any material illegality, lack of jurisdiction, or legal defect?
`IF challenge_to_demolition_or_reconstruction_order and authority_finding_requires_demolition_and_reconstruction and no_material_illegality_or_jurisdictional_defect THEN order_upheld`

**Application**
```
IF challenge_to_demolition_or_reconstruction_order and authority_finding_requires_demolition_and_reconstruction and no_material_illegality_or_jurisdictional_defect
  challenge_to_demolition_or_reconstruction_order = unknown
  authority_finding_requires_demolition_and_reconstruction = unknown
  no_material_illegality_or_jurisdictional_defect = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party has filed a judicial challenge against an order directing demolition or reconstruction of premises.; The municipal, rent‑control, or other competent authority has formally found that demolition (and where applicable reconstruction) of the premises is required.

**Rule** (51.0, sim 0.861): Can a statutory revisional court under rent‑control legislation examine and correct factual findings of the lower authority, or is its power limited to jurisdictional errors?
`IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order THEN revisional_court_may_examine_and_correct_factual_finding`

**Application**
```
IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order
  rent_control_revision = unknown
  statutory_revision_authorizes_examination_of_legality_or_propriety = unknown
  factual_finding_is_material_to_order = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a revision filed under a rent‑control or urban rent restriction statute.; The statute that confers revisional jurisdiction expressly empowers the revisional court to examine the legality, correctness, regularity, or propriety of the order or proceeding.

**Court's actual conclusion:** The finding that the five floors beyond the sanctioned two floors were illegally and unauthorisedly constructed was upheld.

---
### Issue
A will is not proved where its execution is surrounded by serious unexplained suspicious circumstances and the evidence does not establish that the testator understood and accepted its contents.

**Rule** (M9, sim 0.955): When a will is propounded, must the propounder dispel any material suspicious circumstances surrounding its execution before the court can accept it as genuine or grant probate?
`IF will_propounded and suspicious_circumstances and propounder_failed_to_remove_suspicion THEN will_not_accepted_as_genuine`

**Application**
```
IF will_propounded and suspicious_circumstances and propounder_failed_to_remove_suspicion
  will_propounded = unknown
  suspicious_circumstances = True
  propounder_failed_to_remove_suspicion = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A will is being presented or relied upon in a judicial proceeding (e.g., probate, probate appeal, will‑validity suit).

**Rule** (15.0, sim 0.918): When is a will or other attested document not proved because the required attesting witnesses have not been examined and no specific denial of execution exists?
`IF testamentary_proceeding and attesting_witness_examined and examined_witness_fails_due_attestation and another_attesting_witness_available and not another_attesting_witness_examined and not execution_specifically_denied THEN document_not_proved`

**Application**
```
IF testamentary_proceeding and attesting_witness_examined and examined_witness_fails_due_attestation and another_attesting_witness_available and not another_attesting_witness_examined and not execution_specifically_denied
  testamentary_proceeding = True
  attesting_witness_examined = False
  examined_witness_fails_due_attestation = False
  another_attesting_witness_available = False
  another_attesting_witness_examined = False
  execution_specifically_denied = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (15.9, sim 0.908): When the validity of a will is contested, does the presence of a single unusual or apparently disadvantageous feature (e.g., exclusion of a natural heir, unequal distribution, lack of registration) by itself render the will suspicious and invalid?
`IF will_validity_contested and single_suspicious_factor_present and no_other_circumstances_raise_suspicion THEN will_upheld_as_valid`

**Application**
```
IF will_validity_contested and single_suspicious_factor_present and no_other_circumstances_raise_suspicion
  will_validity_contested = unknown
  single_suspicious_factor_present = False
  no_other_circumstances_raise_suspicion = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The will was not proved, and the finding that it had been duly executed was correctly set aside.

---
### Issue
A plaintiff seeking relief on the basis of title must establish the plaintiff’s own title and cannot succeed merely because the defendant has not proved title.

**Rule** (M15, sim 0.946): In a civil suit seeking possession, title, or declaratory relief, does the claimant bear the burden of proving their own title/possession even if the opponent fails to prove a competing claim?
`IF civil_suit_for_possession_or_title and claimant_seeks_relief and not claimant_proves_own_title_or_possession THEN relief_denied_even_if_opponent_fails_to_prove_title`

**Application**
```
IF civil_suit_for_possession_or_title and claimant_seeks_relief and not claimant_proves_own_title_or_possession
  civil_suit_for_possession_or_title = True
  claimant_seeks_relief = True
  claimant_proves_own_title_or_possession = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant has pleaded specific facts and produced documentary or other evidence that establishes, on a balance of probabilities, that the claimant’s title or right to possess the property is valid.

**Rule** (13.1/0, sim 0.907): Is a suit for a declaration of title or ownership maintainable when the plaintiff is out of possession (or the defendant possesses the disputed property) and the plaintiff omits to seek the consequential relief (such as possession) that is available to him?
`IF declaratory_suit and plaintiff_out_of_possession and plaintiff_omits_consequential_relief THEN declaratory_suit_not_maintainable`

**Application**
```
IF declaratory_suit and plaintiff_out_of_possession and plaintiff_omits_consequential_relief
  declaratory_suit = True
  plaintiff_out_of_possession = unknown
  plaintiff_omits_consequential_relief = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (M25, sim 0.902): When can a plaintiff obtain possession or an injunction based on (prior) possession without proving a documentary title, and what must the defendant show to defeat such a claim?
`IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and (defendant_fails_to_establish_better_title) and (claim_not_time_barred) THEN relief_in_possession_claim_granted`

**Application**
```
IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and defendant_fails_to_establish_better_title and claim_not_time_barred
  plaintiff_seeks_possession_or_injunction = True
  plaintiff_established_possession = unknown
  defendant_fails_to_establish_better_title = unknown
  claim_not_time_barred = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The plaintiff has proved, on the facts, that he is in actual, settled or prior possession of the disputed property.; The defendant has not proved a subsisting, superior title or any other legal right that would outweigh the plaintiff's possession.; The plaintiff’s claim is within the limitation period applicable to a possession suit or injunction (e.g., the 12‑year period under the Limitation Act for prior‑possession suits).

**Court's actual conclusion:** The plaintiff bore the burden of proving the title on which the claim was based; the plaintiff had to succeed on the strength of that case.

---
### Issue
An entire law must be struck down when its unconstitutional ceiling and compensation mechanisms are pivotal provisions on which the law's operation depends.

**Rule** (952.0, sim 0.895): When a property acquisition or transfer scheme contains central provisions that are unconstitutional and the scheme is not severable, must the entire scheme be declared invalid?
`IF property_acquisition_scheme_challenged and central_acquisition_provisions_invalid and scheme_is_not_severable THEN scheme_invalid_as_a_whole`

**Application**
```
IF property_acquisition_scheme_challenged and central_acquisition_provisions_invalid and scheme_is_not_severable
  property_acquisition_scheme_challenged = True
  central_acquisition_provisions_invalid = True
  scheme_is_not_severable = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The scheme or statute is held to be indivisible such that the invalid provisions cannot be separated from the rest of the enactment.

**Rule** (1105.0, sim 0.883): When a challenged scheme or award is indivisible and contains an invalid component that cannot be severed, must the entire scheme or award be declared invalid?
`IF proceeding_challenges_scheme_or_award and scheme_or_award_is_indivisible and invalid_component_present and invalid_component_cannot_be_severed THEN entire_scheme_or_award_invalid`

**Application**
```
IF proceeding_challenges_scheme_or_award and scheme_or_award_is_indivisible and invalid_component_present and invalid_component_cannot_be_severed
  proceeding_challenges_scheme_or_award = unknown
  scheme_or_award_is_indivisible = unknown
  invalid_component_present = True
  invalid_component_cannot_be_severed = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A legal proceeding is instituted to question the validity of a scheme, plan, or arbitral award.; The scheme or award is treated as a single, indivisible entity that cannot be meaningfully divided into independent parts.

**Rule** (23.5, sim 0.870): Can a law that was void at the time of its enactment be revived or validated by a later statute, amendment, certification, or extension?
`IF law_void_at_enactment and later_action_attempts_to_validate_or_extend THEN law_remains_void`

**Application**
```
IF law_void_at_enactment and later_action_attempts_to_validate_or_extend
  law_void_at_enactment = unknown
  later_action_attempts_to_validate_or_extend = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The law was invalid at the moment it was enacted because it lacked legislative competence, violated a constitutional condition (e.g., compensation requirement), or otherwise contravened a constitutional provision in force at that time.; A subsequent legislative or constitutional measure (such as a certification, amendment, extension, deeming provision, or protective clause) is relied upon to give legal effect to the earlier law or to its consequences.

**Court's actual conclusion:** The entire law had to be struck down as unconstitutional.

---
### Issue
Enclosing a verandah warrants eviction for material alteration only when the landlord proves that the tenant made the alteration without consent and that it materially impaired the premises’ value or utility; the impairment cannot be presumed from the alteration alone.

**Rule** (3.11, sim 0.927): When does a tenant’s alteration or construction constitute a ground for eviction under rent‑control legislation?
`IF rent_control_eviction_case and tenant_made_alteration and alteration_results_in_material_and_permanent_impairment_of_building_value_or_utility THEN eviction_ground_established`

**Application**
```
IF rent_control_eviction_case and tenant_made_alteration and alteration_results_in_material_and_permanent_impairment_of_building_value_or_utility
  rent_control_eviction_case = unknown
  tenant_made_alteration = True
  alteration_results_in_material_and_permanent_impairment_of_building_value_or_utility = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (3.0, sim 0.914): Does a tenant’s subletting of premises without the landlord’s required written consent constitute a ground for eviction, even if the landlord knew of the subletting or accepted rent?
`IF subletting_occurs and written_consent_required and not written_consent_given THEN eviction_ground_established_for_unauthorized_subletting`

**Application**
```
IF subletting_occurs and written_consent_required and not written_consent_given
  subletting_occurs = unknown
  written_consent_required = unknown
  written_consent_given = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The tenant has transferred possession of the whole or any part of the leased premises to another person (sublet, assign or part with possession).; The lease or the applicable rent‑control/statutory provision expressly mandates that the landlord’s consent to any subletting must be in writing.; There exists a written document or other positive act by the landlord that specifically authorises the particular subletting in question.

**Rule** (3.10, sim 0.903): In a rent‑control eviction proceeding, when a landlord asserts a need for the premises, what must the landlord establish for the eviction relief to be granted?
`IF (eviction_proceeding and landlord_asserts_need_for_premises) and (not landlord_pleaded_need or not need_supported_by_evidence or (need_is_presumed_genuine and tenant_rebutted_with_cogent_material)) THEN eviction_relief_unavailable`

**Application**
```
IF (eviction_proceeding and landlord_asserts_need_for_premises) and (not landlord_pleaded_need or not need_supported_by_evidence or (need_is_presumed_genuine and tenant_rebutted_with_cogent_material))
  eviction_proceeding = unknown
  landlord_asserts_need_for_premises = unknown
  landlord_pleaded_need = unknown
  need_supported_by_evidence = unknown
  need_is_presumed_genuine = unknown
  tenant_rebutted_with_cogent_material = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding under a rent‑control or accommodation‑control statute seeking to evict a tenant.; The landlord’s petition relies on a ground that the landlord (or a dependent) requires the premises for personal occupation, reconstruction, business, or any other use.

**Court's actual conclusion:** The landlord did not prove material impairment, so the alteration did not justify eviction. The High Court correctly rejected eviction on this ground, and the appeal was dismissed.

---
### Issue
The acquisition of intermediary estates to reform land distribution and bring cultivators into direct relation with the State serves a public purpose.

**Rule** (290.0, sim 0.983): Does a land acquisition scheme that eliminates intermediaries and reforms land distribution or tenure to benefit cultivators/occupants and the community, without transferring the land for the private benefit of a specific individual, satisfy the public purpose requirement?
`IF law_aims_to_eliminate_intermediaries and law_reforms_land_distribution_or_tenure and acquisition_not_for_private_benefit THEN acquisition_serves_public_purpose`

**Application**
```
IF law_aims_to_eliminate_intermediaries and law_reforms_land_distribution_or_tenure and acquisition_not_for_private_benefit
  law_aims_to_eliminate_intermediaries = True
  law_reforms_land_distribution_or_tenure = True
  acquisition_not_for_private_benefit = True
=> condition True; THEN acquisition_serves_public_purpose
```
**Conclusion:** acquisition_serves_public_purpose
Would change if: law_aims_to_eliminate_intermediaries; law_reforms_land_distribution_or_tenure; acquisition_not_for_private_benefit

**Rule** (73.0/0, sim 0.904): Does acquiring land for residential housing of workers that is part of a government‑sponsored or public scheme constitute a public purpose under the Land Acquisition Act?
`IF land_acquisition_for_residential_housing_of_workers_serving_public_scheme THEN acquisition_is_public_purpose`

**Application**
```
IF land_acquisition_for_residential_housing_of_workers_serving_public_scheme
  land_acquisition_for_residential_housing_of_workers_serving_public_scheme = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: Land is being compulsorily acquired to construct residential quarters for workers (either staff of a public welfare scheme or industrial labour) and the housing is intended to further a government‑sponsored or otherwise public scheme.

**Rule** (2.5, sim 0.892): When an acquisition covers a large area comprising many plots owned by different persons, is a public purpose described in general terms (e.g., planned development, industrial/residential or housing scheme) sufficiently specific to satisfy the public‑purpose requirement?
`IF acquisition_covers_large_area and purpose_described_in_general_terms and purpose_is_public_purpose THEN stated_purpose_is_sufficiently_specific`

**Application**
```
IF acquisition_covers_large_area and purpose_described_in_general_terms and purpose_is_public_purpose
  acquisition_covers_large_area = unknown
  purpose_described_in_general_terms = True
  purpose_is_public_purpose = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land to be acquired consists of a sizable contiguous or defined area that includes multiple plots owned by different owners.

**Court's actual conclusion:** The acquisition of the estates for the land-reform scheme was for a public purpose.

---
### Issue
The end-use factor in the preferential-right rule did not justify preferring applicants who shared the same intended use in a notified-area allocation.

**Rule** (69.0, sim 0.866): Does Article 14 require a person to be granted the same benefit that was unlawfully or irregularly given to another person?
`IF equality_claim_seeks_extension_of_benefit and comparator_benefit_is_unlawful_or_irregular THEN claimant_has_no_right_to_equal_benefit`

**Application**
```
IF equality_claim_seeks_extension_of_benefit and comparator_benefit_is_unlawful_or_irregular
  equality_claim_seeks_extension_of_benefit = unknown
  comparator_benefit_is_unlawful_or_irregular = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant invokes Article 14 (or a similar equality provision) to obtain the same benefit or relief that was granted to another person.; The benefit or relief granted to the other person was contrary to the applicable law, ultra vires, or was granted without satisfying the statutory eligibility or procedural requirements.

**Rule** (23.0, sim 0.850): Does a State action concerning land acquisition that treats similarly situated landowners differently without a rational basis violate the equality guarantee under Article 14 of the Constitution?
`IF state_action_in_land_acquisition and similarly_situated_landowners_receive_different_treatment and no_rational_basis_for_distinction THEN state_action_violates_equality_under_article_14`

**Application**
```
IF state_action_in_land_acquisition and similarly_situated_landowners_receive_different_treatment and no_rational_basis_for_distinction
  state_action_in_land_acquisition = True
  similarly_situated_landowners_receive_different_treatment = True
  no_rational_basis_for_distinction = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The State provides no intelligible differentia that is reasonably related to the purpose of the law or scheme governing the action.

**Rule** (931.0, sim 0.845): Does a land‑allotment rule that classifies temporary cultivators on the basis of lease commencement period or size of existing holdings, without a rational nexus to the scheme’s objective, violate Article 14 of the Constitution?
`IF constitutional_challenge_to_land_allotment_rules and classification_based_on_arbitrary_factor and no_rational_nexus_to_allotment_objective THEN classification_invalid_under_article_14`

**Application**
```
IF constitutional_challenge_to_land_allotment_rules and classification_based_on_arbitrary_factor and no_rational_nexus_to_allotment_objective
  constitutional_challenge_to_land_allotment_rules = unknown
  classification_based_on_arbitrary_factor = unknown
  no_rational_nexus_to_allotment_objective = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party contests the validity of land‑allotment rules on the ground that they violate the Constitution.; The rules differentiate persons within the same relevant class on a factor such as the date their temporary lease began or the size of their existing land holdings, which is not a statutory or policy‑based distinction.; The distinguishing factor bears no logical or substantive connection to the purpose of the land‑allotment scheme (e.g., equitable distribution, rehabilitation of landless persons).

**Court's actual conclusion:** The end-use rule did not justify the State’s preference in this allocation; it permits consideration of different end uses and applies to cases under Section 11(2), not the notified-area process under Section 11(4).

---
### Issue
A lessee of a composite coal-and-fireclay mine may mine fireclay only if doing so does not involve a coal-mining operation that the lessee is not authorised to conduct.

**Rule** (31.0, sim 0.885): Does the use of land recorded or treated as forest for mining, quarrying or related activities (including renewal of leases) require prior approval of the Central Government under the Forest (Conservation) Act, 1980, and is such use invalid without that approval?
`IF (land_is_forest) and (activity_is_non_forest_use) and (grant_or_renewal_requested) and not (prior_central_approval_obtained) THEN activity_or_renewal_invalid`

**Application**
```
IF land_is_forest and activity_is_non_forest_use and grant_or_renewal_requested and not prior_central_approval_obtained
  land_is_forest = unknown
  activity_is_non_forest_use = unknown
  grant_or_renewal_requested = unknown
  prior_central_approval_obtained = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land is recorded in government records, treated in affidavits, or otherwise classified as forest land (including protected forest) for the purposes of the Forest (Conservation) Act, 1980.; The proposed or continuing activity on the land is a non‑forest purpose such as mining, quarrying, extraction of minerals, or disposal of mining waste (overburden).; The party seeks either an initial grant/assignment of a lease/license or a renewal/extension of an existing lease/license for the activity.; The Central Government has given its prior approval under Section 2 of the Forest (Conservation) Act, 1980 for the specific non‑forest use of the forest land.

**Rule** (272.0, sim 0.881): When mining activity in forest land causes environmental harm, may it be allowed to continue beyond the present, and if so, under what conditions?
`IF (public_interest_writ and mining_in_forest_land and mining_adversely_affects_ecology and (original_lease_unexpired or mining_confined_to_already_disturbed_land)) THEN mining_must_cease_by_lease_expiry_or_resource_exhaustion_subject_to_ecological_safeguards`

**Application**
```
IF public_interest_writ and mining_in_forest_land and mining_adversely_affects_ecology and (original_lease_unexpired or mining_confined_to_already_disturbed_land)
  public_interest_writ = unknown
  mining_in_forest_land = unknown
  mining_adversely_affects_ecology = unknown
  original_lease_unexpired = unknown
  mining_confined_to_already_disturbed_land = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A writ petition filed in the public interest seeking protection of the environment or forest.; The mining operation is situated on land that is classified as forest or substantially forest land.; Evidence shows that the mining activity damages ecological balance, water flow, biodiversity, or other environmental parameters.

**Rule** (146.0, sim 0.880): Whether a lease or application concerning limestone is to be treated as a minor‑mineral lease/application under the Mines and Minerals (Regulation and Development) Act?
`IF lease_or_application_involves_limestone and (description_specifies_lime_burning_use or (description_is_ambiguous and surrounding_circumstances_indicate_minor_mineral)) THEN classified_as_minor_mineral`

**Application**
```
IF lease_or_application_involves_limestone and (description_specifies_lime_burning_use or (description_is_ambiguous and surrounding_circumstances_indicate_minor_mineral))
  lease_or_application_involves_limestone = unknown
  description_specifies_lime_burning_use = unknown
  description_is_ambiguous = unknown
  surrounding_circumstances_indicate_minor_mineral = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The lease or application concerns the extraction of limestone.

**Court's actual conclusion:** The composite leases were not wholly brought within the statutory definition of a coal mine, but their holders could not mine fireclay where that operation required mining coal; fireclay mining remained permissible only to the extent it could be done without coal-mining operations.

---
### Issue
Prima facie evidence that a party has tampered with judicial records or filed false affidavits warrants setting the criminal law in motion to protect the administration of justice.

**Rule** (248.0, sim 0.911): When may a court initiate a complaint for false evidence, false declaration or perjury in judicial proceedings?
`IF (prima_facie_case_of_false_evidence_or_fabrication) and (action_expedient_in_interests_of_justice) THEN complaint_for_false_evidence_or_perjury_may_be_directed`

**Application**
```
IF prima_facie_case_of_false_evidence_or_fabrication and action_expedient_in_interests_of_justice
  prima_facie_case_of_false_evidence_or_fabrication = True
  action_expedient_in_interests_of_justice = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The court, after a separate assessment, forms the opinion that initiating a criminal complaint is expedient and necessary in the interests of justice.

**Rule** (176.0, sim 0.873): Does a communication that imputes bias, malice or dishonesty to a judicial officer, without factual support, and likely to scandalize the court or substantially interfere with the due course of justice constitute criminal contempt?
`IF (conduct_targets_judicial_officer_integrity and accusations_are_unsupported and (likely_to_scandalize_court or likely_to_substantially_interfere_due_course)) THEN conduct_constitutes_criminal_contempt`

**Application**
```
IF conduct_targets_judicial_officer_integrity and accusations_are_unsupported and (likely_to_scandalize_court or likely_to_substantially_interfere_due_course)
  conduct_targets_judicial_officer_integrity = False
  accusations_are_unsupported = False
  likely_to_scandalize_court = False
  likely_to_substantially_interfere_due_course = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: conduct_targets_judicial_officer_integrity + accusations_are_unsupported

**Rule** (37.5, sim 0.861): Should criminal proceedings be quashed or an accused discharged at the preliminary stage when the complaint alleges conduct that, if true, discloses the elements of the offence and the accused's defence relies on facts that are disputed and require evidentiary determination?
`IF complaint_alleges_elements_of_offence and defense_depends_on_disputed_facts THEN proceedings_continue`

**Application**
```
IF complaint_alleges_elements_of_offence and defense_depends_on_disputed_facts
  complaint_alleges_elements_of_offence = unknown
  defense_depends_on_disputed_facts = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The complaint (or charge sheet) sets out facts which, if taken as true, satisfy all the statutory elements of the offence(s) alleged against the accused.; The accused's asserted defence is based on factual matters that are contested and would need to be proved or disproved at trial, i.e., they are not admitted facts.

**Court's actual conclusion:** The Court directed its Registrar to file a complaint before the appropriate court and set the criminal law in motion; it did not determine criminal guilt.

---
### Issue
A pleader’s authority given for proceedings in the trial court may extend to an appeal from those proceedings, so a separate vakalatnama need not accompany the appeal when that pleader files it.

**Rule** (20.5, sim 0.882): Can a person who acquires the interest or right of a party to a pending civil appeal be added to the appeal and continue the proceedings?
`IF appeal_pending and successor_acquires_original_party_interest THEN successor_may_be_added_to_appeal_and_continue_proceedings`

**Application**
```
IF appeal_pending and successor_acquires_original_party_interest
  appeal_pending = unknown
  successor_acquires_original_party_interest = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An appeal in a civil proceeding has been filed and is still awaiting final determination.; The person seeking participation has obtained, by transfer, inheritance, devolution, assignment, or claim through a party, the same substantive right, title or interest in the subject‑matter that the original party possessed when the appeal was filed.

**Rule** (40.0, sim 0.875): May an appellate court entertain a new pure question of law that relies solely on facts already admitted or undisputed, without requiring additional factual investigation or causing prejudice to the opposite party?
`IF appeal_stage and pure_question_of_law and facts_admitted_or_undisputed and no_prejudice_to_opposing_party THEN appellate_court_may_consider_new_legal_ground`

**Application**
```
IF appeal_stage and pure_question_of_law and facts_admitted_or_undisputed and no_prejudice_to_opposing_party
  appeal_stage = True
  pure_question_of_law = unknown
  facts_admitted_or_undisputed = unknown
  no_prejudice_to_opposing_party = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The issue raised is a question of law that does not require any determination of disputed facts.; All factual premises on which the legal question depends have been admitted by the parties or are undisputed in the record.; Allowing the new legal point would not unfairly surprise or prejudice the opposite party.

**Rule** (20.2, sim 0.868): Does the death of a party during a pending appeal or proceeding cause the appeal/proceeding to abate, and under what conditions can the appeal/proceeding continue?
`IF (appeal_pending_after_death and legal_representative_on_record and estate_sufficiently_represented and not_fraud_or_collusion and not_unfair_or_unreal_trial and not_untried_special_defence) THEN appeal_does_not_abate`

**Application**
```
IF appeal_pending_after_death and legal_representative_on_record and estate_sufficiently_represented and not_fraud_or_collusion and not_unfair_or_unreal_trial and not_untried_special_defence
  appeal_pending_after_death = unknown
  legal_representative_on_record = unknown
  estate_sufficiently_represented = unknown
  not_fraud_or_collusion = unknown
  not_unfair_or_unreal_trial = unknown
  not_untried_special_defence = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An appeal (or other civil proceeding) is still pending at the time a party to the appeal dies.; At least one legal representative of the deceased party has been formally brought on the court record.; The representative(s) on record are capable of binding the entire estate or rights of the deceased, i.e., they adequately represent all heirs or successors.; There is no evidence that the omission of any other heirs or representatives was due to fraud, collusion, or bad faith.; No circumstance shows that the proceeding would be unfair, unreal, or impossible to conduct against the absent heirs.; No special defence of an absent heir exists that could not be raised or tried in the pending proceeding.

**Court's actual conclusion:** The organization’s vakalatnama in favour of its trial counsel was sufficient authority for that counsel to file the appeal, even without a separate vakalatnama for the appeal.

---
### Issue
An execution sale cannot be set aside for an irregularity in its proclamation when the applicant did not preserve the objection after notice or has not sustained substantial injury because of the irregularity.

**Rule** (32.1, sim 0.932): When can a court set aside an execution sale of immovable property on the ground of irregularity or fraud?
`IF execution_sale_challenge and material_irregularity_or_fraud and substantial_injury_caused_by_irregularity THEN sale_may_be_set_aside`

**Application**
```
IF execution_sale_challenge and material_irregularity_or_fraud and substantial_injury_caused_by_irregularity
  execution_sale_challenge = True
  material_irregularity_or_fraud = unknown
  substantial_injury_caused_by_irregularity = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (243.0/0, sim 0.921): Is an execution sale of immovable property a nullity when a mandatory procedural requirement under the Code of Civil Procedure is not complied with?
`IF execution_sale_of_immovable_property and mandatory_procedure_not_complied THEN execution_sale_is_nullity`

**Application**
```
IF execution_sale_of_immovable_property and mandatory_procedure_not_complied
  execution_sale_of_immovable_property = True
  mandatory_procedure_not_complied = True
=> condition True; THEN execution_sale_is_nullity
```
**Conclusion:** execution_sale_is_nullity
Would change if: execution_sale_of_immovable_property; mandatory_procedure_not_complied

**Rule** (32.4, sim 0.913): Does a mere allegation that a court or revenue sale fetched an inadequate (low) price, without proof of fraud, material irregularity, or substantial injury, constitute a ground to set aside or void the sale?
`IF (sale_challenged) and (only_ground_is_inadequate_price) and (no_fraud_or_material_irregularity) and (no_substantial_injury) THEN sale_not_set_aside_for_price_inadequacy_alone`

**Application**
```
IF sale_challenged and only_ground_is_inadequate_price and no_fraud_or_material_irregularity and no_substantial_injury
  sale_challenged = True
  only_ground_is_inadequate_price = False
  no_fraud_or_material_irregularity = False
  no_substantial_injury = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: only_ground_is_inadequate_price + no_fraud_or_material_irregularity

**Court's actual conclusion:** The sales could not be set aside under Order XXI, rule 90, because the applicants did not meet its requirements, including the requirement of substantial injury.

---
### Issue
A revenue officer conducting an inquiry that is subject to a statutory appeal must maintain a record of oral evidence sufficient to preserve the effectiveness of that appeal.

**Rule** (2.0, sim 0.877): Must an affected person be given notice and a reasonable opportunity to be heard before an administrative, quasi‑judicial or revisional decision that may prejudice his rights is finalized, unless the statute expressly dispenses with such a hearing?
`IF (proceeding_is_administrative_or_quasi_judicial) and (decision_is_adverse) and (person_is_affected) and (statutory_provision_allows_hearing) and (hearing_not_given) THEN affected_person_must_be_given_notice_and_hearing`

**Application**
```
IF proceeding_is_administrative_or_quasi_judicial and decision_is_adverse and person_is_affected and statutory_provision_allows_hearing and hearing_not_given
  proceeding_is_administrative_or_quasi_judicial = unknown
  decision_is_adverse = unknown
  person_is_affected = unknown
  statutory_provision_allows_hearing = unknown
  hearing_not_given = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (26.6, sim 0.869): Can an appellate court dispose of an appeal without first considering an application for additional evidence?
`IF (appeal_pending or appeal_decided) and additional_evidence_application_filed and (court_disposes_without_hearing or court_disposes_without_consideration) THEN appellate_court_must_consider_application_before_decision`

**Application**
```
IF (appeal_pending or appeal_decided) and additional_evidence_application_filed and (court_disposes_without_hearing or court_disposes_without_consideration)
  appeal_pending = unknown
  appeal_decided = unknown
  additional_evidence_application_filed = unknown
  court_disposes_without_hearing = unknown
  court_disposes_without_consideration = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party has filed an application seeking to adduce or recall evidence that was not part of the original record.

**Rule** (26.4, sim 0.868): When may an appellate court admit additional evidence in a civil appeal under Order XLI Rule 27 of the Code of Civil Procedure?
`IF civil_appeal and application_for_additional_evidence and evidence_is_material_to_main_issues and (evidence_is_needed_for_proper_judgment or interests_of_justice_require_admission) and applicant_shows_due_diligence THEN admit_additional_evidence_with_rebuttal_opportunity`

**Application**
```
IF civil_appeal and application_for_additional_evidence and evidence_is_material_to_main_issues and (evidence_is_needed_for_proper_judgment or interests_of_justice_require_admission) and applicant_shows_due_diligence
  civil_appeal = unknown
  application_for_additional_evidence = unknown
  evidence_is_material_to_main_issues = unknown
  evidence_is_needed_for_proper_judgment = unknown
  interests_of_justice_require_admission = unknown
  applicant_shows_due_diligence = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is an appeal filed under the Code of Civil Procedure.; A party has filed an application to adduce evidence that was not produced in the trial court or earlier stages of the appeal.; The proposed evidence, if proved, would have a direct and important bearing on the substantive issues that the appellate court must decide.; The applicant demonstrates that, despite exercising due diligence, the evidence could not have been produced at the trial court or earlier stages of the appeal.

**Court's actual conclusion:** Even though no specific rule required it, the Settlement Officer was required to maintain some record of the oral evidence so that the statutory appeal would remain an effective remedy; he was not required to follow the procedure for recording evidence in civil courts.

---
### Issue
State Governments and their public-sector undertakings are not eligible to mine coal commercially except within the narrow statutory exception for qualifying isolated small pockets, and arrangements that transfer mining to ineligible private operators cannot avoid that restriction.

**Rule** (172.0, sim 0.910): Does a mandatory statutory prohibition on coal mining (including coking coal) bar any extraction by persons outside the permitted classes and prevent courts from authorising such extraction?
`IF statutory_prohibition_is_mandatory and extraction_is_coal and (operator_outside_permitted_classes or request_for_court_authorization) THEN prohibited_coal_extraction`

**Application**
```
IF statutory_prohibition_is_mandatory and extraction_is_coal and (operator_outside_permitted_classes or request_for_court_authorization)
  statutory_prohibition_is_mandatory = unknown
  extraction_is_coal = True
  operator_outside_permitted_classes = True
  request_for_court_authorization = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The applicable statute contains an explicit, mandatory prohibition on coal mining by persons not listed in the permitted classes, and provides a penal provision for contravention.

**Rule** (31.3, sim 0.895): Can a State legislature, State executive or an autonomous district council validly legislate, regulate or grant rights over a subject that is under Parliament’s exclusive legislative competence (by constitutional list or parliamentary declaration)?
`IF (parliamentary_exclusive_control_over_subject) and (state_or_district_council_attempts_regulation_or_grant) THEN state_or_district_council_lacks_authority`

**Application**
```
IF parliamentary_exclusive_control_over_subject and state_or_district_council_attempts_regulation_or_grant
  parliamentary_exclusive_control_over_subject = True
  state_or_district_council_attempts_regulation_or_grant = True
=> condition True; THEN state_or_district_council_lacks_authority
```
**Conclusion:** state_or_district_council_lacks_authority
Would change if: parliamentary_exclusive_control_over_subject; state_or_district_council_attempts_regulation_or_grant

**Rule** (495.0, sim 0.879): Does a State's rulemaking power under the Mines and Minerals (Development and Regulation) Act, 1957 extend to regulating the movement, sale, or price of minor minerals after they have been lawfully excavated?
`IF state_rule_challenge and minor_mineral and mineral_was_lawfully_excavated and post_extraction_control THEN rule_exceeds_delegated_power`

**Application**
```
IF state_rule_challenge and minor_mineral and mineral_was_lawfully_excavated and post_extraction_control
  state_rule_challenge = unknown
  minor_mineral = False
  mineral_was_lawfully_excavated = False
  post_extraction_control = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** Allocations to State Government undertakings for commercial coal mining were contrary to the Coal Mines (Nationalisation) Act. Joint-venture arrangements with ineligible private firms were also impermissible where they put mining operations in private hands for commercial use.

---
### Issue
A witness’s evidence is not erased merely because the witness is declared hostile, and the court may rely on portions found dependable after careful scrutiny.

**Rule** (1.12, sim 0.961): Does the declaration of a witness as hostile automatically exclude the witness's testimony, or can portions of it be accepted based on reliability, consistency, or corroboration?
`IF witness_declared_hostile THEN hostile_witness_testimony_may_be_partially_accepted_if_reliable_and_corrobated`

**Application**
```
IF witness_declared_hostile
  witness_declared_hostile = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The court has formally designated the witness as hostile under the Evidence Act or procedural law.

**Rule** (M12, sim 0.912): Does a witness's relationship to or interest in a party automatically render his/her testimony inadmissible or require its rejection in a criminal proceeding?
`IF criminal_proceeding and witness_is_related_or_interested and testimony_is_credible THEN testimony_not_rejected_for_relationship_or_interest`

**Application**
```
IF criminal_proceeding and witness_is_related_or_interested and testimony_is_credible
  criminal_proceeding = True
  witness_is_related_or_interested = True
  testimony_is_credible = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: testimony_is_credible

**Rule** (1.9, sim 0.906): Does the acquittal of one or more co‑accused automatically preclude the conviction of another accused in the same criminal proceeding?
`IF multi_accused_criminal_case and some_coaccused_acquitted and credible_evidence_against_appellant and evidence_against_appellant_separable THEN coaccused_acquittal_not_automatic_bar_to_conviction`

**Application**
```
IF multi_accused_criminal_case and some_coaccused_acquitted and credible_evidence_against_appellant and evidence_against_appellant_separable
  multi_accused_criminal_case = unknown
  some_coaccused_acquitted = unknown
  credible_evidence_against_appellant = False
  evidence_against_appellant_separable = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The Court held that hostile testimony was not to be rejected en bloc and could be accepted to the extent it was dependable; it found that the witnesses had concealed material facts to protect the accused.

---
### Issue
A later suit for specific performance is not barred for omitting that relief from an earlier suit for permanent injunction when the two claims arise from independent causes of action.

**Rule** (12.0, sim 0.962): Does a later civil suit get barred by the rule against splitting claims (Order 2 Rule 2 CPC) or res judicata when it is founded on a cause of action different from that of an earlier suit?
`IF earlier_suit_exists and later_suit_exists and causes_of_action_are_distinct THEN later_suit_not_barred_by_order_2_rule_2`

**Application**
```
IF earlier_suit_exists and later_suit_exists and causes_of_action_are_distinct
  earlier_suit_exists = True
  later_suit_exists = True
  causes_of_action_are_distinct = True
=> condition True; THEN later_suit_not_barred_by_order_2_rule_2
```
**Conclusion:** later_suit_not_barred_by_order_2_rule_2
Would change if: earlier_suit_exists; later_suit_exists; causes_of_action_are_distinct

**Rule** (12.12, sim 0.929): Does an earlier civil suit (including representative, dissolution, partition or compromise proceedings) bar a later suit concerning a right, title or claim when the earlier suit did not conclusively decide that specific issue or did not bind the parties or property involved in the later suit?
`IF earlier_suit_exists and later_suit_concerns_right_not_fully_decided_in_earlier and (later_suit_parties_not_bound_by_earlier or subject_property_not_included_in_earlier) THEN later_suit_not_barred_by_res_judicata`

**Application**
```
IF earlier_suit_exists and later_suit_concerns_right_not_fully_decided_in_earlier and (later_suit_parties_not_bound_by_earlier or subject_property_not_included_in_earlier)
  earlier_suit_exists = True
  later_suit_concerns_right_not_fully_decided_in_earlier = True
  later_suit_parties_not_bound_by_earlier = False
  subject_property_not_included_in_earlier = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: later_suit_parties_not_bound_by_earlier; subject_property_not_included_in_earlier

**Rule** (12.3, sim 0.922): Does a prior judgment bar a later suit when the earlier proceeding did not finally adjudicate the specific issue or cause of action sought in the later suit?
`IF later_proceeding and prior_proceeding_exists and same_parties_or_in_privity and issue_not_decided_in_prior THEN later_proceeding_not_barred_by_res_judicata`

**Application**
```
IF later_proceeding and prior_proceeding_exists and same_parties_or_in_privity and issue_not_decided_in_prior
  later_proceeding = True
  prior_proceeding_exists = unknown
  same_parties_or_in_privity = True
  issue_not_decided_in_prior = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: There is an earlier judgment or decree involving at least one of the parties (or parties in legal privity).

**Court's actual conclusion:** The specific-performance suit was not barred by Order 2 Rule 2 and was maintainable for trial on the merits; the courts below erred in rejecting the plaint on that ground.

---
### Issue
Legislation terminating private coal-mining leases and restricting coal-mining operations falls within Parliament’s legislative competence when it advances the public-interest regulation and development of mineral resources.

**Rule** (33.1, sim 0.898): Does central legislation that regulates mining and mineral development invalidate a State law that vests ownership of, extinguishes private rights in, or reserves mineral‑bearing land for public‑sector exploitation?
`IF (state_law_vests_mineral_ownership or state_law_extinguishes_private_mineral_rights or state_law_reserves_mineral_land_for_public) and central_law_regulates_mining_development and central_law_does_not_acquire_ownership THEN state_ownership_or_reservation_is_valid_and_not_repugnant`

**Application**
```
IF (state_law_vests_mineral_ownership or state_law_extinguishes_private_mineral_rights or state_law_reserves_mineral_land_for_public) and central_law_regulates_mining_development and central_law_does_not_acquire_ownership
  state_law_vests_mineral_ownership = unknown
  state_law_extinguishes_private_mineral_rights = unknown
  state_law_reserves_mineral_land_for_public = True
  central_law_regulates_mining_development = unknown
  central_law_does_not_acquire_ownership = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The Union legislation (e.g., the Mines and Minerals (Development and Regulation) Act, 1957 and related rules) provides for the regulation and development of mines and minerals.; The Union legislation does not expressly transfer or acquire ownership of the mineral‑bearing land or the minerals themselves.

**Rule** (617.0, sim 0.893): Can a delegated rule under the Mines and Minerals (Development and Regulation) Act, 1957 validly prohibit private extraction of a minor mineral when the prohibition serves conservation or public‑interest objectives?
`IF delegated_rule_challenged and state_authorized_to_regulate_minor_mineral_concessions and prohibition_serves_conservation_or_public_interest and public_extraction_remains_available THEN private_extraction_prohibition_valid`

**Application**
```
IF delegated_rule_challenged and state_authorized_to_regulate_minor_mineral_concessions and prohibition_serves_conservation_or_public_interest and public_extraction_remains_available
  delegated_rule_challenged = False
  state_authorized_to_regulate_minor_mineral_concessions = unknown
  prohibition_serves_conservation_or_public_interest = True
  public_extraction_remains_available = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (351.0, sim 0.881): Does Article 31A(1)(e) of the Constitution bar a challenge to a law that modifies rights under a mineral lease used for extracting (winning) minerals on the grounds of Articles 14, 19 or 31?
`IF constitutional_challenge_to_law_modifying_mineral_lease_rights and lease_is_for_mineral_extraction THEN challenge_barred_under_Article_31A`

**Application**
```
IF constitutional_challenge_to_law_modifying_mineral_lease_rights and lease_is_for_mineral_extraction
  constitutional_challenge_to_law_modifying_mineral_lease_rights = unknown
  lease_is_for_mineral_extraction = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party seeks to invalidate a statute or rule on the basis that it infringes Articles 14, 19 or 31 of the Constitution, and the statute or rule alters, restricts, terminates or otherwise changes rights granted under a mineral lease.

**Court's actual conclusion:** Parliament had legislative competence to enact the amendment; it was not a mere device to terminate leases without advancing mineral regulation and development.

---
### Issue
A consent decree whose terms themselves transfer title to immovable property between living parties falls within the definitions of conveyance and instrument and is subject to stamp duty.

**Rule** (12.7, sim 0.886): Does a court decree (including a compromise decree or a decree incorporating a family settlement) relating to immovable property require compulsory registration under the Registration Act, 1908?
`IF (decree_is_court_decree_or_order and ((property_is_subject_matter_of_original_suit and decree_merely_recognizes_preexisting_right_or_settles_competing_titles) or (decree_predates_narrowing_amendment and decree_deals_with_property_outside_suit))) and not collusion_alleged and not gift_lease_or_decree_transfer_alleged THEN decree_exempt_from_compulsory_registration`

**Application**
```
IF (decree_is_court_decree_or_order and ((property_is_subject_matter_of_original_suit and decree_merely_recognizes_preexisting_right_or_settles_competing_titles) or (decree_predates_narrowing_amendment and decree_deals_with_property_outside_suit))) and not collusion_alleged and not gift_lease_or_decree_transfer_alleged
  decree_is_court_decree_or_order = True
  property_is_subject_matter_of_original_suit = unknown
  decree_merely_recognizes_preexisting_right_or_settles_competing_titles = False
  decree_predates_narrowing_amendment = unknown
  decree_deals_with_property_outside_suit = unknown
  collusion_alleged = unknown
  gift_lease_or_decree_transfer_alleged = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (18.2, sim 0.876): When a transfer of immovable property is made during pending litigation concerning that property, does the transfer remain effective and, if so, is it subject to the outcome of the litigation?
`IF property_litigation_pending and transfer_during_litigation and transferor_is_party_to_litigation THEN transferee_title_subject_to_litigation_outcome`

**Application**
```
IF property_litigation_pending and transfer_during_litigation and transferor_is_party_to_litigation
  property_litigation_pending = unknown
  transfer_during_litigation = unknown
  transferor_is_party_to_litigation = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A suit, appeal, or other proceeding that directly concerns the ownership or rights in the immovable property is pending at the time of the transfer.; The conveyance, lease, sale or any other dealing with the property is executed while the above litigation is still pending.; The person who effects the transfer is a party (or has been impleaded) in the pending litigation concerning the property.

**Rule** (1134.0, sim 0.875): Can an instrument styled as a release deed convey ownership or property rights when its operative terms clearly manifest an intention to transfer those rights?
`IF instrument_styled_as_release and operative_words_express_intent_to_transfer and intention_to_transfer_ownership THEN release_deed_operates_as_conveyance`

**Application**
```
IF instrument_styled_as_release and operative_words_express_intent_to_transfer and intention_to_transfer_ownership
  instrument_styled_as_release = unknown
  operative_words_express_intent_to_transfer = True
  intention_to_transfer_ownership = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The instrument is described, titled, or labeled as a release deed.

**Court's actual conclusion:** The consent decrees qualified as both conveyances and instruments under the definitions then in force and were liable to stamp duty under Entry 25 of Schedule I.

---
### Issue
A rent controller has discretion to retain a tenant’s defence and to extend the time for rent payment or deposit after a default, rather than automatically striking the defence or ordering eviction.

**Rule** (7.1, sim 0.944): In an eviction proceeding based on rent‑default, when does a court have to strike out the tenant’s defence for non‑payment or non‑deposit of rent?
`IF eviction_rent_proceeding and tenant_default_on_rent_deposit and (not deliberate_wilful_default or justification_present) THEN striking_out_defence_is_discretionary`

**Application**
```
IF eviction_rent_proceeding and tenant_default_on_rent_deposit and (not deliberate_wilful_default or justification_present)
  eviction_rent_proceeding = True
  tenant_default_on_rent_deposit = True
  deliberate_wilful_default = unknown
  justification_present = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The tenant’s failure to comply is intentional, contumacious, or made without any good or adequate reason, showing volitional non‑performance.; The tenant offers a credible explanation showing that the delay or default was due to circumstances beyond the tenant’s control, good‑faith mistake, excess payment retained by the landlord, or the rent‑deposit direction is legally non‑existent or improperly framed.

**Rule** (7.4, sim 0.915): Does a tenant who pays or tenders the arrears demanded within the statutory period, using a method authorized by the rent‑control legislation, avoid being held in default for the purpose of an eviction proceeding even if the landlord does not accept the payment?
`IF rent_default_eviction_proceeding and tenant_paid_or_tendered_arrears_within_prescribed_period and payment_method_authorized_by_statute THEN tenant_not_evicted_for_rent_default`

**Application**
```
IF rent_default_eviction_proceeding and tenant_paid_or_tendered_arrears_within_prescribed_period and payment_method_authorized_by_statute
  rent_default_eviction_proceeding = True
  tenant_paid_or_tendered_arrears_within_prescribed_period = False
  payment_method_authorized_by_statute = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (7.3, sim 0.912): Does a tenant's failure to pay rent on the stipulated due date, without a satisfactory cause, constitute a ground for eviction or habitual arrears even if the default is isolated, repeated, or preceded the enactment of the governing statute?
`IF rent_eviction_proceeding and rent_due_by_fixed_date and tenant_failed_to_pay_on_due_date and not sufficient_cause_shown THEN tenant_is_in_arrears_and_ground_for_eviction`

**Application**
```
IF rent_eviction_proceeding and rent_due_by_fixed_date and tenant_failed_to_pay_on_due_date and not sufficient_cause_shown
  rent_eviction_proceeding = True
  rent_due_by_fixed_date = True
  tenant_failed_to_pay_on_due_date = True
  sufficient_cause_shown = False
=> condition True; THEN tenant_is_in_arrears_and_ground_for_eviction
```
**Conclusion:** tenant_is_in_arrears_and_ground_for_eviction
Would change if: rent_eviction_proceeding; rent_due_by_fixed_date; tenant_failed_to_pay_on_due_date; sufficient_cause_shown

**Court's actual conclusion:** The controller’s power under Section 15(7) of the Delhi Rent Control Act, 1958 is discretionary and includes, by necessary implication, power to extend the time for payment or deposit of future rent. A default does not automatically require the defence to be struck out or eviction to follow.

---
### Issue
A transferee who claims the property under a transfer made during pending litigation cannot perfect title by adverse possession without a properly pleaded and proved hostile possession, and the transfer-pendency rule prevents such a claim from defeating the pending suit.

**Rule** (18.7, sim 0.930): Does a transfer or assignment of an interest in immovable property made during the pendency of a non‑collusive suit that directly concerns rights in that property, without the court’s permission, affect the rights determined by the suit or give the transferee an automatic right to be impleaded?
`IF non_collusive_property_rights_suit_pending and interest_transferred_during_suit_without_court_permission THEN transfer_subject_to_decree_rights`

**Application**
```
IF non_collusive_property_rights_suit_pending and interest_transferred_during_suit_without_court_permission
  non_collusive_property_rights_suit_pending = True
  interest_transferred_during_suit_without_court_permission = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An interest in the disputed immovable property is transferred, assigned, or otherwise dealt with while the suit is pending, and the transfer is made without obtaining leave or authority of the court.

**Rule** (18.2, sim 0.914): When a transfer of immovable property is made during pending litigation concerning that property, does the transfer remain effective and, if so, is it subject to the outcome of the litigation?
`IF property_litigation_pending and transfer_during_litigation and transferor_is_party_to_litigation THEN transferee_title_subject_to_litigation_outcome`

**Application**
```
IF property_litigation_pending and transfer_during_litigation and transferor_is_party_to_litigation
  property_litigation_pending = True
  transfer_during_litigation = True
  transferor_is_party_to_litigation = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The person who effects the transfer is a party (or has been impleaded) in the pending litigation concerning the property.

**Rule** (M3, sim 0.910): When does a claimant successfully establish title by adverse possession against the true owner?
`IF adverse_possession_claim and not adverse_possession_elements_proved THEN adverse_possession_claim_fails`

**Application**
```
IF adverse_possession_claim and not adverse_possession_elements_proved
  adverse_possession_claim = False
  adverse_possession_elements_proved = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: adverse_possession_claim

**Court's actual conclusion:** The purchasers had not perfected title by adverse possession; the claim was unavailable in view of the pending litigation and was also unsupported by adequate pleading and proof.

---
### Issue
A decree passed by a court with jurisdiction is not a nullity merely because of an alleged defect in notice or procedure, and its validity cannot be challenged collaterally in execution unless the court lacked inherent jurisdiction.

**Rule** (11.0, sim 0.942): Can an executing court entertain an objection that a decree is a nullity for lack of inherent jurisdiction and refuse execution, and what evidentiary limits apply?
`IF execution_proceeding and decree_challenged_as_nullity and lack_of_inherent_jurisdiction_is_apparent_on_record THEN executing_court_may_refuse_execution_and_treat_decree_as_nullity`

**Application**
```
IF execution_proceeding and decree_challenged_as_nullity and lack_of_inherent_jurisdiction_is_apparent_on_record
  execution_proceeding = True
  decree_challenged_as_nullity = unknown
  lack_of_inherent_jurisdiction_is_apparent_on_record = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party raises an objection that the decree or order is void (a nullity) because the court that passed it lacked inherent jurisdiction.; The original record (decree, pleadings, or court's findings) clearly shows that the court that passed the decree did not have the statutory power to entertain the suit, without the need to adduce fresh evidence.

**Rule** (11.15, sim 0.910): Can an executing court entertain an objection to a decree that requires investigation of facts not apparent on the face of the record?
`IF (execution_proceeding and objection_requires_fact_inquiry and not objection_apparent_on_record) THEN executing_court_must_execute_decree_without_deciding_objection`

**Application**
```
IF execution_proceeding and objection_requires_fact_inquiry and not objection_apparent_on_record
  execution_proceeding = True
  objection_requires_fact_inquiry = True
  objection_apparent_on_record = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The defect or lack of jurisdiction alleged in the objection is evident from the decree or the record without any further factual investigation.

**Rule** (11.8, sim 0.902): Does an order alleged to be invalid, void or a nullity continue to have legal effect until a competent court sets it aside or declares it invalid?
`IF order_alleged_invalid and order_has_not_been_set_aside THEN order_remains_effective_until_set_aside`

**Application**
```
IF order_alleged_invalid and order_has_not_been_set_aside
  order_alleged_invalid = True
  order_has_not_been_set_aside = True
=> condition True; THEN order_remains_effective_until_set_aside
```
**Conclusion:** order_remains_effective_until_set_aside
Would change if: order_alleged_invalid; order_has_not_been_set_aside

**Court's actual conclusion:** The decree was not void or inexecutable. Any challenge to alleged errors or procedural irregularities had to be pursued in appropriate proceedings to set it aside, rather than by a collateral challenge in execution.

---
### Issue
A court may convict fewer than five accused persons of an offence based on membership in an unlawful assembly only where the evidence establishes that at least five persons participated and the case has a proper evidentiary and charging basis for the additional members.

**Rule** (9.9, sim 0.927): Does an acquittal of some alleged participants defeat liability under Sections 141, 148 or 149 IPC when the prosecution relies on unlawful‑assembly liability?
`IF prosecution_seeks_unlawful_assembly_liability and assembly_of_five_or_more_proved THEN conviction_upheld`

**Application**
```
IF prosecution_seeks_unlawful_assembly_liability and assembly_of_five_or_more_proved
  prosecution_seeks_unlawful_assembly_liability = True
  assembly_of_five_or_more_proved = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: Evidence establishes that the unlawful assembly consisted of at least five persons, either by identification of five persons or by a credible inference that additional unnamed persons participated.

**Rule** (M21, sim 0.907): When does a member of an unlawful assembly incur criminal liability for an offence committed by the assembly under Section 149 of the Indian Penal Code?
`IF (assembly_of_five_or_more and member_at_time_of_offence and common_object_established and (member_shared_common_object or member_knew_offence_likely)) THEN member_liable_under_section_149`

**Application**
```
IF assembly_of_five_or_more and member_at_time_of_offence and common_object_established and (member_shared_common_object or member_knew_offence_likely)
  assembly_of_five_or_more = unknown
  member_at_time_of_offence = unknown
  common_object_established = unknown
  member_shared_common_object = unknown
  member_knew_offence_likely = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: At least five persons gathered together forming an assembly.; The accused was a member of the assembly when the offence was committed.; Evidence shows that the assembly shared a common object of a kind specified in Section 141, either at the time of formation or that it developed during the incident.

**Rule** (19.4, sim 0.893): When is a member of an unlawful assembly liable under Section 149 of the Indian Penal Code for an offence committed by the assembly?
`IF (unlawful_assembly and member_participated) and (offence_committed_in_prosecution_of_common_object or offence_likely_to_be_committed) THEN member_liable_for_offence_under_section_149`

**Application**
```
IF (unlawful_assembly and member_participated) and (offence_committed_in_prosecution_of_common_object or offence_likely_to_be_committed)
  unlawful_assembly = unknown
  member_participated = unknown
  offence_committed_in_prosecution_of_common_object = unknown
  offence_likely_to_be_committed = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An assembly of five or more persons whose common object is unlawful under Section 141 of the Indian Penal Code.; The accused’s participation in the assembly is established by evidence (e.g., presence, armed involvement, coordinated conduct).

**Court's actual conclusion:** Conviction of fewer than five persons is legally possible if the required basis for finding an assembly of five or more is established. The High Court had not made the necessary findings in this case, so the case had to be decided afresh.

---
### Issue
A state without a law regulating sugarcane supply and purchase cannot unilaterally fix a sugarcane price, although the parties may agree to a price above the central minimum.

**Rule** (2.2, sim 0.847): Does the omission of details that are not expressly mandated by the Land Acquisition statutes (such as the executing instrumentality, a development scheme, land type, urgency statement, individual notice, or prescribed form) invalidate a land acquisition notification or proceeding when the statutory minimum notice requirements are satisfied?
`IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute THEN proceeding_valid_despite_omission`

**Application**
```
IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute
  land_acquisition_proceeding = unknown
  statutory_minimum_notice_given = unknown
  omitted_detail_not_required_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding that seeks to acquire land under any provision of the Land Acquisition Act, a state urban‑improvement law, a housing‑board law, or a similar statutory scheme.; The authority has published the acquisition notice in the Official Gazette (or equivalent official publication) and has displayed public notice of the substance of the acquisition at a convenient place in the locality, as required by Section 4(1) of the Land Acquisition Act or the equivalent provision in the applicable statute.; Any of the following particulars is omitted from the notice or from the proceeding, and the relevant statute does not expressly make that particularity mandatory: (a) the instrumentality (government department or company) that will execute the public purpose; (b) a detailed development or use scheme prepared before the notice; (c) a description of whether the land is arable, waste or non‑arable; (d) an explicit statement of the existence or nature of urgency; (e) individual personal notice to each interested person when a public notice suffices; (f) compliance with a prescribed form (e.g., Form 15 award, contract format) when the substantive requirements of the award or agreement are met.

**Rule** (685.0, sim 0.842): Can a State impose a levy or fee on a matter that has been placed under Union legislative competence and for which no State or Concurrent List entry exists?
`IF state_imposes_levy_or_fee and subject_matter_is_under_union_control and no_state_or_concurrent_list_entry_supports_imposition THEN imposition_exceeds_state_legislative_competence`

**Application**
```
IF state_imposes_levy_or_fee and subject_matter_is_under_union_control and no_state_or_concurrent_list_entry_supports_imposition
  state_imposes_levy_or_fee = unknown
  subject_matter_is_under_union_control = unknown
  no_state_or_concurrent_list_entry_supports_imposition = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The State has enacted a law imposing a levy, tax, duty, or fee.; Parliament (or Union legislation) has assumed exclusive legislative authority over the subject matter of the levy/fee, as indicated by a Union List entry or a specific statute.; There is no entry in the State List or Concurrent List that authorises the State to legislate on the subject matter of the levy/fee.

**Rule** (4.0, sim 0.842): In a land‑acquisition compensation proceeding, when can evidence such as sale agreements, registers, prior awards or post‑notice sales be relied upon to determine market value?
`IF land_acquisition_compensation_proceeding and evidence_used_for_market_value_is_unacceptable THEN valuation_based_on_unacceptable_evidence_is_invalid`

**Application**
```
IF land_acquisition_compensation_proceeding and evidence_used_for_market_value_is_unacceptable
  land_acquisition_compensation_proceeding = unknown
  evidence_used_for_market_value_is_unacceptable = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is for fixing compensation for land acquired under the Land Acquisition Act or a similar statutory scheme.; The evidence offered to fix market value (e.g., sale agreements, sale deeds, valuation registers, prior awards, post‑notice sales, newspaper price reports) is not proved to be genuine, is not comparable in location/quality/size, is not contemporaneous with the acquisition date, or lacks any statutory basis for being treated as a market‑value schedule.

**Court's actual conclusion:** The state lacked power to fix the price unilaterally, but sugar mills and growers remained free to agree on a price above the central minimum.

---
### Issue
An arbitrator appointed under one of two independent agreements lacks authority to decide disputes arising under the other agreement unless those disputes fall within the arbitration submission.

**Rule** (153.0/0, sim 0.922): Does an arbitration clause cover a dispute when the dispute arises under a separate agreement or future contract and the parties to the dispute are not parties to the agreement containing the arbitration clause?
`IF arbitration_clause_exists and dispute_arises_from_separate_agreement and parties_to_dispute_not_bound_by_clause THEN arbitration_clause_does_not_cover_dispute`

**Application**
```
IF arbitration_clause_exists and dispute_arises_from_separate_agreement and parties_to_dispute_not_bound_by_clause
  arbitration_clause_exists = True
  dispute_arises_from_separate_agreement = True
  parties_to_dispute_not_bound_by_clause = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: At least one party to the present dispute was not a party to the agreement that contains the arbitration clause and therefore is not bound by that arbitration agreement.

**Rule** (86.0, sim 0.904): Does a limitation provision (including the general residual limitation article) bar a court application to file or refer an arbitration agreement when the application is made under arbitration legislation, and may the court reject such an application on the ground that the underlying claim is time‑barred?
`IF application_to_file_arbitration_agreement and made_under_arbitration_legislation and not contrary_intent_to_extend_residual_limitation and (not underlying_claim_limitation_objection or limitation_rule_governs_arbitrator) THEN application_proceeds_without_limitation_bar`

**Application**
```
IF application_to_file_arbitration_agreement and made_under_arbitration_legislation and not contrary_intent_to_extend_residual_limitation and (not underlying_claim_limitation_objection or limitation_rule_governs_arbitrator)
  application_to_file_arbitration_agreement = unknown
  made_under_arbitration_legislation = unknown
  contrary_intent_to_extend_residual_limitation = unknown
  underlying_claim_limitation_objection = unknown
  limitation_rule_governs_arbitrator = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An application is filed before a court seeking an order to file a written arbitration agreement and/or to refer the dispute to arbitration.; The application is made pursuant to a specific arbitration statute (e.g., Arbitration Act 1940 or Arbitration and Conciliation Act 1996) rather than under the Code of Civil Procedure.; The arbitration legislation or a rule thereunder expressly states, or clearly intends, that the general residual limitation article (or any similar limitation period for applications) applies to such arbitration‑agreement applications.

**Rule** (340.0, sim 0.899): Can an arbitrator act beyond the scope of the claim or matters referred by the court or the arbitration agreement?
`IF (court_referred_arbitration and claim_amount_specified and additional_claim_outside_reference) or (award_already_made and court_directed_arbitrator_to_make_fresh_award) or (arbitrator_issued_interim_direction and direction_exceeded_reference and no_agreement_authorized_interim_measures) THEN action_is_beyond_jurisdiction`

**Application**
```
IF (court_referred_arbitration and claim_amount_specified and additional_claim_outside_reference) or (award_already_made and court_directed_arbitrator_to_make_fresh_award) or (arbitrator_issued_interim_direction and direction_exceeded_reference and no_agreement_authorized_interim_measures)
  court_referred_arbitration = False
  claim_amount_specified = False
  additional_claim_outside_reference = unknown
  award_already_made = False
  court_directed_arbitrator_to_make_fresh_award = False
  arbitrator_issued_interim_direction = False
  direction_exceeded_reference = False
  no_agreement_authorized_interim_measures = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: award_already_made + court_directed_arbitrator_to_make_fresh_award

**Court's actual conclusion:** The arbitrator appointed under the dealership agreement had no authority to decide disputes under the separate lease agreement. The award changing the lease rent and lease period dealt with matters beyond the submission to arbitration and was set aside to that extent.

---
### Issue
A tenant is entitled to restoration under Section 13(B)(1) when the holding was sold in execution of a rent-arrears decree, the tenant was dispossessed within the statutory period, the statutory deposit and application requirements are met, and no qualifying bona fide purchase bars restoration.

**Rule** (7.5, sim 0.901): Does a tenant obtain protection from eviction under rent‑control statutes by satisfying the statutory payment requirements, and what constitutes compliance?
`IF rent_control_eviction_proceeding and tenant_seeks_statutory_protection and full_payment_by_first_hearing and regular_payment_until_decision THEN tenant_protected_from_eviction`

**Application**
```
IF rent_control_eviction_proceeding and tenant_seeks_statutory_protection and full_payment_by_first_hearing and regular_payment_until_decision
  rent_control_eviction_proceeding = unknown
  tenant_seeks_statutory_protection = unknown
  full_payment_by_first_hearing = False
  regular_payment_until_decision = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (344.0, sim 0.897): Does a tenant lose a statutory right (such as pre‑emption or statutory re‑occupation after rebuilding) if the qualifying tenancy ends before the decree deciding the claim?
`IF statutory_tenant_right_claim and claimant_was_tenant_at_trigger and tenancy_ended_before_decree THEN claim_denied`

**Application**
```
IF statutory_tenant_right_claim and claimant_was_tenant_at_trigger and tenancy_ended_before_decree
  statutory_tenant_right_claim = unknown
  claimant_was_tenant_at_trigger = True
  tenancy_ended_before_decree = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claim is made under a statute that grants a tenant a right (e.g., pre‑emption under the Punjab Pre‑emption Act or re‑occupation after rebuilding under the Delhi and Ajmer Rent Control Act) which is conditioned on the claimant holding the land as a tenant.

**Rule** (M16, sim 0.889): Does a tenant obtain protection from eviction for rent default when the tenant fails to make a valid payment or deposit of rent in accordance with the statutory procedure prescribed by the applicable rent law?
`IF rent_default_eviction_proceeding and tenant_failed_to_make_valid_payment_or_deposit_according_to_statutory_procedure THEN tenant_not_entitled_to_protection_from_eviction_for_rent_default`

**Application**
```
IF rent_default_eviction_proceeding and tenant_failed_to_make_valid_payment_or_deposit_according_to_statutory_procedure
  rent_default_eviction_proceeding = True
  tenant_failed_to_make_valid_payment_or_deposit_according_to_statutory_procedure = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The tenant either (a) did not pay the full amount of arrears, interest and costs within the time prescribed, or (b) deposited the rent in a manner or before/after a deadline that is not the one prescribed by the rent‑control statute, and no statutory extension or exemption applies.

**Court's actual conclusion:** The tenants were entitled to restoration of possession; the later decree to recover possession from their trespass did not defeat that entitlement.

---
### Issue
An order permitting rent to be deposited does not prevent the court hearing an eviction suit from examining whether the deposit met the statutory requirements.

**Rule** (7.3, sim 0.900): Does a tenant's failure to pay rent on the stipulated due date, without a satisfactory cause, constitute a ground for eviction or habitual arrears even if the default is isolated, repeated, or preceded the enactment of the governing statute?
`IF rent_eviction_proceeding and rent_due_by_fixed_date and tenant_failed_to_pay_on_due_date and not sufficient_cause_shown THEN tenant_is_in_arrears_and_ground_for_eviction`

**Application**
```
IF rent_eviction_proceeding and rent_due_by_fixed_date and tenant_failed_to_pay_on_due_date and not sufficient_cause_shown
  rent_eviction_proceeding = unknown
  rent_due_by_fixed_date = unknown
  tenant_failed_to_pay_on_due_date = unknown
  sufficient_cause_shown = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is an eviction, rent-recovery, or rent-control action brought against the tenant under a rent‑control or tenancy statute.; The tenancy or statutory order requires rent to be paid on a specific calendar date each month (or by a fixed deadline).; The tenant did not make the required rent payment (or deposit) on the date prescribed for that period, whether the failure occurred once or on multiple occasions.

**Rule** (7.1, sim 0.899): In an eviction proceeding based on rent‑default, when does a court have to strike out the tenant’s defence for non‑payment or non‑deposit of rent?
`IF eviction_rent_proceeding and tenant_default_on_rent_deposit and (not deliberate_wilful_default or justification_present) THEN striking_out_defence_is_discretionary`

**Application**
```
IF eviction_rent_proceeding and tenant_default_on_rent_deposit and (not deliberate_wilful_default or justification_present)
  eviction_rent_proceeding = unknown
  tenant_default_on_rent_deposit = unknown
  deliberate_wilful_default = unknown
  justification_present = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The suit is an eviction or possession proceeding that rests on the tenant’s alleged failure to pay or deposit rent as required by the applicable rent‑control legislation.; The tenant failed to make a rent payment or deposit in the manner, amount or time ordered by the court (including late, missed or irregular deposits).

**Rule** (26.2, sim 0.898): In a landlord‑tenant eviction proceeding based on the landlord’s personal/bona‑fide requirement, must the court consider material events that occur after the suit is filed and may affect the existence of that requirement?
`IF personal_requirement_eviction_proceeding and material_subsequent_event_affects_need THEN court_must_consider_event_and_mould_relief`

**Application**
```
IF personal_requirement_eviction_proceeding and material_subsequent_event_affects_need
  personal_requirement_eviction_proceeding = unknown
  material_subsequent_event_affects_need = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The eviction suit is filed by the landlord on the ground that he or a family member has a personal or bona‑fide need for the premises (e.g., for residence, business, professional practice).; A factual development that occurs after the filing of the eviction suit and that either satisfies the landlord’s claimed need (e.g., acquisition of alternative premises, death of the landlord, fulfillment of the need) or extinguishes it, and the event is relevant, proven and not merely speculative.

**Court's actual conclusion:** The order permitting the deposit was not conclusive in the eviction suit. The court hearing that suit could examine the validity of the deposit and whether the statutory requirements had been met.

---
### Issue
An appeal filed out of time with an application to condone delay remains an appeal even when it is disposed of without a hearing on the merits.

**Rule** (7.0, sim 0.916): When may a court condone a delay in filing an appeal, application or petition that is beyond the prescribed limitation period?
`IF delayed_filing and sufficient_cause and not_bad_faith THEN delay_condoned`

**Application**
```
IF delayed_filing and sufficient_cause and not_bad_faith
  delayed_filing = True
  sufficient_cause = unknown
  not_bad_faith = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The applicant has shown a reasonable, justifiable and rational explanation for the delay that is not attributable to negligence, mala fides or deliberate inaction.; There is no evidence that the delay was caused by bad faith, willful neglect, or an attempt to evade the limitation period.

**Rule** (7.16, sim 0.908): Can a delay in filing an appeal be condoned when the alleged cause for the delay arose only after the limitation period had expired?
`IF delayed_appeal and not pre_expiry_sufficient_cause THEN delay_condonation_denied`

**Application**
```
IF delayed_appeal and not pre_expiry_sufficient_cause
  delayed_appeal = unknown
  pre_expiry_sufficient_cause = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The appeal (or statutory appeal) was filed after the period prescribed by the Limitation Act, 1963 had expired.; A cause or circumstance that arose before the expiry of the limitation period and, if proved, would have made it impossible to file the appeal within time, thereby satisfying the requirement of sufficient cause under Section 5 of the Limitation Act, 1963.

**Rule** (17.6, sim 0.894): Does a higher court set aside a lower authority's discretionary decision merely because the party seeking relief delayed filing the petition?
`IF higher_court_review_of_lower_authority_decision and lower_authority_exercised_discretion_to_entertain and challenge_is_based_solely_on_delay THEN higher_court_refuses_to_set_aside_due_to_delay`

**Application**
```
IF higher_court_review_of_lower_authority_decision and lower_authority_exercised_discretion_to_entertain and challenge_is_based_solely_on_delay
  higher_court_review_of_lower_authority_decision = True
  lower_authority_exercised_discretion_to_entertain = unknown
  challenge_is_based_solely_on_delay = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The lower authority, exercising its statutory or inherent discretion, chose to admit or entertain the original petition/revision despite the passage of time.; The appellant’s principal ground for the higher‑court challenge is that the lower authority should not have entertained the matter because of the delay in filing, without raising any other substantive merit.

**Court's actual conclusion:** An appeal does not cease to be an appeal because it was filed out of time or was disposed of on a preliminary ground rather than on its merits.

---
### Issue
An eviction order based on a landlord’s bona fide residential need need not expressly state that execution is postponed by law.

**Rule** (3.8, sim 0.917): Does a special eviction provision that contains an overriding (non‑obstante) clause displace a prior‑permission requirement imposed by another statute covering the same premises?
`IF eviction_proceeding_uses_special_provision_with_override_clause and other_law_requires_prior_permission and statutes_are_inconsistent_on_same_premises THEN prior_permission_not_required`

**Application**
```
IF eviction_proceeding_uses_special_provision_with_override_clause and other_law_requires_prior_permission and statutes_are_inconsistent_on_same_premises
  eviction_proceeding_uses_special_provision_with_override_clause = unknown
  other_law_requires_prior_permission = unknown
  statutes_are_inconsistent_on_same_premises = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The eviction suit is instituted under a statutory provision that expressly contains a non‑obstante or overriding clause giving that provision precedence over other laws.; Another statute that applies to the same premises imposes a requirement to obtain prior permission from a competent authority before commencing eviction proceedings.; The two statutes (the special provision and the other law) both govern the same premises and their requirements conflict with each other.

**Rule** (3.6, sim 0.909): Does a landlord's claim of personal residential requirement remain a valid ground for eviction when the eviction order also cites demolition, reconstruction, or planned alterations?
`IF eviction_proceeding and landlord_bona_fide_personal_requirement_primary and (demolition_reconstruction_ground_mentioned or planned_alterations_before_occupation) and landlord_bona_fide_need_assessed THEN eviction_allowed_on_personal_requirement`

**Application**
```
IF eviction_proceeding and landlord_bona_fide_personal_requirement_primary and (demolition_reconstruction_ground_mentioned or planned_alterations_before_occupation) and landlord_bona_fide_need_assessed
  eviction_proceeding = unknown
  landlord_bona_fide_personal_requirement_primary = True
  demolition_reconstruction_ground_mentioned = False
  planned_alterations_before_occupation = unknown
  landlord_bona_fide_need_assessed = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The landlord has instituted a proceeding seeking possession of the premises under a rent‑control or accommodation‑control statute.; The landlord states an intention to carry out alterations, repairs, or reconstruction before occupying the premises for personal residence.

**Rule** (11.1, sim 0.904): Does a landlord need to give a separate notice under the general Transfer of Property Act (or equivalent general lease‑termination notice) when seeking eviction through a special statutory eviction proceeding that provides its own procedure?
`IF special_statutory_eviction_proceeding and statutory_eviction_requirements_met THEN separate_general_notice_not_required`

**Application**
```
IF special_statutory_eviction_proceeding and statutory_eviction_requirements_met
  special_statutory_eviction_proceeding = unknown
  statutory_eviction_requirements_met = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The eviction action is instituted under a specific rent‑control, public‑premises, or other special statute that contains a complete procedure for eviction.; The landlord has complied with all substantive grounds and procedural steps prescribed by that special statute for obtaining eviction.

**Court's actual conclusion:** The eviction order was not required to recite the restriction; the law itself prevented the landlord from executing it before the statutory period expired.

---
### Issue
A court cannot convert a suit for declaration of title and injunction into a suit for partition and grant partition as a lesser relief when the causes of action differ and the suit omits other joint family properties and co-sharers.

**Rule** (12.0, sim 0.900): Does a later civil suit get barred by the rule against splitting claims (Order 2 Rule 2 CPC) or res judicata when it is founded on a cause of action different from that of an earlier suit?
`IF earlier_suit_exists and later_suit_exists and causes_of_action_are_distinct THEN later_suit_not_barred_by_order_2_rule_2`

**Application**
```
IF earlier_suit_exists and later_suit_exists and causes_of_action_are_distinct
  earlier_suit_exists = unknown
  later_suit_exists = unknown
  causes_of_action_are_distinct = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An earlier civil suit concerning the same parties or related subject matter was filed before the later suit.; A later civil suit concerning the same subject matter was filed after the earlier suit.; The factual and legal basis (cause of action) for the later suit is different from that of the earlier suit, so that the relief sought in the later suit could not have been claimed in the earlier suit.

**Rule** (M29, sim 0.895): Does a later suit or claim for relief that was omitted from an earlier suit, without the court’s leave, and arising from the same cause of action, get barred under Order II Rule 2 of the CPC (or the constructive‑res‑judicata principle of Section 11(Explanation IV) CPC)?
`IF (later_suit_for_omitted_relief or later_claim_for_omitted_ground) and same_cause_of_action and plaintiff_entitled_to_relief and relief_omitted_without_leave THEN later_suit_or_claim_barred`

**Application**
```
IF (later_suit_for_omitted_relief or later_claim_for_omitted_ground) and same_cause_of_action and plaintiff_entitled_to_relief and relief_omitted_without_leave
  later_suit_for_omitted_relief = unknown
  later_claim_for_omitted_ground = unknown
  same_cause_of_action = unknown
  plaintiff_entitled_to_relief = unknown
  relief_omitted_without_leave = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (13.1/0, sim 0.891): Is a suit for a declaration of title or ownership maintainable when the plaintiff is out of possession (or the defendant possesses the disputed property) and the plaintiff omits to seek the consequential relief (such as possession) that is available to him?
`IF declaratory_suit and plaintiff_out_of_possession and plaintiff_omits_consequential_relief THEN declaratory_suit_not_maintainable`

**Application**
```
IF declaratory_suit and plaintiff_out_of_possession and plaintiff_omits_consequential_relief
  declaratory_suit = True
  plaintiff_out_of_possession = unknown
  plaintiff_omits_consequential_relief = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The High Court was not justified in granting partition through amendment; the trial court’s and first appellate court’s decrees dismissing the suits were restored.

---
### Issue
A charge on immovable property does not require witness attestation merely because provisions governing simple mortgages apply to the charge.

**Rule** (15.0, sim 0.879): When is a will or other attested document not proved because the required attesting witnesses have not been examined and no specific denial of execution exists?
`IF testamentary_proceeding and attesting_witness_examined and examined_witness_fails_due_attestation and another_attesting_witness_available and not another_attesting_witness_examined and not execution_specifically_denied THEN document_not_proved`

**Application**
```
IF testamentary_proceeding and attesting_witness_examined and examined_witness_fails_due_attestation and another_attesting_witness_available and not another_attesting_witness_examined and not execution_specifically_denied
  testamentary_proceeding = False
  attesting_witness_examined = unknown
  examined_witness_fails_due_attestation = unknown
  another_attesting_witness_available = unknown
  another_attesting_witness_examined = unknown
  execution_specifically_denied = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (2.2, sim 0.868): Does the omission of details that are not expressly mandated by the Land Acquisition statutes (such as the executing instrumentality, a development scheme, land type, urgency statement, individual notice, or prescribed form) invalidate a land acquisition notification or proceeding when the statutory minimum notice requirements are satisfied?
`IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute THEN proceeding_valid_despite_omission`

**Application**
```
IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute
  land_acquisition_proceeding = unknown
  statutory_minimum_notice_given = unknown
  omitted_detail_not_required_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding that seeks to acquire land under any provision of the Land Acquisition Act, a state urban‑improvement law, a housing‑board law, or a similar statutory scheme.; The authority has published the acquisition notice in the Official Gazette (or equivalent official publication) and has displayed public notice of the substance of the acquisition at a convenient place in the locality, as required by Section 4(1) of the Land Acquisition Act or the equivalent provision in the applicable statute.; Any of the following particulars is omitted from the notice or from the proceeding, and the relevant statute does not expressly make that particularity mandatory: (a) the instrumentality (government department or company) that will execute the public purpose; (b) a detailed development or use scheme prepared before the notice; (c) a description of whether the land is arable, waste or non‑arable; (d) an explicit statement of the existence or nature of urgency; (e) individual personal notice to each interested person when a public notice suffices; (f) compliance with a prescribed form (e.g., Form 15 award, contract format) when the substantive requirements of the award or agreement are met.

**Rule** (M23, sim 0.865): Does a contract or agreement for the sale of immovable property transfer any title, ownership interest, or charge in the property when the law requires a registered instrument and such registration has not been completed?
`IF immovable_property_sale_contract and transfer_requires_registration and not registered_conveyance_completed THEN no_title_or_interest_transferred`

**Application**
```
IF immovable_property_sale_contract and transfer_requires_registration and not registered_conveyance_completed
  immovable_property_sale_contract = unknown
  transfer_requires_registration = unknown
  registered_conveyance_completed = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: There exists a contract or agreement for the sale of immovable property between the parties.; The applicable law (statutory threshold, land‑reform act, or other provision) mandates that a transfer of the immovable property must be effected by a registered instrument.; A deed transferring title in the immovable property to the purchaser has been executed and the registration of that deed has been completed in the public register.

**Court's actual conclusion:** The charge did not require witness attestation; because the bond was duly registered, it was valid and operative.

---
### Issue
A lessee’s contractual payment to reimburse a landholder’s statutory liability does not make the lessee an inferior holder or make the landholder an agent collecting the charge for the government.

**Rule** (2.7, sim 0.881): Does a tenant's or lessee's acquisition of only a part of the landlord's interest, or the holding of lease and mortgage interests by the same person, automatically merge the tenancy/lease and extinguish the landlord‑tenant relationship?
`IF (partial_acquisition_of_landlord_interest) or (lease_and_mortgage_held_by_same_person_without_higher_lower_relation) or (acquisition_of_subordinate_interest_without_intent_to_merge) THEN tenancy_continues_without_merger`

**Application**
```
IF partial_acquisition_of_landlord_interest or lease_and_mortgage_held_by_same_person_without_higher_lower_relation or acquisition_of_subordinate_interest_without_intent_to_merge
  partial_acquisition_of_landlord_interest = False
  lease_and_mortgage_held_by_same_person_without_higher_lower_relation = unknown
  acquisition_of_subordinate_interest_without_intent_to_merge = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A single person holds both a leasehold interest and a mortgage (or usufructuary mortgage) over the same property, and the lease and mortgage are not in a hierarchical (higher‑lower) relationship as defined under the Transfer of Property Act.; The holder possesses both a superior landlord interest and a subordinate raiyati (or similar) interest in the same land, but there is no clear, express intention to merge the two interests into a single estate.

**Rule** (14.0, sim 0.880): Does a landlord’s acceptance of rent (or other payment) after a notice of termination or after lease expiry, by itself, waive the termination notice or create a new tenancy/holding‑over when there is no other evidence of the landlord’s assent to continued possession?
`IF (acceptance_of_rent_after_termination_notice or acceptance_of_rent_after_lease_expiry) and landlord_continues_eviction_proceeding and not landlord_shows_assent_to_continued_possession THEN acceptance_of_rent_alone_does_not_waive_notice_or_create_new_tenancy`

**Application**
```
IF (acceptance_of_rent_after_termination_notice or acceptance_of_rent_after_lease_expiry) and landlord_continues_eviction_proceeding and not landlord_shows_assent_to_continued_possession
  acceptance_of_rent_after_termination_notice = unknown
  acceptance_of_rent_after_lease_expiry = unknown
  landlord_continues_eviction_proceeding = unknown
  landlord_shows_assent_to_continued_possession = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The landlord, after accepting the rent, either filed an eviction suit, pursued the suit, or otherwise acted to enforce possession.; The landlord, by any act or communication (e.g., written renewal, explicit statement, conduct that a reasonable person would interpret as consent), indicates agreement to let the tenant remain in possession after the termination notice or lease expiry.

**Rule** (31.6, sim 0.866): Is a levy that is a royalty payment for mineral extraction rights, a cess imposed on such royalty, or a charge per unit of mineral produced, a tax on land or mineral rights under the Constitution?
`IF (levy_related_to_royalty_or_mineral_production) and (levy_is_not_direct_tax_on_land_or_mineral_rights) THEN levy_is_not_a_tax_on_land_or_mineral_rights`

**Application**
```
IF levy_related_to_royalty_or_mineral_production and levy_is_not_direct_tax_on_land_or_mineral_rights
  levy_related_to_royalty_or_mineral_production = False
  levy_is_not_direct_tax_on_land_or_mineral_rights = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: levy_related_to_royalty_or_mineral_production + levy_is_not_direct_tax_on_land_or_mineral_rights

**Court's actual conclusion:** The lessee was not an inferior holder; the landholder remained liable for the cess, and the landholder was not the government’s agent for collecting it.

---
### Issue
A rent controller has no discretion to extend the time fixed by law for complying with an order requiring payment or deposit of rent.

**Rule** (179.0, sim 0.898): Can an executing court validly extend a time limit that was fixed by a party agreement or by statute, and does such an unchallenged extension alter the original decree or order?
`IF execution_stage and deadline_fixed_by_agreement_or_statute and court_extended_deadline THEN void_extension_does_not_modify_decree_or_bar_enforcement`

**Application**
```
IF execution_stage and deadline_fixed_by_agreement_or_statute and court_extended_deadline
  execution_stage = True
  deadline_fixed_by_agreement_or_statute = unknown
  court_extended_deadline = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (M16, sim 0.884): Does a tenant obtain protection from eviction for rent default when the tenant fails to make a valid payment or deposit of rent in accordance with the statutory procedure prescribed by the applicable rent law?
`IF rent_default_eviction_proceeding and tenant_failed_to_make_valid_payment_or_deposit_according_to_statutory_procedure THEN tenant_not_entitled_to_protection_from_eviction_for_rent_default`

**Application**
```
IF rent_default_eviction_proceeding and tenant_failed_to_make_valid_payment_or_deposit_according_to_statutory_procedure
  rent_default_eviction_proceeding = unknown
  tenant_failed_to_make_valid_payment_or_deposit_according_to_statutory_procedure = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An eviction suit or proceeding is based on the ground that the tenant has not paid or tendered rent that is legally recoverable.

**Rule** (74.0, sim 0.883): Can a non‑court statutory or quasi‑judicial authority condone delay under Section 5 of the Limitation Act when the special enactment governing the proceeding does not expressly empower it to extend the prescribed filing period?
`IF (non_court_authority and special_law_prescribes_filing_deadline and no_express_power_to_extend_deadline and application_filed_after_deadline) THEN delay_cannot_be_condoned`

**Application**
```
IF non_court_authority and special_law_prescribes_filing_deadline and no_express_power_to_extend_deadline and application_filed_after_deadline
  non_court_authority = True
  special_law_prescribes_filing_deadline = unknown
  no_express_power_to_extend_deadline = unknown
  application_filed_after_deadline = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The applicable special statute or regulation sets a specific time limit for filing the appeal, application, reference, leave or other proceeding.; The special law contains no express provision, nor an implication from its scheme, that allows the authority to extend or condone the filing deadline.; The appeal, application, reference, or other pleading was submitted after the prescribed deadline had expired.

**Court's actual conclusion:** The controller cannot extend the time prescribed for compliance with the order.

---
### Issue
Occupancy rights under a law whose occupancy provisions commence after vesting are determined by who is lawfully in possession when those provisions commence.

**Rule** (M25, sim 0.883): When can a plaintiff obtain possession or an injunction based on (prior) possession without proving a documentary title, and what must the defendant show to defeat such a claim?
`IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and (defendant_fails_to_establish_better_title) and (claim_not_time_barred) THEN relief_in_possession_claim_granted`

**Application**
```
IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and defendant_fails_to_establish_better_title and claim_not_time_barred
  plaintiff_seeks_possession_or_injunction = unknown
  plaintiff_established_possession = unknown
  defendant_fails_to_establish_better_title = unknown
  claim_not_time_barred = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The plaintiff has filed a suit for possession of land or an injunction to protect possession.; The plaintiff has proved, on the facts, that he is in actual, settled or prior possession of the disputed property.; The defendant has not proved a subsisting, superior title or any other legal right that would outweigh the plaintiff's possession.; The plaintiff’s claim is within the limitation period applicable to a possession suit or injunction (e.g., the 12‑year period under the Limitation Act for prior‑possession suits).

**Rule** (8.1, sim 0.881): Does a statutory amendment or new rent‑control provision govern an eviction/possession proceeding that was pending when the amendment came into force?
`IF proceeding_is_eviction_or_possession and proceeding_pending_when_amendment_took_effect and ( amendment_expressly_applies_to_pending or amendment_is_clarificatory_or_modifies_without_radical_departure or amendment_preserves_or_restores_rights ) THEN amendment_applies_to_pending_proceeding`

**Application**
```
IF proceeding_is_eviction_or_possession and proceeding_pending_when_amendment_took_effect and (amendment_expressly_applies_to_pending or amendment_is_clarificatory_or_modifies_without_radical_departure or amendment_preserves_or_restores_rights)
  proceeding_is_eviction_or_possession = True
  proceeding_pending_when_amendment_took_effect = unknown
  amendment_expressly_applies_to_pending = unknown
  amendment_is_clarificatory_or_modifies_without_radical_departure = unknown
  amendment_preserves_or_restores_rights = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The suit or its appeal had not been finally decided at the date the amendment or new law came into force.

**Rule** (681.0, sim 0.880): Does mere physical possession of a building, without lawful title or legal holding, qualify a person for statutory settlement under the U.P. Zamindari Abolition and Land Reforms Act?
`IF building_settlement_proceeding and building_within_vested_estate and person_physically_possessed_building and not person_lawfully_held_building THEN not_eligible_for_deemed_settlement`

**Application**
```
IF building_settlement_proceeding and building_within_vested_estate and person_physically_possessed_building and not person_lawfully_held_building
  building_settlement_proceeding = unknown
  building_within_vested_estate = True
  person_physically_possessed_building = True
  person_lawfully_held_building = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The operative date for deciding occupancy rights was the commencement of the full law, not the initial vesting. An inamdar who accepted a tenant’s surrender and remained in possession on that date was entitled to occupancy rights; where both claimed possession, the Government had to determine who was lawfully in possession on that date. The appeals were dismissed. 

---
### Issue
A land acquisition notification is sufficiently descriptive when it identifies the land and makes further land plans and details available, and a later objection to its description may be rejected when no such deficiency was raised within the objection period.

**Rule** (2.9, sim 0.937): When does a land‑acquisition notification satisfy the requirement of sufficient description of public purpose and land identification so that it is not invalid for vagueness?
`IF acquisition_notification_challenge and public_purpose_described_understandably and (land_identifiable_from_notice_or_referenced_plan or owners_knew_purpose) and owners_made_detailed_objections and not substantial_prejudice_shown THEN notification_not_invalid_for_vagueness`

**Application**
```
IF acquisition_notification_challenge and public_purpose_described_understandably and (land_identifiable_from_notice_or_referenced_plan or owners_knew_purpose) and owners_made_detailed_objections and not substantial_prejudice_shown
  acquisition_notification_challenge = True
  public_purpose_described_understandably = unknown
  land_identifiable_from_notice_or_referenced_plan = True
  owners_knew_purpose = unknown
  owners_made_detailed_objections = unknown
  substantial_prejudice_shown = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The notice states the public purpose in terms that are clear in the factual and statutory context, or the purpose is explained by the record so that a reasonable person can understand it.; The owners filed written objections that specifically addressed the stated purpose or the land concerned, showing they understood the purpose.

**Rule** (2.2, sim 0.900): Does the omission of details that are not expressly mandated by the Land Acquisition statutes (such as the executing instrumentality, a development scheme, land type, urgency statement, individual notice, or prescribed form) invalidate a land acquisition notification or proceeding when the statutory minimum notice requirements are satisfied?
`IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute THEN proceeding_valid_despite_omission`

**Application**
```
IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute
  land_acquisition_proceeding = True
  statutory_minimum_notice_given = unknown
  omitted_detail_not_required_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The authority has published the acquisition notice in the Official Gazette (or equivalent official publication) and has displayed public notice of the substance of the acquisition at a convenient place in the locality, as required by Section 4(1) of the Land Acquisition Act or the equivalent provision in the applicable statute.; Any of the following particulars is omitted from the notice or from the proceeding, and the relevant statute does not expressly make that particularity mandatory: (a) the instrumentality (government department or company) that will execute the public purpose; (b) a detailed development or use scheme prepared before the notice; (c) a description of whether the land is arable, waste or non‑arable; (d) an explicit statement of the existence or nature of urgency; (e) individual personal notice to each interested person when a public notice suffices; (f) compliance with a prescribed form (e.g., Form 15 award, contract format) when the substantive requirements of the award or agreement are met.

**Rule** (1031.0, sim 0.897): Does a land acquisition challenge based on alleged lack of notice or symbolic possession succeed when the notice was actually served and the authority has evidence of actual possession or an opportunity to object?
`IF land_acquisition_challenge and notice_served and (possession_taken or opportunity_to_object) THEN challenge_rejected`

**Application**
```
IF land_acquisition_challenge and notice_served and (possession_taken or opportunity_to_object)
  land_acquisition_challenge = unknown
  notice_served = True
  possession_taken = unknown
  opportunity_to_object = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party is contesting the validity of a land acquisition order.

**Court's actual conclusion:** The notification was not vague, and the later complaint about its description did not require consideration because it was raised outside the prescribed period.

---
### Issue
An application for judicial appointment under the agreed-procedure route is maintainable only when the parties have a written arbitration agreement and have agreed in writing on the appointment procedure.

**Rule** (86.0, sim 0.895): Does a limitation provision (including the general residual limitation article) bar a court application to file or refer an arbitration agreement when the application is made under arbitration legislation, and may the court reject such an application on the ground that the underlying claim is time‑barred?
`IF application_to_file_arbitration_agreement and made_under_arbitration_legislation and not contrary_intent_to_extend_residual_limitation and (not underlying_claim_limitation_objection or limitation_rule_governs_arbitrator) THEN application_proceeds_without_limitation_bar`

**Application**
```
IF application_to_file_arbitration_agreement and made_under_arbitration_legislation and not contrary_intent_to_extend_residual_limitation and (not underlying_claim_limitation_objection or limitation_rule_governs_arbitrator)
  application_to_file_arbitration_agreement = False
  made_under_arbitration_legislation = unknown
  contrary_intent_to_extend_residual_limitation = unknown
  underlying_claim_limitation_objection = unknown
  limitation_rule_governs_arbitrator = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (189.0, sim 0.879): When does a court have the authority to appoint an arbitrator (sole or substitute) in an arbitration proceeding?
`IF arbitration_proceeding and (tribunal_not_constituted or arbitrator_vacancy) and agreement_allows_court_appointment and parties_agree_or_no_objection THEN court_appoints_arbitrator`

**Application**
```
IF arbitration_proceeding and (tribunal_not_constituted or arbitrator_vacancy) and agreement_allows_court_appointment and parties_agree_or_no_objection
  arbitration_proceeding = True
  tribunal_not_constituted = False
  arbitrator_vacancy = unknown
  agreement_allows_court_appointment = unknown
  parties_agree_or_no_objection = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An arbitrator who was named, nominated, or appointed is unable or unwilling to act, leaving a vacant seat on the tribunal.; The arbitration agreement does not expressly prohibit a court from appointing an arbitrator and may contain a provision that permits court appointment when the agreed process fails.; The parties have either expressly consented to a court appointment or the non‑appointing party has remained silent or failed to object to the proposed appointment.

**Rule** (205.0, sim 0.865): Does a written arbitration clause remain enforceable as an independent agreement even when the underlying contract or instrument is defective, unregistered, or does not expressly state that the arbitral award is final and binding?
`IF written_arbitration_clause_exists and clause_shows_intent_to_arbitrate and not clause_excludes_essential_arbitration_attributes THEN arbitration_clause_is_enforceable_independently_of_main_agreement_status`

**Application**
```
IF written_arbitration_clause_exists and clause_shows_intent_to_arbitrate and not clause_excludes_essential_arbitration_attributes
  written_arbitration_clause_exists = False
  clause_shows_intent_to_arbitrate = False
  clause_excludes_essential_arbitration_attributes = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: written_arbitration_clause_exists + clause_shows_intent_to_arbitrate

**Court's actual conclusion:** The application under section 11(6) was not maintainable. Where parties have agreed to arbitrate but have no agreed appointment procedure, the appointment route under section 11(5), rather than section 11(6), applies.

---
### Issue
A tribunal may act as the court of first instance for assigned disputes, and related exclusions of ordinary court jurisdiction and transfers of pending cases are valid only while constitutional judicial review by the High Court and Supreme Court remains available.

**Rule** (0.6, sim 0.883): When may a higher court exercising supervisory, revisional or judicial‑review jurisdiction set aside or correct a decision of a lower court, tribunal or authority?
`IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction) THEN higher_court_may_set_aside_or_correct_decision`

**Application**
```
IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction)
  higher_court_review = True
  lower_authority_misapplied_law = unknown
  lower_authority_ignored_relevant_jurisdictional_fact = unknown
  lower_authority_exceeded_jurisdiction = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The lower court, tribunal or authority applied an incorrect legal test, ignored a statutory requirement, or based its conclusion on a legal premise that is wrong.; The lower authority failed to consider a fact that is essential to determine whether it has jurisdiction to decide the matter.

**Rule** (51.0, sim 0.882): Can a statutory revisional court under rent‑control legislation examine and correct factual findings of the lower authority, or is its power limited to jurisdictional errors?
`IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order THEN revisional_court_may_examine_and_correct_factual_finding`

**Application**
```
IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order
  rent_control_revision = False
  statutory_revision_authorizes_examination_of_legality_or_propriety = True
  factual_finding_is_material_to_order = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (11.5, sim 0.880): When does the Waqf Tribunal have exclusive jurisdiction over a dispute concerning waqf property, thereby excluding civil‑court jurisdiction?
`IF dispute_relates_to_waqf_property and question_assigned_to_tribunal and not preexisting_civil_suit THEN tribunal_has_exclusive_jurisdiction`

**Application**
```
IF dispute_relates_to_waqf_property and question_assigned_to_tribunal and not preexisting_civil_suit
  dispute_relates_to_waqf_property = unknown
  question_assigned_to_tribunal = unknown
  preexisting_civil_suit = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The suit or proceeding concerns a matter that involves a waqf or waqf property, such as its status, sale, injunction, trustee removal, accounts, or entry in a published waqf list.; The specific issue raised is one that the Waqf Act, 1995 expressly mandates the Waqf Tribunal to decide (e.g., whether property is waqf property or listed as such, the sect of a listed waqf, validity of a sale or alienation without the Board’s prior sanction, removal of trustees, or rendition of accounts).; The proceeding was instituted before the Waqf Act (or its amendment) came into force, so a statutory saving preserves the civil court’s jurisdiction over the matter.

**Court's actual conclusion:** The High Court’s findings invalidating the relevant provisions were set aside. The tribunal could act as the first-instance forum, provided its decisions remained subject to High Court review and the constitutional judicial-review jurisdiction was not excluded.

---
### Issue
A High Court may undertake limited factual review in a second appeal when the lower appellate court’s findings are perverse because it overlooked material evidence, subject to the conditions governing factual determination in second appeal.

**Rule** (0.4, sim 0.932): Does a High Court exercising second‑appellate jurisdiction under Section 100 of the Code of Civil Procedure have to formulate a substantial question of law before hearing the appeal and decide the appeal only on that formulated question?
`IF second_appeal and (not substantial_question_formulated_before_hearing or decision_on_facts_without_substantial_question) THEN second_appeal_judgment_invalid`

**Application**
```
IF second_appeal and (not substantial_question_formulated_before_hearing or decision_on_facts_without_substantial_question)
  second_appeal = True
  substantial_question_formulated_before_hearing = False
  decision_on_facts_without_substantial_question = True
=> condition True; THEN second_appeal_judgment_invalid
```
**Conclusion:** second_appeal_judgment_invalid
Would change if: second_appeal

**Rule** (M0, sim 0.926): Can a High Court exercising second‑appellate or statutory revisional jurisdiction overturn concurrent factual findings of lower courts when those findings are supported by the record, not perverse, and no substantial question of law is raised?
`IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law THEN high_court_may_not_interfere_with_concurrent_findings`

**Application**
```
IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law
  second_appeal = True
  revisional_jurisdiction = False
  concurrent_factual_findings = False
  findings_supported_by_evidence = False
  findings_not_perverse = True
  no_substantial_question_of_law = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (0.6, sim 0.914): When may a higher court exercising supervisory, revisional or judicial‑review jurisdiction set aside or correct a decision of a lower court, tribunal or authority?
`IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction) THEN higher_court_may_set_aside_or_correct_decision`

**Application**
```
IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction)
  higher_court_review = False
  lower_authority_misapplied_law = True
  lower_authority_ignored_relevant_jurisdictional_fact = unknown
  lower_authority_exceeded_jurisdiction = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: higher_court_review

**Court's actual conclusion:** The High Court was justified in correcting the first appellate court’s factual findings through limited factual review, and the appeals challenging its judgment were dismissed.

---
### Issue
An oral sale of land does not transfer title when the applicable law requires a registered instrument for the sale.

**Rule** (M23, sim 0.927): Does a contract or agreement for the sale of immovable property transfer any title, ownership interest, or charge in the property when the law requires a registered instrument and such registration has not been completed?
`IF immovable_property_sale_contract and transfer_requires_registration and not registered_conveyance_completed THEN no_title_or_interest_transferred`

**Application**
```
IF immovable_property_sale_contract and transfer_requires_registration and not registered_conveyance_completed
  immovable_property_sale_contract = True
  transfer_requires_registration = True
  registered_conveyance_completed = False
=> condition True; THEN no_title_or_interest_transferred
```
**Conclusion:** no_title_or_interest_transferred
Would change if: immovable_property_sale_contract; transfer_requires_registration; registered_conveyance_completed

**Rule** (18.3, sim 0.897): Does a transferee acquire enforceable title when the transferor does not possess a valid title at the time of the transfer?
`IF transfer_occurred and transferor_lacks_valid_title THEN transferee_acquires_no_title`

**Application**
```
IF transfer_occurred and transferor_lacks_valid_title
  transfer_occurred = False
  transferor_lacks_valid_title = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (18.1, sim 0.896): Does a transfer of land that contravenes a statutory restriction on alienation (e.g., ceiling, acquisition, assignment, vesting, or lack of required permission) become void and fail to convey title?
`IF land_transfer and statutory_restriction_exists and transfer_occurs_in_violation_of_restriction THEN transfer_is_void_and_no_title_passes`

**Application**
```
IF land_transfer and statutory_restriction_exists and transfer_occurs_in_violation_of_restriction
  land_transfer = False
  statutory_restriction_exists = True
  transfer_occurs_in_violation_of_restriction = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: land_transfer

**Court's actual conclusion:** The alleged oral sales did not pass title to the transferees.

---
### Issue
Future mesne profits may be awarded to a defendant who substantially seeks the same relief as a plaintiff claiming possession and mesne profits, even if the defendant was not formally transposed as a plaintiff.

**Rule** (93.0/0, sim 0.901): In a suit for possession of immovable property, when the claimant succeeds and the defendant continues to occupy the property, may the court order an inquiry into mesne profits (past and future) even if future profits are not specifically pleaded?
`IF suit_for_possession and claimant_obtains_decree_for_possession and defendant_occupies_property THEN court_may_order_inquiry_into_mesne_profits_for_period_up_to_possession_delivery`

**Application**
```
IF suit_for_possession and claimant_obtains_decree_for_possession and defendant_occupies_property
  suit_for_possession = True
  claimant_obtains_decree_for_possession = False
  defendant_occupies_property = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (190.0, sim 0.881): Does the omission of, or failure to prove, consequential or further relief in a suit that seeks a declaratory decree render the suit unmaintainable at the threshold?
`IF (declaratory_suit and consequential_relief_claimed) or (declaratory_suit and further_relief_omitted) THEN suit_not_dismissed_at_threshold_for_omission_or_failure_of_consequential_relief`

**Application**
```
IF (declaratory_suit and consequential_relief_claimed) or (declaratory_suit and further_relief_omitted)
  declaratory_suit = False
  consequential_relief_claimed = False
  further_relief_omitted = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: declaratory_suit + consequential_relief_claimed

**Rule** (93.0/1, sim 0.879): Is a claimant entitled to recover mesne profits for the period of a defendant's wrongful possession of land that later vested in the State, subject to the limitation period?
`IF mesne_profits_claim and wrongful_possession and land_vested_in_state and claim_within_limitation_period THEN mesne_profits_recoverable_for_wrongful_possession_before_vesting`

**Application**
```
IF mesne_profits_claim and wrongful_possession and land_vested_in_state and claim_within_limitation_period
  mesne_profits_claim = True
  wrongful_possession = unknown
  land_vested_in_state = unknown
  claim_within_limitation_period = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The defendant's possession of the land is unlawful or wrongful with respect to the claimant's title.; During the pendency of the suit, the land became vested in the State under a land‑reform statute.; The claim for mesne profits is filed within the period prescribed by the applicable limitation law.

**Court's actual conclusion:** The award of future mesne profits to the co-defendant was upheld.

---
### Issue
The evidence did not establish an agreement among the accused to sell or purchase the property below its value for wrongful gain or loss.

**Rule** (32.4, sim 0.895): Does a mere allegation that a court or revenue sale fetched an inadequate (low) price, without proof of fraud, material irregularity, or substantial injury, constitute a ground to set aside or void the sale?
`IF (sale_challenged) and (only_ground_is_inadequate_price) and (no_fraud_or_material_irregularity) and (no_substantial_injury) THEN sale_not_set_aside_for_price_inadequacy_alone`

**Application**
```
IF sale_challenged and only_ground_is_inadequate_price and no_fraud_or_material_irregularity and no_substantial_injury
  sale_challenged = unknown
  only_ground_is_inadequate_price = unknown
  no_fraud_or_material_irregularity = True
  no_substantial_injury = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party has filed an application or petition seeking to set aside or declare void a court‑ordered execution, auction, or revenue sale of property.; The petition relies solely on the contention that the sale price was lower than the market or estimated value, without raising any other procedural or substantive defect.; The petitioner does not demonstrate that the alleged low price caused substantial injury or loss beyond the ordinary consequences of a forced sale.

**Rule** (493.0, sim 0.885): Does insufficient evidential basis for an alleged conspiracy to obtain compensation for government land, where the government interest is disclosed, the lessee's interest is identified, no meeting of minds is proven, and the prosecution's circumstances are explainable, warrant a discharge under Section 227 of the CrPC?
`IF alleged_conspiracy_to_obtain_compensation and government_interest_disclosed and lessee_interest_identified and no_evidence_of_meeting_of_minds and prosecution_circumstances_explainable THEN discharge_upheld`

**Application**
```
IF alleged_conspiracy_to_obtain_compensation and government_interest_disclosed and lessee_interest_identified and no_evidence_of_meeting_of_minds and prosecution_circumstances_explainable
  alleged_conspiracy_to_obtain_compensation = True
  government_interest_disclosed = unknown
  lessee_interest_identified = unknown
  no_evidence_of_meeting_of_minds = True
  prosecution_circumstances_explainable = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: It is established that the land in question is owned by the Government and this fact is known to the authorities and not concealed by the accused.; The acquisition proceedings and related documents identify that the interest being acquired is the lessee’s (Raiyyati) interest in the government land.; The circumstances cited by the prosecution (e.g., rapid acquisition, prior sanction of compensation estimate) are satisfactorily explained by administrative urgency or procedural steps and do not create grave suspicion.

**Rule** (1112.0, sim 0.885): In a suit for specific performance of a sale, does the plaintiff need to prove a concluded agreement with definite terms for the decree to be granted?
`IF specific_performance_suit and not clear_agreement_proved THEN no_concluded_agreement_proved`

**Application**
```
IF specific_performance_suit and not clear_agreement_proved
  specific_performance_suit = unknown
  clear_agreement_proved = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The plaintiff has instituted a suit seeking specific performance of a contract for sale.; The plaintiff has produced evidence that establishes a concluded sale agreement between the parties, with all essential terms (price, property, parties, and consent) settled with certainty.

**Court's actual conclusion:** The charge of conspiracy was not proved.

---
### Issue
An assignee may enforce a right of repurchase by specific performance when the contract does not make that right personal to the original holders.

**Rule** (202.0, sim 0.873): Can an equitable assignee of a decree execute the decree in its own name when the ordinary decree‑transfer procedure is unavailable?
`IF decree_execution_proceeding and equitable_assignee_of_decree and ordinary_transferee_procedure_unavailable THEN equitable_assignee_may_execute_decree_in_own_right`

**Application**
```
IF decree_execution_proceeding and equitable_assignee_of_decree and ordinary_transferee_procedure_unavailable
  decree_execution_proceeding = False
  equitable_assignee_of_decree = False
  ordinary_transferee_procedure_unavailable = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: decree_execution_proceeding + equitable_assignee_of_decree

**Rule** (16.1, sim 0.873): When does a plaintiff seeking specific performance of a sale agreement for immovable property obtain the relief?
`IF specific_performance_suit and valid_contract and plaintiff_continuously_ready_and_willing and not (equitable_ground_exists or contract_terms_uncertain) THEN specific_performance_granted`

**Application**
```
IF specific_performance_suit and valid_contract and plaintiff_continuously_ready_and_willing and not (equitable_ground_exists or contract_terms_uncertain)
  specific_performance_suit = True
  valid_contract = True
  plaintiff_continuously_ready_and_willing = True
  equitable_ground_exists = unknown
  contract_terms_uncertain = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (29.1, sim 0.860): Does a subsequent purchaser who has notice of an earlier contract/agreement enjoy the protection of a bona‑fide purchaser defence (or part‑performance defence) against the enforcement of specific performance of the earlier contract?
`IF later_purchaser_claims_protection and later_purchaser_had_notice_of_earlier_agreement THEN protection_not_granted`

**Application**
```
IF later_purchaser_claims_protection and later_purchaser_had_notice_of_earlier_agreement
  later_purchaser_claims_protection = unknown
  later_purchaser_had_notice_of_earlier_agreement = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The later purchaser seeks to rely on a defence such as part‑performance or the status of a bona‑fide purchaser for value without notice to defeat the earlier purchaser's claim.; The later purchaser possessed actual or constructive notice (e.g., through direct communication, public notice, registered instruments, or circumstances that would put a reasonable person on inquiry) of a prior contract or agreement concerning the same immovable property.

**Court's actual conclusion:** The plaintiff was a representative in interest and could enforce the assigned repurchase rights by specific performance; the appeals were allowed and the trial court decrees restored.

---
### Issue
Acquisition of evacuee property does not violate a decree-holder’s right to acquire, hold, or dispose of property when the decree-holder has no proprietary interest in the acquired property.

**Rule** (2.12, sim 0.903): Does a person who was not a party to a prior successful quashing of an acquisition declaration, who filed no objections, or who has no interest in the land, obtain the benefit of that quashing or have standing to challenge the acquisition?
`IF (challenge_made_by_person) and (person_not_party_to_prior_quashing or person_filed_no_objections or person_has_no_interest_in_property) and (prior_quashing_exists and prior_quashing_limited_to_other_petitioners) THEN challenge_unavailable_or_benefit_not_extended`

**Application**
```
IF challenge_made_by_person and (person_not_party_to_prior_quashing or person_filed_no_objections or person_has_no_interest_in_property) and (prior_quashing_exists and prior_quashing_limited_to_other_petitioners)
  challenge_made_by_person = unknown
  person_not_party_to_prior_quashing = unknown
  person_filed_no_objections = unknown
  person_has_no_interest_in_property = True
  prior_quashing_exists = unknown
  prior_quashing_limited_to_other_petitioners = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is instituted by a person seeking to set aside or limit an acquisition declaration or related order.; A court has previously issued an order quashing, in whole or in part, the acquisition declaration.; The earlier quashing order was confined to the specific petitioners in that case and did not expressly annul the declaration for all landowners.

**Rule** (8.10, sim 0.903): Does a deprivation of a statutory or quasi‑permanent interest, when effected under a law that expressly authorises it and following the prescribed procedure, constitute a violation of the constitutional prohibition against deprivation of property without authority of law?
`IF (deprivation_of_interest) and (statutory_authority_exists) and (procedure_followed_and_opportunity_to_be_heard) THEN no_deprivation_without_authority_of_law`

**Application**
```
IF deprivation_of_interest and statutory_authority_exists and procedure_followed_and_opportunity_to_be_heard
  deprivation_of_interest = False
  statutory_authority_exists = unknown
  procedure_followed_and_opportunity_to_be_heard = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (25.5, sim 0.902): Does a retrospective or time‑limited restriction on the transfer or possession of land, when applied to pending cases, violate the constitutional right to acquire, hold and dispose of property?
`IF constitutional_challenge_to_retroactive_restriction and restriction_is_reasonable_and_targeted and affected_interest_is_defeasible_or_subject_to_confirmation_or_transfer_limit and law_applies_to_pending_cases THEN restriction_is_valid_and_not_unconstitutional_deprivation`

**Application**
```
IF constitutional_challenge_to_retroactive_restriction and restriction_is_reasonable_and_targeted and affected_interest_is_defeasible_or_subject_to_confirmation_or_transfer_limit and law_applies_to_pending_cases
  constitutional_challenge_to_retroactive_restriction = unknown
  restriction_is_reasonable_and_targeted = unknown
  affected_interest_is_defeasible_or_subject_to_confirmation_or_transfer_limit = False
  law_applies_to_pending_cases = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** Section 12 did not interfere with the appellant’s property in the decrees, and the appellant could not rely on Article 19(1)(f) to challenge the acquisition of the building.

---
### Issue
A public statutory corporation that remains in occupation after a lease expires and without paying rent must pay market rent for the period until it delivers possession.

**Rule** (90.0, sim 0.900): Does continued occupation of public premises after the legal authority (lease, licence, tenancy, or other grant) that permitted occupation has expired or been terminated constitute unauthorised occupation under the public‑premises eviction statutes?
`IF public_premises_eviction_proceeding and authority_to_occupy_expired_or_terminated and occupant_continues_occupying THEN occupation_is_unauthorised`

**Application**
```
IF public_premises_eviction_proceeding and authority_to_occupy_expired_or_terminated and occupant_continues_occupying
  public_premises_eviction_proceeding = unknown
  authority_to_occupy_expired_or_terminated = True
  occupant_continues_occupying = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A statutory eviction proceeding under a public‑premises or public‑building eviction Act has been instituted.

**Rule** (988.0, sim 0.882): Does an occupant who continues to use premises after a limited‑period licence has been revoked remain liable to pay compensation for such use and occupation?
`IF license_revoked and occupant_continues_using_premises THEN occupant_liable_for_compensation_for_use_and_occupation`

**Application**
```
IF license_revoked and occupant_continues_using_premises
  license_revoked = unknown
  occupant_continues_using_premises = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The limited‑period licence granted to the occupant has expired or been otherwise revoked, so the legal right to occupy the premises no longer exists.; The occupant remains in possession of, or continues to use, the premises after the licence has been revoked.

**Rule** (111.0, sim 0.880): When a court has granted an eviction/ejectment decree and the occupant continues to possess the property after the decree, must the court order the occupant to pay reasonable compensation for that period?
`IF eviction_decree_granted and occupant_remains_in_possession_after_decree THEN reasonable_occupation_compensation_must_be_ordered`

**Application**
```
IF eviction_decree_granted and occupant_remains_in_possession_after_decree
  eviction_decree_granted = unknown
  occupant_remains_in_possession_after_decree = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A decree for eviction or ejectment directing the occupant to vacate the premises has been issued by a competent court.; The occupant continues to occupy the premises after the decree, whether because execution is delayed, a stay of execution is in force, or an appeal is pending.

**Court's actual conclusion:** The tenant company was ordered to pay arrears of market rent from the expiry of the lease until delivery of possession; the determination of the market rent was postponed for written submissions and supporting documents.

---
### Issue
Delay in seeking specific performance does not bar relief when the claimant has not waived the remedy and the delay has not placed the other party at an unfair disadvantage.

**Rule** (16.2, sim 0.924): When a suit for specific performance is filed within the statutory limitation period, does mere delay in filing or in performance, absent any third‑party rights, waiver, inequity or plaintiff’s own default, justify refusing the specific performance?
`IF specific_performance_suit and suit_filed_within_applicable_limitation and not(third_party_rights_acquired or waiver_or_inequity or plaintiff_default) THEN delay_alone_does_not_justify_refusal_of_specific_performance`

**Application**
```
IF specific_performance_suit and suit_filed_within_applicable_limitation and not (third_party_rights_acquired or waiver_or_inequity or plaintiff_default)
  specific_performance_suit = True
  suit_filed_within_applicable_limitation = unknown
  third_party_rights_acquired = False
  waiver_or_inequity = False
  plaintiff_default = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The suit was instituted before the period prescribed by Article 54 of the Limitation Act, 1963 (or the equivalent provision) expires.

**Rule** (16.3, sim 0.911): When may a court refuse to grant specific performance of a contract despite the claim being timely and the contract being lawful?
`IF suit_for_specific_performance and (claimant_conduct_makes_relief_inequitable or enforcement_impracticable or public_purpose_unachievable or substantial_hardship_to_other_party or unfair_advantage_to_claimant) THEN specific_performance_relief_refused`

**Application**
```
IF suit_for_specific_performance and (claimant_conduct_makes_relief_inequitable or enforcement_impracticable or public_purpose_unachievable or substantial_hardship_to_other_party or unfair_advantage_to_claimant)
  suit_for_specific_performance = True
  claimant_conduct_makes_relief_inequitable = False
  enforcement_impracticable = unknown
  public_purpose_unachievable = unknown
  substantial_hardship_to_other_party = unknown
  unfair_advantage_to_claimant = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: Performance of the contract is practically impossible or cannot be supervised effectively (e.g., due to planning restrictions, missing approvals, or physical impossibility).; The contract was premised on a public‑purpose scheme that cannot be realised because the scheme has been repealed, failed, or is otherwise impossible to achieve.; Enforcing the contract would cause a greater, unforeseen hardship to the defendant than the plaintiff would suffer from non‑performance.; The circumstances, terms of the agreement, or the claimant’s position give the claimant an unfair advantage over the other party, making enforcement inequitable.

**Rule** (M26, sim 0.904): Does a delay in any stage of the land acquisition process automatically invalidate the acquisition, declaration, or award?
`IF (acquisition_process_initiated and required_statutory_steps_completed and delay_occurred) and not (delay_is_inordinate or delay_exceeds_statutory_limit or delay_attributable_to_bad_faith or delay_pleaded_by_challenger) THEN acquisition_not_invalidated_due_to_delay`

**Application**
```
IF (acquisition_process_initiated and required_statutory_steps_completed and delay_occurred) and not (delay_is_inordinate or delay_exceeds_statutory_limit or delay_attributable_to_bad_faith or delay_pleaded_by_challenger)
  acquisition_process_initiated = unknown
  required_statutory_steps_completed = unknown
  delay_occurred = unknown
  delay_is_inordinate = unknown
  delay_exceeds_statutory_limit = unknown
  delay_attributable_to_bad_faith = unknown
  delay_pleaded_by_challenger = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land acquisition proceeding, including preliminary notification or declaration, has been lawfully started.; All procedural steps mandated by the Land Acquisition Act (e.g., publication of notice, hearing of objections, issuance of declaration) have been performed in accordance with the statute.; There was a lapse of time between two statutory steps (e.g., notice and declaration, declaration and award, award and possession) that is longer than the ideal or expected period.; The lapse of time is unreasonable in the circumstances, is attributable to the acquiring authority, and is shown to be excessive beyond what is necessary for due process.; The time taken exceeds the maximum period prescribed by the relevant provision of the Land Acquisition Act (e.g., Section 11A, Section 4(2), Section 6(1) proviso).; The delay is shown to be caused by a mala fide or colourable purpose, such as pegging down land prices or pursuing a collateral purpose.

**Court's actual conclusion:** The purchasers’ delay did not disentitle them to specific performance.

---
### Issue
Acquisition proceedings do not lapse when possession has been taken, even if compensation has not been paid or was only deposited.

**Rule** (2.6, sim 0.915): Does a failure to make a compensation award within the period prescribed by Section 11A of the Land Acquisition Act cause an acquisition that was carried out under the urgency/ emergency procedure and for which possession has already been taken to lapse or to require restoration of possession to the former owner?
`IF (urgency_acquisition or emergency_acquisition) and possession_taken and land_vested_in_state THEN acquisition_does_not_lapse`

**Application**
```
IF (urgency_acquisition or emergency_acquisition) and possession_taken and land_vested_in_state
  urgency_acquisition = unknown
  emergency_acquisition = unknown
  possession_taken = True
  land_vested_in_state = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land has vested absolutely in the State (or a public authority) free of encumbrances under Sections 16/17 of the Land Acquisition Act or an equivalent provision.

**Rule** (2.4, sim 0.910): Do acquisition proceedings under the pre‑2013 land acquisition regime lapse when an award was made at least five years before the commencement of the 2013 Act and either physical possession was not taken or compensation was not paid (or not paid in the manner required by law)?
`IF prior_award_under_1894 and award_made_at_least_five_years_before_2013 and (possession_not_taken or compensation_not_paid) THEN acquisition_proceedings_deemed_lapsed`

**Application**
```
IF prior_award_under_1894 and award_made_at_least_five_years_before_2013 and (possession_not_taken or compensation_not_paid)
  prior_award_under_1894 = unknown
  award_made_at_least_five_years_before_2013 = unknown
  possession_not_taken = False
  compensation_not_paid = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An award was made under the Land Acquisition Act, 1894 (or its predecessor) in respect of the land.; The date of that award is five years or more before the commencement date of the Right to Fair Compensation and Transparency in Land Acquisition, Rehabilitation and Resettlement Act, 2013.

**Rule** (M26, sim 0.897): Does a delay in any stage of the land acquisition process automatically invalidate the acquisition, declaration, or award?
`IF (acquisition_process_initiated and required_statutory_steps_completed and delay_occurred) and not (delay_is_inordinate or delay_exceeds_statutory_limit or delay_attributable_to_bad_faith or delay_pleaded_by_challenger) THEN acquisition_not_invalidated_due_to_delay`

**Application**
```
IF (acquisition_process_initiated and required_statutory_steps_completed and delay_occurred) and not (delay_is_inordinate or delay_exceeds_statutory_limit or delay_attributable_to_bad_faith or delay_pleaded_by_challenger)
  acquisition_process_initiated = unknown
  required_statutory_steps_completed = unknown
  delay_occurred = unknown
  delay_is_inordinate = unknown
  delay_exceeds_statutory_limit = unknown
  delay_attributable_to_bad_faith = unknown
  delay_pleaded_by_challenger = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land acquisition proceeding, including preliminary notification or declaration, has been lawfully started.; All procedural steps mandated by the Land Acquisition Act (e.g., publication of notice, hearing of objections, issuance of declaration) have been performed in accordance with the statute.; There was a lapse of time between two statutory steps (e.g., notice and declaration, declaration and award, award and possession) that is longer than the ideal or expected period.; The lapse of time is unreasonable in the circumstances, is attributable to the acquiring authority, and is shown to be excessive beyond what is necessary for due process.; The time taken exceeds the maximum period prescribed by the relevant provision of the Land Acquisition Act (e.g., Section 11A, Section 4(2), Section 6(1) proviso).; The delay is shown to be caused by a mala fide or colourable purpose, such as pegging down land prices or pursuing a collateral purpose.; The party challenging the acquisition specifically pleads delay as a ground and provides evidence that the delay caused prejudice.

**Court's actual conclusion:** The acquisition did not lapse because possession had been taken. The later deposit did not alter that result.

---
### Issue
A trial court may be understood to have condoned delay in seeking restoration when it considers facts pleaded to explain the delay and grants restoration, even without expressly referring to the condonation request.

**Rule** (7.0, sim 0.916): When may a court condone a delay in filing an appeal, application or petition that is beyond the prescribed limitation period?
`IF delayed_filing and sufficient_cause and not_bad_faith THEN delay_condoned`

**Application**
```
IF delayed_filing and sufficient_cause and not_bad_faith
  delayed_filing = unknown
  sufficient_cause = True
  not_bad_faith = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The filing of the appeal, application or petition was made after the period prescribed by the relevant limitation provision.

**Rule** (7.6, sim 0.903): When can a court condone delay and allow an application to set aside an ex parte decree or restore a defaulted appeal despite the lapse of the prescribed period?
`IF (application_for_setting_aside_ex_parte_decree_or_appeal) and (delay_explanation_provided) and (delay_explanation_satisfactory) and not (applicant_negligent or applicant_inactive or applicant_not_bona_fide) THEN court_condones_delay_and_grants_relief`

**Application**
```
IF application_for_setting_aside_ex_parte_decree_or_appeal and delay_explanation_provided and delay_explanation_satisfactory and not (applicant_negligent or applicant_inactive or applicant_not_bona_fide)
  application_for_setting_aside_ex_parte_decree_or_appeal = True
  delay_explanation_provided = True
  delay_explanation_satisfactory = True
  applicant_negligent = False
  applicant_inactive = False
  applicant_not_bona_fide = False
=> condition True; THEN court_condones_delay_and_grants_relief
```
**Conclusion:** court_condones_delay_and_grants_relief
Would change if: application_for_setting_aside_ex_parte_decree_or_appeal; delay_explanation_provided; delay_explanation_satisfactory; applicant_negligent; applicant_inactive; applicant_not_bona_fide

**Rule** (41.0, sim 0.902): Can a court decide or grant relief on an issue or ground that was not specifically pleaded or formally framed when the parties were aware of the dispute, had a chance to present evidence, and suffered no prejudice?
`IF issue_not_specifically_pleaded_or_framed and parties_knew_issue_was_in_dispute and parties_had_opportunity_to_present_evidence and no_prejudice_to_any_party THEN unpleaded_issue_may_be_decided`

**Application**
```
IF issue_not_specifically_pleaded_or_framed and parties_knew_issue_was_in_dispute and parties_had_opportunity_to_present_evidence and no_prejudice_to_any_party
  issue_not_specifically_pleaded_or_framed = True
  parties_knew_issue_was_in_dispute = unknown
  parties_had_opportunity_to_present_evidence = unknown
  no_prejudice_to_any_party = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: Both the plaintiff and the defendant understood during the trial that the matter was contested between them.; Each side was able to adduce evidence on the issue, either by calling witnesses, producing documents, or cross‑examining the opponent.; No party claimed that the omission of a specific pleading or framed issue caused prejudice, such as denial of a chance to meet the case or exclusion of material evidence.

**Court's actual conclusion:** The trial court’s order showed that it had considered and accepted the explanation for delay; the delay was therefore implicitly condoned.

---
### Issue
An appellate court must not reverse an acquittal when the trial court adopted a reasonable view of the evidence and the grounds for reversal do not establish that view was perverse or otherwise legally unsustainable.

**Rule** (M5, sim 0.962): When may an appellate court reverse an acquittal on appeal?
`IF appeal_against_acquittal and trial_court_view_reasonably_possible and not compelling_reason_to_reverse THEN acquittal_upheld`

**Application**
```
IF appeal_against_acquittal and trial_court_view_reasonably_possible and not compelling_reason_to_reverse
  appeal_against_acquittal = True
  trial_court_view_reasonably_possible = True
  compelling_reason_to_reverse = False
=> condition True; THEN acquittal_upheld
```
**Conclusion:** acquittal_upheld
Would change if: appeal_against_acquittal; trial_court_view_reasonably_possible; compelling_reason_to_reverse

**Rule** (M7, sim 0.937): When may an appellate court lawfully reverse an acquittal on appeal?
`IF appeal_against_acquittal and (trial_court_assessment_perverse or trial_court_misread_evidence or trial_court_overlooked_material_evidence or trial_court_reasoning_unreasonable) and (no_reasonable_alternative_view or evidence_establishes_guilt_beyond_reasonable_doubt) THEN reversal_of_acquittal_upheld`

**Application**
```
IF appeal_against_acquittal and (trial_court_assessment_perverse or trial_court_misread_evidence or trial_court_overlooked_material_evidence or trial_court_reasoning_unreasonable) and (no_reasonable_alternative_view or evidence_establishes_guilt_beyond_reasonable_doubt)
  appeal_against_acquittal = True
  trial_court_assessment_perverse = False
  trial_court_misread_evidence = False
  trial_court_overlooked_material_evidence = False
  trial_court_reasoning_unreasonable = False
  no_reasonable_alternative_view = False
  evidence_establishes_guilt_beyond_reasonable_doubt = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: trial_court_assessment_perverse + no_reasonable_alternative_view; trial_court_misread_evidence + no_reasonable_alternative_view; trial_court_overlooked_material_evidence + no_reasonable_alternative_view; trial_court_reasoning_unreasonable + no_reasonable_alternative_view

**Rule** (5.14, sim 0.922): When may an appellate court validly reverse an acquittal on appeal?
`IF state_appeal_from_acquittal and (trial_acquittal_reasons_perverse or trial_acquittal_reasons_flous) and appellate_court_addressed_principal_reasons and appellate_court_justified_contrary_view THEN reversal_of_acquittal_upheld`

**Application**
```
IF state_appeal_from_acquittal and (trial_acquittal_reasons_perverse or trial_acquittal_reasons_flous) and appellate_court_addressed_principal_reasons and appellate_court_justified_contrary_view
  state_appeal_from_acquittal = True
  trial_acquittal_reasons_perverse = False
  trial_acquittal_reasons_flous = unknown
  appellate_court_addressed_principal_reasons = False
  appellate_court_justified_contrary_view = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: trial_acquittal_reasons_perverse + appellate_court_addressed_principal_reasons

**Court's actual conclusion:** The High Court was not justified in reversing the acquittal. Its judgment was set aside and the trial court's acquittal restored.

---
### Issue
A declaratory decree made during an owner's lifetime does not fix the identity of the eventual heir when it declares only that the next reversioner at the owner's death will take the property.

**Rule** (534.0, sim 0.880): Do proceedings to declare a person and his/her property as evacuee property continue after the person dies before the declaration, when the property has already devolved to heirs and the governing statute provides no mechanism for continuation?
`IF evacuee_status_declaration_proceeding and person_died_before_declaration and property_devolved_to_heirs_by_succession and no_statutory_continuation_mechanism THEN proceedings_lapse_and_declaration_invalid`

**Application**
```
IF evacuee_status_declaration_proceeding and person_died_before_declaration and property_devolved_to_heirs_by_succession and no_statutory_continuation_mechanism
  evacuee_status_declaration_proceeding = unknown
  person_died_before_declaration = unknown
  property_devolved_to_heirs_by_succession = True
  no_statutory_continuation_mechanism = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding (including an appeal) has been instituted to determine whether a living person and the person's property are to be declared evacuee and evacuee property.; The person against whom the declaration is sought died before any final declaration of evacuee status or evacuee property was made.; The statute governing evacuee property contains no provision that allows substitution of the heirs or continuation of the declaration proceeding after the death of the original person.

**Rule** (180.0, sim 0.880): Does a declaratory decree that limits an alienation of ancestral property to the alienor's lifetime cause the property to revert to the alienor's estate at death and become available to all persons entitled to inherit under the succession law applicable at the time of death?
`IF declaratory_decree_limits_alienation_to_lifetime and alienor_deceased and applicable_succession_law_exists and heir_is_entitled_under_applicable_law THEN property_devolves_to_heir_under_applicable_law`

**Application**
```
IF declaratory_decree_limits_alienation_to_lifetime and alienor_deceased and applicable_succession_law_exists and heir_is_entitled_under_applicable_law
  declaratory_decree_limits_alienation_to_lifetime = True
  alienor_deceased = True
  applicable_succession_law_exists = True
  heir_is_entitled_under_applicable_law = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The person claiming the property is among those who, under the applicable succession law, is entitled to a share in the alienor's estate at the time of death, irrespective of whether that person could have challenged the alienation when it was made.

**Rule** (M19, sim 0.867): Does a prior decision operate as a bar under res judicata when the earlier proceeding did not directly and substantially decide the issue, lacked jurisdiction, involved different parties, or concerned a different subject‑matter?
`IF (prior_proceeding and later_suit_directly_addresses_issue) and (issue_not_directly_substantial or prior_court_lacked_jurisdiction or parties_different or subject_matter_different) THEN prior_decision_not_res_judicata_bar`

**Application**
```
IF (prior_proceeding and later_suit_directly_addresses_issue) and (issue_not_directly_substantial or prior_court_lacked_jurisdiction or parties_different or subject_matter_different)
  prior_proceeding = True
  later_suit_directly_addresses_issue = unknown
  issue_not_directly_substantial = False
  prior_court_lacked_jurisdiction = unknown
  parties_different = unknown
  subject_matter_different = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The later suit puts the matter that was allegedly decided in the prior proceeding directly and substantially in issue.

**Court's actual conclusion:** The decree left the identity of the successor to be determined when the owner died, so the heirs entitled under the law then in force could inherit.

---
### Issue
A subsidy reimbursement due from the former Coal Board is money due to the mine and may be collected and applied within the statutory mine-accounting scheme rather than paid directly to the former owner.

**Rule** (624.0, sim 0.859): When a retrospective amendment to the nationalisation Act deems scheduled compensation to include the value of coal stock existing immediately before the appointed day, is that stock value payable separately or creditable in the management‑period accounts?
`IF interim_management_accounting_case and owner_retained_ownership_before_transfer and coal_in_stock_at_transition and retrospective_law_deems_compensation_includes_stock THEN stock_value_not_separately_payable_or_creditable_in_interim_accounts`

**Application**
```
IF interim_management_accounting_case and owner_retained_ownership_before_transfer and coal_in_stock_at_transition and retrospective_law_deems_compensation_includes_stock
  interim_management_accounting_case = unknown
  owner_retained_ownership_before_transfer = unknown
  coal_in_stock_at_transition = unknown
  retrospective_law_deems_compensation_includes_stock = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The dispute concerns the accounting of a period during which a mine was managed by a government custodian before the mine was transferred to the government under a nationalisation scheme.; The private owner continued to hold legal title to the mine throughout the management period prior to the transfer of ownership.; Coal extracted during the management period remained physically in stock at the mine immediately before the appointed day of transfer.; A retrospective provision in the governing nationalisation legislation declares that the scheduled compensation payable on transfer includes the value of the coal stock existing immediately before the appointed day.

**Rule** (96.0, sim 0.846): When is a payment made by a mining or related business treated as revenue expenditure deductible under the Income Tax Act?
`IF tax_deduction_claim and payment_related_to_continuing_business_operation and not new_capital_asset_acquired and not acquisition_of_enduring_right THEN expenditure_is_revenue_and_deductible`

**Application**
```
IF tax_deduction_claim and payment_related_to_continuing_business_operation and not new_capital_asset_acquired and not acquisition_of_enduring_right
  tax_deduction_claim = unknown
  payment_related_to_continuing_business_operation = False
  new_capital_asset_acquired = False
  acquisition_of_enduring_right = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (52.0, sim 0.846): When a sale, auction, execution sale or specific‑performance order is not confirmed, is set aside, annulled or refused, must the money deposited by the buyer/purchaser be returned with interest?
`IF (transaction_invalidated) and (money_deposited_by_buyer) THEN money_refunded_with_interest`

**Application**
```
IF transaction_invalidated and money_deposited_by_buyer
  transaction_invalidated = unknown
  money_deposited_by_buyer = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The underlying transaction (public‑property auction, execution sale, auction sale, specific‑performance decree, or any similar sale) has been cancelled, not confirmed, set aside, annulled, or specific performance has been refused.; The buyer or purchaser has paid earnest money, a deposit, the purchase price or any balance consideration in anticipation of acquiring the property.

**Court's actual conclusion:** The subsidy was money due to the mine within the meaning of the statutory collection scheme, so the direction requiring direct payment to the former owners was incorrect.

---
### Issue
A factual issue finally determined between parties remains binding on them in a later proceeding, even when that proceeding concerns different property and a different cause of action.

**Rule** (21.2, sim 0.950): Does a final determination of an issue by a competent court bind the parties (or their successors) in later stages or later proceedings, preventing relitigation of that issue?
`IF (issue_finally_decided_by_competent_court and same_parties_or_successor and not jurisdiction_or_statutory_conflict and not change_in_governing_law and not determination_interlocutory and not determination_successfully_challenged) THEN issue_cannot_be_relitigated`

**Application**
```
IF issue_finally_decided_by_competent_court and same_parties_or_successor and not jurisdiction_or_statutory_conflict and not change_in_governing_law and not determination_interlocutory and not determination_successfully_challenged
  issue_finally_decided_by_competent_court = True
  same_parties_or_successor = True
  jurisdiction_or_statutory_conflict = unknown
  change_in_governing_law = unknown
  determination_interlocutory = False
  determination_successfully_challenged = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The issue involves a question of the court's jurisdiction or would conflict with a statutory direction, prohibition, or a subsequent change in the law.; The substantive law applicable to the issue has changed between the earlier and later proceedings.

**Rule** (M30, sim 0.921): Does a final decision of a competent court on an issue that was directly and substantially in issue between the same parties (or their privies) preclude relitigation of that issue in a later proceeding?
`IF later_proceeding and same_parties_or_privies and issue_directly_and_substantially_in_issue_in_prior_proceeding and prior_decision_final_by_competent_court THEN prior_decision_bars_relitigation`

**Application**
```
IF later_proceeding and same_parties_or_privies and issue_directly_and_substantially_in_issue_in_prior_proceeding and prior_decision_final_by_competent_court
  later_proceeding = False
  same_parties_or_privies = True
  issue_directly_and_substantially_in_issue_in_prior_proceeding = True
  prior_decision_final_by_competent_court = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: later_proceeding

**Rule** (21.0, sim 0.917): Does a final decision on an issue by a court that was competent to decide that issue (at the time the former suit was filed) bar relitigation of the same issue in a later suit between the same parties or their privies, even if the earlier court could not have tried the later suit?
`IF (prior_decision_final_on_issue and prior_court_competent_to_decide_issue_at_time_of_filing and later_suit_between_same_parties_or_privies and same_issue_raised_in_later_suit) THEN prior_decision_binds`

**Application**
```
IF prior_decision_final_on_issue and prior_court_competent_to_decide_issue_at_time_of_filing and later_suit_between_same_parties_or_privies and same_issue_raised_in_later_suit
  prior_decision_final_on_issue = True
  prior_court_competent_to_decide_issue_at_time_of_filing = unknown
  later_suit_between_same_parties_or_privies = True
  same_issue_raised_in_later_suit = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The final factual determination remained binding on the parties under issue estoppel, although the legal question decided in the earlier proceeding could be reconsidered.

---
### Issue
A landowner who could not meet the deadline for undertaking and planting an orchard because the land was not in their possession during the planting period cannot obtain an orchard exemption by having the deadline extended judicially.

**Rule** (2.1, sim 0.882): Does a former owner, intermediary or claimant have any right to obtain restitution, possession, injunction or execution of a decree based on pre‑acquisition rights after the land has been compulsorily acquired, possession taken and the estate vested in the State?
`IF (land_acquisition_completed and possession_taken and land_vested_in_state and claim_seeks_restoration_or_possession_or_injunction_or_execution) THEN claim_unavailable`

**Application**
```
IF land_acquisition_completed and possession_taken and land_vested_in_state and claim_seeks_restoration_or_possession_or_injunction_or_execution
  land_acquisition_completed = unknown
  possession_taken = True
  land_vested_in_state = unknown
  claim_seeks_restoration_or_possession_or_injunction_or_execution = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The compulsory acquisition process, including notification and award, has been lawfully completed.; By operation of the applicable land‑reform or acquisition statute, the estate and all rights in the land have vested in the State free from encumbrances.; The proceeding seeks either (a) restitution or return of the land, (b) a decree of possession in favour of the former owner/intermediary, (c) an injunction restraining the State or its agency, or (d) execution of a decree based on rights that existed before vesting.

**Rule** (74.0, sim 0.881): Can a non‑court statutory or quasi‑judicial authority condone delay under Section 5 of the Limitation Act when the special enactment governing the proceeding does not expressly empower it to extend the prescribed filing period?
`IF (non_court_authority and special_law_prescribes_filing_deadline and no_express_power_to_extend_deadline and application_filed_after_deadline) THEN delay_cannot_be_condoned`

**Application**
```
IF non_court_authority and special_law_prescribes_filing_deadline and no_express_power_to_extend_deadline and application_filed_after_deadline
  non_court_authority = unknown
  special_law_prescribes_filing_deadline = unknown
  no_express_power_to_extend_deadline = True
  application_filed_after_deadline = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The decision‑maker is a statutory, quasi‑judicial or executive authority, not a court within the meaning of Section 3(d) of the Limitation Act.; The applicable special statute or regulation sets a specific time limit for filing the appeal, application, reference, leave or other proceeding.; The appeal, application, reference, or other pleading was submitted after the prescribed deadline had expired.

**Rule** (17.9/0, sim 0.877): Does laches (culpable or avoidable delay) bar a court from entertaining a challenge to a land acquisition proceeding?
`IF acquisition_challenge_proceeding and laches_exists THEN challenge_barred_by_laches`

**Application**
```
IF acquisition_challenge_proceeding and laches_exists
  acquisition_challenge_proceeding = unknown
  laches_exists = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The landowner could not claim the additional area for an orchard; the Court could not extend the planting period, and any remedy for the legislative omission lay with the legislature.

---
### Issue
A merely incorrect occupancy entry in the specified revenue records does not cease to determine entitlement to possession unless it is fictitious, fraudulent, surreptitious, or maliciously introduced.

**Rule** (406.0, sim 0.935): Does a fraudulent, fictitious or otherwise irregular revenue/land‑record entry confer statutory occupancy or possessory title to the person named in it?
`IF (claim_based_on_record_entry) and (entry_is_fraudulent_or_fictitious_or_irregular) THEN entry_cannot_confer_statutory_occupancy_or_possessory_title`

**Application**
```
IF claim_based_on_record_entry and entry_is_fraudulent_or_fictitious_or_irregular
  claim_based_on_record_entry = True
  entry_is_fraudulent_or_fictitious_or_irregular = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: entry_is_fraudulent_or_fictitious_or_irregular

**Rule** (2.10, sim 0.897): Do entries in revenue, mutation, settlement, patta or municipal tax records by themselves confer or establish title to immovable property?
`IF (claim_to_title_based_on_revenue_entry) and (revenue_entry_type_mutation or revenue_entry_type_patta or revenue_entry_type_settlement or revenue_entry_type_municipal_tax) THEN entry_does_not_establish_title`

**Application**
```
IF claim_to_title_based_on_revenue_entry and (revenue_entry_type_mutation or revenue_entry_type_patta or revenue_entry_type_settlement or revenue_entry_type_municipal_tax)
  claim_to_title_based_on_revenue_entry = True
  revenue_entry_type_mutation = unknown
  revenue_entry_type_patta = unknown
  revenue_entry_type_settlement = unknown
  revenue_entry_type_municipal_tax = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The record in question is a mutation entry (change of name of occupier/payee in the land revenue register).; The record in question is a ryotwari patta or similar settlement‑grant document issued under a revenue settlement law.; The record in question arises from a revenue settlement or conversion of inam into ryotwari rights.; The record in question is a municipal assessment or tax entry that identifies a person as liable for property tax.

**Rule** (174.0, sim 0.880): Does a permission for a limited‑term residential tenancy under the Delhi Rent Control Act become invalid for fraud merely because the landlord has obtained successive limited‑term lettings or has not explained why the premises are not required?
`IF permission_granted and challenge_on_fraud and (no_evidence_of_fraud or repeated_limited_lettings_alone) THEN permission_remains_valid`

**Application**
```
IF permission_granted and challenge_on_fraud and (no_evidence_of_fraud or repeated_limited_lettings_alone)
  permission_granted = unknown
  challenge_on_fraud = unknown
  no_evidence_of_fraud = unknown
  repeated_limited_lettings_alone = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A rent‑control authority (the Controller) has issued permission to let the premises for a limited residential period in accordance with section 21 of the Delhi Rent Control Act.; The permission is contested in a proceeding (e.g., execution or possession suit) on the ground that it was obtained by fraud, collusion, falsehood, or concealment.

**Court's actual conclusion:** The entry, though potentially incorrect, was not shown to be fictitious or otherwise non-genuine and therefore governed the determination of entitlement to possession and adhivasi status. The appeal was dismissed.

---
### Issue
A tribal woman may alienate inherited tribal land only subject to applicable land-protection laws and a prior opportunity for specified male family heirs to purchase it.

**Rule** (100.0, sim 0.883): Does a daughter or sister (or her line) inherit non‑ancestral property ahead of collateral relatives under the applicable custom or, failing proof of such custom, under the parties' personal law?
`IF property_is_non_ancestral and female_claimant and (custom_proved_female_preference or (no_custom_proved and personal_law_gives_female_preference)) THEN female_preferred_to_collaterals`

**Application**
```
IF property_is_non_ancestral and female_claimant and (custom_proved_female_preference or (no_custom_proved and personal_law_gives_female_preference))
  property_is_non_ancestral = unknown
  female_claimant = unknown
  custom_proved_female_preference = unknown
  no_custom_proved = unknown
  personal_law_gives_female_preference = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The disputed property is classified as non‑ancestral (separate) property, not part of the ancestral holdings of the community or family.; The claimant is a daughter or a sister of the deceased, or the claimant is a son of such a sister (i.e., the female line of succession).

**Rule** (M22, sim 0.881): In land‑ceiling or agricultural‑holding proceedings, when must land held by a member of the statutory family/unit (including spouses, minor children, adult sons, or a transferee) be aggregated into the family’s/ unit’s holding for the purpose of determining the ceiling, and what exceptions prevent such aggregation?
`IF (land_ceiling_proceeding and member_of_statutory_family and land_held_by_member) and not (transfer_pre_cutoff and transfer_excluded_by_statute) and not (transfer_post_cutoff and qualifying_protected_transfer) THEN land_included_in_family_holding_for_ceiling`

**Application**
```
IF (land_ceiling_proceeding and member_of_statutory_family and land_held_by_member) and not (transfer_pre_cutoff and transfer_excluded_by_statute) and not (transfer_post_cutoff and qualifying_protected_transfer)
  land_ceiling_proceeding = unknown
  member_of_statutory_family = unknown
  land_held_by_member = unknown
  transfer_pre_cutoff = unknown
  transfer_excluded_by_statute = unknown
  transfer_post_cutoff = unknown
  qualifying_protected_transfer = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is being conducted under a land‑ceiling, agricultural‑holding or similar statutory scheme to determine the permissible area of land for a family or unit.; The person who holds the land is a member of the family or unit defined by the relevant statute (e.g., spouse, minor child, adult son, or any other person falling within the statutory definition of family/person).; The land in question is owned, possessed or otherwise held by that family member, whether as separate property, by purchase, gift, inheritance, or under a contract of sale.

**Rule** (222.0, sim 0.879): Does a holder of ancestral agricultural land, governed by settled customary law, have the power to transfer the land for consideration, and can such a transfer be set aside by descendants or reversionary heirs on the basis of the holder having sons or the transfer being for an immoral purpose?
`IF (transfer_for_consideration and holder_customary_power and not immoral_purpose) THEN transfer_valid_and_not_set_aside_by_heirs`

**Application**
```
IF transfer_for_consideration and holder_customary_power and not immoral_purpose
  transfer_for_consideration = True
  holder_customary_power = unknown
  immoral_purpose = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The applicable settled customary law, as reflected in recognized customary‑law manuals and precedent, confers on the holder the power to alienate ancestral agricultural land for consideration.; The purpose of the transfer is to further an act that is considered immoral under the same customary law (e.g., to facilitate a prohibited activity).

**Court's actual conclusion:** The Court permitted alienation subject to applicable statutory restrictions and permission requirements, a first offer to the brother or a male lineal descendant, and civil-court determination of consideration in case of disagreement.

---
### Issue
A requisition must serve a public purpose, but the purpose need not be stated in the requisition order if the State can establish it to the court.

**Rule** (955.0, sim 0.903): Does an omission in a land acquisition award or requisition order automatically invalidate the acquisition or order when the public purpose for the acquisition is genuine and can be established by other evidence?
`IF challenge_to_acquisition_or_requisition and order_or_award_omits_some_element and public_purpose_genuine_or_established THEN omission_does_not_invalidate_acquisition_or_requisition`

**Application**
```
IF challenge_to_acquisition_or_requisition and order_or_award_omits_some_element and public_purpose_genuine_or_established
  challenge_to_acquisition_or_requisition = unknown
  order_or_award_omits_some_element = True
  public_purpose_genuine_or_established = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (2.2, sim 0.889): Does the omission of details that are not expressly mandated by the Land Acquisition statutes (such as the executing instrumentality, a development scheme, land type, urgency statement, individual notice, or prescribed form) invalidate a land acquisition notification or proceeding when the statutory minimum notice requirements are satisfied?
`IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute THEN proceeding_valid_despite_omission`

**Application**
```
IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute
  land_acquisition_proceeding = True
  statutory_minimum_notice_given = unknown
  omitted_detail_not_required_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The authority has published the acquisition notice in the Official Gazette (or equivalent official publication) and has displayed public notice of the substance of the acquisition at a convenient place in the locality, as required by Section 4(1) of the Land Acquisition Act or the equivalent provision in the applicable statute.; Any of the following particulars is omitted from the notice or from the proceeding, and the relevant statute does not expressly make that particularity mandatory: (a) the instrumentality (government department or company) that will execute the public purpose; (b) a detailed development or use scheme prepared before the notice; (c) a description of whether the land is arable, waste or non‑arable; (d) an explicit statement of the existence or nature of urgency; (e) individual personal notice to each interested person when a public notice suffices; (f) compliance with a prescribed form (e.g., Form 15 award, contract format) when the substantive requirements of the award or agreement are met.

**Rule** (2.5, sim 0.882): When an acquisition covers a large area comprising many plots owned by different persons, is a public purpose described in general terms (e.g., planned development, industrial/residential or housing scheme) sufficiently specific to satisfy the public‑purpose requirement?
`IF acquisition_covers_large_area and purpose_described_in_general_terms and purpose_is_public_purpose THEN stated_purpose_is_sufficiently_specific`

**Application**
```
IF acquisition_covers_large_area and purpose_described_in_general_terms and purpose_is_public_purpose
  acquisition_covers_large_area = unknown
  purpose_described_in_general_terms = False
  purpose_is_public_purpose = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** Omitting the public purpose from the order did not by itself invalidate it, but the State had to establish the purpose by other means; on the material before the court, it had not done so.

---
### Issue
A promissory note is supported by legally enforceable consideration when the evidence establishes that it was given in exchange for delivery of property, even if a related sale agreement later falls through.

**Rule** (16.1, sim 0.874): When does a plaintiff seeking specific performance of a sale agreement for immovable property obtain the relief?
`IF specific_performance_suit and valid_contract and plaintiff_continuously_ready_and_willing and not (equitable_ground_exists or contract_terms_uncertain) THEN specific_performance_granted`

**Application**
```
IF specific_performance_suit and valid_contract and plaintiff_continuously_ready_and_willing and not (equitable_ground_exists or contract_terms_uncertain)
  specific_performance_suit = unknown
  valid_contract = True
  plaintiff_continuously_ready_and_willing = unknown
  equitable_ground_exists = unknown
  contract_terms_uncertain = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The suit is filed for specific performance of a contract for sale of immovable property.; From the date of the contract through the hearing, the plaintiff has shown readiness and willingness to perform his part (e.g., has sufficient funds, has made payments, has taken steps required by the contract).; There are equitable considerations that justify refusing relief, such as the plaintiff’s inordinate delay, unfair advantage over the defendant, hardship to the defendant, or other conduct that defeats the purpose of specific performance.

**Rule** (472.0, sim 0.870): Does non‑payment of the whole purchase price invalidate a sale of immovable property when the deed is executed, registered, and the parties intended to transfer ownership?
`IF deed_executed_and_registered and parties_intended_to_transfer_ownership and price_paid_or_promised THEN title_passes_despite_unpaid_price_subject_to_seller_charge`

**Application**
```
IF deed_executed_and_registered and parties_intended_to_transfer_ownership and price_paid_or_promised
  deed_executed_and_registered = unknown
  parties_intended_to_transfer_ownership = True
  price_paid_or_promised = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The sale deed for the immovable property was executed by the parties and subsequently registered under the applicable law.; The purchase price was either fully paid, partially paid with the balance promised, or wholly promised at the time of execution of the deed.

**Rule** (76.0, sim 0.865): When does a transfer of property, effected by a single instrument containing a repayment‑and‑reconveyance condition, constitute a mortgage by conditional sale rather than an outright sale with a right of repurchase?
`IF single_document_contains_repurchase_condition and condition_embodied_in_same_document and parties_intended_transfer_as_security and debtor_creditor_relationship THEN transaction_is_mortgage_by_conditional_sale`

**Application**
```
IF single_document_contains_repurchase_condition and condition_embodied_in_same_document and parties_intended_transfer_as_security and debtor_creditor_relationship
  single_document_contains_repurchase_condition = unknown
  condition_embodied_in_same_document = unknown
  parties_intended_transfer_as_security = unknown
  debtor_creditor_relationship = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The instrument includes a clause that obligates the transferee to reconvey the property to the transferor upon repayment of a specified amount.; The repayment‑and‑reconveyance condition is contained within the same document that effects the transfer, not in a separate document.; From the language of the instrument and the surrounding circumstances, the parties intended that the transfer of property was to secure a debt rather than to effect an outright sale.

**Court's actual conclusion:** The additional property was delivered in consideration for the promissory note, and that transfer was legally enforceable consideration. The concurrent findings supporting recovery disclosed no illegality warranting interference, so the decree was upheld and the appeal dismissed.

---
### Issue
A delayed public-interest challenge to a developmental project may be barred by laches after the project has been cleared, construction has begun, and substantial public money has been spent, except insofar as it concerns implementation of rehabilitation obligations.

**Rule** (17.11, sim 0.922): Should a court dismiss or deny a challenge when it is filed after an unreasonable delay and the subject matter has substantially progressed, especially where third‑party interests have arisen?
`IF (challenge_filed_after_unreasonable_delay and subject_matter_substantially_progressed) or (challenge_filed_after_unreasonable_delay and third_party_interests_arose) THEN challenge_dismissed_due_to_delay`

**Application**
```
IF (challenge_filed_after_unreasonable_delay and subject_matter_substantially_progressed) or (challenge_filed_after_unreasonable_delay and third_party_interests_arose)
  challenge_filed_after_unreasonable_delay = True
  subject_matter_substantially_progressed = True
  third_party_interests_arose = unknown
=> condition True; THEN challenge_dismissed_due_to_delay
```
**Conclusion:** challenge_dismissed_due_to_delay
Would change if: challenge_filed_after_unreasonable_delay

**Rule** (M24, sim 0.917): Should a writ challenge to a land acquisition be dismissed when it is filed after a substantial delay and granting relief would prejudice public interest or third‑party rights?
`IF writ_challenge_to_land_acquisition and substantial_delay and acquisition_effectuated_and_subsequent_development and granting_relief_would_cause_prejudice_to_public_or_third_parties THEN delayed_acquisition_challenge_dismissed`

**Application**
```
IF writ_challenge_to_land_acquisition and substantial_delay and acquisition_effectuated_and_subsequent_development and granting_relief_would_cause_prejudice_to_public_or_third_parties
  writ_challenge_to_land_acquisition = False
  substantial_delay = True
  acquisition_effectuated_and_subsequent_development = unknown
  granting_relief_would_cause_prejudice_to_public_or_third_parties = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (17.2, sim 0.903): Does a belated challenge to a land acquisition notification, declaration, or related procedural ground get barred on the ground of laches when the challenger could have raised the issue earlier and the acquisition process has substantially progressed?
`IF acquisition_challenge and challenge_delayed and grounds_available_earlier THEN challenge_barred_by_laches`

**Application**
```
IF acquisition_challenge and challenge_delayed and grounds_available_earlier
  acquisition_challenge = False
  challenge_delayed = True
  grounds_available_earlier = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: acquisition_challenge

**Court's actual conclusion:** Challenges concerning the project’s height, submergence, environmental studies and clearance, hydrology, and seismicity were not entertained because they were brought too late; implementation of relief and rehabilitation remained open to scrutiny.

---
### Issue
Suspicion arising from circumstantial evidence does not establish guilt when proof is lacking or the identity of the perpetrators cannot be fixed.

**Rule** (9.5, sim 0.934): Can a conviction based primarily on circumstantial evidence be sustained when the circumstances are not firmly established, are contradicted, or do not form a complete chain that excludes reasonable hypotheses of innocence?
`IF appeal_from_conviction and circumstantial_evidence_case and (essential_circumstances_unproved or material_contradictions_exist or circumstantial_chain_incomplete or reasonable_alternative_hypothesis_remains) THEN conviction_set_aside_or_acquittal`

**Application**
```
IF appeal_from_conviction and circumstantial_evidence_case and (essential_circumstances_unproved or material_contradictions_exist or circumstantial_chain_incomplete or reasonable_alternative_hypothesis_remains)
  appeal_from_conviction = unknown
  circumstantial_evidence_case = True
  essential_circumstances_unproved = True
  material_contradictions_exist = unknown
  circumstantial_chain_incomplete = True
  reasonable_alternative_hypothesis_remains = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is an appeal against a conviction and sentence imposed by a lower court.

**Rule** (M8, sim 0.923): When does the prosecution’s evidence fail to establish an accused’s participation in a criminal offence beyond reasonable doubt, requiring the court to give the benefit of doubt and set aside the conviction or uphold an acquittal?
`IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld`

**Application**
```
IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation
  criminal_proceeding = True
  evidence_unreliable_and_insufficient_to_establish_participation = True
=> condition True; THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld
```
**Conclusion:** benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld
Would change if: criminal_proceeding; evidence_unreliable_and_insufficient_to_establish_participation

**Rule** (9.6, sim 0.906): Can a criminal conviction be sustained when the prosecution evidence fails to prove the accused's guilt beyond reasonable doubt due to material doubts about identity, causation, weapon link or reliance on suspicion?
`IF criminal_appeal_from_conviction and prosecution_evidence_fails_to_prove_guilt_beyond_reasonable_doubt THEN conviction_cannot_be_upheld`

**Application**
```
IF criminal_appeal_from_conviction and prosecution_evidence_fails_to_prove_guilt_beyond_reasonable_doubt
  criminal_appeal_from_conviction = unknown
  prosecution_evidence_fails_to_prove_guilt_beyond_reasonable_doubt = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter before the court is an appeal challenging a conviction that was previously recorded against the accused.

**Court's actual conclusion:** Suspicion, however strong, could not substitute for proof, and the evidence did not establish the accused’s guilt.

---
### Issue
A ban on locating highly polluting industries within a specified area around protected water sources must be enforced, and existing industries in that area may be reviewed for relocation.

**Rule** (711.0, sim 0.858): Can an industry that requires operating consent continue its operations when its primary effluent treatment plant is not functional or its operating consent is not in force?
`IF environmental_public_interest_writ and industry_requires_operating_consent and (not primary_treatment_functional or not operating_consent_valid) THEN industry_must_be_restrained_from_operating`

**Application**
```
IF environmental_public_interest_writ and industry_requires_operating_consent and (not primary_treatment_functional or not operating_consent_valid)
  environmental_public_interest_writ = unknown
  industry_requires_operating_consent = unknown
  primary_treatment_functional = unknown
  operating_consent_valid = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A writ petition has been filed under the environmental public interest litigation jurisdiction.; The industry’s activity is subject to the requirement of obtaining an operating consent from the appropriate Pollution Control Board under environmental statutes.

**Rule** (94.0, sim 0.855): Does a party that causes environmental damage in a public‑interest proceeding have to pay for restoration of the environment and compensate affected persons?
`IF public_interest_environment_proceeding and actor_causes_environmental_damage and loss_to_ecology_or_affected_people THEN actor_must_pay_environmental_restoration_and_compensatory_damages`

**Application**
```
IF public_interest_environment_proceeding and actor_causes_environmental_damage and loss_to_ecology_or_affected_people
  public_interest_environment_proceeding = unknown
  actor_causes_environmental_damage = unknown
  loss_to_ecology_or_affected_people = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is instituted in the public interest for environmental protection, e.g., under Article 32, a writ petition, or a statutory environmental action.; The party’s activity (construction, operation, discharge, etc.) directly results in pollution, degradation, or other ecological harm.; There is demonstrable loss to the ecosystem (e.g., mangroves, water flow, biodiversity) or to persons (e.g., loss of livelihood, health impact) caused by the damage.

**Rule** (31.0, sim 0.843): Does the use of land recorded or treated as forest for mining, quarrying or related activities (including renewal of leases) require prior approval of the Central Government under the Forest (Conservation) Act, 1980, and is such use invalid without that approval?
`IF (land_is_forest) and (activity_is_non_forest_use) and (grant_or_renewal_requested) and not (prior_central_approval_obtained) THEN activity_or_renewal_invalid`

**Application**
```
IF land_is_forest and activity_is_non_forest_use and grant_or_renewal_requested and not prior_central_approval_obtained
  land_is_forest = unknown
  activity_is_non_forest_use = unknown
  grant_or_renewal_requested = unknown
  prior_central_approval_obtained = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land is recorded in government records, treated in affidavits, or otherwise classified as forest land (including protected forest) for the purposes of the Forest (Conservation) Act, 1980.; The proposed or continuing activity on the land is a non‑forest purpose such as mining, quarrying, extraction of minerals, or disposal of mining waste (overburden).; The party seeks either an initial grant/assignment of a lease/license or a renewal/extension of an existing lease/license for the activity.; The Central Government has given its prior approval under Section 2 of the Forest (Conservation) Act, 1980 for the specific non‑forest use of the forest land.

**Court's actual conclusion:** The government order was to be enforced, no new listed industry was to be permitted in the prohibited area, and the authority could review existing industries and direct relocation.

---
### Issue
An acquisition award outside the specified transitional period may qualify for increased solatium when a literal application of the transition provision would produce an anomalous exclusion inconsistent with its purpose.

**Rule** (8.9, sim 0.889): Is a claimant entitled to the additional compensation/solatium under Section 23(1‑A) (or the 1984 amendment) when the acquisition award was made before the amendment’s applicable/transitional period, even if an appeal is pending?
`IF claim_for_additional_amount and award_made_before_transitional_threshold THEN additional_compensation_unavailable`

**Application**
```
IF claim_for_additional_amount and award_made_before_transitional_threshold
  claim_for_additional_amount = unknown
  award_made_before_transitional_threshold = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant seeks the extra amount prescribed by Section 23(1‑A) of the Land Acquisition Act, 1894, or the enhanced solatium introduced by the 1984 amendment.

**Rule** (22.4, sim 0.888): Does an inordinate or unexplained delay in appointing an arbitrator (or otherwise determining compensation) justify the award or upholding of equitable extra compensation such as solatium or interest, even when the governing statute provides no express provision for such awards?
`IF arbitration_compensation_proceeding and arbitrator_appointment_delayed THEN equitable_extra_compensation_awarded`

**Application**
```
IF arbitration_compensation_proceeding and arbitrator_appointment_delayed
  arbitration_compensation_proceeding = unknown
  arbitrator_appointment_delayed = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter involves a statutory or contractual compensation claim that is to be determined by an arbitrator, tribunal, or similar authority.; The appointment of the arbitrator (or the commencement of the compensation determination) was postponed for a substantial period (typically several years) without adequate justification.

**Rule** (583.0, sim 0.888): When are enhanced statutory solatium and interest available in land acquisition compensation proceedings under the 1984 amendment?
`IF land_acquisition_compensation_proceeding and (award_made_within_transition_window or appeal_from_award_made_within_transition_window) THEN enhanced_transitional_benefits_available`

**Application**
```
IF land_acquisition_compensation_proceeding and (award_made_within_transition_window or appeal_from_award_made_within_transition_window)
  land_acquisition_compensation_proceeding = True
  award_made_within_transition_window = False
  appeal_from_award_made_within_transition_window = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An appellate order (e.g., by a reference court or High Court) was issued in respect of an award that itself was made within the transition window.

**Court's actual conclusion:** The claimant was entitled to increased solatium, and the High Court’s award of solatium at the higher rate was left undisturbed.

---
### Issue
A paper attornment by tenants does not establish effective possession for a claimant without title unless the tenants pay rent to that claimant voluntarily or under a decree.

**Rule** (3.2, sim 0.904): Does a tenant (or a person claiming through the tenant) who has been let into possession by a landlord and has accepted the landlord’s title by paying rent or attorning become estopped from denying the landlord’s title at the commencement of the tenancy while the tenancy continues?
`IF (tenant_in_possession_by_landlord and tenant_paid_rent_or_attorned_to_landlord and possession_not_surrendered and tenancy_continues) THEN tenant_estopped_from_denying_landlord_title_at_tenancy_start`

**Application**
```
IF tenant_in_possession_by_landlord and tenant_paid_rent_or_attorned_to_landlord and possession_not_surrendered and tenancy_continues
  tenant_in_possession_by_landlord = unknown
  tenant_paid_rent_or_attorned_to_landlord = False
  possession_not_surrendered = unknown
  tenancy_continues = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (118.0, sim 0.895): Does a rent, eviction or title claim succeed when the party relying on it fails to prove the essential factual element(s) required for the claim?
`IF claim_in_rent_or_eviction_or_title_proceeding and essential_factual_element_unproved THEN claim_is_rejected`

**Application**
```
IF claim_in_rent_or_eviction_or_title_proceeding and essential_factual_element_unproved
  claim_in_rent_or_eviction_or_title_proceeding = True
  essential_factual_element_unproved = True
=> condition True; THEN claim_is_rejected
```
**Conclusion:** claim_is_rejected
Would change if: claim_in_rent_or_eviction_or_title_proceeding; essential_factual_element_unproved

**Rule** (11.10, sim 0.894): Can a landlord or other authority evict a tenant protected by rent‑control legislation without a judicial finding of a statutory ground for eviction, e.g., by adding municipal tax to rent, by invoking a compromise, or by using a secured‑asset enforcement proceeding?
`IF (eviction_or_possession_proceeding_under_rent_control) and (decree_or_order_based_on_compromise_or_tax_addition_or_secured_asset_enforcement) and (not judicial_finding_of_permitted_eviction_ground) THEN eviction_or_possession_not_permissible`

**Application**
```
IF eviction_or_possession_proceeding_under_rent_control and decree_or_order_based_on_compromise_or_tax_addition_or_secured_asset_enforcement and not judicial_finding_of_permitted_eviction_ground
  eviction_or_possession_proceeding_under_rent_control = unknown
  decree_or_order_based_on_compromise_or_tax_addition_or_secured_asset_enforcement = False
  judicial_finding_of_permitted_eviction_ground = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The majority held that the paper attornment did not establish effective possession for the claimants because the tenants had paid no rent to them and no decree for rent had been obtained.

---
### Issue
A High Court exercising broad revisionary powers may differ from concurrent findings of the lower courts.

**Rule** (0.6, sim 0.925): When may a higher court exercising supervisory, revisional or judicial‑review jurisdiction set aside or correct a decision of a lower court, tribunal or authority?
`IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction) THEN higher_court_may_set_aside_or_correct_decision`

**Application**
```
IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction)
  higher_court_review = True
  lower_authority_misapplied_law = unknown
  lower_authority_ignored_relevant_jurisdictional_fact = unknown
  lower_authority_exceeded_jurisdiction = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The lower court, tribunal or authority applied an incorrect legal test, ignored a statutory requirement, or based its conclusion on a legal premise that is wrong.; The lower authority failed to consider a fact that is essential to determine whether it has jurisdiction to decide the matter.; The lower authority acted beyond the scope of power granted to it by statute, rule or constitutional provision.

**Rule** (51.0, sim 0.910): Can a statutory revisional court under rent‑control legislation examine and correct factual findings of the lower authority, or is its power limited to jurisdictional errors?
`IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order THEN revisional_court_may_examine_and_correct_factual_finding`

**Application**
```
IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order
  rent_control_revision = unknown
  statutory_revision_authorizes_examination_of_legality_or_propriety = True
  factual_finding_is_material_to_order = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The proceeding is a revision filed under a rent‑control or urban rent restriction statute.; The factual finding under review is essential to determining whether the order is legal, correct, regular or proper.

**Rule** (M0, sim 0.906): Can a High Court exercising second‑appellate or statutory revisional jurisdiction overturn concurrent factual findings of lower courts when those findings are supported by the record, not perverse, and no substantial question of law is raised?
`IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law THEN high_court_may_not_interfere_with_concurrent_findings`

**Application**
```
IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law
  second_appeal = False
  revisional_jurisdiction = True
  concurrent_factual_findings = True
  findings_supported_by_evidence = unknown
  findings_not_perverse = unknown
  no_substantial_question_of_law = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The concurrent factual findings are backed by material evidence in the record and are not based on speculation or lack of proof.; The findings are not perverse; i.e., they are not contrary to logic, the evidence, or established law.; No substantial question of law, as defined by Section 100 CPC, is raised that warrants the High Court’s intervention.

**Court's actual conclusion:** The challenge to the High Court’s authority to differ from the concurrent findings was rejected because the revisionary powers were couched in wide terms.

---
### Issue
A contention about whether a community falls within a scheduled tribal group cannot be raised for the first time in a second appeal or an appeal under Article 136.

**Rule** (M2, sim 0.905): Can a party raise a defence, claim, or factual contention for the first time on appeal when it was not pleaded, raised, or investigated in any court below?
`IF appellate_proceeding and issue_not_raised_in_lower_courts THEN new_issue_not_open_on_appeal`

**Application**
```
IF appellate_proceeding and issue_not_raised_in_lower_courts
  appellate_proceeding = True
  issue_not_raised_in_lower_courts = True
=> condition True; THEN new_issue_not_open_on_appeal
```
**Conclusion:** new_issue_not_open_on_appeal
Would change if: appellate_proceeding; issue_not_raised_in_lower_courts

**Rule** (6.4, sim 0.890): Can a party raise for the first time before the Supreme Court an issue, plea or argument that was not raised in any court below?
`IF supreme_court_appeal and issue_not_raised_in_lower_courts and not exceptional_ground_exists THEN new_issue_not_entertained`

**Application**
```
IF supreme_court_appeal and issue_not_raised_in_lower_courts and not exceptional_ground_exists
  supreme_court_appeal = True
  issue_not_raised_in_lower_courts = True
  exceptional_ground_exists = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: There are exceptional circumstances or compelling reasons that justify departing from the usual procedural rule of not allowing a fresh issue at the Supreme Court stage.

**Rule** (6.12, sim 0.884): Can a court entertain a constitutional or statutory validity challenge in an appellate or revisional proceeding when the challenge was not raised in the lower courts or the reviewing authority lacks jurisdiction to decide such validity?
`IF (proceeding_is_appellate_or_revision) and (validity_challenge_present) and (challenge_not_raised_below or authority_lacks_power_to_decide_validity) THEN validity_challenge_not_admitted`

**Application**
```
IF proceeding_is_appellate_or_revision and validity_challenge_present and (challenge_not_raised_below or authority_lacks_power_to_decide_validity)
  proceeding_is_appellate_or_revision = True
  validity_challenge_present = False
  challenge_not_raised_below = True
  authority_lacks_power_to_decide_validity = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: validity_challenge_present

**Court's actual conclusion:** The contention could not be raised for the first time in the second appeal and could not be raised in the appeal under Article 136.

---
### Issue
An appeal does not abate on the death of a respondent below when no relief was sought against that respondent and the appeal concerns parties adversely affected by the challenged decision.

**Rule** (20.4, sim 0.952): Does a pending appeal or criminal proceeding abate when a party to it dies during its pendency?
`IF (proceeding_pending and deceased_party_involved) and (claim_survives_against_subject_matter or deceased_party_is_formal_or_managerial or interest_already_represented_by_surviving_or_transferee or statute_excludes_abatement_on_deceased_party) THEN proceeding_does_not_abate`

**Application**
```
IF (proceeding_pending and deceased_party_involved) and (claim_survives_against_subject_matter or deceased_party_is_formal_or_managerial or interest_already_represented_by_surviving_or_transferee or statute_excludes_abatement_on_deceased_party)
  proceeding_pending = True
  deceased_party_involved = unknown
  claim_survives_against_subject_matter = True
  deceased_party_is_formal_or_managerial = True
  interest_already_represented_by_surviving_or_transferee = unknown
  statute_excludes_abatement_on_deceased_party = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party to the pending proceeding died while the proceeding was still pending.

**Rule** (20.9, sim 0.944): Does the death of a party (or failure to substitute its legal representatives) automatically abate an appeal, or can the appeal continue for the remaining parties when the deceased party's interest is not essential to the relief sought?
`IF (appeal_pending and party_dies_without_substitution and deceased_party_interest_nonessential and relief_enforceable_without_conflict) THEN appeal_continues_for_remaining_parties`

**Application**
```
IF appeal_pending and party_dies_without_substitution and deceased_party_interest_nonessential and relief_enforceable_without_conflict
  appeal_pending = True
  party_dies_without_substitution = unknown
  deceased_party_interest_nonessential = True
  relief_enforceable_without_conflict = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party to the appeal dies and no legal representative or successor is substituted within the time prescribed by law.

**Rule** (20.2, sim 0.938): Does the death of a party during a pending appeal or proceeding cause the appeal/proceeding to abate, and under what conditions can the appeal/proceeding continue?
`IF (appeal_pending_after_death and legal_representative_on_record and estate_sufficiently_represented and not_fraud_or_collusion and not_unfair_or_unreal_trial and not_untried_special_defence) THEN appeal_does_not_abate`

**Application**
```
IF appeal_pending_after_death and legal_representative_on_record and estate_sufficiently_represented and not_fraud_or_collusion and not_unfair_or_unreal_trial and not_untried_special_defence
  appeal_pending_after_death = True
  legal_representative_on_record = unknown
  estate_sufficiently_represented = unknown
  not_fraud_or_collusion = unknown
  not_unfair_or_unreal_trial = unknown
  not_untried_special_defence = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: At least one legal representative of the deceased party has been formally brought on the court record.; The representative(s) on record are capable of binding the entire estate or rights of the deceased, i.e., they adequately represent all heirs or successors.; There is no evidence that the omission of any other heirs or representatives was due to fraud, collusion, or bad faith.; No circumstance shows that the proceeding would be unfair, unreal, or impossible to conduct against the absent heirs.; No special defence of an absent heir exists that could not be raised or tried in the pending proceeding.

**Court's actual conclusion:** The death of the respondent did not cause the appeal to abate.

---
### Issue
The property transaction did not establish criminal misconduct by obtaining a valuable thing or pecuniary advantage through corrupt or illegal means, abuse of public office, or without public interest.

**Rule** (2.3, sim 0.876): Does a land acquisition that has been lawfully made for a public purpose remain valid despite subsequent changes, transfers, releases, or procedural omissions, absent evidence of mala fides or a colourable private purpose?
`IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object THEN acquisition_remains_valid`

**Application**
```
IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object
  acquisition_lawfully_made_for_public_purpose = unknown
  no_specific_mala_fides_evidence = True
  no_collateral_private_object = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land was acquired under the applicable statutory procedure and the acquiring authority declared that the acquisition was for a public purpose.

**Rule** (318.0, sim 0.866): When is a transfer of a debtor's property not voidable or annullable despite a challenge under creditor protection statutes?
`IF (transfer_challenge) and (adequate_consideration) and (debtor_retained_no_benefit) and (transfer_made_honestly) THEN transfer_not_voidable_or_annullable`

**Application**
```
IF transfer_challenge and adequate_consideration and debtor_retained_no_benefit and transfer_made_honestly
  transfer_challenge = unknown
  adequate_consideration = True
  debtor_retained_no_benefit = unknown
  transfer_made_honestly = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A creditor or a statutory authority seeks to set aside the transfer on the ground that it was made to defeat or delay creditors.; After the transfer the debtor does not retain any direct or indirect benefit, advantage, or control over the transferred property.

**Rule** (32.4, sim 0.865): Does a mere allegation that a court or revenue sale fetched an inadequate (low) price, without proof of fraud, material irregularity, or substantial injury, constitute a ground to set aside or void the sale?
`IF (sale_challenged) and (only_ground_is_inadequate_price) and (no_fraud_or_material_irregularity) and (no_substantial_injury) THEN sale_not_set_aside_for_price_inadequacy_alone`

**Application**
```
IF sale_challenged and only_ground_is_inadequate_price and no_fraud_or_material_irregularity and no_substantial_injury
  sale_challenged = unknown
  only_ground_is_inadequate_price = unknown
  no_fraud_or_material_irregularity = True
  no_substantial_injury = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party has filed an application or petition seeking to set aside or declare void a court‑ordered execution, auction, or revenue sale of property.; The petition relies solely on the contention that the sale price was lower than the market or estimated value, without raising any other procedural or substantive defect.

**Court's actual conclusion:** The charge under Section 13(1)(d), read with Section 13(2) of the Prevention of Corruption Act, was not established.

---
### Issue
Solatium cannot be denied or differentiated solely because land was acquired under a different enactment when the government could apply the general land-acquisition provisions to that acquisition.

**Rule** (2.3, sim 0.910): Does a land acquisition that has been lawfully made for a public purpose remain valid despite subsequent changes, transfers, releases, or procedural omissions, absent evidence of mala fides or a colourable private purpose?
`IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object THEN acquisition_remains_valid`

**Application**
```
IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object
  acquisition_lawfully_made_for_public_purpose = unknown
  no_specific_mala_fides_evidence = unknown
  no_collateral_private_object = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land was acquired under the applicable statutory procedure and the acquiring authority declared that the acquisition was for a public purpose.; The challenger has not produced factual material showing that the acquiring authority acted with an improper motive or for a private benefit.; There is no material evidence that the acquisition was a colourable exercise of power intended to achieve a private or non‑public objective.

**Rule** (23.6, sim 0.906): Does a statutory land‑acquisition or land‑vesting scheme that uses a distinct, legislatively prescribed compensation method and provides a defined mechanism for owners to challenge the award violate the equality guarantee under Article 14?
`IF (special_land_scheme) and (prescribed_compensation_method) and ((challenge_mechanism) or (no_arbitrary_choice)) THEN scheme_not_unconstitutional_under_article_14`

**Application**
```
IF special_land_scheme and prescribed_compensation_method and (challenge_mechanism or no_arbitrary_choice)
  special_land_scheme = unknown
  prescribed_compensation_method = unknown
  challenge_mechanism = unknown
  no_arbitrary_choice = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A statutory scheme that acquires, vests, or reconstitutes land for a specific purpose (e.g., welfare, town‑planning, municipal development) and is separate from the general Land Acquisition Act.; The scheme specifies a compensation calculation method that is recognised by law (e.g., market value on a defined date, income‑capitalisation, or any other method laid down in the statute).

**Rule** (23.0, sim 0.905): Does a State action concerning land acquisition that treats similarly situated landowners differently without a rational basis violate the equality guarantee under Article 14 of the Constitution?
`IF state_action_in_land_acquisition and similarly_situated_landowners_receive_different_treatment and no_rational_basis_for_distinction THEN state_action_violates_equality_under_article_14`

**Application**
```
IF state_action_in_land_acquisition and similarly_situated_landowners_receive_different_treatment and no_rational_basis_for_distinction
  state_action_in_land_acquisition = True
  similarly_situated_landowners_receive_different_treatment = unknown
  no_rational_basis_for_distinction = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: Two or more landowners who are alike with respect to the relevant criteria (e.g., type of land, use, valuation, ownership status) are subjected to different legal consequences (e.g., acquisition, compensation amount, solatium, withdrawal, exemption, ceiling) by the same State action.

**Court's actual conclusion:** The Court directed payment of solatium on the compensation awarded by the High Court and otherwise confirmed the decree.

---
### Issue
A claim of adverse possession that was not pleaded in the written statement cannot be raised for the first time at the appellate stage.

**Rule** (M2, sim 0.947): Can a party raise a defence, claim, or factual contention for the first time on appeal when it was not pleaded, raised, or investigated in any court below?
`IF appellate_proceeding and issue_not_raised_in_lower_courts THEN new_issue_not_open_on_appeal`

**Application**
```
IF appellate_proceeding and issue_not_raised_in_lower_courts
  appellate_proceeding = True
  issue_not_raised_in_lower_courts = True
=> condition True; THEN new_issue_not_open_on_appeal
```
**Conclusion:** new_issue_not_open_on_appeal
Would change if: appellate_proceeding; issue_not_raised_in_lower_courts

**Rule** (6.9, sim 0.916): Can a court grant relief or entertain a claim based on a factual or legal ground that was not pleaded (or raised) in the original proceeding and is not supported by evidence?
`IF (unpleaded_ground) and (no_supporting_evidence) THEN relief_cannot_be_granted_on_unpleaded_ground`

**Application**
```
IF unpleaded_ground and no_supporting_evidence
  unpleaded_ground = True
  no_supporting_evidence = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The record does not contain evidence that establishes the alleged fact, prejudice, or damage required to sustain that ground.

**Rule** (6.4, sim 0.916): Can a party raise for the first time before the Supreme Court an issue, plea or argument that was not raised in any court below?
`IF supreme_court_appeal and issue_not_raised_in_lower_courts and not exceptional_ground_exists THEN new_issue_not_entertained`

**Application**
```
IF supreme_court_appeal and issue_not_raised_in_lower_courts and not exceptional_ground_exists
  supreme_court_appeal = unknown
  issue_not_raised_in_lower_courts = True
  exceptional_ground_exists = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter is an appeal or reference before the Supreme Court of India.; There are exceptional circumstances or compelling reasons that justify departing from the usual procedural rule of not allowing a fresh issue at the Supreme Court stage.

**Court's actual conclusion:** The adverse-possession claim could not be raised at that stage.

---
### Issue
An application whose substance complains of obstruction to execution must be treated according to that substance even if it is filed under an inapplicable procedural label.

**Rule** (39.0, sim 0.883): When may a court reject a plaint at the threshold under Order 7 Rule 11 of the Code of Civil Procedure?
`IF (application_to_reject_plaint) and (plaint_discloses_no_cause_of_action or (plaint_shows_legal_bar and bar_is_unambiguous_and_not_dependent_on_disputed_facts)) THEN plaint_may_be_rejected_at_threshold`

**Application**
```
IF application_to_reject_plaint and (plaint_discloses_no_cause_of_action or (plaint_shows_legal_bar and bar_is_unambiguous_and_not_dependent_on_disputed_facts))
  application_to_reject_plaint = unknown
  plaint_discloses_no_cause_of_action = unknown
  plaint_shows_legal_bar = unknown
  bar_is_unambiguous_and_not_dependent_on_disputed_facts = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An application under Order 7 Rule 11 has been filed seeking the dismissal of the plaint without trial.

**Rule** (162.0, sim 0.860): Can a separate civil suit be maintained to set aside a compromise or consent decree on the ground that the compromise was unlawful?
`IF separate_suit_seeks_to_set_aside_compromise_decree and challenge_alleges_compromise_unlawful and suit_filed_before_other_court_than_recording_court THEN separate_suit_not_maintainable`

**Application**
```
IF separate_suit_seeks_to_set_aside_compromise_decree and challenge_alleges_compromise_unlawful and suit_filed_before_other_court_than_recording_court
  separate_suit_seeks_to_set_aside_compromise_decree = False
  challenge_alleges_compromise_unlawful = False
  suit_filed_before_other_court_than_recording_court = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: separate_suit_seeks_to_set_aside_compromise_decree + challenge_alleges_compromise_unlawful + suit_filed_before_other_court_than_recording_court

**Rule** (86.0, sim 0.857): Does a limitation provision (including the general residual limitation article) bar a court application to file or refer an arbitration agreement when the application is made under arbitration legislation, and may the court reject such an application on the ground that the underlying claim is time‑barred?
`IF application_to_file_arbitration_agreement and made_under_arbitration_legislation and not contrary_intent_to_extend_residual_limitation and (not underlying_claim_limitation_objection or limitation_rule_governs_arbitrator) THEN application_proceeds_without_limitation_bar`

**Application**
```
IF application_to_file_arbitration_agreement and made_under_arbitration_legislation and not contrary_intent_to_extend_residual_limitation and (not underlying_claim_limitation_objection or limitation_rule_governs_arbitrator)
  application_to_file_arbitration_agreement = False
  made_under_arbitration_legislation = False
  contrary_intent_to_extend_residual_limitation = unknown
  underlying_claim_limitation_objection = False
  limitation_rule_governs_arbitrator = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The initial application had to be treated as an application for adjudication of the obstruction. The executing court was required to examine its averments and apply the relevant procedure; the later applications could not be rejected on limitation or res judicata grounds in the circumstances. An enquiry into the obstruction was directed.

---
### Issue
The validity of a statutory provision must be decided before severability can be considered, even if the court considers that the provision would not be severable if invalid.

**Rule** (210.0, sim 0.858): When a legal instrument contains an invalid or illegal provision, does the instrument remain enforceable if the invalid provision can be severed and the remaining provisions form a complete and workable scheme?
`IF (challenge_to_instrument) and (invalid_part_present) and (invalid_part_severable) and (remaining_provisions_complete_and_workable) THEN remaining_provisions_remain_enforceable`

**Application**
```
IF challenge_to_instrument and invalid_part_present and invalid_part_severable and remaining_provisions_complete_and_workable
  challenge_to_instrument = True
  invalid_part_present = unknown
  invalid_part_severable = unknown
  remaining_provisions_complete_and_workable = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The instrument contains a provision that is invalid, illegal, or beyond the competence of the enacting authority.; The invalid provision can be removed without destroying the logical or functional integrity of the rest of the instrument.; After removal of the invalid provision, the rest of the instrument constitutes a self‑contained scheme that can operate effectively on its own.

**Rule** (11.8, sim 0.858): Does an order alleged to be invalid, void or a nullity continue to have legal effect until a competent court sets it aside or declares it invalid?
`IF order_alleged_invalid and order_has_not_been_set_aside THEN order_remains_effective_until_set_aside`

**Application**
```
IF order_alleged_invalid and order_has_not_been_set_aside
  order_alleged_invalid = True
  order_has_not_been_set_aside = True
=> condition True; THEN order_remains_effective_until_set_aside
```
**Conclusion:** order_remains_effective_until_set_aside
Would change if: order_alleged_invalid; order_has_not_been_set_aside

**Rule** (8.8, sim 0.845): Can a legislature render a final judicial judgment ineffective merely by declaring it invalid, or must it alter the legal basis on which the judgment rests?
`IF legislature_enacts_law_targeting_final_judgment and not law_alters_legal_basis_of_judgment THEN law_is_unconstitutional_or_invalid`

**Application**
```
IF legislature_enacts_law_targeting_final_judgment and not law_alters_legal_basis_of_judgment
  legislature_enacts_law_targeting_final_judgment = unknown
  law_alters_legal_basis_of_judgment = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The legislature passes a statute, amendment or ordinance whose purpose or effect is to disregard, nullify, or override a specific final judgment of a civil court or tribunal.; The legislative provision changes, removes, or neutralises the substantive legal rule, fact or statutory basis that the earlier judgment relied upon, thereby eliminating the judgment's material foundation.

**Court's actual conclusion:** It was necessary to decide the validity of the challenged portion to dispose of the case; the High Court was to withdraw the case and either dispose of it or determine the validity question and return it for disposal in accordance with that determination.

---
### Issue
Members of an unlawful assembly may be liable for murder when a member commits the killing in pursuit of the assembly’s object or the members knew such an offence was likely in pursuit of that object.

**Rule** (19.4, sim 0.968): When is a member of an unlawful assembly liable under Section 149 of the Indian Penal Code for an offence committed by the assembly?
`IF (unlawful_assembly and member_participated) and (offence_committed_in_prosecution_of_common_object or offence_likely_to_be_committed) THEN member_liable_for_offence_under_section_149`

**Application**
```
IF (unlawful_assembly and member_participated) and (offence_committed_in_prosecution_of_common_object or offence_likely_to_be_committed)
  unlawful_assembly = unknown
  member_participated = True
  offence_committed_in_prosecution_of_common_object = False
  offence_likely_to_be_committed = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An assembly of five or more persons whose common object is unlawful under Section 141 of the Indian Penal Code.

**Rule** (M21, sim 0.950): When does a member of an unlawful assembly incur criminal liability for an offence committed by the assembly under Section 149 of the Indian Penal Code?
`IF (assembly_of_five_or_more and member_at_time_of_offence and common_object_established and (member_shared_common_object or member_knew_offence_likely)) THEN member_liable_under_section_149`

**Application**
```
IF assembly_of_five_or_more and member_at_time_of_offence and common_object_established and (member_shared_common_object or member_knew_offence_likely)
  assembly_of_five_or_more = unknown
  member_at_time_of_offence = True
  common_object_established = True
  member_shared_common_object = True
  member_knew_offence_likely = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: At least five persons gathered together forming an assembly.

**Rule** (19.5, sim 0.921): When does membership in an unlawful assembly not give rise to liability for murder under Section 149 of the Indian Penal Code?
`IF unlawful_assembly and murder_committed and not murder_committed_in_prosecution_of_common_object and not members_knew_murder_likely_in_prosecution_of_common_object THEN no_section149_murder_liability`

**Application**
```
IF unlawful_assembly and murder_committed and not murder_committed_in_prosecution_of_common_object and not members_knew_murder_likely_in_prosecution_of_common_object
  unlawful_assembly = True
  murder_committed = True
  murder_committed_in_prosecution_of_common_object = False
  members_knew_murder_likely_in_prosecution_of_common_object = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: members_knew_murder_likely_in_prosecution_of_common_object

**Court's actual conclusion:** The accused were guilty of murder read with the unlawful-assembly liability rule; the Court found no basis to reduce the offence to culpable homicide not amounting to murder.

---
### Issue
Association evidence has little probative value when a delayed report to the police leaves the timing of the alleged association indeterminate.

**Rule** (1.7, sim 0.895): Does a delay in reporting, investigation, evidence collection or related procedural step, by itself, justify quashing the proceeding or rendering the prosecution case unreliable?
`IF (delay_exists and delay_explained and no_prejudice_shown and no_other_infirmity) THEN delay_alone_does_not_undermine_prosecution`

**Application**
```
IF delay_exists and delay_explained and no_prejudice_shown and no_other_infirmity
  delay_exists = True
  delay_explained = unknown
  no_prejudice_shown = unknown
  no_other_infirmity = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The delay is accounted for by factual circumstances such as medical emergency, distance to police station, adverse weather, investigative duties, safety concerns, or other cogent reasons.; The accused has not demonstrated that the delay caused any material prejudice to the defence or to the fairness of the trial.; There is no other substantive defect in the prosecution case, such as lack of disclosure of an offence, manifest failure of proof, fabricated evidence, or unreliable core testimony.

**Rule** (9.7, sim 0.874): Can a criminal conviction be sustained when the prosecution evidence is unreliable, contradictory, incomplete, or fails to establish the essential elements of the offence?
`IF criminal_appeal_or_prosecution and (essential_prosecution_elements_unproved or prosecution_evidence_unreliable or unexplained_fir_transmission_delay or charge_not_framed or evidence_lacks_key_elements_of_offence or material_witness_contradictions or investigative_gaps_or_inadequate_corrob or recovered_items_lacked_identifying_features or confession_not_voluntary or weapon_location_not_exclusively_known) THEN conviction_not_sustained_and_acquittal`

**Application**
```
IF criminal_appeal_or_prosecution and (essential_prosecution_elements_unproved or prosecution_evidence_unreliable or unexplained_fir_transmission_delay or charge_not_framed or evidence_lacks_key_elements_of_offence or material_witness_contradictions or investigative_gaps_or_inadequate_corrob or recovered_items_lacked_identifying_features or confession_not_voluntary or weapon_location_not_exclusively_known)
  criminal_appeal_or_prosecution = unknown
  essential_prosecution_elements_unproved = unknown
  prosecution_evidence_unreliable = unknown
  unexplained_fir_transmission_delay = unknown
  charge_not_framed = unknown
  evidence_lacks_key_elements_of_offence = unknown
  material_witness_contradictions = unknown
  investigative_gaps_or_inadequate_corrob = unknown
  recovered_items_lacked_identifying_features = unknown
  confession_not_voluntary = unknown
  weapon_location_not_exclusively_known = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter is a criminal appeal against a conviction, or a trial where a conviction is being sought.

**Rule** (M8, sim 0.873): When does the prosecution’s evidence fail to establish an accused’s participation in a criminal offence beyond reasonable doubt, requiring the court to give the benefit of doubt and set aside the conviction or uphold an acquittal?
`IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld`

**Application**
```
IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation
  criminal_proceeding = unknown
  evidence_unreliable_and_insufficient_to_establish_participation = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter before the court is a criminal case involving an alleged offence such as assault, murder, conspiracy or related offences.

**Court's actual conclusion:** The prosecution could derive little benefit from the association evidence.

---
### Issue
A claim that a person was destitute cannot be considered as a factual basis for expanding a property interest when no factual foundation for that claim was laid before the lower courts.

**Rule** (6.9, sim 0.912): Can a court grant relief or entertain a claim based on a factual or legal ground that was not pleaded (or raised) in the original proceeding and is not supported by evidence?
`IF (unpleaded_ground) and (no_supporting_evidence) THEN relief_cannot_be_granted_on_unpleaded_ground`

**Application**
```
IF unpleaded_ground and no_supporting_evidence
  unpleaded_ground = unknown
  no_supporting_evidence = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The factual or legal ground/claim was not included in the pleadings of the original petition (or any amendment thereof) and no amendment was sought to introduce it at a later stage.

**Rule** (670.0, sim 0.906): Can an alternative claim be entertained when it is not supported by necessary pleadings or material in the record?
`IF alternative_claim_raised and claim_lacks_foundation_in_pleadings_and_record THEN alternative_claim_not_entertained`

**Application**
```
IF alternative_claim_raised and claim_lacks_foundation_in_pleadings_and_record
  alternative_claim_raised = unknown
  claim_lacks_foundation_in_pleadings_and_record = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The pleading or suit includes an alternative claim that is separate from the main relief sought.

**Rule** (118.0, sim 0.897): Does a rent, eviction or title claim succeed when the party relying on it fails to prove the essential factual element(s) required for the claim?
`IF claim_in_rent_or_eviction_or_title_proceeding and essential_factual_element_unproved THEN claim_is_rejected`

**Application**
```
IF claim_in_rent_or_eviction_or_title_proceeding and essential_factual_element_unproved
  claim_in_rent_or_eviction_or_title_proceeding = False
  essential_factual_element_unproved = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: claim_in_rent_or_eviction_or_title_proceeding

**Court's actual conclusion:** The Court did not consider the destitution-based contention because it lacked a factual foundation in the lower courts.

---
### Issue
Statutory compensation benefits introduced by a later amendment are unavailable for an acquisition where possession and the original award predate the amendment’s extension to that acquisition regime.

**Rule** (8.9, sim 0.941): Is a claimant entitled to the additional compensation/solatium under Section 23(1‑A) (or the 1984 amendment) when the acquisition award was made before the amendment’s applicable/transitional period, even if an appeal is pending?
`IF claim_for_additional_amount and award_made_before_transitional_threshold THEN additional_compensation_unavailable`

**Application**
```
IF claim_for_additional_amount and award_made_before_transitional_threshold
  claim_for_additional_amount = True
  award_made_before_transitional_threshold = True
=> condition True; THEN additional_compensation_unavailable
```
**Conclusion:** additional_compensation_unavailable
Would change if: claim_for_additional_amount; award_made_before_transitional_threshold

**Rule** (45.0, sim 0.918): Does acceptance of a land‑acquisition compensation award without protest (or by a written consent agreement that excludes further claims) preclude a later application for a reference or any claim for additional statutory benefits or enhancement?
`IF (compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)) THEN cannot_seek_reference_or_claim_additional_benefits`

**Application**
```
IF compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)
  compensation_award_accepted_without_protest = unknown
  consent_award_accepted = unknown
  agreement_excludes_further_claims = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The interested person received the compensation award and accepted it, and there is evidence that the acceptance was made without any protest, objection, or reservation at the time of receipt.

**Rule** (24.0, sim 0.916): Does statutory interest under the Land Acquisition Act, 1894 accrue for a period preceding the date when compensation becomes payable (i.e., before the preliminary acquisition notification or before the award)?
`IF land_acquisition_compensation_case and interest_claimed_for_pre_compensation_period THEN pre_notification_statutory_interest_unavailable`

**Application**
```
IF land_acquisition_compensation_case and interest_claimed_for_pre_compensation_period
  land_acquisition_compensation_case = unknown
  interest_claimed_for_pre_compensation_period = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The dispute concerns compensation for land acquired by the State under the Land Acquisition Act, 1894 (or a successor statute).; The claimant seeks statutory interest on the compensation for a period that predates the date on which compensation becomes payable under the Act (i.e., before the award is made or before possession taken under the Act after a Section 4(1) notification).

**Court's actual conclusion:** The later award of solatium, additional amount, and enhanced statutory interest under the amended central law was not authorized; liability was to be recomputed under the governing state statute, including interest at six per cent from the date possession was taken.

---
### Issue
An extra-judicial confession must be assessed by its circumstances, timing, and the credibility of the witnesses, rather than presumed weak merely because it was made outside court.

**Rule** (M12, sim 0.875): Does a witness's relationship to or interest in a party automatically render his/her testimony inadmissible or require its rejection in a criminal proceeding?
`IF criminal_proceeding and witness_is_related_or_interested and testimony_is_credible THEN testimony_not_rejected_for_relationship_or_interest`

**Application**
```
IF criminal_proceeding and witness_is_related_or_interested and testimony_is_credible
  criminal_proceeding = True
  witness_is_related_or_interested = unknown
  testimony_is_credible = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The witness has a familial, personal, or other direct relationship with a victim, accused, or party, or otherwise stands to gain or lose from the outcome of the case.

**Rule** (M33, sim 0.868): Does a procedural irregularity in a criminal trial automatically invalidate the trial or conviction, or is the trial only vitiated when the irregularity causes material prejudice to the accused?
`IF (criminal_trial or criminal_appeal) and procedural_irregularity and no_material_prejudice_shown THEN trial_or_conviction_not_invalidated`

**Application**
```
IF (criminal_trial or criminal_appeal) and procedural_irregularity and no_material_prejudice_shown
  criminal_trial = unknown
  criminal_appeal = unknown
  procedural_irregularity = unknown
  no_material_prejudice_shown = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: An omission, variation, or failure to comply with a procedural requirement (e.g., omission of a question to the accused, failure to examine a witness, failure to supply statements or documents, variation in a local inspection) occurred during the trial or investigation.; The accused has not demonstrated that the irregularity caused material prejudice to the defence or resulted in a failure of justice.

**Rule** (1.6, sim 0.866): When can the testimony of an approver or accomplice be relied upon to sustain a conviction?
`IF approver_testimony_used and approver_reliable and material_corroboration_present THEN conviction_supported_by_approver_testimony`

**Application**
```
IF approver_testimony_used and approver_reliable and material_corroboration_present
  approver_testimony_used = False
  approver_reliable = False
  material_corroboration_present = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: approver_testimony_used + approver_reliable + material_corroboration_present

**Court's actual conclusion:** The extra-judicial confession evidence was credible and, together with the eyewitness evidence, was sufficient to warrant conviction.

---
### Issue
A tenant’s prior non-eviction protection under a repealed rent-control law does not bar protection under the successor law when the tenant makes the successor law’s required rent deposit.

**Rule** (14.9, sim 0.917): Does a person who continues in possession of premises after the contractual tenancy has ended retain the status of tenant and the statutory protection against eviction under rent‑control legislation, and does that protection extend to the heirs in the absence of a statutory restriction?
`IF (rent_control_law_applies and statutory_definition_includes_continuing_possession and possession_continues_after_contractual_termination and not eviction_decree_or_valid_ground) THEN tenant_protection_applies`

**Application**
```
IF rent_control_law_applies and statutory_definition_includes_continuing_possession and possession_continues_after_contractual_termination and not eviction_decree_or_valid_ground
  rent_control_law_applies = True
  statutory_definition_includes_continuing_possession = unknown
  possession_continues_after_contractual_termination = unknown
  eviction_decree_or_valid_ground = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The statute defines ‘tenant’ to include a person who remains in possession of the premises after the contractual tenancy has been terminated, unless an eviction decree or specific statutory ground is made out.; The occupant remains in actual possession of the premises after the contractual lease or tenancy has been lawfully terminated.

**Rule** (11.2, sim 0.915): When does a rent‑control eviction proceeding succeed on statutory grounds such as alternative residence, cessation of occupation, or non‑use of the premises?
`IF rent_control_eviction_proceeding and ( (tenant_has_present_right_to_reside_elsewhere and (tenant_built_other_residence or tenant_acquired_vacant_possession or other_residence_allotted_to_tenant)) or (tenant_ceased_occupying_without_reasonable_cause and resident_family_shifted_to_alternative_home and alternative_home_reasonably_sufficient) or (premises_let_for_specific_purpose and continuous_nonuse_without_reasonable_cause) ) THEN eviction_permissible`

**Application**
```
IF rent_control_eviction_proceeding and ((tenant_has_present_right_to_reside_elsewhere and (tenant_built_other_residence or tenant_acquired_vacant_possession or other_residence_allotted_to_tenant)) or (tenant_ceased_occupying_without_reasonable_cause and resident_family_shifted_to_alternative_home and alternative_home_reasonably_sufficient) or (premises_let_for_specific_purpose and continuous_nonuse_without_reasonable_cause))
  rent_control_eviction_proceeding = True
  tenant_has_present_right_to_reside_elsewhere = unknown
  tenant_built_other_residence = unknown
  tenant_acquired_vacant_possession = unknown
  other_residence_allotted_to_tenant = unknown
  tenant_ceased_occupying_without_reasonable_cause = unknown
  resident_family_shifted_to_alternative_home = unknown
  alternative_home_reasonably_sufficient = unknown
  premises_let_for_specific_purpose = unknown
  continuous_nonuse_without_reasonable_cause = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional

**Rule** (11.1, sim 0.911): Does a landlord need to give a separate notice under the general Transfer of Property Act (or equivalent general lease‑termination notice) when seeking eviction through a special statutory eviction proceeding that provides its own procedure?
`IF special_statutory_eviction_proceeding and statutory_eviction_requirements_met THEN separate_general_notice_not_required`

**Application**
```
IF special_statutory_eviction_proceeding and statutory_eviction_requirements_met
  special_statutory_eviction_proceeding = True
  statutory_eviction_requirements_met = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The landlord has complied with all substantive grounds and procedural steps prescribed by that special statute for obtaining eviction.

**Court's actual conclusion:** The earlier protection under the repealed law did not trigger the successor law’s bar on obtaining its non-eviction protection. The tenants were entitled to that protection, and the appeals were dismissed.

---
### Issue
A contractual sum stipulated for breach does not preclude specific performance when it is a penalty securing performance rather than an alternative to performance.

**Rule** (186.0, sim 0.947): Does a contractual clause stipulating a sum payable on breach of an agreement to transfer immovable property bar a suit for specific performance when the clause does not give the defaulting party an option to pay money instead of performing?
`IF specific_performance_suit and contract_contains_breach_payment_clause and not contract_makes_payment_alternative THEN breach_payment_clause_does_not_bar_specific_performance`

**Application**
```
IF specific_performance_suit and contract_contains_breach_payment_clause and not contract_makes_payment_alternative
  specific_performance_suit = unknown
  contract_contains_breach_payment_clause = True
  contract_makes_payment_alternative = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A suit has been filed seeking specific performance of a contract to transfer immovable property.

**Rule** (16.8, sim 0.872): When may a court refuse to grant specific performance and instead award monetary compensation?
`IF specific_performance_suit and equitable_factors_prevent_specific_performance THEN monetary_compensation_awarded_in_lieu_of_specific_performance`

**Application**
```
IF specific_performance_suit and equitable_factors_prevent_specific_performance
  specific_performance_suit = unknown
  equitable_factors_prevent_specific_performance = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A civil suit is filed seeking an order of specific performance of a contract.; The circumstances show that either (a) performance has become impossible without fault of the plaintiff, or (b) compelling performance would cause inequity, hardship, or injustice because of parties' conduct, long delay, acquisition, substantial change in value, or other equitable considerations.

**Rule** (16.1, sim 0.871): When does a plaintiff seeking specific performance of a sale agreement for immovable property obtain the relief?
`IF specific_performance_suit and valid_contract and plaintiff_continuously_ready_and_willing and not (equitable_ground_exists or contract_terms_uncertain) THEN specific_performance_granted`

**Application**
```
IF specific_performance_suit and valid_contract and plaintiff_continuously_ready_and_willing and not (equitable_ground_exists or contract_terms_uncertain)
  specific_performance_suit = unknown
  valid_contract = unknown
  plaintiff_continuously_ready_and_willing = unknown
  equitable_ground_exists = unknown
  contract_terms_uncertain = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The suit is filed for specific performance of a contract for sale of immovable property.; The contract for sale is proved, contains certain essential terms, is not illegal or void, and the parties have reached consensus ad idem on those terms.; From the date of the contract through the hearing, the plaintiff has shown readiness and willingness to perform his part (e.g., has sufficient funds, has made payments, has taken steps required by the contract).; There are equitable considerations that justify refusing relief, such as the plaintiff’s inordinate delay, unfair advantage over the defendant, hardship to the defendant, or other conduct that defeats the purpose of specific performance.; The material terms of the contract are uncertain or the parties lacked a matching understanding of essential provisions, so the contract cannot be said to be enforceable.

**Court's actual conclusion:** The penalty clause did not prevent a decree for specific performance.

---
### Issue
An owner who suffers damage or incurs costs because of acquisition proceedings may claim compensation when the government withdraws before taking possession.

**Rule** (256.0, sim 0.890): Does a claimant obtain compensation for severance or injurious effects when part of his property is acquired, and must the claimant prove that the acquisition caused damage or diminution to the remaining property?
`IF (compensation_claim_for_severance_or_injurious_effects and acquisition_caused_damage_to_remaining_property) THEN severance_or_injurious_effects_compensation_allowed`

**Application**
```
IF compensation_claim_for_severance_or_injurious_effects and acquisition_caused_damage_to_remaining_property
  compensation_claim_for_severance_or_injurious_effects = unknown
  acquisition_caused_damage_to_remaining_property = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The claimant seeks compensation on the ground that the acquisition has either severed part of the land or injuriously affected the portion of the land that remains in his possession.; Evidence shows that the act of acquiring the portion of land directly resulted in a loss of value, loss of use, or any other measurable injury to the portion of land that was left with the owner.

**Rule** (296.0/0, sim 0.881): Can the government validly withdraw land from a statutory acquisition after possession of that land has been taken under the vesting provisions?
`IF not possession_taken_under_vesting_procedure THEN withdrawal_is_permissible`

**Application**
```
IF not possession_taken_under_vesting_procedure
  possession_taken_under_vesting_procedure = False
=> condition True; THEN withdrawal_is_permissible
```
**Conclusion:** withdrawal_is_permissible
Would change if: possession_taken_under_vesting_procedure

**Rule** (52.0, sim 0.878): When a sale, auction, execution sale or specific‑performance order is not confirmed, is set aside, annulled or refused, must the money deposited by the buyer/purchaser be returned with interest?
`IF (transaction_invalidated) and (money_deposited_by_buyer) THEN money_refunded_with_interest`

**Application**
```
IF transaction_invalidated and money_deposited_by_buyer
  transaction_invalidated = unknown
  money_deposited_by_buyer = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The underlying transaction (public‑property auction, execution sale, auction sale, specific‑performance decree, or any similar sale) has been cancelled, not confirmed, set aside, annulled, or specific performance has been refused.; The buyer or purchaser has paid earnest money, a deposit, the purchase price or any balance consideration in anticipation of acquiring the property.

**Court's actual conclusion:** The owner could pursue a claim for compensation for damage or costs resulting from the acquisition proceedings, and the government was to dispose of that claim in accordance with law.

---
### Issue
Family relationship and shared household arrangements alone do not establish that family members permissively possess a portion of rented premises.

**Rule** (14.1, sim 0.914): Does the mere use of rented premises by another person or entity, without the tenant transferring legal possession or exclusive possession, constitute subletting/parting with possession for the purpose of an eviction ground?
`IF eviction_claim_for_subletting and tenant_retains_legal_possession and not other_entity_has_exclusive_possession THEN subletting_ground_not_established`

**Application**
```
IF eviction_claim_for_subletting and tenant_retains_legal_possession and not other_entity_has_exclusive_possession
  eviction_claim_for_subletting = unknown
  tenant_retains_legal_possession = unknown
  other_entity_has_exclusive_possession = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The landlord’s eviction proceeding alleges that the tenant has sublet, assigned, or otherwise parted with possession of the premises.; The tenant continues to hold the legal right to possess the premises and has not transferred that right to another party.

**Rule** (642.0, sim 0.893): Does a spouse have a right to reside in a house owned exclusively by an in‑law solely because it was the matrimonial home or because of a claim under the Protection of Women from Domestic Violence Act, 2005?
`IF spouse_claims_residence_right and house_owned_exclusively_by_inlaw and husband_has_no_ownership_or_tenancy and house_not_joint_family_property THEN spouse_has_no_residence_right_against_inlaw`

**Application**
```
IF spouse_claims_residence_right and house_owned_exclusively_by_inlaw and husband_has_no_ownership_or_tenancy and house_not_joint_family_property
  spouse_claims_residence_right = unknown
  house_owned_exclusively_by_inlaw = unknown
  husband_has_no_ownership_or_tenancy = unknown
  house_not_joint_family_property = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The spouse seeks a legal right to continue residing in the house.; The house is owned or held solely by a parent‑in‑law and not by the spouse or the spouse’s husband.; The husband does not have any ownership, co‑ownership, or tenancy/lease interest in the house.; The house is not part of a joint‑family property of which the husband is a member.

**Rule** (M22, sim 0.881): In land‑ceiling or agricultural‑holding proceedings, when must land held by a member of the statutory family/unit (including spouses, minor children, adult sons, or a transferee) be aggregated into the family’s/ unit’s holding for the purpose of determining the ceiling, and what exceptions prevent such aggregation?
`IF (land_ceiling_proceeding and member_of_statutory_family and land_held_by_member) and not (transfer_pre_cutoff and transfer_excluded_by_statute) and not (transfer_post_cutoff and qualifying_protected_transfer) THEN land_included_in_family_holding_for_ceiling`

**Application**
```
IF (land_ceiling_proceeding and member_of_statutory_family and land_held_by_member) and not (transfer_pre_cutoff and transfer_excluded_by_statute) and not (transfer_post_cutoff and qualifying_protected_transfer)
  land_ceiling_proceeding = unknown
  member_of_statutory_family = unknown
  land_held_by_member = unknown
  transfer_pre_cutoff = unknown
  transfer_excluded_by_statute = unknown
  transfer_post_cutoff = unknown
  qualifying_protected_transfer = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is being conducted under a land‑ceiling, agricultural‑holding or similar statutory scheme to determine the permissible area of land for a family or unit.; The person who holds the land is a member of the family or unit defined by the relevant statute (e.g., spouse, minor child, adult son, or any other person falling within the statutory definition of family/person).; The land in question is owned, possessed or otherwise held by that family member, whether as separate property, by purchase, gift, inheritance, or under a contract of sale.

**Court's actual conclusion:** No presumption of permissive possession could be drawn merely from the family relationship or from joint living and joint messing.

---
### Issue
A legislature with authority over a subject may enact provisions by incorporating provisions from an earlier enactment, including provisions that were invalid as legislation of another legislature.

**Rule** (8.3, sim 0.932): When can a legislature retrospectively validate a law, levy or action that a court has held invalid?
`IF challenge_to_retrospective_validation and legislature_has_competence and defect_removed_or_basis_changed and conforms_to_constitution and no_prior_judgment_invalidated THEN validation_is_effective`

**Application**
```
IF challenge_to_retrospective_validation and legislature_has_competence and defect_removed_or_basis_changed and conforms_to_constitution and no_prior_judgment_invalidated
  challenge_to_retrospective_validation = True
  legislature_has_competence = True
  defect_removed_or_basis_changed = True
  conforms_to_constitution = unknown
  no_prior_judgment_invalidated = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The validating law complies with all constitutional limitations, including fundamental‑rights provisions and any other relevant constitutional provisions.

**Rule** (941.0, sim 0.908): Can a parliamentary enactment that adopts or deems prior state levy provisions and provides for retrospective operation create a valid levy/cess retrospectively as a parliamentary law?
`IF parliamentary_law_adopts_state_levy_provisions and parliamentary_law_contains_deeming_language and parliamentary_law_operates_retrospectively THEN retrospective_levy_created_under_parliamentary_law`

**Application**
```
IF parliamentary_law_adopts_state_levy_provisions and parliamentary_law_contains_deeming_language and parliamentary_law_operates_retrospectively
  parliamentary_law_adopts_state_levy_provisions = True
  parliamentary_law_contains_deeming_language = True
  parliamentary_law_operates_retrospectively = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The parliamentary statute expressly provides that its effect is to apply to a period preceding its own commencement.

**Rule** (8.11, sim 0.898): Does a retrospectively enacted validation statute that applies to earlier land acquisitions, provided the earlier acquisitions satisfy the substantive conditions of the validating law and the legislature has authority over acquisition, render those acquisitions constitutionally valid and free from unreasonable discrimination?
`IF validation_law_applies_retrospectively and earlier_acquisition_satisfies_substantive_conditions and legislature_has_acquisition_authority THEN earlier_acquisition_is_validated_and_not_unconstitutionally_discriminatory`

**Application**
```
IF validation_law_applies_retrospectively and earlier_acquisition_satisfies_substantive_conditions and legislature_has_acquisition_authority
  validation_law_applies_retrospectively = unknown
  earlier_acquisition_satisfies_substantive_conditions = unknown
  legislature_has_acquisition_authority = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The validating statute expressly states that it applies to acquisitions or related actions that were taken before the statute was enacted.; The earlier acquisition or action meets the substantive public‑purpose or other conditions required by the validating statute (or would have been valid under the earlier law on those same grounds).

**Court's actual conclusion:** Parliament could not revive the provision as an enactment of the state legislature, but it could adopt the provision as its own law by incorporation because the subject was within Parliament's legislative authority.

---
### Issue
A rent controller has discretion, rather than a duty, to strike out a tenant’s defence after the tenant fails to comply with an order to pay or deposit rent, and may allow delayed payment.

**Rule** (7.1, sim 0.951): In an eviction proceeding based on rent‑default, when does a court have to strike out the tenant’s defence for non‑payment or non‑deposit of rent?
`IF eviction_rent_proceeding and tenant_default_on_rent_deposit and (not deliberate_wilful_default or justification_present) THEN striking_out_defence_is_discretionary`

**Application**
```
IF eviction_rent_proceeding and tenant_default_on_rent_deposit and (not deliberate_wilful_default or justification_present)
  eviction_rent_proceeding = True
  tenant_default_on_rent_deposit = True
  deliberate_wilful_default = False
  justification_present = True
=> condition True; THEN striking_out_defence_is_discretionary
```
**Conclusion:** striking_out_defence_is_discretionary
Would change if: eviction_rent_proceeding; tenant_default_on_rent_deposit

**Rule** (7.3, sim 0.923): Does a tenant's failure to pay rent on the stipulated due date, without a satisfactory cause, constitute a ground for eviction or habitual arrears even if the default is isolated, repeated, or preceded the enactment of the governing statute?
`IF rent_eviction_proceeding and rent_due_by_fixed_date and tenant_failed_to_pay_on_due_date and not sufficient_cause_shown THEN tenant_is_in_arrears_and_ground_for_eviction`

**Application**
```
IF rent_eviction_proceeding and rent_due_by_fixed_date and tenant_failed_to_pay_on_due_date and not sufficient_cause_shown
  rent_eviction_proceeding = True
  rent_due_by_fixed_date = unknown
  tenant_failed_to_pay_on_due_date = True
  sufficient_cause_shown = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (7.4, sim 0.915): Does a tenant who pays or tenders the arrears demanded within the statutory period, using a method authorized by the rent‑control legislation, avoid being held in default for the purpose of an eviction proceeding even if the landlord does not accept the payment?
`IF rent_default_eviction_proceeding and tenant_paid_or_tendered_arrears_within_prescribed_period and payment_method_authorized_by_statute THEN tenant_not_evicted_for_rent_default`

**Application**
```
IF rent_default_eviction_proceeding and tenant_paid_or_tendered_arrears_within_prescribed_period and payment_method_authorized_by_statute
  rent_default_eviction_proceeding = True
  tenant_paid_or_tendered_arrears_within_prescribed_period = False
  payment_method_authorized_by_statute = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The Rent Controller was not required automatically to strike out the tenant’s defence for non-compliance with the payment order. The power to strike out the defence is discretionary, and the Controller may, after considering the circumstances, extend time or condone delay. The appeal was dismissed, leaving the tenant’s protection against eviction intact.

---
### Issue
A landowner who enters a binding written agreement for a consent compensation award and accepts payment under it is not entitled to seek a reference for enhanced compensation.

**Rule** (45.0, sim 0.938): Does acceptance of a land‑acquisition compensation award without protest (or by a written consent agreement that excludes further claims) preclude a later application for a reference or any claim for additional statutory benefits or enhancement?
`IF (compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)) THEN cannot_seek_reference_or_claim_additional_benefits`

**Application**
```
IF compensation_award_accepted_without_protest or (consent_award_accepted and agreement_excludes_further_claims)
  compensation_award_accepted_without_protest = True
  consent_award_accepted = True
  agreement_excludes_further_claims = unknown
=> condition True; THEN cannot_seek_reference_or_claim_additional_benefits
```
**Conclusion:** cannot_seek_reference_or_claim_additional_benefits
Would change if: compensation_award_accepted_without_protest + consent_award_accepted

**Rule** (4.8, sim 0.889): In a land‑acquisition compensation appeal, when must the court leave the existing compensation award unchanged?
`IF land_acquisition_compensation_appeal and lands_materially_similar_to_comparables and no_material_difference_evidence and no_sufficient_basis_to_alter_award THEN existing_compensation_award_remains_unchanged`

**Application**
```
IF land_acquisition_compensation_appeal and lands_materially_similar_to_comparables and no_material_difference_evidence and no_sufficient_basis_to_alter_award
  land_acquisition_compensation_appeal = True
  lands_materially_similar_to_comparables = unknown
  no_material_difference_evidence = unknown
  no_sufficient_basis_to_alter_award = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land(s) whose compensation is under dispute are of the same nature, quality, and potential as other land(s) for which a compensation rate or award has already been fixed.; The appellant has not produced evidence showing a material difference in factors such as location, topography, development potential, or any other attribute that would affect market value.; There is no statutory, evidentiary, or factual justification presented that would warrant increasing or decreasing the already‑determined compensation.

**Rule** (46.0, sim 0.883): When may an interested person who did not obtain an effective Section 18 reference seek compensation redetermination under Section 28‑A of the Land Acquisition Act, 1894, and how is the limitation period measured?
`IF land_acquisition_redetermination_case and no_effective_section_18_reference and land_covered_by_same_acquisition_notification and other_land_court_award_enhanced and application_filed_within_three_months_of_award THEN redetermination_application_permitted`

**Application**
```
IF land_acquisition_redetermination_case and no_effective_section_18_reference and land_covered_by_same_acquisition_notification and other_land_court_award_enhanced and application_filed_within_three_months_of_award
  land_acquisition_redetermination_case = unknown
  no_effective_section_18_reference = False
  land_covered_by_same_acquisition_notification = unknown
  other_land_court_award_enhanced = unknown
  application_filed_within_three_months_of_award = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The landowners were not entitled to seek a reference for enhanced compensation because the consent award under the agreement foreclosed that right.

---
### Issue
After accepting full payment of the mortgage debt, the competent officer must direct symbolic possession but cannot direct vacant possession without the custodian’s agreement.

**Rule** (18.0, sim 0.867): Does a tenancy created by a mortgagee in possession bind the mortgagor/owner after the mortgage is redeemed?
`IF (mortgage_redemption and tenancy_created_by_mortgagee) and (lease_not_prudent or deed_lacks_survival_term or mortgagor_consent_absent or no_statutory_right) THEN tenancy_does_not_bind_owner_and_tenant_must_yield_possession`

**Application**
```
IF (mortgage_redemption and tenancy_created_by_mortgagee) and (lease_not_prudent or deed_lacks_survival_term or mortgagor_consent_absent or no_statutory_right)
  mortgage_redemption = True
  tenancy_created_by_mortgagee = unknown
  lease_not_prudent = unknown
  deed_lacks_survival_term = unknown
  mortgagor_consent_absent = True
  no_statutory_right = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: During the period of possession the mortgagee granted a lease or tenancy to a person.

**Rule** (107.0, sim 0.860): When does a written document relating to a mortgage created by deposit of title deeds need to be registered under the Registration Act?
`IF mortgage_by_title_deed_deposit and document_intended_as_operating_agreement THEN registration_required`

**Application**
```
IF mortgage_by_title_deed_deposit and document_intended_as_operating_agreement
  mortgage_by_title_deed_deposit = unknown
  document_intended_as_operating_agreement = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A mortgage is created by the delivery of title deeds to the creditor with the intention that the deeds secure a debt, as contemplated in Section 58(f) of the Transfer of Property Act.; The written document (e.g., memorandum, authorization, preliminary agreement) is intended to embody the operative bargain that creates the mortgage, i.e., it is the instrument by which the parties agree the security will arise.

**Rule** (469.0, sim 0.857): When does a mortgagee in possession of mortgaged property have to render accounts for the property's receipts under the Transfer of Property Act?
`IF mortgagee_in_possession and not_entitled_to_all_property_receipts_as_interest THEN mortgagee_must_render_accounts`

**Application**
```
IF mortgagee_in_possession and not_entitled_to_all_property_receipts_as_interest
  mortgagee_in_possession = unknown
  not_entitled_to_all_property_receipts_as_interest = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The mortgagee has taken physical possession of the mortgaged property.; The mortgage agreement does not give the mortgagee the right to appropriate the entire rent, produce, or other receipts of the property as payment of interest; the mortgagee is entitled only to a fixed sum or a portion of the receipts.

**Court's actual conclusion:** The mortgage was discharged and the competent officer was bound to direct symbolic possession to the mortgagor, but could not order the custodian to give vacant possession.

---
### Issue
The Supreme Court may interfere in a criminal matter on special leave when a violation of fundamental principles of justice or a grave and substantial miscarriage of justice has occurred, but not merely because of an error that caused no such injustice.

**Rule** (35.2/0, sim 0.930): When may the Supreme Court, exercising its special leave jurisdiction under Article 136, interfere with factual findings of lower tribunals?
`IF special_leave_appeal and findings_challenged and (material_evidence_ignored_or_misread or finding_manifestly_unjust) and grave_injustice THEN supreme_court_may_interfere_with_factual_findings`

**Application**
```
IF special_leave_appeal and findings_challenged and (material_evidence_ignored_or_misread or finding_manifestly_unjust) and grave_injustice
  special_leave_appeal = True
  findings_challenged = True
  material_evidence_ignored_or_misread = unknown
  finding_manifestly_unjust = True
  grave_injustice = True
=> condition True; THEN supreme_court_may_interfere_with_factual_findings
```
**Conclusion:** supreme_court_may_interfere_with_factual_findings
Would change if: special_leave_appeal; findings_challenged; grave_injustice

**Rule** (35.2/1, sim 0.915): When does the Supreme Court of India, exercising its discretionary jurisdiction under Article 136, intervene in a criminal appeal by special leave to disturb concurrent factual findings of a lower court?
`IF special_leave_criminal_appeal and concurrent_factual_findings and not (legal_error or procedural_error or violation_of_natural_justice or material_error_of_record or misreading_material_evidence or disregard_of_vital_inconsistencies or wrong_legal_inference or conclusion_unsupported_by_evidence or finding_shocks_conscience or substantial_and_grave_injustice) THEN supreme_court_finds_findings_undisturbed`

**Application**
```
IF special_leave_criminal_appeal and concurrent_factual_findings and not (legal_error or procedural_error or violation_of_natural_justice or material_error_of_record or misreading_material_evidence or disregard_of_vital_inconsistencies or wrong_legal_inference or conclusion_unsupported_by_evidence or finding_shocks_conscience or substantial_and_grave_injustice)
  special_leave_criminal_appeal = True
  concurrent_factual_findings = unknown
  legal_error = unknown
  procedural_error = unknown
  violation_of_natural_justice = unknown
  material_error_of_record = unknown
  misreading_material_evidence = unknown
  disregard_of_vital_inconsistencies = unknown
  wrong_legal_inference = unknown
  conclusion_unsupported_by_evidence = unknown
  finding_shocks_conscience = unknown
  substantial_and_grave_injustice = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (35.3, sim 0.912): May the Supreme Court, exercising its power under Article 136, interfere with lower‑court factual findings or interim orders when those findings/orders are perverse, grossly erroneous, or contrary to settled law, resulting in manifest injustice?
`IF appeal_under_article_136 and lower_court_decision_is_perverse_or_contrary_to_settled_law THEN supreme_court_may_interfere_with_decision`

**Application**
```
IF appeal_under_article_136 and lower_court_decision_is_perverse_or_contrary_to_settled_law
  appeal_under_article_136 = True
  lower_court_decision_is_perverse_or_contrary_to_settled_law = True
=> condition True; THEN supreme_court_may_interfere_with_decision
```
**Conclusion:** supreme_court_may_interfere_with_decision
Would change if: appeal_under_article_136; lower_court_decision_is_perverse_or_contrary_to_settled_law

**Court's actual conclusion:** The Court applied the established limits on interference in criminal cases and held that the failure to decide the vital possession issue justified its intervention.

---
### Issue
A competent court’s adjudication of the rights of a person in possession and the true owner satisfies due process, so the owner need not bring a further suit before relying on that adjudication.

**Rule** (M25, sim 0.888): When can a plaintiff obtain possession or an injunction based on (prior) possession without proving a documentary title, and what must the defendant show to defeat such a claim?
`IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and (defendant_fails_to_establish_better_title) and (claim_not_time_barred) THEN relief_in_possession_claim_granted`

**Application**
```
IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and defendant_fails_to_establish_better_title and claim_not_time_barred
  plaintiff_seeks_possession_or_injunction = True
  plaintiff_established_possession = unknown
  defendant_fails_to_establish_better_title = False
  claim_not_time_barred = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (159.0, sim 0.886): Does an order determining possession in a criminal magistrate proceeding or a non‑final administrative settlement preclude a competent civil court from independently adjudicating the parties' right to possession?
`IF (order_determines_possession and order_is_not_final_binding_on_title and order_issued_by_criminal_magistrate_or_admin_settlement) THEN civil_court_can_independently_adjudicate_possession`

**Application**
```
IF order_determines_possession and order_is_not_final_binding_on_title and order_issued_by_criminal_magistrate_or_admin_settlement
  order_determines_possession = unknown
  order_is_not_final_binding_on_title = True
  order_issued_by_criminal_magistrate_or_admin_settlement = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The order states which party is in actual possession of the property at a specific point in time.; The order was made by a criminal magistrate in summary proceedings under the Code of Criminal Procedure, or by an administrative settlement authority, and not by a civil court.

**Rule** (M30, sim 0.884): Does a final decision of a competent court on an issue that was directly and substantially in issue between the same parties (or their privies) preclude relitigation of that issue in a later proceeding?
`IF later_proceeding and same_parties_or_privies and issue_directly_and_substantially_in_issue_in_prior_proceeding and prior_decision_final_by_competent_court THEN prior_decision_bars_relitigation`

**Application**
```
IF later_proceeding and same_parties_or_privies and issue_directly_and_substantially_in_issue_in_prior_proceeding and prior_decision_final_by_competent_court
  later_proceeding = unknown
  same_parties_or_privies = unknown
  issue_directly_and_substantially_in_issue_in_prior_proceeding = True
  prior_decision_final_by_competent_court = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A subsequent suit, petition, or other proceeding seeks determination of the same legal issue that was earlier decided.; The parties in the later proceeding are the same as, or privies of, the parties in the earlier proceeding.; The earlier decision was rendered by a court or quasi‑judicial tribunal having jurisdiction over the matter and is final (no pending appeal or reversal).

**Court's actual conclusion:** The prior adjudication satisfied due process; the defendant was not required to bring a separate suit before the injunction claim could be dismissed.

---
### Issue
A court has inherent jurisdiction to address a decree obtained by fraud, and res judicata does not protect a judgment so obtained.

**Rule** (1042.0, sim 0.908): Can a court of record set aside or recall an earlier decision that has become final when that decision was procured by fraud?
`IF decision_procured_by_fraud and court_is_court_of_record THEN earlier_decision_may_be_set_aside_or_recalled`

**Application**
```
IF decision_procured_by_fraud and court_is_court_of_record
  decision_procured_by_fraud = unknown
  court_is_court_of_record = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The decision or order was obtained through fraudulent misrepresentation, concealment, or other dishonest means that materially misled the court.

**Rule** (11.0, sim 0.906): Can an executing court entertain an objection that a decree is a nullity for lack of inherent jurisdiction and refuse execution, and what evidentiary limits apply?
`IF execution_proceeding and decree_challenged_as_nullity and lack_of_inherent_jurisdiction_is_apparent_on_record THEN executing_court_may_refuse_execution_and_treat_decree_as_nullity`

**Application**
```
IF execution_proceeding and decree_challenged_as_nullity and lack_of_inherent_jurisdiction_is_apparent_on_record
  execution_proceeding = False
  decree_challenged_as_nullity = False
  lack_of_inherent_jurisdiction_is_apparent_on_record = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (11.8, sim 0.903): Does an order alleged to be invalid, void or a nullity continue to have legal effect until a competent court sets it aside or declares it invalid?
`IF order_alleged_invalid and order_has_not_been_set_aside THEN order_remains_effective_until_set_aside`

**Application**
```
IF order_alleged_invalid and order_has_not_been_set_aside
  order_alleged_invalid = True
  order_has_not_been_set_aside = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: order_has_not_been_set_aside

**Court's actual conclusion:** The court has inherent jurisdiction to address a decree obtained by fraud, including under Section 151 of the Code of Civil Procedure. If fraud on the court is established, res judicata does not apply; the High Court erred in shutting out the challenge on that basis, and its judgment was set aside for reconsideration.

---
### Issue
A High Court may revise a trial court order where an erroneous legal ruling on the availability of relief constitutes material irregularity in the exercise of jurisdiction.

**Rule** (0.6, sim 0.946): When may a higher court exercising supervisory, revisional or judicial‑review jurisdiction set aside or correct a decision of a lower court, tribunal or authority?
`IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction) THEN higher_court_may_set_aside_or_correct_decision`

**Application**
```
IF higher_court_review and (lower_authority_misapplied_law or lower_authority_ignored_relevant_jurisdictional_fact or lower_authority_exceeded_jurisdiction)
  higher_court_review = True
  lower_authority_misapplied_law = unknown
  lower_authority_ignored_relevant_jurisdictional_fact = unknown
  lower_authority_exceeded_jurisdiction = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The lower court, tribunal or authority applied an incorrect legal test, ignored a statutory requirement, or based its conclusion on a legal premise that is wrong.; The lower authority failed to consider a fact that is essential to determine whether it has jurisdiction to decide the matter.; The lower authority acted beyond the scope of power granted to it by statute, rule or constitutional provision.

**Rule** (5.10, sim 0.928): When may a higher court set aside or reverse an acquittal – on appeal or in a private revision – and what conditions must be satisfied?
`IF (appeal_against_acquittal and appellate_court_reappraised_evidence and appellate_court_addressed_acquittal_reasons) or (private_revision_against_acquittal and manifest_illegality_or_gross_miscarriage_or_glaring_defect) THEN set_aside_acquittal_is_permissible`

**Application**
```
IF (appeal_against_acquittal and appellate_court_reappraised_evidence and appellate_court_addressed_acquittal_reasons) or (private_revision_against_acquittal and manifest_illegality_or_gross_miscarriage_or_glaring_defect)
  appeal_against_acquittal = False
  appellate_court_reappraised_evidence = unknown
  appellate_court_addressed_acquittal_reasons = False
  private_revision_against_acquittal = False
  manifest_illegality_or_gross_miscarriage_or_glaring_defect = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: private_revision_against_acquittal + manifest_illegality_or_gross_miscarriage_or_glaring_defect

**Rule** (51.0, sim 0.904): Can a statutory revisional court under rent‑control legislation examine and correct factual findings of the lower authority, or is its power limited to jurisdictional errors?
`IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order THEN revisional_court_may_examine_and_correct_factual_finding`

**Application**
```
IF rent_control_revision and statutory_revision_authorizes_examination_of_legality_or_propriety and factual_finding_is_material_to_order
  rent_control_revision = unknown
  statutory_revision_authorizes_examination_of_legality_or_propriety = unknown
  factual_finding_is_material_to_order = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The High Court was competent to interfere in revision because the trial court’s legal error amounted to material irregularity or illegality in the exercise of its jurisdiction.

---
### Issue
A valuation by a third person is an admission under section 20 only where a party clearly refers the matter to that person for information or an opinion.

**Rule** (467.0, sim 0.867): Is a statement made by a party in a prior proceeding admissible as evidence against that same party in a later suit?
`IF prior_proceeding_admission_by_party THEN admission_admissible_against_maker`

**Application**
```
IF prior_proceeding_admission_by_party
  prior_proceeding_admission_by_party = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: prior_proceeding_admission_by_party

**Rule** (505.0, sim 0.855): Can a court accept one part of a statement or admission while rejecting another part when the parts are separable and the accepted part is supported by evidence?
`IF (criminal_trial or civil_proceeding) and statement_has_separable_parts and part_relied_on_supported_by_evidence THEN court_may_accept_part_and_reject_other_parts`

**Application**
```
IF (criminal_trial or civil_proceeding) and statement_has_separable_parts and part_relied_on_supported_by_evidence
  criminal_trial = False
  civil_proceeding = True
  statement_has_separable_parts = unknown
  part_relied_on_supported_by_evidence = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (230.0, sim 0.853): Is a party's prior admission, if duly proved, admissible as substantive evidence against that party even when the party does not testify, is not confronted with the admission, or the admission was not adverse to the party's interest at the time it was made?
`IF admission_duly_proved and admission_made_by_party and party_is_maker_of_admission THEN admission_admissible_as_substantive_evidence`

**Application**
```
IF admission_duly_proved and admission_made_by_party and party_is_maker_of_admission
  admission_duly_proved = unknown
  admission_made_by_party = False
  party_is_maker_of_admission = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The assessor's valuation was not an admission under section 20 on which the damages claim could be decreed.

---
### Issue
A municipal committee may exercise its power to control encroachments and sales on public streets without first making bye-laws governing the conditions and periods for permission.

**Rule** (2.2, sim 0.858): Does the omission of details that are not expressly mandated by the Land Acquisition statutes (such as the executing instrumentality, a development scheme, land type, urgency statement, individual notice, or prescribed form) invalidate a land acquisition notification or proceeding when the statutory minimum notice requirements are satisfied?
`IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute THEN proceeding_valid_despite_omission`

**Application**
```
IF land_acquisition_proceeding and statutory_minimum_notice_given and omitted_detail_not_required_by_statute
  land_acquisition_proceeding = unknown
  statutory_minimum_notice_given = unknown
  omitted_detail_not_required_by_statute = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding that seeks to acquire land under any provision of the Land Acquisition Act, a state urban‑improvement law, a housing‑board law, or a similar statutory scheme.; The authority has published the acquisition notice in the Official Gazette (or equivalent official publication) and has displayed public notice of the substance of the acquisition at a convenient place in the locality, as required by Section 4(1) of the Land Acquisition Act or the equivalent provision in the applicable statute.; Any of the following particulars is omitted from the notice or from the proceeding, and the relevant statute does not expressly make that particularity mandatory: (a) the instrumentality (government department or company) that will execute the public purpose; (b) a detailed development or use scheme prepared before the notice; (c) a description of whether the land is arable, waste or non‑arable; (d) an explicit statement of the existence or nature of urgency; (e) individual personal notice to each interested person when a public notice suffices; (f) compliance with a prescribed form (e.g., Form 15 award, contract format) when the substantive requirements of the award or agreement are met.

**Rule** (634.0, sim 0.853): Is a prior attempt to purchase land by private agreement required before a municipality can seek compulsory acquisition for a public purpose?
`IF municipality_seeks_compulsory_acquisition and not prior_private_purchase_attempt_made THEN compulsory_acquisition_allowed_without_prior_private_purchase`

**Application**
```
IF municipality_seeks_compulsory_acquisition and not prior_private_purchase_attempt_made
  municipality_seeks_compulsory_acquisition = unknown
  prior_private_purchase_attempt_made = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The municipality has applied for or initiated compulsory acquisition of land for a municipal public purpose.; The municipality has made an attempt to acquire the land through a private agreement or purchase before initiating compulsory acquisition.

**Rule** (3.8, sim 0.847): Does a special eviction provision that contains an overriding (non‑obstante) clause displace a prior‑permission requirement imposed by another statute covering the same premises?
`IF eviction_proceeding_uses_special_provision_with_override_clause and other_law_requires_prior_permission and statutes_are_inconsistent_on_same_premises THEN prior_permission_not_required`

**Application**
```
IF eviction_proceeding_uses_special_provision_with_override_clause and other_law_requires_prior_permission and statutes_are_inconsistent_on_same_premises
  eviction_proceeding_uses_special_provision_with_override_clause = unknown
  other_law_requires_prior_permission = unknown
  statutes_are_inconsistent_on_same_premises = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The eviction suit is instituted under a statutory provision that expressly contains a non‑obstante or overriding clause giving that provision precedence over other laws.; Another statute that applies to the same premises imposes a requirement to obtain prior permission from a competent authority before commencing eviction proceedings.; The two statutes (the special provision and the other law) both govern the same premises and their requirements conflict with each other.

**Court's actual conclusion:** The absence of bye-laws did not prevent the committee from acting under its general power to grant or withdraw permission for use of public streets.

---
### Issue
A finding of fact in a first appeal may be reversed in second appeal when it rests on speculation rather than evidence in the record.

**Rule** (0.14, sim 0.899): When may a higher court set aside a lower court's factual finding?
`IF higher_court_reverses_finding and lower_court_factual_finding and (not higher_court_conducts_detailed_evidence_assessment or not higher_court_provides_cogent_reasons) and not substantial_question_of_law_present and not perverse_or_unsupported_finding_shown THEN reversal_is_unsustainable`

**Application**
```
IF higher_court_reverses_finding and lower_court_factual_finding and (not higher_court_conducts_detailed_evidence_assessment or not higher_court_provides_cogent_reasons) and not substantial_question_of_law_present and not perverse_or_unsupported_finding_shown
  higher_court_reverses_finding = True
  lower_court_factual_finding = True
  higher_court_conducts_detailed_evidence_assessment = True
  higher_court_provides_cogent_reasons = True
  substantial_question_of_law_present = unknown
  perverse_or_unsupported_finding_shown = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Rule** (5.0, sim 0.899): Does a first appellate court that fails to independently assess the evidence, address the material issues/points for determination, and give reasoned findings render its judgment unsustainable?
`IF first_appeal and appellate_court_fails_to_address_issues_or_evidence_or_give_reasons THEN appellate_judgment_unsustainable`

**Application**
```
IF first_appeal and appellate_court_fails_to_address_issues_or_evidence_or_give_reasons
  first_appeal = True
  appellate_court_fails_to_address_issues_or_evidence_or_give_reasons = True
=> condition True; THEN appellate_judgment_unsustainable
```
**Conclusion:** appellate_judgment_unsustainable
Would change if: first_appeal; appellate_court_fails_to_address_issues_or_evidence_or_give_reasons

**Rule** (M0, sim 0.899): Can a High Court exercising second‑appellate or statutory revisional jurisdiction overturn concurrent factual findings of lower courts when those findings are supported by the record, not perverse, and no substantial question of law is raised?
`IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law THEN high_court_may_not_interfere_with_concurrent_findings`

**Application**
```
IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law
  second_appeal = unknown
  revisional_jurisdiction = unknown
  concurrent_factual_findings = False
  findings_supported_by_evidence = False
  findings_not_perverse = False
  no_substantial_question_of_law = unknown
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply

**Court's actual conclusion:** The High Court was justified in reversing the first appellate court’s finding because it was legally vitiated by reliance on surmises and conjectures rather than supporting evidence.

---
### Issue
Account-book entries should be rejected as unreliable when no witness supports their correctness and relevant corroborating material is withheld.

**Rule** (9.0, sim 0.889): Can a criminal conviction be sustained when the prosecution's case rests on witness testimony that is unreliable, uncorroborated, or materially contradicted and no independent evidence corroborates the material particulars of that testimony?
`IF conviction_relies_on_witness_testimony and witness_testimony_unreliable and not independent_corrobation_exists THEN conviction_unsustainable`

**Application**
```
IF conviction_relies_on_witness_testimony and witness_testimony_unreliable and not independent_corrobation_exists
  conviction_relies_on_witness_testimony = unknown
  witness_testimony_unreliable = True
  independent_corrobation_exists = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The prosecution's case for the conviction is based primarily or solely on the oral or written testimony of one or more witnesses (e.g., accomplice, eyewitness, dying declaration, child, interested or partisan witness) rather than on independent forensic, documentary or other reliable evidence.

**Rule** (M8, sim 0.871): When does the prosecution’s evidence fail to establish an accused’s participation in a criminal offence beyond reasonable doubt, requiring the court to give the benefit of doubt and set aside the conviction or uphold an acquittal?
`IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation THEN benefit_of_doubt_applies_and_conviction_set_aside_or_acquittal_upheld`

**Application**
```
IF criminal_proceeding and evidence_unreliable_and_insufficient_to_establish_participation
  criminal_proceeding = unknown
  evidence_unreliable_and_insufficient_to_establish_participation = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The matter before the court is a criminal case involving an alleged offence such as assault, murder, conspiracy or related offences.

**Rule** (9.10, sim 0.864): When does reliance on eyewitness testimony render a criminal conviction unsafe, entitling the accused to the benefit of doubt?
`IF criminal_prosecution and eyewitness_testimony_relied_upon and (material_contradictions_in_testimony or conflict_with_medical_evidence or witness_lacked_opportunity_to_observe or witness_coached_or_inconsistent) THEN testimony_is_unsafe_and_benefit_of_doubt_applies`

**Application**
```
IF criminal_prosecution and eyewitness_testimony_relied_upon and (material_contradictions_in_testimony or conflict_with_medical_evidence or witness_lacked_opportunity_to_observe or witness_coached_or_inconsistent)
  criminal_prosecution = unknown
  eyewitness_testimony_relied_upon = unknown
  material_contradictions_in_testimony = unknown
  conflict_with_medical_evidence = unknown
  witness_lacked_opportunity_to_observe = unknown
  witness_coached_or_inconsistent = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The case involves a prosecution for a criminal offence.; The prosecution's case depends principally on the testimony of one or more eyewitnesses.

**Court's actual conclusion:** The account books were not reliable and were rejected.

---
### Issue
The historical disparity in bargaining power did not make the water-sharing agreements unconscionable and void.

**Rule** (10.6, sim 0.862): Does the omission of solatium, interest, rehabilitation or other ancillary compensation components in a statutory acquisition or related scheme, when the scheme provides its own compensation framework, render the scheme unconstitutional under Articles 14, 31 or related provisions?
`IF (statutory_compensation_scheme and omission_of_ancillary_compensation and scheme_is_self_contained_and_rational) THEN omission_not_unconstitutional`

**Application**
```
IF statutory_compensation_scheme and omission_of_ancillary_compensation and scheme_is_self_contained_and_rational
  statutory_compensation_scheme = unknown
  omission_of_ancillary_compensation = unknown
  scheme_is_self_contained_and_rational = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The acquisition, town‑planning, rehabilitation or related scheme is created by a specific statute that prescribes a compensation mechanism.; The statute‑based scheme does not provide solatium, interest, rehabilitation or other ancillary benefits that are available under a different acquisition law such as the Land Acquisition Act.; The scheme contains its own principles for valuation, vesting or redetermination, and the classification or valuation criteria are intelligible, relevant to the scheme’s purpose and have a reasonable nexus to that purpose.

**Rule** (2.3, sim 0.858): Does a land acquisition that has been lawfully made for a public purpose remain valid despite subsequent changes, transfers, releases, or procedural omissions, absent evidence of mala fides or a colourable private purpose?
`IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object THEN acquisition_remains_valid`

**Application**
```
IF acquisition_lawfully_made_for_public_purpose and no_specific_mala_fides_evidence and no_collateral_private_object
  acquisition_lawfully_made_for_public_purpose = unknown
  no_specific_mala_fides_evidence = unknown
  no_collateral_private_object = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The land was acquired under the applicable statutory procedure and the acquiring authority declared that the acquisition was for a public purpose.; The challenger has not produced factual material showing that the acquiring authority acted with an improper motive or for a private benefit.; There is no material evidence that the acquisition was a colourable exercise of power intended to achieve a private or non‑public objective.

**Rule** (M17, sim 0.852): Does a constitutional challenge to a law relating to land acquisition, agrarian reform or estate acquisition fail when the law is saved from challenge by a constitutional provision (e.g., Article 31A, Article 31B, Article 31(5)(a) or a pre‑constitutional saving) and, where required, has obtained the President’s assent?
`IF (constitutional_challenge_to_land_acquisition_or_reform_law) and (law_is_saved_by_constitutional_provision) THEN challenge_fails`

**Application**
```
IF constitutional_challenge_to_land_acquisition_or_reform_law and law_is_saved_by_constitutional_provision
  constitutional_challenge_to_land_acquisition_or_reform_law = unknown
  law_is_saved_by_constitutional_provision = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A party seeks to invalidate a statute or amendment that deals with acquisition, compulsory acquisition, requisition, redistribution or vesting of land/estate interests on the ground of violation of fundamental rights such as property, equality, or the adequacy of compensation.; The statute or amendment is protected from such challenge by any of the following: (a) Article 31A (including the requirement of presidential assent for State laws); (b) Article 31B because it is included in the Ninth Schedule; (c) Article 31(5)(a) which saves pre‑constitutional acquisition laws; or (d) a similar constitutional saving provision expressly preserving the law.

**Court's actual conclusion:** The agreements were not void for unconscionability.

---
### Issue
A decree for specific performance that is affirmed on appeal merges into the appellate decree, which is the operative decree for execution.

**Rule** (739.0, sim 0.914): Does a trial court decree or judgment merge into the appellate decree or judgment when the entire or any part of it is appealed and the appellate court decides the appeal on its merits?
`IF appeal_from_trial_order and appellate_court_decided_on_merits THEN trial_order_merges_into_appellate_order`

**Application**
```
IF appeal_from_trial_order and appellate_court_decided_on_merits
  appeal_from_trial_order = True
  appellate_court_decided_on_merits = True
=> condition True; THEN trial_order_merges_into_appellate_order
```
**Conclusion:** trial_order_merges_into_appellate_order
Would change if: appeal_from_trial_order; appellate_court_decided_on_merits

**Rule** (8.14, sim 0.898): When does the limitation period for executing a decree start if an appellate decree supersedes the lower‑court decree?
`IF execution_application and appellate_decree_supersedes_lower_decree THEN limitation_runs_from_appellate_decree`

**Application**
```
IF execution_application and appellate_decree_supersedes_lower_decree
  execution_application = True
  appellate_decree_supersedes_lower_decree = True
=> condition True; THEN limitation_runs_from_appellate_decree
```
**Conclusion:** limitation_runs_from_appellate_decree
Would change if: execution_application; appellate_decree_supersedes_lower_decree

**Rule** (20.1, sim 0.873): Does a consolidation notification covering land cause a pending civil proceeding that seeks determination of rights or interests in that land to abate?
`IF consolidation_notification_covers_land and pending_civil_proceeding_concerning_land_rights and proceeding_requires_adjudication_of_rights THEN proceeding_abates`

**Application**
```
IF consolidation_notification_covers_land and pending_civil_proceeding_concerning_land_rights and proceeding_requires_adjudication_of_rights
  consolidation_notification_covers_land = unknown
  pending_civil_proceeding_concerning_land_rights = unknown
  proceeding_requires_adjudication_of_rights = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A government notification under the relevant Consolidation of Holdings Act has been issued that includes the land that is the subject of the proceeding.; A civil suit, appeal, execution application, ceiling determination, or any other court/authority proceeding is pending and its purpose is to determine or enforce rights or interests in the notified land.; The outcome of the proceeding depends on a determination of the parties' rights or interests in the land, and such determination could be made by the consolidation authority under the Act.

**Court's actual conclusion:** The trial court’s decree merged into the appellate decree, and the decree-holder’s right to execute the appellate decree could not be defeated on the ground that the trial court’s payment period had elapsed.

---
### Issue
Compensation for acquired land held under a continuing long-term tenancy may be apportioned between tenant and landlord by considering the duration and nature of the tenancy rights and the tenant’s improvements.

**Rule** (4.2, sim 0.894): When a land acquisition involves multiple parcels, may the compensation rates differ for parcels that differ in material characteristics such as location, quality, category or development potential?
`IF land_acquisition_compensation_appeal and lands_share_acquisition and lands_have_material_differences and evidence_supports_differences THEN different_compensation_rates_may_be_set`

**Application**
```
IF land_acquisition_compensation_appeal and lands_share_acquisition and lands_have_material_differences and evidence_supports_differences
  land_acquisition_compensation_appeal = True
  lands_share_acquisition = True
  lands_have_material_differences = unknown
  evidence_supports_differences = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The parcels differ in at least one of the following material respects: physical location (e.g., proximity to road or highway), soil quality, existing use, category (agricultural vs. cultivated vs. waste), or development potential.; The record contains reliable evidence (e.g., sale deeds, expert reports, belt classifications, comparable awards) that demonstrates the existence of the material differences identified.

**Rule** (3.1, sim 0.879): When a landlord seeks eviction on the ground of a bona‑fide need, how must the court assess comparative hardship and what outcome follows if the landlord’s hardship outweighs the tenant’s?
`IF eviction_proceeding and landlord_bona_fide_need_established and landlord_hardship_exceeds_tenant_hardship THEN eviction_order_can_be_granted`

**Application**
```
IF eviction_proceeding and landlord_bona_fide_need_established and landlord_hardship_exceeds_tenant_hardship
  eviction_proceeding = unknown
  landlord_bona_fide_need_established = unknown
  landlord_hardship_exceeds_tenant_hardship = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: A proceeding is pending under a rent‑control or lease‑rent law seeking to evict the tenant.; The landlord has proved, on the facts, a genuine and reasonable requirement for possession of the premises (e.g., for personal occupation, business use, or additional accommodation).; On the evidence, the hardship that would be suffered by the landlord if possession is refused is greater than any hardship that the tenant would suffer if evicted, taking into account factors such as availability of alternative premises for either party, the nature and extent of each party’s business or residential needs, and any other relevant circumstances.

**Rule** (14.5, sim 0.878): Does a person who continues in possession of land after a lease term (or without a formal allotment) retain statutory tenant protection against eviction unless the landlord follows the prescribed eviction procedure?
`IF (tenant_status and (possession_continues_after_lease_expiry or holding_over_with_consent or lease_without_allotment_order or tenant_at_will)) and proper_eviction_process_not_followed THEN tenant_protected_from_eviction`

**Application**
```
IF (tenant_status and (possession_continues_after_lease_expiry or holding_over_with_consent or lease_without_allotment_order or tenant_at_will)) and proper_eviction_process_not_followed
  tenant_status = True
  possession_continues_after_lease_expiry = False
  holding_over_with_consent = False
  lease_without_allotment_order = unknown
  tenant_at_will = False
  proper_eviction_process_not_followed = True
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The lease creating the tenancy was executed without the statutory allotment order required by the relevant rent‑control or tenancy Act.

**Court's actual conclusion:** The Court held that an apportionment of 60% to the tenant and 40% to the landlord was reasonable and directed payment on that basis.

---
### Issue
A court may not reexamine the genuineness of the stated need for land after a public-purpose declaration unless the government's action is fraudulent.

**Rule** (104.0, sim 0.914): Is a statutory declaration under Section 6(3) of the Land Acquisition Act, 1894 that land is needed for a public purpose conclusive and therefore not open to merits review, except when the declaration is shown to be a colourable or mala‑fide exercise of power?
`IF (land_acquisition_challenge and public_purpose_declaration_made and not (colourable_exercise_shown or mala_fides_established)) THEN public_purpose_declaration_is_conclusive_and_not_open_to_merits_review`

**Application**
```
IF land_acquisition_challenge and public_purpose_declaration_made and not (colourable_exercise_shown or mala_fides_established)
  land_acquisition_challenge = True
  public_purpose_declaration_made = True
  colourable_exercise_shown = unknown
  mala_fides_established = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The challenger has produced evidence that the declaration was a colourable exercise of power, i.e., a pretext for a private purpose or an abuse of the acquisition power.

**Rule** (M0, sim 0.893): Can a High Court exercising second‑appellate or statutory revisional jurisdiction overturn concurrent factual findings of lower courts when those findings are supported by the record, not perverse, and no substantial question of law is raised?
`IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law THEN high_court_may_not_interfere_with_concurrent_findings`

**Application**
```
IF (second_appeal or revisional_jurisdiction) and concurrent_factual_findings and findings_supported_by_evidence and findings_not_perverse and no_substantial_question_of_law
  second_appeal = unknown
  revisional_jurisdiction = unknown
  concurrent_factual_findings = unknown
  findings_supported_by_evidence = unknown
  findings_not_perverse = unknown
  no_substantial_question_of_law = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The trial court and the first appellate court (or equivalent lower authority) have arrived at the same factual conclusions.; The concurrent factual findings are backed by material evidence in the record and are not based on speculation or lack of proof.; The findings are not perverse; i.e., they are not contrary to logic, the evidence, or established law.; No substantial question of law, as defined by Section 100 CPC, is raised that warrants the High Court’s intervention.

**Rule** (803.0, sim 0.891): Does a civil court have jurisdiction to entertain a suit that seeks to set aside or modify a decision made under the Inams (Abolition and Conversion into Ryotwari) Act, absent fraud, misrepresentation, or collusion?
`IF civil_suit_seeks_to_set_aside_or_modify_statutory_decision and decision_made_under_inam_abolition_legislation and not fraud_misrepresentation_or_collusion_obtained_decision THEN civil_court_jurisdiction_excluded`

**Application**
```
IF civil_suit_seeks_to_set_aside_or_modify_statutory_decision and decision_made_under_inam_abolition_legislation and not fraud_misrepresentation_or_collusion_obtained_decision
  civil_suit_seeks_to_set_aside_or_modify_statutory_decision = unknown
  decision_made_under_inam_abolition_legislation = unknown
  fraud_misrepresentation_or_collusion_obtained_decision = False
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The civil suit is filed for the purpose of nullifying, overturning, or altering a decision that was rendered under a specific statutory scheme.; The decision that is the subject of the suit was issued pursuant to the Andhra Pradesh (Andhra Area) Inams (Abolition and Conversion into Ryotwari) Act, 1956 (or a similar inam‑abolition statute).

**Court's actual conclusion:** The Court could not examine whether the need was genuine because no fraud was shown.

---
### Issue
A claimant relying on a registered sale deed and evidence of means to purchase property establishes ownership against an attachment for a spouse’s debt when the attaching creditor neither clearly pleads nor proves that the spouse was the real purchaser.

**Rule** (M25, sim 0.894): When can a plaintiff obtain possession or an injunction based on (prior) possession without proving a documentary title, and what must the defendant show to defeat such a claim?
`IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and (defendant_fails_to_establish_better_title) and (claim_not_time_barred) THEN relief_in_possession_claim_granted`

**Application**
```
IF (plaintiff_seeks_possession_or_injunction and plaintiff_established_possession) and defendant_fails_to_establish_better_title and claim_not_time_barred
  plaintiff_seeks_possession_or_injunction = True
  plaintiff_established_possession = unknown
  defendant_fails_to_establish_better_title = True
  claim_not_time_barred = unknown
=> condition unresolved; conclusion conditional on unknown facts
```
**Conclusion:** conditional
Unresolved: The plaintiff has proved, on the facts, that he is in actual, settled or prior possession of the disputed property.; The plaintiff’s claim is within the limitation period applicable to a possession suit or injunction (e.g., the 12‑year period under the Limitation Act for prior‑possession suits).

**Rule** (M15, sim 0.892): In a civil suit seeking possession, title, or declaratory relief, does the claimant bear the burden of proving their own title/possession even if the opponent fails to prove a competing claim?
`IF civil_suit_for_possession_or_title and claimant_seeks_relief and not claimant_proves_own_title_or_possession THEN relief_denied_even_if_opponent_fails_to_prove_title`

**Application**
```
IF civil_suit_for_possession_or_title and claimant_seeks_relief and not claimant_proves_own_title_or_possession
  civil_suit_for_possession_or_title = True
  claimant_seeks_relief = True
  claimant_proves_own_title_or_possession = True
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: claimant_proves_own_title_or_possession

**Rule** (372.0, sim 0.886): Does the fact that a husband provides the purchase money for an immovable property registered in his wife's name automatically make the transaction a benami transaction or a gift of immovable property?
`IF (property_purchased_in_wife_name and husband_provided_purchase_money and benami_or_gift_dispute) and not compelling_evidence_of_nominal_ownership THEN transaction_not_presumed_benami_or_gift`

**Application**
```
IF (property_purchased_in_wife_name and husband_provided_purchase_money and benami_or_gift_dispute) and not compelling_evidence_of_nominal_ownership
  property_purchased_in_wife_name = True
  husband_provided_purchase_money = False
  benami_or_gift_dispute = False
  compelling_evidence_of_nominal_ownership = False
=> condition False; rule does not fire
```
**Conclusion:** rule does not apply
Would change if: husband_provided_purchase_money + benami_or_gift_dispute

**Court's actual conclusion:** The claimant’s ownership was established and the attachment could not stand; the appeal was allowed, the High Court’s judgment was set aside, and the suit was decreed.
