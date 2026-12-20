% p31_f_single_blow_intent  unstated (not required): force_target, weapon_type
matches_irac(Case, IRAC, p31_f_single_blow_intent) :-
    neg_sudden_fight_exception(Case, IRAC, CaseContext),
    inferred_intent_knowledge(Case, IRAC, Accused, Victim).
% p31_f_sudden_fight_exception  unstated (not required): neg_premeditation_proven, no_undue_advantage_or_cruelty
matches_irac(Case, IRAC, p31_f_sudden_fight_exception) :-
    sudden_fight_without_premeditation(Case, IRAC, Accused, Victim),
    court_finding_intention_to_cause_death(Case, IRAC, Accused, Victim).
matches_irac(Case, IRAC, p31_f_sudden_fight_exception) :-
    sudden_fight_without_premeditation(Case, IRAC, Accused, Victim),
    court_finding_knowledge_of_fatal_risk(Case, IRAC, Accused, Victim).
% p31_f_intent_injury_sufficient_murder  unstated (not required): intentional_injury
matches_irac(Case, IRAC, p31_f_intent_injury_sufficient_murder) :-
    injury_sufficient_to_cause_death(Case, IRAC, Injury),
    applies_clause_iii_section_300(Case, IRAC, Accused).
% p31_f_insufficient_causal_link_grievous_hurt  unstated (not required): grievous_hurt_evidence
matches_irac(Case, IRAC, p31_f_insufficient_causal_link_grievous_hurt) :-
    no_causal_link(Case, IRAC, Accused, Evidence),
    apply_section_325_or_324_34(Case, IRAC, Accused, Court).
% p32_tax_land_value  unstated (not required): court_cites_entries, state_competence
matches_irac(Case, IRAC, p32_tax_land_value) :-
    direct_tax_on_property(Case, IRAC, State, Tax, LandOrBuilding),
    valuation_basis_type(Case, IRAC, Tax, ValuationType).
% p33_f1  unstated (not required): neg_fails_to_disclose_offence, neg_frivolous_vexatious_malafide, quashing_unsustainable
matches_irac(Case, IRAC, p33_f1) :-
    alleged_factual_matrix(Case, IRAC, AllegedActor, AllegedVictim, AllegedConduct, Statute),
    prima_facie_disclosure(Case, IRAC, Court, Statute).
% p33_f2  unstated (not required): criminal_proceeding_exists, criminal_proceeding_self_evidence
matches_irac(Case, IRAC, p33_f2) :-
    civil_finding_exists(Case, IRAC, CivilCourt),
    civil_not_binding_principle(Case, IRAC, CivilCourt).
% p33_f4  unstated (not required): complaint_alleges_shared_conduct, principle_civil_not_bar_criminal
matches_irac(Case, IRAC, p33_f4) :-
    civil_claim_exists(Case, IRAC, CivilPlaintiff, Remedy),
    quashing_impermissible_prima_facie(Case, IRAC, CriminalDefendant).
% p33_f5  unstated (not required): -
matches_irac(Case, IRAC, p33_f5) :-
    court_examined_evidence(Case, IRAC, Court, EvidenceItem),
    principle_no_reliability_assessment_at_quash(Case, IRAC),
    quashing_unsustainable(Case, IRAC, Court).
% p34_f1  unstated (not required): neg_external_evidence_needed_for_limitation
matches_irac(Case, IRAC, p34_f1) :-
    plaint_averments_limitation_dates(Case, IRAC, Plaintiff),
    annexed_document_content(Case, IRAC, Document).
% p34_f2  unstated (not required): neg_reliance_on_defendant_statement, plaint_averments_disclose_statutory_bar
matches_irac(Case, IRAC, p34_f2) :-
    no_cause_of_action_disclosed(Case, IRAC, Plaintiff),
    neg_reliance_on_defendant_statement(Case, IRAC, Defendant).
matches_irac(Case, IRAC, p34_f2) :-
    plaint_averments_disclose_statutory_bar(Case, IRAC, Plaintiff),
    statutory_provision_identified(Case, IRAC, StatutoryProvision).
% p34_f4  unstated (not required): alleged_fraud_or_collusion, cites_statutory_provision
matches_irac(Case, IRAC, p34_f4) :-
    civil_finding_exists(Case, IRAC, Court),
    neg_no_fraud_or_collusion_pleaded(Case, IRAC, Plaintiff, Defendant, CompromiseDecree).
