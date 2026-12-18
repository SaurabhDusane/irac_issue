% Certified minimal matcher library (addons.py minimize)
matches_irac(Case, IRAC, p31_exception4_sudden_fight_applied) :-
    death_caused_in_fight_with_deceased_found(Case, IRAC, Accused, Deceased, Incident),
    sudden_fight_upon_sudden_quarrel_found(Case, IRAC, Incident),
    heat_of_passion_found(Case, IRAC, Accused, Incident),
    no_premeditation_found(Case, IRAC, Accused, Incident),
    no_undue_advantage_found(Case, IRAC, Accused, Incident),
    no_cruel_or_unusual_conduct_found(Case, IRAC, Accused, Incident).
matches_irac(Case, IRAC, p35_mortgagee_lease_not_binding_after_redemption) :-
    tenancy_created_by_mortgagee_in_possession(Case, IRAC, Mortgagee, Mortgagor_or_Owner, Occupant_Tenant, Premises, Mortgage, Lease).
matches_irac(Case, IRAC, p39_hc_coordinate_bench_disagreement_must_refer) :-
    earlier_decision_by_high_court_bench(Case, IRAC, EarlierDecision, EarlierBench, HighCourt),
    earlier_decision_decides_legal_point(Case, IRAC, EarlierDecision, LegalPoint),
    later_bench_same_court_equal_or_lesser_strength(Case, IRAC, LaterBench, EarlierBench, HighCourt),
    later_bench_decides_same_legal_point(Case, IRAC, LaterBench, LegalPoint),
    later_bench_treated_earlier_inapplicable_on_non_distinguishing_ground(Case, IRAC, LaterBench, EarlierDecision).
matches_irac(Case, IRAC, p39_hc_coordinate_bench_disagreement_must_refer) :-
    earlier_decision_by_high_court_bench(Case, IRAC, EarlierDecision, EarlierBench, HighCourt),
    earlier_decision_decides_legal_point(Case, IRAC, EarlierDecision, LegalPoint),
    later_bench_same_court_equal_or_lesser_strength(Case, IRAC, LaterBench, EarlierBench, HighCourt),
    later_bench_decides_same_legal_point(Case, IRAC, LaterBench, LegalPoint),
    later_bench_took_contrary_view_and_acted_on_it(Case, IRAC, LaterBench, EarlierDecision, LegalPoint).
matches_irac(Case, IRAC, p39_hc_coordinate_bench_disagreement_must_refer) :-
    earlier_decision_by_high_court_bench(Case, IRAC, EarlierDecision, EarlierBench, HighCourt),
    earlier_decision_decides_legal_point(Case, IRAC, EarlierDecision, LegalPoint),
    later_bench_same_court_equal_or_lesser_strength(Case, IRAC, LaterBench, EarlierBench, HighCourt),
    later_bench_decides_same_legal_point(Case, IRAC, LaterBench, LegalPoint),
    later_bench_declined_to_follow_contrary_interpretation(Case, IRAC, LaterBench, EarlierDecision, LegalPoint).
matches_irac(Case, IRAC, p39_hc_coordinate_bench_disagreement_must_refer) :-
    earlier_decision_by_high_court_bench(Case, IRAC, EarlierDecision, EarlierBench, HighCourt),
    earlier_decision_decides_legal_point(Case, IRAC, EarlierDecision, LegalPoint),
    later_bench_same_court_equal_or_lesser_strength(Case, IRAC, LaterBench, EarlierBench, HighCourt),
    later_bench_decides_same_legal_point(Case, IRAC, LaterBench, LegalPoint),
    later_bench_rejected_earlier_as_wrong_unable_to_distinguish(Case, IRAC, LaterBench, EarlierDecision).
matches_irac(Case, IRAC, p39_hc_single_judge_vs_same_court_precedent_must_follow_or_refer) :-
    applicable_earlier_decision_of_same_or_superior_court_found(Case, IRAC, SingleJudge, EarlierDecision, LegalPoint),
    judge_relied_on_evidence_act_or_oath_to_disregard_precedent(Case, IRAC, SingleJudge, EarlierDecision),
    no_referral_to_larger_bench_found(Case, IRAC, SingleJudge, EarlierDecision, LegalPoint),
    no_larger_bench_contrary_ruling_found(Case, IRAC, EarlierDecision, LegalPoint).
matches_irac(Case, IRAC, p39_hc_single_judge_vs_same_court_precedent_must_follow_or_refer) :-
    applicable_earlier_decision_of_same_or_superior_court_found(Case, IRAC, SingleJudge, EarlierDecision, LegalPoint),
    judge_decided_contrary_to_or_declined_to_follow_earlier_decision(Case, IRAC, SingleJudge, EarlierDecision),
    no_referral_to_larger_bench_found(Case, IRAC, SingleJudge, EarlierDecision, LegalPoint),
    no_larger_bench_contrary_ruling_found(Case, IRAC, EarlierDecision, LegalPoint).
