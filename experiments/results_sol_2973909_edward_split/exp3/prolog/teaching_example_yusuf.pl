claimed_prior_possession(yusuf, plot_42).
claimed_dispossession(yusuf, hasan, plot_42).
authenticated_deed(deed_17, yusuf, plot_42).
deed_confers_current_right_to_possess(deed_17, yusuf, plot_42).
corroborated_possession_record(possession_record_8, yusuf, plot_42).
verified_dispossession_record(incident_record_9, yusuf, hasan, plot_42).
reviewed_no_better_possessory_right(hasan, plot_42).
reviewed_no_lawful_basis_for_dispossession(hasan, yusuf, plot_42).

accepted_claim(possession_rights, Plaintiff, Lot) :-
    claimed_prior_possession(Plaintiff, Lot),
    claimed_dispossession(Plaintiff, Defendant, Lot),
    authenticated_deed(Deed, Plaintiff, Lot),
    deed_confers_current_right_to_possess(Deed, Plaintiff, Lot),
    corroborated_possession_record(_PossessionRecord, Plaintiff, Lot),
    verified_dispossession_record(_IncidentRecord, Plaintiff, Defendant, Lot),
    reviewed_no_better_possessory_right(Defendant, Lot),
    reviewed_no_lawful_basis_for_dispossession(Defendant, Plaintiff, Lot).

issue_resolved(possession_rights, Plaintiff, Lot, in_favour) :-
    accepted_claim(possession_rights, Plaintiff, Lot).