% p35_mort_tenancy_ends  unstated (not required): lease_granted_by_mortgagee_in_possession, mortgage_redemption_occurred
matches_irac(Case, IRAC, p35_mort_tenancy_ends) :-
    lease_granted_by_mortgagee_in_possession(Case, IRAC, Mortgagee, Tenant, Lease),
    statutory_tenancy_right(Case, IRAC, StatutoryProvision, Lease).
matches_irac(Case, IRAC, p35_mort_tenancy_ends) :-
    lease_granted_by_mortgagee_in_possession(Case, IRAC, Mortgagee, Tenant, Lease),
    lease_authorised_by_mortgage_deed(Case, IRAC, MortgageDeed, Lease).
matches_irac(Case, IRAC, p35_mort_tenancy_ends) :-
    neg_lease_is_prudent_management(Case, IRAC, Lease),
    neg_mortgagor_consents_continuation(Case, IRAC, Mortgagor, Lease).
% p35_rent_control_no_survival  unstated (not required): neg_rent_control_act_applies_due_to_surviving_tenancy, no_landlord_tenant_relationship_survived
matches_irac(Case, IRAC, p35_rent_control_no_survival) :-
    tenancy_created_by_mortgagee_in_possession(Case, IRAC, Tenant, Mortgagee),
    mortgage_redemption_occurred_v1(Case, IRAC, Mortgagee).
% p35_statutory_prohibition_tenancy  unstated (not required): neg_tenancy_created_before_prohibition_date
matches_irac(Case, IRAC, p35_statutory_prohibition_tenancy) :-
    statute_prohibits_new_tenancies(Case, IRAC, Statute),
    tenancy_created_after_prohibition_date(Case, IRAC, Tenant, Tenancy).
% p35_lawful_cultivation_for_statutory_rights  unstated (not required): -
matches_irac(Case, IRAC, p35_lawful_cultivation_for_statutory_rights) :-
    statutory_requires_cultivation_possession(Case, IRAC, Statute),
    neg_lawful_cultivation_possession(Case, IRAC, Claimant).
% p36_fee_tax_1  unstated (not required): correlation_collections_expenses, court_fee_tax_analysis, not_general_tax
matches_irac(Case, IRAC, p36_fee_tax_1) :-
    statutory_contribution(Case, IRAC, Legislature, Trust, Fund),
    earmarked_for_administration(Case, IRAC, Fund, Trust).
% p36_rel_duty_reg_1  unstated (not required): neg_prohibits_religious_practice, targets_duties_not_practice
matches_irac(Case, IRAC, p36_rel_duty_reg_1) :-
    authorises_regulation_of_religious_duties(Case, IRAC, Regulatory_body),
    requires_observe_religious_law(Case, IRAC, Regulatory_body).
% p36_heredity_abolish_1  unstated (not required): court_finds_secular_custom, hereditary_right_not_essential
matches_irac(Case, IRAC, p36_heredity_abolish_1) :-
    statute_abolishes_hereditary_right(Case, IRAC, Statute, ReligiousOfficeHolder),
    statute_preserves_religious_practices(Case, IRAC, Statute).
% p37_excess_private_defence  unstated (not required): force_employed_in_response, force_excessive, murder_conviction_reduced, not_initial_aggressor, reasonable_apprehension_of_harm
matches_irac(Case, IRAC, p37_excess_private_defence) :-
    lawful_possession(Case, IRAC, Defendant, Land),
    neg_no_excess(Case, IRAC, Defendant).
% p37_no_private_defence_property_exclusive  unstated (not required): aggressor, defence_claim, neg_no_exclusive_possession
matches_irac(Case, IRAC, p37_no_private_defence_property_exclusive) :-
    exclusive_possession(Case, IRAC, ResistingParty, Land),
    outcome_reject_defence_claim(Case, IRAC, Claimant).
% p38_family_a  unstated (not required): appeal_not_maintainable, no_intra_court_appeal_from_supervisory
matches_irac(Case, IRAC, p38_family_a) :-
    challenge_single_judge_decision(Case, IRAC, Appellant, Respondent, SingleJudge),
    single_judge_supervisory_jurisdiction(Case, IRAC, SingleJudge).
% p38_family_b  unstated (not required): appeal_maintainable, charter_appeal_available_unless_excluded, charter_appeal_provision_exists
matches_irac(Case, IRAC, p38_family_b) :-
    single_judge_decision(Case, IRAC, Judge),
    neg_statute_excludes_charter_appeal(Case, IRAC, Statute).
