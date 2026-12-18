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
matches_irac(Case, IRAC, p31_r2_p31_murder_clause3_intended_injury_sufficient) :-
    accused_inflicted_injury_on_deceased(Case, IRAC, Accused, Deceased, Injury),
    injury_caused_death_of_deceased(Case, IRAC, Injury, Deceased),
    court_inferred_intention_to_inflict_injury_from_circumstances(Case, IRAC, Accused, Injury, Weapon),
    court_found_injury_sufficient_in_ordinary_course(Case, IRAC, Injury),
    no_statutory_exception_found(Case, IRAC, Accused, Deceased),
    no_intervening_negligent_treatment_found(Case, IRAC, Injury, Deceased).
matches_irac(Case, IRAC, p31_r2_p31_murder_clause3_intended_injury_sufficient) :-
    accused_inflicted_injury_on_deceased(Case, IRAC, Accused, Deceased, Injury),
    injury_caused_death_of_deceased(Case, IRAC, Injury, Deceased),
    court_found_intention_to_inflict_injury(Case, IRAC, Accused, Injury),
    injury_sufficient_in_ordinary_course_per_medical_evidence(Case, IRAC, Injury, Medical_witness),
    no_statutory_exception_found(Case, IRAC, Accused, Deceased),
    no_intervening_negligent_treatment_found(Case, IRAC, Injury, Deceased).
matches_irac(Case, IRAC, p31_r2_p31_murder_clause3_intended_injury_sufficient) :-
    accused_inflicted_injury_on_deceased(Case, IRAC, Accused, Deceased, Injury),
    injury_caused_death_of_deceased(Case, IRAC, Injury, Deceased),
    court_inferred_intention_to_inflict_injury_from_circumstances(Case, IRAC, Accused, Injury, Weapon),
    injury_sufficient_in_ordinary_course_per_medical_evidence(Case, IRAC, Injury, Medical_witness),
    no_statutory_exception_found(Case, IRAC, Accused, Deceased),
    no_intervening_negligent_treatment_found(Case, IRAC, Injury, Deceased).
matches_irac(Case, IRAC, p31_r2_p31_murder_clause3_intended_injury_sufficient) :-
    accused_inflicted_injury_on_deceased(Case, IRAC, Accused, Deceased, Injury),
    injury_caused_death_of_deceased(Case, IRAC, Injury, Deceased),
    court_found_intention_to_inflict_injury(Case, IRAC, Accused, Injury),
    court_found_injury_sufficient_in_ordinary_course(Case, IRAC, Injury),
    no_statutory_exception_found(Case, IRAC, Accused, Deceased),
    no_intervening_negligent_treatment_found(Case, IRAC, Injury, Deceased).
matches_irac(Case, IRAC, p35_r2_p35_tenancy_created_contrary_to_prohibition_no_protection) :-
    occupant_claims_tenancy_as_basis_of_protection(Case, IRAC, Occupant, Tenancy, ProtectionClaimed),
    prohibition_barred_creation_of_tenancy_kind(Case, IRAC, Prohibition, Tenancy),
    prohibition_source_is_court_injunction_binding_actor(Case, IRAC, Prohibition, CreatingActor),
    protection_sought_is_deemed_tenancy_requiring_lawful_cultivation(Case, IRAC, ProtectionClaimed),
    tenancy_created_or_held_in_breach_of_prohibition(Case, IRAC, CreatingActor, Tenancy, Prohibition),
    no_genuine_dispute_on_creation_timing_found(Case, IRAC, Tenancy, Prohibition),
    no_validating_provision_or_exception_found(Case, IRAC, Tenancy, Prohibition).
matches_irac(Case, IRAC, p35_r2_p35_tenancy_created_contrary_to_prohibition_no_protection) :-
    occupant_claims_tenancy_as_basis_of_protection(Case, IRAC, Occupant, Tenancy, ProtectionClaimed),
    prohibition_barred_creation_of_tenancy_kind(Case, IRAC, Prohibition, Tenancy),
    prohibition_source_is_court_injunction_binding_actor(Case, IRAC, Prohibition, CreatingActor),
    protection_sought_is_defence_to_possession_claim(Case, IRAC, ProtectionClaimed),
    tenancy_created_or_held_in_breach_of_prohibition(Case, IRAC, CreatingActor, Tenancy, Prohibition),
    no_genuine_dispute_on_creation_timing_found(Case, IRAC, Tenancy, Prohibition),
    no_validating_provision_or_exception_found(Case, IRAC, Tenancy, Prohibition).