matches_irac(Case, IRAC, p39_hc_single_judge_vs_same_court_precedent_must_follow_or_refer) :-
    applicable_earlier_decision_of_same_or_superior_court_found(Case, IRAC, SingleJudge, EarlierDecision, LegalPoint),
    judge_reconsidered_earlier_decision_alone(Case, IRAC, SingleJudge, EarlierDecision),
    earlier_decision_not_overruled_by_supreme_court_found(Case, IRAC, EarlierDecision),
    no_referral_to_larger_bench_found(Case, IRAC, SingleJudge, EarlierDecision, LegalPoint),
    no_larger_bench_contrary_ruling_found(Case, IRAC, EarlierDecision, LegalPoint).
matches_irac(Case, IRAC, p39_conflicting_precedents_refer_to_larger_bench_not_choose) :-
    conflicting_decisions_on_legal_point(Case, IRAC, DecidingBench, EarlierDecisionA, EarlierDecisionB, LegalPoint),
    conflict_requires_resolution_before_decision(Case, IRAC, DecidingBench, EarlierDecisionA, EarlierDecisionB, LegalPoint),
    decisions_of_different_bench_strengths(Case, IRAC, DecidingBench, EarlierDecisionA, EarlierDecisionB).
matches_irac(Case, IRAC, p39_conflicting_precedents_refer_to_larger_bench_not_choose) :-
    conflicting_decisions_on_legal_point(Case, IRAC, DecidingBench, EarlierDecisionA, EarlierDecisionB, LegalPoint),
    conflict_requires_resolution_before_decision(Case, IRAC, DecidingBench, EarlierDecisionA, EarlierDecisionB, LegalPoint),
    decisions_of_coordinate_division_benches(Case, IRAC, DecidingBench, EarlierDecisionA, EarlierDecisionB).
matches_irac(Case, IRAC, p39_conflicting_precedents_refer_to_larger_bench_not_choose) :-
    conflicting_decisions_on_legal_point(Case, IRAC, DecidingBench, EarlierDecisionA, EarlierDecisionB, LegalPoint),
    conflict_requires_resolution_before_decision(Case, IRAC, DecidingBench, EarlierDecisionA, EarlierDecisionB, LegalPoint),
    conflict_only_prima_facie(Case, IRAC, DecidingBench, EarlierDecisionA, EarlierDecisionB, LegalPoint).
matches_irac(Case, IRAC, p43_union_mining_field_ousts_subordinate_power) :-
    central_mining_statute_declares_union_control_over_field(Case, IRAC, CentralStatute, DeclarationOfUnionControl, Field),
    subordinate_body_exercises_power_over_matter_by_measure(Case, IRAC, SubordinateBody, Measure, Matter),
    court_characterises_matter_as_within_occupied_field(Case, IRAC, Matter, Field, CentralStatute),
    matter_is_grant_or_regulation_of_mining_leases(Case, IRAC, Matter),
    no_central_delegation_of_matter_to_state_found(Case, IRAC, CentralStatute, Matter).
matches_irac(Case, IRAC, p43_union_mining_field_ousts_subordinate_power) :-
    central_mining_statute_declares_union_control_over_field(Case, IRAC, CentralStatute, DeclarationOfUnionControl, Field),
    subordinate_body_exercises_power_over_matter_by_measure(Case, IRAC, SubordinateBody, Measure, Matter),
    court_characterises_matter_as_within_occupied_field(Case, IRAC, Matter, Field, CentralStatute),
    matter_is_disposal_of_mine_waste(Case, IRAC, Matter),
    no_central_delegation_of_matter_to_state_found(Case, IRAC, CentralStatute, Matter).
matches_irac(Case, IRAC, p43_union_mining_field_ousts_subordinate_power) :-
    central_mining_statute_declares_union_control_over_field(Case, IRAC, CentralStatute, DeclarationOfUnionControl, Field),
    subordinate_body_exercises_power_over_matter_by_measure(Case, IRAC, SubordinateBody, Measure, Matter),
    court_characterises_matter_as_within_occupied_field(Case, IRAC, Matter, Field, CentralStatute),
    matter_is_levy_tied_to_mineral_development_or_royalty(Case, IRAC, Matter),
    no_central_delegation_of_matter_to_state_found(Case, IRAC, CentralStatute, Matter).