% p38_family_c  unstated (not required): reached_by_special_leave, supreme_court_can_entertain
matches_irac(Case, IRAC, p38_family_c) :-
    statutory_bar_on_appeal(Case, IRAC, StatutoryProvision, Proceeding),
    article_136_not_limited_by_statutory_bar(Case, IRAC, SupremeCourt, StatutoryProvision).
% p38_family_d  unstated (not required): article133_substantial_question_required, certificate_revoked_or_insufficient, high_court_cannot_limit_certificate_scope
matches_irac(Case, IRAC, p38_family_d) :-
    certificate_granted_by_single_judge(Case, IRAC, Judge),
    certificate_basis(Case, IRAC, Basis).
% p38_family_e  unstated (not required): amendment_non_retrospective, appeal_maintainable_v2
matches_irac(Case, IRAC, p38_family_e) :-
    single_judge_decision(Case, IRAC, Judge),
    intra_court_appeal_filed(Case, IRAC, Appellant, FilingTiming).
% p39_f_a  unstated (not required): earlier_decision_exists, no_larger_bench_ruling
matches_irac(Case, IRAC, p39_f_a) :-
    later_disagreement_exists(Case, IRAC, LaterBench, Judge),
    earlier_decision_not_binding_due_to_different_strength(Case, IRAC, EarlierDecision).
matches_irac(Case, IRAC, p39_f_a) :-
    later_disagreement_exists(Case, IRAC, LaterBench, Judge),
    larger_bench_overruled(Case, IRAC, LargerBench).
matches_irac(Case, IRAC, p39_f_a) :-
    later_disagreement_exists(Case, IRAC, LaterBench, Judge),
    referral_required(Case, IRAC, LaterBench, LargerBench).
% p39_f_d  unstated (not required): -
matches_irac(Case, IRAC, p39_f_d) :-
    conflict_exists_on_issue(Case, IRAC, LargerBenchDecision, Issue),
    smaller_bench_hearing(Case, IRAC, SmallerBench, Issue),
    larger_bench_binds_or_referral(Case, IRAC, LargerBenchDecision, SmallerBench, Issue).
% p40_fam01  unstated (not required): evidence_adduced, no_prejudice, parties_aware_and_tried
matches_irac(Case, IRAC, p40_fam01) :-
    failure_to_frame_issue(Case, IRAC),
    neg_objection_new_claim(Case, IRAC, Defendant).
% p40_fam02  unstated (not required): evidence_on_permissive_occupation, no_brand_new_defence_raised, no_prejudice
matches_irac(Case, IRAC, p40_fam02) :-
    unproved_tenancy_claim(Case, IRAC, Plaintiff),
    defendant_permissive_occupation_basis(Case, IRAC, Defendant).
% p40_fam03  unstated (not required): bona_fide_requirement_proved, neg_non_disclosure_device_conceal_mala_fides, no_prejudice_from_non_disclosure
matches_irac(Case, IRAC, p40_fam03) :-
    non_disclosure_other_accommodation(Case, IRAC, Landlord),
    parties_addressed_accommodation_suitability(Case, IRAC, Landlord, Tenant).
% p41_ep15_5  unstated (not required): express_grant_examine_legality_or_propriety, finding_perverse_or_unsupported, limitation_not_full_appeal, neg_no_substitution_when_supported, scope_review_factual_findings, statute_section
matches_irac(Case, IRAC, p41_ep15_5) :-
    express_grant_examine_legality_or_propriety(Case, IRAC, Court),
    infirmity_of_finding_in_law(Case, IRAC, Infirmity).
matches_irac(Case, IRAC, p41_ep15_5) :-
    statute_section(Case, IRAC, Statute),
    neg_no_substitution_when_supported(Case, IRAC, Court, Finding, Evidence).
% p41_ka50  unstated (not required): neg_no_de_novo_rehearing, revision_grant_examine, revision_not_full_appeal
matches_irac(Case, IRAC, p41_ka50) :-
    statute_section(Case, IRAC, Statute),
    neg_no_de_novo_rehearing(Case, IRAC, Restriction).
matches_irac(Case, IRAC, p41_ka50) :-
    statute_section(Case, IRAC, Statute),
    factual_correction_authority(Case, IRAC, Authority).