matches_irac(Case, IRAC, p35_r2_p35_tenancy_created_contrary_to_prohibition_no_protection) :-
    occupant_claims_tenancy_as_basis_of_protection(Case, IRAC, Occupant, Tenancy, ProtectionClaimed),
    prohibition_barred_creation_of_tenancy_kind(Case, IRAC, Prohibition, Tenancy),
    prohibition_source_is_statute(Case, IRAC, Prohibition),
    protection_sought_is_deemed_tenancy_requiring_lawful_cultivation(Case, IRAC, ProtectionClaimed),
    tenancy_created_or_held_in_breach_of_prohibition(Case, IRAC, CreatingActor, Tenancy, Prohibition),
    no_genuine_dispute_on_creation_timing_found(Case, IRAC, Tenancy, Prohibition),
    no_validating_provision_or_exception_found(Case, IRAC, Tenancy, Prohibition).
matches_irac(Case, IRAC, p35_r2_p35_tenancy_created_contrary_to_prohibition_no_protection) :-
    occupant_claims_tenancy_as_basis_of_protection(Case, IRAC, Occupant, Tenancy, ProtectionClaimed),
    prohibition_barred_creation_of_tenancy_kind(Case, IRAC, Prohibition, Tenancy),
    prohibition_source_is_statute(Case, IRAC, Prohibition),
    protection_sought_is_defence_to_possession_claim(Case, IRAC, ProtectionClaimed),
    tenancy_created_or_held_in_breach_of_prohibition(Case, IRAC, CreatingActor, Tenancy, Prohibition),
    no_genuine_dispute_on_creation_timing_found(Case, IRAC, Tenancy, Prohibition),
    no_validating_provision_or_exception_found(Case, IRAC, Tenancy, Prohibition).
matches_irac(Case, IRAC, p35_r2_p35_tenancy_created_contrary_to_prohibition_no_protection) :-
    occupant_claims_tenancy_as_basis_of_protection(Case, IRAC, Occupant, Tenancy, ProtectionClaimed),
    prohibition_barred_creation_of_tenancy_kind(Case, IRAC, Prohibition, Tenancy),
    prohibition_source_is_court_injunction_binding_actor(Case, IRAC, Prohibition, CreatingActor),
    protection_sought_is_statutory_premises_tenancy_protection(Case, IRAC, ProtectionClaimed),
    tenancy_created_or_held_in_breach_of_prohibition(Case, IRAC, CreatingActor, Tenancy, Prohibition),
    no_genuine_dispute_on_creation_timing_found(Case, IRAC, Tenancy, Prohibition),
    no_validating_provision_or_exception_found(Case, IRAC, Tenancy, Prohibition).
matches_irac(Case, IRAC, p35_r2_p35_tenancy_created_contrary_to_prohibition_no_protection) :-
    occupant_claims_tenancy_as_basis_of_protection(Case, IRAC, Occupant, Tenancy, ProtectionClaimed),
    prohibition_barred_creation_of_tenancy_kind(Case, IRAC, Prohibition, Tenancy),
    prohibition_source_is_statute(Case, IRAC, Prohibition),
    protection_sought_is_statutory_premises_tenancy_protection(Case, IRAC, ProtectionClaimed),
    tenancy_created_or_held_in_breach_of_prohibition(Case, IRAC, CreatingActor, Tenancy, Prohibition),
    no_genuine_dispute_on_creation_timing_found(Case, IRAC, Tenancy, Prohibition),
    no_validating_provision_or_exception_found(Case, IRAC, Tenancy, Prohibition).
matches_irac(Case, IRAC, p35_r2_p35_up_adhivasi_lawful_cultivatory_possession) :-
    claims_adhivasi_status_on_cultivatory_possession(Case, IRAC, Claimant, Land, AgriculturalYear, StatutoryStatus),
    court_applies_lawful_possession_requirement_for_status(Case, IRAC, StatutoryStatus, AgriculturalYear),
    no_lawful_possession_right_against_owner_established_reviewed(Case, IRAC, Claimant, Owner_or_TenureHolder, Land, AgriculturalYear),
    claimant_no_established_right_to_occupy_or_lawful_basis_against_owners_found(Case, IRAC, Claimant, Owner_or_TenureHolder, Land).
matches_irac(Case, IRAC, p35_r2_p35_up_adhivasi_lawful_cultivatory_possession) :-
    claims_adhivasi_status_on_cultivatory_possession(Case, IRAC, Claimant, Land, AgriculturalYear, StatutoryStatus),
    court_applies_lawful_possession_requirement_for_status(Case, IRAC, StatutoryStatus, AgriculturalYear),
    no_lawful_possession_right_against_owner_established_reviewed(Case, IRAC, Claimant, Owner_or_TenureHolder, Land, AgriculturalYear),
    inducted_by_landholder_lacking_right_to_grant_possession_against_tenure_holder(Case, IRAC, Claimant, Landholder, Owner_or_TenureHolder, Land).
