% HANDCRAFTED RECORD-MATCHING GRAMMAR ONLY. Not rules of possession law.
% Every static atom shares Case and IRAC. All role bindings must agree.
matches_irac(Case, IRAC, pattern_01) :-
    compatible_scope(Case, IRAC, frame_1),
    prior_possession_pattern(Case, IRAC, Person, Lot),
    deed_pattern(Case, IRAC, Person, Lot).
matches_irac(Case, IRAC, pattern_01) :-
    compatible_scope(Case, IRAC, frame_1),
    prior_possession_pattern(Case, IRAC, Person, Lot),
    registry_pattern(Case, IRAC, Person, Lot).

matches_irac(Case, IRAC, pattern_02) :-
    compatible_scope(Case, IRAC, frame_1),
    prior_possession_pattern(Case, IRAC, Person, Lot),
    deed_pattern(Case, IRAC, Person, Lot),
    witness_pattern(Case, IRAC, Person, Lot).
matches_irac(Case, IRAC, pattern_02) :-
    compatible_scope(Case, IRAC, frame_1),
    prior_possession_pattern(Case, IRAC, Person, Lot),
    registry_pattern(Case, IRAC, Person, Lot),
    video_pattern(Case, IRAC, Person, Lot).

matches_irac(Case, IRAC, pattern_03) :-
    compatible_scope(Case, IRAC, frame_1),
    prior_possession_pattern(Case, IRAC, Person, Lot),
    reviewed_authority_absence_pattern(Case, IRAC, Person, Lot).

% Positive descriptors, correlated-route counterexamples, role mismatch and
% explicit-negative versus unknown fixtures. These are not real case evidence.
compatible_scope(case_a, i1, frame_1).
compatible_scope(case_b, i2, frame_1).
compatible_scope(case_c, i3, frame_1).
compatible_scope(case_d, i4, frame_1).
compatible_scope(case_e, i5, frame_1).
compatible_scope(case_f, i6, frame_1).
compatible_scope(case_g, i7, frame_1).
compatible_scope(case_h, i8, frame_1).
compatible_scope(case_i, i9, frame_1).
prior_possession_pattern(case_a, i1, person_1, plot_42).
prior_possession_pattern(case_b, i2, person_1, plot_42).
prior_possession_pattern(case_c, i3, person_1, plot_42).
prior_possession_pattern(case_d, i4, person_1, plot_42).
prior_possession_pattern(case_e, i5, person_1, plot_42).
prior_possession_pattern(case_f, i6, person_1, plot_42).
prior_possession_pattern(case_g, i7, person_1, plot_42).
prior_possession_pattern(case_h, i8, person_1, plot_42).
prior_possession_pattern(case_i, i9, person_1, plot_42).
deed_pattern(case_a, i1, person_1, plot_42).
deed_pattern(case_c, i3, other_person, other_plot).
deed_pattern(case_f, i6, person_1, plot_42).
deed_pattern(case_h, i8, person_1, plot_42).
registry_pattern(case_b, i2, person_1, plot_42).
registry_pattern(case_g, i7, person_1, plot_42).
registry_pattern(case_i, i9, person_1, plot_42).
witness_pattern(case_f, i6, person_1, plot_42).
witness_pattern(case_i, i9, person_1, plot_42).
video_pattern(case_g, i7, person_1, plot_42).
video_pattern(case_h, i8, person_1, plot_42).
reviewed_authority_absence_pattern(case_e, i5, person_1, plot_42).

% Nine expected record/pattern pairs. Query failure is NOT_DERIVED; it is
% not a determination of FALSE or a legal rejection. Keep UNKNOWN externally.
main :-
    findall(match(Case, IRAC, Pattern), matches_irac(Case, IRAC, Pattern), Matches),
    sort(Matches, Actual),
    sort([match(case_a,i1,pattern_01),match(case_b,i2,pattern_01),
          match(case_e,i5,pattern_03),match(case_f,i6,pattern_01),
          match(case_f,i6,pattern_02),match(case_g,i7,pattern_01),
          match(case_g,i7,pattern_02),match(case_h,i8,pattern_01),
          match(case_i,i9,pattern_01)], Expected),
    (Actual == Expected -> writeln(all_expected_matching_pairs_passed); halt(1)).