matches_irac(Case, IRAC, p41_ka50) :-
    statute_section(Case, IRAC, Statute),
    material_subsequent_evidence_admitted(Case, IRAC, Evidence).
% p42_delay_harassment_civil_parallel  unstated (not required): frivolous_vexatious_malafide_v0, invokes_statutory_provision, neg_prompt_filing_or_unrelated
matches_irac(Case, IRAC, p42_delay_harassment_civil_parallel) :-
    civil_claim_exists(Case, IRAC, CivilPlaintiff, Remedy),
    unexplained_delay_between(Case, IRAC, CivilProceeding, CriminalComplaint, TemporalFactor).
% p42_settlement_futility_noncompoundable  unstated (not required): court_futility_assessment, invocation_section_482, neg_settlement_fails_to_remove_criminal_element
matches_irac(Case, IRAC, p42_settlement_futility_noncompoundable) :-
    bona_fide_settlement(Case, IRAC, Complainant, Accused, Settlement),
    neg_offence_compoundable(Case, IRAC, Offence).
% p43_f_a1  unstated (not required): central_mining_legislation, constitutional_entries_cited, court_conclusion_lacks_power
matches_irac(Case, IRAC, p43_f_a1) :-
    claim_of_authority(Case, IRAC, Claimant),
    no_express_reservation(Case, IRAC, CentralAct).
% p44_fa1  unstated (not required): appellate_stage, concurrent_factual_finding, neg_law_misinterpreted_or_misapplied, neg_substantial_question_of_law
matches_irac(Case, IRAC, p44_fa1) :-
    finding_left_undisturbed(Case, IRAC, Conclusion),
    neg_perverse_finding(Case, IRAC, Finding).
% p45_f1  unstated (not required): contract_made_before_cutoff_not_saved, estate_vested_in_state, neg_express_saving_clause_present
matches_irac(Case, IRAC, p45_f1) :-
    vests_proprietary_rights(Case, IRAC, Statute),
    prevest_contract_claim(Case, IRAC, Contract, Right, Estate).
% p45_f2  unstated (not required): agreement_express_licence, grantee_no_exclusive_possession, neg_agreement_confers_easement_right, right_to_enter_ancillary
matches_irac(Case, IRAC, p45_f2) :-
    agreement_no_estate_interest(Case, IRAC, Agreement),
    neg_statutory_provision_exclusive_possession(Case, IRAC, StatutoryProvision).
% p46_earnest_refund_interest  unstated (not required): court_orders_repayment_with_interest, sale_not_confirmed
matches_irac(Case, IRAC, p46_earnest_refund_interest) :-
    deposited_earnest_money(Case, IRAC, Purchaser, Money),
    interest_rate_to_be_determined(Case, IRAC, Court, Money).
matches_irac(Case, IRAC, p46_earnest_refund_interest) :-
    deposited_earnest_money(Case, IRAC, Purchaser, Money),
    interest_rate_specified(Case, IRAC, Court, Money).
% p46_sale_setaside_restitution_interest  unstated (not required): blocked_money_earned_interest, blocked_money_no_interest, court_decides_interest_payable, purchase_money_deposited, sale_set_aside
matches_irac(Case, IRAC, p46_sale_setaside_restitution_interest) :-
    purchaser_possession(Case, IRAC, Purchaser, Property),
    court_decides_interest_payable(Case, IRAC, Court).
matches_irac(Case, IRAC, p46_sale_setaside_restitution_interest) :-
    purchase_money_deposited(Case, IRAC, Purchaser, Money),
    purchaser_no_possession(Case, IRAC, Purchaser, Property).
% p46_auction_purchaser_protection  unstated (not required): neg_protection_denied_due_to_decree_holder_or_name_lender, neg_purchaser_collusive, section_144_protection_applied
matches_irac(Case, IRAC, p46_auction_purchaser_protection) :-
    purchaser_had_knowledge_of_pending_appeal(Case, IRAC, Purchaser),
    section_144_protection_applied(Case, IRAC, Purchaser).
matches_irac(Case, IRAC, p46_auction_purchaser_protection) :-
    purchaser_collusive(Case, IRAC, Purchaser),
    section_144_protection_applied(Case, IRAC, Purchaser).
matches_irac(Case, IRAC, p46_auction_purchaser_protection) :-
    purchaser_is_decree_holder(Case, IRAC, Purchaser),
    section_144_protection_applied(Case, IRAC, Purchaser).