matches_irac(Case, IRAC, p43_r2_p43_land_levy_subject_distinct_from_mineral_measure) :-
    levy_imposed_on_land_as_subject(Case, IRAC, Levy, Land),
    court_applies_substance_test_levy_subject_distinct_from_measure(Case, IRAC, Levy, Measure),
    levy_measure_is_quantity_removed_or_dispatched_from_land(Case, IRAC, Levy, Land, Measure),
    no_levy_directly_on_royalty_found(Case, IRAC, Levy).
matches_irac(Case, IRAC, p43_r2_p43_land_levy_subject_distinct_from_mineral_measure) :-
    levy_imposed_on_land_as_subject(Case, IRAC, Levy, Land),
    court_applies_substance_test_levy_subject_distinct_from_measure(Case, IRAC, Levy, Measure),
    levy_measure_is_land_value_assessed_using_mineral_production(Case, IRAC, Levy, Land, Measure),
    no_levy_directly_on_royalty_found(Case, IRAC, Levy).
matches_irac(Case, IRAC, p43_r2_p43_land_levy_subject_distinct_from_mineral_measure) :-
    levy_imposed_on_land_as_subject(Case, IRAC, Levy, Land),
    court_applies_substance_test_levy_subject_distinct_from_measure(Case, IRAC, Levy, Measure),
    levy_measure_is_land_rent_value_including_lease_royalty(Case, IRAC, Levy, Land, Measure),
    no_levy_directly_on_royalty_found(Case, IRAC, Levy).
matches_irac(Case, IRAC, p43_r2_royalty_characterised_as_extraction_consideration_not_tax_or_surface_payment) :-
    royalty_payable_under_mining_lease_for_minerals(Case, IRAC, Payment, MiningLease, Mineral),
    court_characterises_royalty_as_extraction_consideration_distinct_from_tax(Case, IRAC, Payment, MiningLease).
matches_irac(Case, IRAC, p43_r2_royalty_characterised_as_extraction_consideration_not_tax_or_surface_payment) :-
    royalty_payable_under_mining_lease_for_minerals(Case, IRAC, Payment, MiningLease, Mineral),
    court_construes_royalty_as_mineral_payment_distinct_from_surface_use_payment(Case, IRAC, Payment, MiningLease, Provision).
matches_irac(Case, IRAC, p43_r2_central_mining_legislation_does_not_displace_land_levy_of_distinct_purpose) :-
    central_enactment_regulates_or_develops_mines_minerals(Case, IRAC, CentralEnactment),
    state_levy_is_land_cess_or_tax_on_land(Case, IRAC, StateLevy),
    no_levy_direction_to_mineral_development_or_regulation_found(Case, IRAC, StateLevy, CentralEnactment),
    implied_repeal_challenge_based_on_central_enactment(Case, IRAC, CentralEnactment, StateLevy),
    court_finds_no_overlapping_field_between_levy_and_central_enactment(Case, IRAC, StateLevy, CentralEnactment, Field).
matches_irac(Case, IRAC, p43_r2_central_mining_legislation_does_not_displace_land_levy_of_distinct_purpose) :-
    central_enactment_regulates_or_develops_mines_minerals(Case, IRAC, CentralEnactment),
    state_levy_is_land_cess_or_tax_on_land(Case, IRAC, StateLevy),
    no_levy_direction_to_mineral_development_or_regulation_found(Case, IRAC, StateLevy, CentralEnactment),
    legislative_competence_challenge_based_on_central_enactment(Case, IRAC, CentralEnactment, StateLevy),
    court_finds_no_breached_limitation_on_state_power_to_tax(Case, IRAC, StateLevy, CentralEnactment).
matches_irac(Case, IRAC, p44_r2_p44_concurrent_finding_on_tenant_defence_or_rent_issue_not_disturbed) :-
    contested_non_need_tenancy_issue(Case, IRAC, TenancyIssue, Tenant, Landlord, Premises),
    issue_is_historical_or_prevailing_rent_basis(Case, IRAC, TenancyIssue),
    lower_forum_made_finding_on_issue(Case, IRAC, LowerForum, TenancyIssue, Finding),
    finding_affirmed_by_next_forum(Case, IRAC, NextForum, Finding),
    finding_challenged_before_reviewing_court(Case, IRAC, ReviewingCourt, Finding).
matches_irac(Case, IRAC, p44_r2_p44_concurrent_finding_on_tenant_defence_or_rent_issue_not_disturbed) :-
    contested_non_need_tenancy_issue(Case, IRAC, TenancyIssue, Tenant, Landlord, Premises),
    issue_is_acquiescence_plea_against_change_of_use(Case, IRAC, TenancyIssue),
    lower_forum_made_finding_on_issue(Case, IRAC, LowerForum, TenancyIssue, Finding),
    finding_affirmed_by_next_forum(Case, IRAC, NextForum, Finding),
    finding_challenged_before_reviewing_court(Case, IRAC, ReviewingCourt, Finding).