matches_irac(Case, IRAC, p43_levy_subject_is_royalty_or_mineral_quantity_not_land) :-
    state_law_imposes_levy_on_mining_land_or_lessees(Case, IRAC, StateLaw, Levy),
    court_finds_levy_subject_is_royalty_or_mineral_quantity_not_land_unit(Case, IRAC, Levy, Subject),
    court_applies_direct_land_unit_rule_and_royalty_or_output_not_land_tax(Case, IRAC, Levy, Entry),
    levy_calculated_by_reference_to_royalty_or_dead_rent(Case, IRAC, Levy, Royalty).
matches_irac(Case, IRAC, p43_levy_subject_is_royalty_or_mineral_quantity_not_land) :-
    state_law_imposes_levy_on_mining_land_or_lessees(Case, IRAC, StateLaw, Levy),
    court_finds_levy_subject_is_royalty_or_mineral_quantity_not_land_unit(Case, IRAC, Levy, Subject),
    court_applies_direct_land_unit_rule_and_royalty_or_output_not_land_tax(Case, IRAC, Levy, Entry),
    levy_imposed_per_unit_mineral_raised_or_triggered_by_mining(Case, IRAC, Levy).
matches_irac(Case, IRAC, p44_concurrent_comparative_hardship_finding_not_disturbed) :-
    fact_finder_found_landlord_greater_hardship_if_eviction_refused(Case, IRAC, Landlord, Tenant, Premises, HardshipFinding, FindingAuthority),
    further_court_affirmed_or_concurred_in_hardship_finding(Case, IRAC, HardshipFinding, ConcurringCourt),
    reviewing_court_treats_hardship_finding_as_pure_question_of_fact(Case, IRAC, ReviewingCourt, HardshipFinding),
    reviewing_court_holds_hardship_finding_not_open_to_interference(Case, IRAC, ReviewingCourt, HardshipFinding),
    no_proper_basis_for_interference_with_hardship_finding_found(Case, IRAC, ReviewingCourt, HardshipFinding).
matches_irac(Case, IRAC, p44_hc_second_appeal_reversal_of_concurrent_findings_corrected) :-
    concurrent_finding_by_trial_and_first_appellate_court(Case, IRAC, TrialCourt, FirstAppellateCourt, Finding),
    finding_concerns_comparative_hardship(Case, IRAC, Finding),
    high_court_disturbed_finding_in_appeal(Case, IRAC, HighCourt, Finding, Appeal),
    appeal_is_second_appeal(Case, IRAC, Appeal),
    appeal_arises_from_rent_eviction_proceeding(Case, IRAC, Appeal),
    tenant_presented_no_evidence_of_unavailable_alternative_accommodation_found(Case, IRAC, Tenant, Finding).
matches_irac(Case, IRAC, p44_hc_second_appeal_reversal_of_concurrent_findings_corrected) :-
    concurrent_finding_by_trial_and_first_appellate_court(Case, IRAC, TrialCourt, FirstAppellateCourt, Finding),
    finding_concerns_comparative_hardship(Case, IRAC, Finding),
    high_court_disturbed_finding_in_appeal(Case, IRAC, HighCourt, Finding, Appeal),
    appeal_is_second_appeal(Case, IRAC, Appeal),
    appeal_arises_from_rent_eviction_proceeding(Case, IRAC, Appeal),
    finding_supported_by_inspection_or_commissioner_evidence(Case, IRAC, Finding).
matches_irac(Case, IRAC, p44_hc_second_appeal_reversal_of_concurrent_findings_corrected) :-
    concurrent_finding_by_trial_and_first_appellate_court(Case, IRAC, TrialCourt, FirstAppellateCourt, Finding),
    finding_concerns_bona_fide_need(Case, IRAC, Finding),
    high_court_disturbed_finding_in_appeal(Case, IRAC, HighCourt, Finding, Appeal),
    appeal_is_second_appeal(Case, IRAC, Appeal),
    appeal_arises_from_rent_eviction_proceeding(Case, IRAC, Appeal),
    tenant_presented_no_evidence_of_unavailable_alternative_accommodation_found(Case, IRAC, Tenant, Finding).
matches_irac(Case, IRAC, p44_hc_second_appeal_reversal_of_concurrent_findings_corrected) :-
    concurrent_finding_by_trial_and_first_appellate_court(Case, IRAC, TrialCourt, FirstAppellateCourt, Finding),
    finding_concerns_bona_fide_need(Case, IRAC, Finding),
    high_court_disturbed_finding_in_appeal(Case, IRAC, HighCourt, Finding, Appeal),
    appeal_is_second_appeal(Case, IRAC, Appeal),
    appeal_arises_from_rent_eviction_proceeding(Case, IRAC, Appeal),
    finding_supported_by_inspection_or_commissioner_evidence(Case, IRAC, Finding).