matches_irac(Case, IRAC, p46_auction_purchaser_protection) :-
    purchaser_is_stranger(Case, IRAC, Purchaser),
    neg_purchaser_had_knowledge_of_pending_appeal(Case, IRAC, Purchaser).
% p46_inherent_compensation  unstated (not required): compensation_equal_blocked_money, court_invokes_inherent_powers
matches_irac(Case, IRAC, p46_inherent_compensation) :-
    purchase_money_blocked(Case, IRAC, Purchaser, Court),
    stat_compensation_not_applicable(Case, IRAC, Statute).
% p47_ultra_vires_estoppel  unstated (not required): authority_lacks_legal_power, detrimental_reliance
matches_irac(Case, IRAC, p47_ultra_vires_estoppel) :-
    representation_made(Case, IRAC, PublicAuthority, Statement),
    neg_representation_within_statutory_competence(Case, IRAC, PublicAuthority, Statement).
% p47_no_detrimental_reliance  unstated (not required): -
matches_irac(Case, IRAC, p47_no_detrimental_reliance) :-
    representation_made_by_authority(Case, IRAC, Promisor, Promisee, Statement),
    no_material_detriment(Case, IRAC, Claimant).
% p47_sovereign_executive_limit  unstated (not required): detrimental_reliance_v1, representation_not_statutory_or_revisional_power
matches_irac(Case, IRAC, p47_sovereign_executive_limit) :-
    representation_made(Case, IRAC, Promisor, Representation),
    sovereign_executive_function(Case, IRAC, Promisor).
% p47_statutory_procedure_obstacle  unstated (not required): procedure_not_complied, representation_ultra_vires
matches_irac(Case, IRAC, p47_statutory_procedure_obstacle) :-
    representation_issued(Case, IRAC, PublicAuthority, Order),
    statutory_procedure_required(Case, IRAC, Procedure).
% p47_public_interest_evidence  unstated (not required): public_interest_evidence, reliance_on_representation
matches_irac(Case, IRAC, p47_public_interest_evidence) :-
    representation_made(Case, IRAC, Promisor, Promisee),
    neg_no_concrete_public_interest_evidence(Case, IRAC, Promisor).
% p31_r2_p31_f_common_intention_ch  unstated (not required): caused_fatal_injury, conviction_under_304_part_i, court_applied_section_34
matches_irac(Case, IRAC, p31_r2_p31_f_common_intention_ch) :-
    common_intention_participation(Case, IRAC, Accused, CoAccused),
    generic_conviction_homicide_or_murder(Case, IRAC, Accused, ConvictionCategory).
% p32_r2_p32_dev_plan  unstated (not required): central_law_not_expressly_occupy_field, incidental_encroachment_test, no_irreconcilable_conflict
matches_irac(Case, IRAC, p32_r2_p32_dev_plan) :-
    state_law_dominant_field(Case, IRAC, StateLegislature, Statute, Field),
    land_acquisition_incidental(Case, IRAC, StateLegislature, Statute).
% p32_r2_p32_state_mineral_vest  unstated (not required): central_licences_survive, state_law_not_regulate_mining
matches_irac(Case, IRAC, p32_r2_p32_state_mineral_vest) :-
    state_vests_mineral_ownership(Case, IRAC, State, MineralDeposit),
    central_legislation_not_occupy_ownership_field(Case, IRAC, Union, MineralDeposit).
% p32_r2_p32_agrarian_reform  unstated (not required): acquisition_supported_by_concurrent_power, ceiling_acquisition_incidental, characterised_as_tax_on_land, neg_solely_revenue_raising_measure
matches_irac(Case, IRAC, p32_r2_p32_agrarian_reform) :-
    law_dominant_purpose_agrarian_reform(Case, IRAC, StateLegislature),
    characterised_as_debt_of_agriculturists(Case, IRAC, StateLegislature).
matches_irac(Case, IRAC, p32_r2_p32_agrarian_reform) :-
    law_dominant_purpose_agrarian_reform(Case, IRAC, StateLegislature),
    ceiling_acquisition_incidental(Case, IRAC, StateLegislature).
% p32_r2_p32_mineral_reservation  unstated (not required): no_conflict_with_union_provision, state_owns_mineral_land
matches_irac(Case, IRAC, p32_r2_p32_mineral_reservation) :-
    reservation_for_public_exploitation(Case, IRAC, StateGov, MineralLand),
    union_legislation_not_divest_state_ownership(Case, IRAC, StateGov, MineralLand).