matches_irac(Case, IRAC, p44_r2_p44_concurrent_finding_on_tenant_defence_or_rent_issue_not_disturbed) :-
    contested_non_need_tenancy_issue(Case, IRAC, TenancyIssue, Tenant, Landlord, Premises),
    issue_is_rent_default(Case, IRAC, TenancyIssue),
    lower_forum_made_finding_on_issue(Case, IRAC, LowerForum, TenancyIssue, Finding),
    finding_affirmed_by_next_forum(Case, IRAC, NextForum, Finding),
    finding_challenged_before_reviewing_court(Case, IRAC, ReviewingCourt, Finding).
matches_irac(Case, IRAC, p35_r2_p35_status_claim_fails_possession_derived_from_grantor_without_right) :-
    claims_statutory_status_by_possession(Case, IRAC, Claimant, Land, StatutoryStatus, Statute),
    statute_requires_validly_created_tenancy_for_status(Case, IRAC, Statute, StatutoryStatus),
    claimant_possession_derived_from_grantor(Case, IRAC, Claimant, Grantor, Land).
matches_irac(Case, IRAC, p35_r2_p35_status_claim_fails_possession_derived_from_grantor_without_right) :-
    claims_statutory_status_by_possession(Case, IRAC, Claimant, Land, StatutoryStatus, Statute),
    statute_requires_lawful_cultivatory_possession_for_status(Case, IRAC, Statute, StatutoryStatus),
    claimant_possession_derived_from_grantor(Case, IRAC, Claimant, Grantor, Land).
matches_irac(Case, IRAC, p39_r2_p39_stated_ground_for_avoiding_binding_precedent_held_insufficient) :-
    applicable_earlier_decision_of_same_or_superior_court_found(Case, IRAC, LaterBench, EarlierDecision, LegalPoint),
    judge_decided_contrary_to_or_declined_to_follow_earlier_decision(Case, IRAC, LaterBench, EarlierDecision).
matches_irac(Case, IRAC, p39_r2_p39_stated_ground_for_avoiding_binding_precedent_held_insufficient) :-
    earlier_decision_by_high_court_bench(Case, IRAC, EarlierDecision, EarlierBench, HighCourt),
    earlier_decision_decides_legal_point(Case, IRAC, EarlierDecision, LegalPoint),
    later_bench_same_court_equal_or_lesser_strength(Case, IRAC, LaterBench, EarlierBench, HighCourt),
    later_bench_decides_same_legal_point(Case, IRAC, LaterBench, LegalPoint),
    later_bench_declined_to_follow_contrary_interpretation(Case, IRAC, LaterBench, EarlierDecision, LegalPoint).
matches_irac(Case, IRAC, p39_r2_p39_sc_bench_strength_hierarchy_larger_bench_view_prevails) :-
    conflicting_decisions_on_legal_point(Case, IRAC, DecidingBench, LargerBenchDecision, SmallerBenchDecision, LegalPoint),
    decision_of_larger_bench_than_other_on_point(Case, IRAC, LargerBenchDecision, SmallerBenchDecision, LegalPoint),
    court_applies_larger_bench_preference_rule(Case, IRAC, DecidingBench, LargerBenchDecision, SmallerBenchDecision, LegalPoint),
    bench_is_supreme_court_of_india_bench(Case, IRAC, DecidingBench).
matches_irac(Case, IRAC, p39_r2_p39_sc_bench_strength_hierarchy_larger_bench_view_prevails) :-
    earlier_decision_by_larger_bench_than_referring_bench(Case, IRAC, EarlierDecision, ReferringBench, LegalPoint),
    referring_bench_questions_correctness_of_earlier_decision(Case, IRAC, ReferringBench, EarlierDecision, LegalPoint),
    bench_referred_matter_to_larger_bench(Case, IRAC, ReferringBench, TargetBench, EarlierDecision, LegalPoint),
    court_applies_bench_strength_reference_discipline_rule(Case, IRAC, ReferringBench, EarlierDecision, LegalPoint),
    no_intermediate_bench_finding_earlier_decision_incorrect_found(Case, IRAC, ReferringBench, EarlierDecision, LegalPoint),
    bench_is_supreme_court_of_india_bench(Case, IRAC, ReferringBench).
matches_irac(Case, IRAC, p39_r2_p39_sc_divergent_views_directed_to_chief_justice_for_larger_bench) :-
    legal_point_material_to_appeal(Case, IRAC, DecidingBench).
matches_irac(Case, IRAC, p44_r2_p44_concurrent_finding_on_landlord_need_not_disturbed) :-
    landlord_need_contested_in_eviction(Case, IRAC, Landlord, Tenant, Premises),
    finding_concerns_landlord_bona_fide_requirement(Case, IRAC, Finding, Landlord, Premises),
    finding_made_by_lower_forum_below_reviewing_court(Case, IRAC, Finding).