% p32_r2_p32_central_mining_reg  unstated (not required): -
matches_irac(Case, IRAC, p32_r2_p32_central_mining_reg) :-
    pertains_to_mine_regulation(Case, IRAC, Parliament, MiningRule),
    no_acquisition_justification(Case, IRAC, Parliament, MiningRule).
% p32_r2_p32_land_tenure_reform  unstated (not required): measures_aimed_at_cultivation_resettlement_or_tenancy_improvement
matches_irac(Case, IRAC, p32_r2_p32_land_tenure_reform) :-
    legislation_targets_land_holdings_tenure_or_landlord_tenant(Case, IRAC, StateLegislature, LandOwner),
    neg_law_attempts_agricultural_income_regulation_without_land_tenure_power(Case, IRAC, StateLegislature).
% p34_r2_p34_f5  unstated (not required): relief_not_barred_by_statute
matches_irac(Case, IRAC, p34_r2_p34_f5) :-
    statutory_provision_excludes_jurisdiction(Case, IRAC, StatutoryProvision),
    cpc_section_preserves_jurisdiction(Case, IRAC, CPCSection).
% p34_r2_p34_f6  unstated (not required): order7_rule11d_limits_to_plaint
matches_irac(Case, IRAC, p34_r2_p34_f6) :-
    res_judicata_claim(Case, IRAC, ResJudiataClaim),
    requires_examination_of_prior_suit(Case, IRAC, PriorSuit).
% p35_r2_mort_tenancy_deed_auth  unstated (not required): mortgage_redemption_occurred
matches_irac(Case, IRAC, p35_r2_mort_tenancy_deed_auth) :-
    lease_granted_by_mortgagee_in_possession(Case, IRAC, Mortgagee, Tenant, Lease),
    lease_not_authorised_by_mortgage_deed(Case, IRAC, MortgageDeed, Lease).
% p36_r2_temp_admin_arr_1  unstated (not required): alternative_suspension_temporary, arrangement_no_religious_restriction, arrangement_preserves_title, court_conclusion_no_violation, neg_order_extinguishes_title_or_transfers
matches_irac(Case, IRAC, p36_r2_temp_admin_arr_1) :-
    temp_arrangement_created(Case, IRAC, Creator, Religious_officeholder),
    arrangement_limited_time_purpose(Case, IRAC, Temporary_administrator, Religious_officeholder).
% p36_r2_sec_admin_reg_1  unstated (not required): court_finds_no_interference, neg_regulation_dictates_religious_content, regulation_constitutionally_valid, regulation_is_secular_control, statute_requires_secular_admin
matches_irac(Case, IRAC, p36_r2_sec_admin_reg_1) :-
    statute_requires_secular_admin(Case, IRAC, Legislature, Trust),
    regulation_of_trust_property(Case, IRAC, Record).
matches_irac(Case, IRAC, p36_r2_sec_admin_reg_1) :-
    statute_requires_secular_admin(Case, IRAC, Legislature, Trust),
    agrarian_reform_regulation_of_denominational_land(Case, IRAC, Record).
matches_irac(Case, IRAC, p36_r2_sec_admin_reg_1) :-
    statute_requires_secular_admin(Case, IRAC, Legislature, Trust),
    transfer_of_temple_management(Case, IRAC, Record).
matches_irac(Case, IRAC, p36_r2_sec_admin_reg_1) :-
    statute_requires_secular_admin(Case, IRAC, Legislature, Trust),
    supervisory_powers_over_religious_trusts(Case, IRAC, Record).
matches_irac(Case, IRAC, p36_r2_sec_admin_reg_1) :-
    court_finds_no_interference(Case, IRAC, Court, RegulatoryBody, Trust),
    regulation_of_jain_trust_investment(Case, IRAC, Record).
% p36_r2_article27_levy_1  unstated (not required): conclusion_no_article27_violation, contribution_instance_public_trust_admin, neg_levy_intended_for_religious_promotion, purpose_secular_administration
matches_irac(Case, IRAC, p36_r2_article27_levy_1) :-
    contribution_levy_imposed(Case, IRAC, Statute, ReligiousTrust),
    court_finds_no_link_to_denominaton(Case, IRAC, Levy, ReligionDenomination).
% p37_r2_p37_aggressor_no_defence  unstated (not required): defence_claim, defender_possession
matches_irac(Case, IRAC, p37_r2_p37_aggressor_no_defence) :-
    aggressor(Case, IRAC, Defendant),
    neg_not_initial_aggressor(Case, IRAC, Defendant).
% p37_r2_p37_defence_third_party  unstated (not required): force_employed_in_response, reasonable_apprehension_of_danger
matches_irac(Case, IRAC, p37_r2_p37_defence_third_party) :-
    protected_person_identity(Case, IRAC, ProtectedPerson),
    neg_no_reasonable_apprehension_of_danger(Case, IRAC, Defender, ProtectedPerson).
% p41_r2_writ_fact_det  unstated (not required): court_not_appellate
matches_irac(Case, IRAC, p41_r2_writ_fact_det) :-
    writ_fact_issue(Case, IRAC, Court, FactIssue),
    writ_fact_principle(Case, IRAC, Court, Statute).
% p41_r2_stat_rev_factual  unstated (not required): revisional_authority_may_examine_facts, statutory_revisional_scope
matches_irac(Case, IRAC, p41_r2_stat_rev_factual) :-
    revisional_authority_exercised_power_correctly(Case, IRAC, RevisionalAuthority, Statute),
    authority_not_substitute_facts(Case, IRAC, RevisionalAuthority).
% p43_r2_p43_f_b1  unstated (not required): conclusion_levy_invalid, levy_calculated_on_royalty, no_direct_land_tax, no_service_relation
matches_irac(Case, IRAC, p43_r2_p43_f_b1) :-
    issue_royalty_cess_tax(Case, IRAC, State, Cess, Royalty),
    principle_tax_must_be_direct_on_land(Case, IRAC, Court, State).
% p45_r2_p45_f3  unstated (not required): agreement_granting_harvest_rights, court_conclusion_not_contract_for_sale
matches_irac(Case, IRAC, p45_r2_p45_f3) :-
    statutory_definition_goods(Case, IRAC, Statute),
    agreement_fails_sale_of_goods_test(Case, IRAC, Agreement).
% p46_r2_int_interest_held_money  unstated (not required): court_directs_repayment_with_interest, interest_earned_while_held, interest_payable_for_non_earned_period
matches_irac(Case, IRAC, p46_r2_int_interest_held_money) :-
    sale_set_aside(Case, IRAC, Court, Sale),
    purchase_money_remained_in_court(Case, IRAC, Purchaser, Court, Money).
% p47_r2_p47_no_specific_representation  unstated (not required): induced_reliance
matches_irac(Case, IRAC, p47_r2_p47_no_specific_representation) :-
    specific_representation(Case, IRAC, Promisor, Promisee, Representation),
    neg_no_specific_representation(Case, IRAC, Promisor, Promisee, Representation).
% p47_r2_p47_authorized_representation_estoppel  unstated (not required): detrimental_reliance, neg_representation_legislative_function
matches_irac(Case, IRAC, p47_r2_p47_authorized_representation_estoppel) :-
    authorized_representation(Case, IRAC, PublicAuthority, PublicOfficer, Statement),
    neg_representation_ultra_vires_v3(Case, IRAC, PublicAuthority, PublicOfficer, Statement).
% p31_r2_p31_f_knowledge_partii  unstated (not required): neg_court_finding_intention_to_cause_death
matches_irac(Case, IRAC, p31_r2_p31_f_knowledge_partii) :-
    caused_fatal_injury(Case, IRAC, Accused, Victim, Injury),
    court_finding_knowledge_of_fatal_risk(Case, IRAC, Accused, Victim),
    applied_legal_rule(Case, IRAC, LegalRule).
% p32_r2_p32_state_acquisition  unstated (not required): acquisition_incidental_to_purpose
matches_irac(Case, IRAC, p32_r2_p32_state_acquisition) :-
    state_law_dominant_purpose_field(Case, IRAC, State, Property),
    no_direct_conflict_irreconcilable(Case, IRAC, State, Property),
    central_law_not_exhaustive(Case, IRAC, CentralLaw, Property).
% p42_r2_f1_no_offence_disclosed  unstated (not required): neg_discloses_offence, section_482_invoked
matches_irac(Case, IRAC, p42_r2_f1_no_offence_disclosed) :-
    fails_to_disclose_offence(Case, IRAC, Court, Statute),
    complaint_not_frivolous(Case, IRAC, Court).
