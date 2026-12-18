# Boolean fact patterns for Experiment 2 rules

## Market value compensation in land acquisition proven by comparable evidence (rule 2.2, 25 members)

In a compulsory land acquisition, how must the market value for compensation be determined?

`{market value, compensation, comparable sale, sale instance, fair market value} x {land acquisition, acquired land, acquired, acquiring authority, acquisition, nearby land, land sales} x {evidence, proved, proof, reliable, sale deed, mutation, witness, sale}`

In compulsory land acquisition, compensation must reflect the acquired land's market value, which courts must assess from properly proved, reliable comparable sales and evidence of the land's characteristics and potential.

member recall 0.92 · precision 0.10 · train_fit matches 225

## Eyewitness identification corroborated by medical/forensic or dying-declaration evidence (sustaining conviction) (rule 1.0, 25 members)

Can a conviction be sustained when a credible eyewitness identifies the accused and that identification is corroborated by independent medical, forensic or other evidential material?

`{eyewitness, eyewitnesses, eyewitness testimony, identification, identified, witnesses, witness who arrived} x {medical evidence, forensic, reliable evidence, human blood, bloodstained} x {immediate apprehension, dying declaration, stabbed him, caught one accused, promptly handed}`

Matches Indian Supreme Court rulings where a conviction rests on eyewitness identification (or a witness who arrived after the offence) and is supported by a corroborating element: medical or forensic evidence, human-blood findings on weapons, or a dying declaration, together with an immediate apprehension, a dying declaration, or a stabbing or catching-at-scene fact pattern. Excludes rulings where eyewitness accounts conflict with medical evidence and no such immediate-apprehension or dying-declaration facts appear.

member recall 0.16 · precision 0.33 · train_fit matches 12 · refined in iteration 2

## Appellate reversal of acquittal on a reasonable evidentiary view (rule M0, 25 members)

When may an appellate court interfere with an acquittal on appeal?

`{acquittal, acquitted} x {evidence, witness, eyewitness, witnesses, prosecution} x {reasonable, reasonably, plausible, possible}`

An appellate court reversed or was asked to reverse an acquittal, but the trial court's acquittal rested on a reasonable or plausible reading of an evidence record that was weak, inconsistent, or unreliable on material points.

member recall 0.84 · precision 0.30 · train_fit matches 71

## New contention raised first on appeal (rule M2, 25 members)

Can a party raise a new factual, mixed or evidentiary contention for the first time on appeal when it was not pleaded, framed, or included in any petition in the proceedings below?

`{first time, first raised, not raised, not been raised, nor raised, not pursued, raise on appeal} x {contention, ground, plea, defence, objection, point, argument}`

A party tries to raise a factual, mixed, or evidentiary contention for the first time on appeal, though it was never pleaded, framed, or raised in the proceedings below, so the appellate court may refuse to consider it.

member recall 0.96 · precision 0.10 · train_fit matches 236

## Appellate remand or failure to independently reassess (rule M12, 25 members)

When must a first appellate court (or any appellate court reviewing a lower court decision) set aside its judgment and remand the case because it failed to independently assess the evidence, address the material issues, and give reasoned findings?

`{first appellate, appellate authority, appellate court} x {remanded, remand, afresh, independently assess, reappreciated, reversed that decision, paraphrased} x {trial court's judgment, reproduce, explain why remand, its own adequate reasons, reasons for disagreement}`

Matches appellate reviews of a lower-court or primary-authority decision where the appellate court remands, reverses without adequate reasons, or fails to independently reassess the evidence. Excludes second appeals, revisional reviews of concurrent findings, compensation enhancement, acquittal reversals, and Lok Adalat writ challenges.

member recall 0.12 · precision 1.00 · train_fit matches 3 · refined in iteration 2

## Appellate reversal of acquittal for perverse or unreasonable evidentiary assessment (rule M4, 25 members)

When may an appellate court set aside an acquittal on appeal?

`{acquittal, acquitting, acquitted} x {trial court, High Court, reviewing court, appellate court} x {perverse, unsustainable, unreasonable, erroneous, unsafe, manifestly erroneous, not reasonable, untenable}`

A higher court reviews an acquittal entered by a trial or lower court and may set it aside only where that court's reasons or evidentiary assessment are perverse, unreasonable, erroneous, or otherwise unsustainable on the record.

member recall 0.80 · precision 0.37 · train_fit matches 54

## Second-appellate or revisional interference with concurrent factual findings (rule M1, 25 members)

Can a higher court (second‑appellate or revisional) overturn concurrent factual findings of lower courts merely by re‑appraising the evidence?

`{second appeal, second-appeal, second appellate, second-appellate, revisional, revision} x {concurrent, factual finding, findings of fact, finding of fact} x {interfere, interference, overturn, reverse, reversed, disturb, set aside, altered}`

A higher court in a second appeal or revision overturns or alters factual findings that lower courts reached concurrently and that are supported by evidence and not perverse, typically by reappraising the evidence without identifying a substantial question of law or a legal or procedural defect.

member recall 0.88 · precision 0.16 · train_fit matches 141

## High Court interference in second appeal without a framed substantial question of law (rule M6, 25 members)

Can a High Court, in a second appeal, interfere with the factual findings of the first appellate court without first formulating a substantial question of law?

`{second appeal, second appellate} x {substantial question, substantial questions, questions of law, question of law} x {High Court, reversed, set aside, dismissed, disturbed}`

A High Court hearing a second appeal may not reappraise evidence or disturb a first appellate court's factual findings, or decide the appeal, unless it has formulated a substantial question of law before hearing the appeal.

member recall 1.00 · precision 0.32 · train_fit matches 78

## Minor discrepancies in eyewitness testimony (rule 1.1, 24 members)

Do minor, collateral or explainable discrepancies or omissions in eyewitness testimony that do not affect the core of the prosecution case justify rejecting or discrediting that testimony?

`{eyewitness, prosecution account, core of the prosecution} x {discrepancies, discrepancy, initial report, first information report}`

Finds cases where minor, collateral, or explainable discrepancies or omissions do not discredit eyewitness testimony or the core prosecution account. Requires eyewitness or core-account language together with discrepancy or prior-report language.

member recall 0.58 · precision 0.26 · train_fit matches 54 · refined in iteration 2

## Land-reform constitutional challenge (Part III) (rule M5, 24 members)

Does a law that provides for state acquisition of estates or imposes land‑ceiling measures as part of an agrarian‑reform scheme enjoy protection from constitutional challenges under the fundamental‑rights provisions of Part III of the Constitution?

`{land-tenure, land-reform, tenure, agrarian reform, agrarian-reform} x {fundamental-rights, fundamental rights, Part III, constitutional challenge, constitutional validity, equality, property rights} x {self-cultivation, personal cultivation, tenant, surplus land, presidential assent, President's assent}`

Matches Indian Supreme Court cases where an agrarian or land-tenure reform law (land-ceiling, surplus land, tenant rights, self-cultivation limits) faces a Part III fundamental-rights challenge, including equality or property-rights claims and presidential-assent issues. Excludes compensation, valuation, and tax cases involving acquired land.

member recall 0.25 · precision 0.55 · train_fit matches 11 · refined in iteration 2

## Appellate deference to land and structure valuation awards (rule 2.0, 23 members)

When may an appellate or reviewing court disturb a lower court/tribunal's compensation or valuation award in land acquisition, stamp duty, wealth‑tax or similar matters?

`{compensation, valuation, market-value, market value} x {High Court, tribunal, reference court, Supreme Court, lower court, Collector} x {disturb, disturbed, interfere, interference, upheld, undisturbed, sustainable, stand}`

A reviewing court leaves a compensation or valuation award undisturbed when the lower body (High Court, tribunal, reference court, or Collector) assessed valuation evidence on a sound basis and no error of principle, misapplied material evidence, or unsupported finding is shown.

member recall 0.96 · precision 0.22 · train_fit matches 102

## Conviction unsustainable due to unreliable or uncorroborated key-witness evidence (rule 7.0, 23 members)

Can a criminal conviction be sustained when the prosecution's case rests primarily on eyewitness or key‑witness testimony that is found to be materially unreliable, contradictory, or uncorroborated?

`{conviction cannot be sustained, conviction cannot stand, criminal conviction cannot be sustained} x {prosecution witnesses, key witnesses, eyewitness evidence, police statements} x {materially unreliable, materially undermined, contradictions in, material contradictions, uncorroborated, without corroboration, not reliably established}`

Matches Indian Supreme Court excerpts holding that a conviction cannot stand where prosecution or key/eyewitness evidence is materially unreliable, contradictory, or uncorroborated, and excludes cases on acquittal reversal, unexplained injuries, unexamined witnesses, and reliable testimony.

member recall 0.17 · precision 1.00 · train_fit matches 4 · refined in iteration 2

## Non-examination of witnesses does not automatically vitiate the prosecution (rule 1.3, 22 members)

Does the failure to examine a witness (or independent witness) automatically invalidate a criminal prosecution or require an adverse inference against the prosecution?

`{witness, witnesses, eyewitness, eyewitnesses} x {not examined, did not examine, failure to examine, failure to call, did not call, non-examination, not called} x {undermine, invalidate, vitiate, defeat, rejection, rejecting, unreliable}`

Where the prosecution did not examine a witness (often an independent or eyewitness), the courts held that the omission does not by itself invalidate the trial or conviction when other reliable evidence proves the case and the defence showed no specific prejudice or materiality.

member recall 0.68 · precision 0.33 · train_fit matches 45

## Condonation of delay in filing after limitation (rule 10.0, 22 members)

When may a court condone a delay in filing an appeal or application that is filed after the limitation period has expired?

`{condonation of delay, condone the delay, condoned the delay, delay is condonable, delay in filing, enlarge the time, extending the time, days late} x {appellant, respondent, counsel, tribunal} x {limitation, wrong forum, proper forum, filed an application, filed the appeal}`

Matches texts where a party seeks or obtains condonation or extension of time for a late filing, the filing is tied to a limitation rule or a wrong-forum error, and a litigant such as an appellant, respondent, counsel, or tribunal is involved. Excludes laches-only, title-based, and auction-payment texts that lack these terms.

member recall 0.18 · precision 0.50 · train_fit matches 8 · refined in iteration 2

## Small-plot sales used to value a large compulsorily acquired tract (rule 2.1, 22 members)

In a compulsory land acquisition, can the market value of a large tract be determined solely by sales of small plots or other non‑comparable transactions?

`{acquisition, acquired, acquiring, acquire} x {market value, valuation, value, price, rate, rates} x {plot, plots, sale, sales, transaction, transactions, comparable, comparables, comparison}`

In compulsory land acquisitions, courts examine whether the market value of a much larger tract can be fixed from sales of small or otherwise non-comparable plots, and require adjustments for differences in size, location, timing, and character.

member recall 0.95 · precision 0.10 · train_fit matches 203

## Adverse possession claim against owner (rule M15, 22 members)

Does a claimant acquire title to land by adverse possession when the claimant fails to prove the statutory requirements of hostile, open, continuous possession with animus for the prescribed limitation period?

`{possession, possessed, possess} x {hostile, adverse} x {owner, ownership, title}`

A person in possession of land claims title by adverse possession against a true owner or co-owner, and the dispute turns on whether that possession was hostile, open, continuous, and held for the required period, or was instead permissive or non-adverse.

member recall 1.00 · precision 0.16 · train_fit matches 141

## Former owner or successor seeks return, restitution, reconveyance, or further relief after vesting or acquisition of land (rule 3.1, 21 members)

Does a former owner (or intermediary) have any right to restitution, possession, reconveyance, or further compensation for land that has been lawfully acquired and vested in the State?

`{vested in the State, acquired land, acquisition process, taking of possession} x {former owner, successor, defendants, housing board} x {further opportunity, restitution of possession, mesne profits, physical possession, reconvey}`

Matches Indian Supreme Court disputes in which a former owner, successor, or defendant seeks restitution, reconveyance, mesne profits, or a further opportunity regarding land already vested in the State or acquired and no longer held by the claimant. Excludes solatium/interest timing, purchase-price, mortgage-money, partnership, and compensation-deposit allocation disputes.

member recall 0.19 · precision 0.50 · train_fit matches 8 · refined in iteration 2

## Plaint rejection under Order VII Rule 11 CPC (rule 37.0, 21 members)

When may a court reject a plaint at the pleading stage under Order VII Rule 11 of the CPC?

`{reject, rejected, rejection} x {limitation, time-barred, barred, res judicata, cause of action, legally available} x {plaint, face value, plaint alone, beyond the plaint} x {defendant, defendants, purchasers, sought rejection, applied}`

A defendant seeks rejection of a plaint at the threshold, and the court decides from the plaint's own allegations (read as a whole, without the defendant's disputed version) whether a bar such as limitation, res judicata, lack of cause of action, or legal unavailability of relief appears on its face.

member recall 0.76 · precision 0.67 · train_fit matches 24

## Unexplained injuries to accused and prosecution case survival (rule 1.2, 20 members)

Does the prosecution’s failure to explain injuries sustained by an accused (or opposing party) automatically invalidate or require rejection of the prosecution case?

`{injuries, injury, injured, injuring} x {accused} x {explain, unexplained, explanation, explained}`

Supreme Court of India cases in which the prosecution failed to explain injuries sustained by an accused or opposing party, and the question is whether that omission alone requires rejecting an otherwise credible prosecution case.

member recall 0.95 · precision 0.28 · train_fit matches 67

## Related-witness testimony not rejected for relationship alone (rule 1.5, 20 members)

Does a witness's familial or close relationship to the victim, by itself, render the witness's testimony inadmissible or require its rejection in a criminal proceeding?

`{relative, relatives, related, relationship, interested} x {witness, witnesses, eyewitness, eyewitnesses} x {testimony, evidence, statements, accounts} x {rejected, rejecting, rejection, unreliable, credible}`

Courts repeatedly hold that an eyewitness's familial or close relationship to the deceased or victim does not, by itself, justify rejecting testimony that is natural in its presence, consistent, corroborated, and free of shown motive to falsely implicate the accused.

member recall 0.85 · precision 0.27 · train_fit matches 64

## Departure from coordinate precedent without larger-bench referral (rule 42.0, 19 members)

When a judge or bench encounters an earlier decision of the same court on the same point and disagrees with it, must the matter be referred to a larger bench before departing from that decision?

`{disagree, contrary, different view, declined to follow, reconsider, disregard, rejected, overrule, departing, questioned, decided contrary, conflict} x {coordinate, co-ordinate, earlier decision, prior decision, precedent} x {larger bench, refer, referred, Full Bench, three-judge}`

A later bench disagrees with, rejects, or declines to follow an earlier coordinate-bench decision on the same legal point, and does not refer the question to a larger bench.

member recall 0.95 · precision 0.69 · train_fit matches 26

## Higher-court interference with discretionary lower-court decisions (rule 17.0, 19 members)

When may a higher court interfere with a lower court's discretionary order?

`{discretion, discretionary, sentence} x {interim, interlocutory, injunction, specific, delay, extension, sentence} x {interfere, interference, untenable, perverse, arbitrary, capricious, wrong legal principle, error of law, procedural error, failure of justice}`

Appellate, revisional, or special-leave courts are asked to overturn a lower court's discretionary ruling (on interim relief, delay, sentence, specific performance, or extension of time), and they may do so only if the lower court's exercise of discretion shows a demonstrable error such as arbitrariness, perversity, a wrong legal principle, or a failure of justice.

member recall 0.84 · precision 0.52 · train_fit matches 31

## Eyewitness testimony upheld despite medical-evidence conflict (rule 1.6, 19 members)

When can a court uphold credible eyewitness testimony despite the presence of conflicting, inconclusive, or unreliable medical evidence?

`{eyewitnesses said, eyewitness testimony, eyewitness account, medical witness} x {doctor, blunt object, immediate death, incised wound} x {could have caused, could not run, could run}`

Matches cases where a court relies on eyewitness accounts and treats a medical witness's opinion as limited, unsupported, or compatible with the eyewitness version, while excluding cases centered on consistency or discrepancies in the medical evidence.

member recall 0.37 · precision 1.00 · train_fit matches 7 · refined in iteration 2

## Unpleaded issue decided on record facts without prejudice (rule 44.0, 18 members)

Can a court decide an issue or grant relief when the issue was not specifically pleaded or formally framed, provided the parties knew the issue, it was contested, evidence was adduced, and no prejudice resulted?

`{vaguely pleaded, pleadings concerning, pleading alleged, pleadings gave notice, did not specifically plead, did not disclose in the plaint} x {without objection, fully argued, not taken by surprise, no element of surprise, facts necessary to decide, facts necessary to determine, facts admitted or proved, were before the court, mala fides}`

Matches cases where a ground was not specifically pleaded or was vaguely pleaded, but the facts needed to decide it are on the record, the issue was fully argued without objection, and the opposing party was not taken by surprise. Excludes first-time appellate grounds, special-leave misstatements, counterclaims, Order 8 Rule 10 judgments, and common-title issues.

member recall 0.22 · precision 1.00 · train_fit matches 4 · refined in iteration 2

## Schedule protection against fundamental-rights challenges (rule 8.1, 18 members)

Does inclusion of a law in the Ninth Schedule (or other constitutional protection schedule) bar a challenge to that law on the ground that it violates fundamental rights under Part III of the Constitution?

`{Ninth Schedule, constitutional schedule, included in the Ninth, listed in the Ninth, placed in the Ninth} x {fundamental rights, fundamental-rights, Part III, Article 19, Article 14, Article 31A, property right, property-right, property guarantee, agrarian-reform}`

A challenge to a law on the ground that it violates fundamental rights (such as property, equality, or Part III guarantees) is barred or defeated where that law has been placed in the Ninth Schedule or another constitutional protection schedule.

member recall 0.83 · precision 0.52 · train_fit matches 29

## Procedural delay alone does not defeat prosecution or justify quashing (rule 1.7, 18 members)

Does a delay in any procedural step of a criminal proceeding, by itself, justify quashing the proceeding, discrediting the prosecution evidence, or granting exoneration?

`{delay, delayed, delays, delaying} x {report, investigation, evidence, witness, statement, acquittal, inquest} x {magistrate, constable, police, accused, informant, deceased, investigating officer, officer}`

Courts repeatedly hold that a delay in a criminal procedural step (reporting, forwarding a report, collecting evidence, recording statements, or completing the investigation or appeal) does not by itself discredit the prosecution, quash the proceeding, or require exoneration, especially where the delay is explained and no prejudice is shown.

member recall 0.94 · precision 0.24 · train_fit matches 72

## Will propounded amid unremoved suspicious circumstances (rule M9, 18 members)

When a will is propounded in a proceeding and material suspicious circumstances surround its execution, must the propounder dispel those suspicions before the court can accept the will as genuine or valid?

`{will, purported will, unregistered will} x {suspicious circumstances, suspicious, suspicions, suspicion, doubts} x {beneficiary, propounder, proponent, propounding, appellant, executant}`

A will (or purported will) is propounded by an interested beneficiary or proponent who took an active role in its making, and the court finds suspicious circumstances that the propounder failed to dispel, so the will is not accepted as genuine.

member recall 0.94 · precision 0.44 · train_fit matches 39

## Section 34 IPC common-intention murder convictions without proven shared intention (rule 7.1, 17 members)

Can a conviction that relies on joint liability under Section 34 of the Indian Penal Code be sustained when the prosecution fails to prove beyond reasonable doubt a shared intention and the accused's participation in the criminal act?

`{murder, fatal assault, group assault} x {common intention, common-intention, shared intention, shared an intention, common object, constructive liability, preconcert, joint}`

Murder convictions resting on joint or common-intention liability under Section 34 IPC are set aside where the evidence does not establish the accused's individual participation in the fatal act or a shared intention or preconcert with the actual perpetrator.

member recall 0.76 · precision 0.16 · train_fit matches 80

## Rejection of unproved sale or valuation evidence in land acquisition compensation (rule 2.4, 17 members)

In land acquisition compensation proceedings, when can sale‑related or valuation‑register evidence be rejected for determining market value?

`{sale deed, sale document, valuation report, newspaper reports, sales made after, sold to a public authority, square yards} x {unproved, unexamined, not examined, not made part of the record, speculation} x {acquisition notice, town-improvement, leasehold, Land Acquisition Officer, public authority}`

Matches cases where sale, valuation, or register evidence is rejected for market value because it is unproved, unexamined, post-notice, or tied to a public-authority sale without supporting witnesses or records. Excludes cases that rely on comparable awards, potential value, highest bona fide exemplars, or danga land.

member recall 0.18 · precision 0.75 · train_fit matches 4 · refined in iteration 2

## Comparable-sale valuation in land acquisition (rule 2.5, 17 members)

When direct local sale evidence of the acquired land is unavailable, may the market value for compensation in a land‑acquisition proceeding be determined from comparable sale transactions, and what conditions must those comparables satisfy?

`{sale, sale deed, sale transactions, sale instances, sale evidence, resale} x {acquisition, acquired land, acquisition notification, acquisition authority, land acquisition, acquisition proceedings} x {market value, value, compensation, price, valuation} x {comparable, nearby, near, proximate, adjust, adjustment}`

Where direct local sale evidence of acquired land is unavailable, courts determine its market value from genuine, proximate, comparable sale transactions (or earlier comparable awards), with adjustments for timing, size, location, and development potential.

member recall 0.94 · precision 0.19 · train_fit matches 85

## Bona fide business or personal need in rent-control eviction (rule 6.2, 17 members)

In rent‑control eviction proceedings, when does a landlord’s claim of a bona‑fide requirement for business or personal occupation survive despite factors such as lack of experience, lack of funds, lack of preparatory steps, unsuitable or unavailable alternative premises, or the non‑examination of a family member who will use the premises?

`{landlord, landlords, owner, owners} x {business, businesses, factory, hotel} x {premises, shop}`

A landlord seeks possession of rented premises for their own or a family member's business, and the court must decide whether the claimed need is genuine despite arguments about experience, funds, preparations, alternative premises, or an unexamined family member.

member recall 0.88 · precision 0.09 · train_fit matches 161

## Tenant seeks standard-rent determination as defence in rent-arrears eviction (rule M7, 17 members)

Does a tenant avoid eviction for rent default when the statutory rent‑control law prescribes a specific payment or deposit procedure and the tenant fails to comply with that procedure?

`{tenant, tenant's, tenants} x {rent arrears, rent-arrears, arrears of rent, rent default, eviction proceeding, eviction proceedings} x {standard rent, determine standard rent, determination of standard rent, standard-rent determination, written statement}`

Matches tenant defences in rent-arrears eviction or decree proceedings that raise a standard-rent determination claim, such as a written statement seeking standard-rent fixation after the statutory period, and excludes deposit, tender, and benami or ownership cases.

member recall 0.24 · precision 0.24 · train_fit matches 17 · refined in iteration 2

## Unregistered agreement fails to transfer immovable property title (rule M14, 17 members)

Does a contract or agreement purporting to transfer ownership or interest in immovable property create title when the applicable law requires a registered instrument and such registration has not been completed?

`{agreement, contract, instrument, document, deed} x {title, transfer, interest, immovable property, sale deed}`

A contract, agreement, or unregistered instrument for immovable property, where the law requires a registered instrument and registration was not completed, does not transfer title or create an enforceable interest in the property.

member recall 1.00 · precision 0.02 · train_fit matches 1078

## Large-tract compensation valued from small-plot sales with deduction (rule 2.7, 16 members)

When compensation for a large acquired tract is assessed using sales of smaller plots, should the court apply a deduction to account for size difference and/or development requirements?

`{large acquired tract, large tract, large undeveloped tract, acquired tract, acquired land, acquired parcel, large acquired parcel, large extent, larger acquisition} x {small plots, small plot, smaller plots, smaller plot, small-plot, small developed plot, small site} x {deduction, deducted, adjustment, adjusted}`

When a large acquired tract is valued using sales of small plots, courts apply a deduction or adjustment for size difference and/or development requirements.

member recall 0.88 · precision 0.54 · train_fit matches 26

## Compensation adequacy bar via fixed amount or valuation principles (rule 8.2, 16 members)

Does a law authorising compulsory acquisition satisfy the constitutional compensation guarantee when it either fixes an amount or prescribes valuation principles that are relevant and non‑illusory, thereby barring a challenge on the ground of inadequacy?

`{compensation guarantee, constitutional compensation, requirement for compensation, compensation to the lessees, compensation was inadequate, non-illusory} x {compulsory acquisition, land leases, determined leases, lessees} x {valuation principles, prescribes valuation, fixes an amount, fixed an amount, determining land leases}`

Matches Indian compulsory-acquisition rulings where a statute either fixes compensation or prescribes valuation principles so that an inadequacy challenge is barred, and excludes goodwill, comparable-award, enhancement, potential-value, and delay cases. Also matches the land-lease determination case through literal phrases.

member recall 0.12 · precision 1.00 · train_fit matches 2 · refined in iteration 2

## Concurrent factual findings in landlord-tenant disputes (rule 47.0, 16 members)

When may a higher appellate court disturb a concurrent factual finding in a landlord‑tenant eviction or rent dispute?

`{finding, findings, concurrent finding, factual finding, fact-finding} x {landlord, tenant, respondents, Magistrate}`

A higher court is asked to disturb a concurrent lower-court finding of fact, usually about a landlord's bona fide requirement, need, or hardship, between a landlord and tenant; one member, about a Magistrate's breach-of-peace order, matches only through the broader finding and party terms.

member recall 0.88 · precision 0.04 · train_fit matches 332

## Second-appeal bar on reappraising lower-court facts (rule 0.6, 16 members)

Can a higher appellate court set aside a factual finding of a lower court in a second appeal (or special leave appeal) merely by re‑appraising the evidence?

`{second appeal, appellate court, special leave} x {factual finding, findings of fact, factual title, question of fact, factual issue}`

Across these Supreme Court of India issues, a higher court (High Court or Supreme Court) in a second appeal, special leave appeal, or similar proceeding sets aside or reweighs a factual finding of the lower or first appellate court (on fraud, tenancy, possession, rent tender, title, or value) by reappraising the evidence, without a permissible ground such as an error of law.

member recall 1.00 · precision 0.09 · train_fit matches 188

## Co-sharer adverse possession without clear ouster (rule 12.0, 16 members)

Does a co‑owner/co‑sharer acquire title by adverse possession against the other co‑owners only when there is a clear, open and hostile ouster known to them for the statutory period?

`{co-sharer, co-owner, co-heir, co-heirs, co-sharers, co-owners} x {adverse possession, adverse, ouster, hostile, dispossessed}`

A co-owner, co-heir, or co-sharer in possession of jointly held property seeks to claim title by adverse possession against the other co-sharers, and the courts must decide whether the possession was an open, hostile ouster known to them for the statutory period, as opposed to ordinary exclusive possession or enjoyment.

member recall 0.94 · precision 0.50 · train_fit matches 30

## co-accused acquittal and separable evidence (rule 1.8, 15 members)

Does the acquittal of one co‑accused or the rejection of evidence against some co‑accused automatically invalidate the evidence and conviction of other co‑accused?

`{acquittal of one, acquittal of other, acquitted some of them, rejected the evidence, rejecting the evidence, identification parade, identified him, declaration} x {accused, co-accused, appellants, other accused, participants, alleged participants} x {eyewitness, eyewitnesses, witnesses, independent witness, credible part of the evidence, direct evidence, separable evidence}`

Matches rulings where an acquittal or rejected evidence against some co-accused is tested against the evidence for other accused, including identification and declaration issues, while excluding rulings on injuries, prosecution witness omissions, appellate reversal, and police record reliability.

member recall 0.33 · precision 0.13 · train_fit matches 39 · refined in iteration 2

## Hostile-witness evidence: partisan eyewitness assessed for credibility and corroboration (rule 1.9, 15 members)

Does a declaration of a witness as hostile automatically render the witness's evidence inadmissible or require its wholesale rejection in a criminal case?

`{eyewitness evidence, eyewitnesses, eyewitness account, eyewitness} x {enmity, factional enmity, complainant's group, belonged to the complainant's group, partisan} x {corroborated by other evidence, intrinsic discrepancies, independent and reliable witness, closely scrutinised, nature of the injuries}`

Matches texts where eyewitness evidence is challenged because the witness is aligned with a party group amid enmity, and the court must decide whether that evidence is still credible and corroborated.

member recall 0.07 · precision 1.00 · train_fit matches 1 · refined in iteration 2

## Revisional power to correct factual findings (rent-control) (rule 45.0, 14 members)

When does a statutory rent‑control revisional court have the authority to examine and correct factual findings of a lower authority?

`{revisional court, revisional power, statutory revisional, revisional jurisdiction, revision} x {factual finding, factual issue, reassess, reappraise, jurisdictional error} x {material errors, material subsequent evidence, jurisdictional error, statutory revisional power, may correct, may determine}`

Matches rent-control revisional decisions that address the scope of revisional power over factual findings, including material errors, material subsequent evidence, and jurisdictional error. Excludes concurrent-findings and supervisory-jurisdiction cases.

member recall 0.29 · precision 0.50 · train_fit matches 8 · refined in iteration 2

## Notice omits means of achieving public purpose (need not specify) (rule 3.2, 14 members)

Does the omission of non‑essential particulars (such as whether the public purpose will be achieved by the government or a company, the land’s arable/waste character, the implementing instrumentality, a detailed scheme, specific parcel use, a master‑plan reference, or an explicit urgency statement) invalidate a land‑acquisition notification under the Land Acquisition Act or related statutes?

`{acquisition notice, initial acquisition notice, nature of the proposed acquisition, declaration} x {public purpose, housing society, society's cost, same public purpose, objection} x {need not, specify whether, purpose will be achieved}`

Matches acquisition or notice documents where the public purpose is stated but need not be tied to government or company implementation, and the notice's specificity is at issue. Excludes cases on delay, laches, town-planning schemes, new appeal contentions, and private intermediaries.

member recall 0.14 · precision 0.33 · train_fit matches 6 · refined in iteration 2

## Pending proceedings under repealed statute (rule 11.0, 14 members)

Do legal proceedings that were commenced under a statute before it was repealed continue to be governed by that repealed statute when the repeal does not expressly extinguish or transfer them?

`{proceeding, proceedings} x {law, legislation, enactment, statutory} x {repeal, repealed, repeals, amendment, withdrawal} x {pending, continue, continues, continuation, preserved, preserving, saving, survive, remain}`

A proceeding begun under a law that was later repealed or replaced, and still pending, continues to be governed by that earlier law unless the repeal expressly displaces it or a saving provision directs otherwise.

member recall 1.00 · precision 0.19 · train_fit matches 74

## Jurisdictional nullity objection raised at execution (rule 13.0, 14 members)

Can an executing court entertain an objection that a decree is a nullity because the court that passed it lacked inherent jurisdiction, and under what condition may it refuse execution?

`{execution, executing court, execute, enforced, enforcement, possession suit} x {nullity, inherently lacked, inherent jurisdiction, lacked jurisdiction, without jurisdiction, void} x {decree, award, compensation order, auction, sale}`

A party resists execution of a decree, order, or award by arguing it is a nullity because the issuing body inherently lacked jurisdiction, and the executing court must decide whether that defect is established on the record.

member recall 1.00 · precision 0.26 · train_fit matches 54

## Land vested in State after possession taken; reversal attempts (rule 3.4, 14 members)

Does the State's title to land that has vested in it free from encumbrances after possession is taken under a land acquisition law get divested or reversed by later scheme lapse, repeal, statutory change, withdrawal, re‑acquisition, release request or occupant’s resumption?

`{vested in the State, vesting notification, valid acquisition, surplus land, ceiling regime, free from encumbrances} x {taken into possession, possession had been taken, possession certificate, took possession} x {repeal legislation, restoring the land, former owner, surrender}`

Matches Supreme Court of India matters where land vested in the State free from encumbrances, possession was taken under a land acquisition law, and the owner later seeks reversal through repeal, surrender, or restoration. Excludes resumption, eviction, title-declaration, adverse-possession, and tenancy disputes.

member recall 0.14 · precision 0.33 · train_fit matches 6 · refined in iteration 2

## Revenue entry alone does not establish title (rule 3.6, 14 members)

Does a revenue‑record entry (mutation, patta, occupancy, correction etc.) by itself create, transfer or extinguish ownership title to immovable property?

`{revenue record, revenue entry, revenue entries, mutation, mutated, patta, pattadar, record of rights, acquisition records} x {land, property, site} x {title, ownership, owner}`

Courts repeatedly hold that a revenue-record entry such as a mutation, patta, occupancy entry or correction, without a valid title instrument or other supporting evidence, does not by itself create, transfer or extinguish ownership of land or property.

member recall 1.00 · precision 0.12 · train_fit matches 119

## Earlier eviction or suit proceeding as a bar to a later one (rule 9.3, 14 members)

Does an earlier eviction or related proceeding bar a later eviction proceeding when the earlier proceeding did not finally decide the same issue or was based on a different cause, period, or procedural regime?

`{eviction, suit, petition, proceeding, ejectment} x {earlier, previous, later, concurrent, pending, fresh, another} x {title, possession, default, withdrawn, dismissed, bona fide, occupation, non-use, recovery}`

A later eviction, possession, or ejectment proceeding is challenged as barred by an earlier proceeding that was dismissed, withdrawn, pending, or decided on a different ground, period, title, or procedure.

member recall 1.00 · precision 0.01 · train_fit matches 1088

## Reversal of acquittal on appellate review (rule 5.2, 13 members)

When an appellate court reviews an appeal against an acquittal, what conditions must be satisfied for the court to lawfully reverse the acquittal?

`{High Court, appellate court, reviewing court, higher court} x {acquittal, acquitted, trial court's finding, trial court's view, trial court's assessment} x {review the evidence, reviewing the evidence, reviewed the evidence, reassess, reassessing, entire evidence, evaluating the evidence, considering the evidence, reappraising the evidence}`

An appellate court, usually a High Court, reassesses the evidence in an appeal against a trial court's acquittal, giving due weight to the trial court's findings and the presumption of innocence before deciding whether to reverse.

member recall 1.00 · precision 0.36 · train_fit matches 36

## Suspicious-circumstances will challenge (beneficiary participation or exclusion of heirs) (rule 19.3, 13 members)

When does a will remain valid and probative despite alleged suspicious circumstances such as beneficiary participation or exclusion of natural heirs?

`{will, testamentary instrument, instrument} x {testator, testatrix, beneficiary} x {execution, executed, executing, suspicious, suspicion}`

A testator's will is challenged as suspicious because a beneficiary took part in its execution or natural heirs were excluded, and the court upholds it where due execution, testamentary capacity, and free will are proved and the suspicion is dispelled or explained.

member recall 0.92 · precision 0.14 · train_fit matches 88

## Rent-controlled property valued for municipal or income tax (rule 53.0, 13 members)

When a property is governed by rent‑control legislation, does the annual (or rateable) value for tax assessment have to be limited to the standard/fair rent determinable under that legislation, even if no formal rent fixation order exists?

`{annual value, annual letting value, annual rental value, rateable value, ratable value, annual ratable value, rental value} x {standard rent, fair rent, actual rent, contractual rent, rent payable, rent control, rent-control, rent-controlled} x {municipal, rateable, ratable, assessment, assessed, valuation, property tax, tax authorities}`

Tax authorities assessed rent-controlled premises on an annual or rateable value based on actual or contractual rent, and the question was whether that value must be capped by the standard or fair rent determinable under rent-control law even when no rent was formally fixed.

member recall 1.00 · precision 0.48 · train_fit matches 27

## Sole eyewitness reliability (revised) (rule 1.10, 13 members)

When can the testimony of a sole or single eyewitness be treated as reliable enough to support a conviction?

`{sole eyewitness, single eyewitness, one eyewitness} x {the assault, accused's participation, injuries} x {cross-examined, cross-examination, credibility}`

Best-effort revision based only on the truncated excerpts provided; verify against full texts. Group 1 narrows eyewitness terms to sole/single/one eyewitness, which excludes the unrelated cases' plural or 'eyewitness account' wording. Group 2 adds the literal 'the assault' and 'accused's participation' from the missed case. Group 3 adds 'cross-examined', 'cross-examination', and 'credibility' so the missed case matches on testimony-tested-in-court language.

member recall 0.15 · precision 0.50 · train_fit matches 4 · refined in iteration 2

## Plaint amendment before trial (rule 20.2, 13 members)

When can a plaintiff amend the plaint in a pending civil suit without the amendment being barred?

`{plaint, pleading, pleaded, pleadings} x {amend, amendment, amended, amending}`

Civil suits in which a plaintiff seeks to amend the plaint or pleading, before trial, to change or add relief or facts without altering the suit's nature or causing irremediable prejudice to the opposing party.

member recall 1.00 · precision 0.10 · train_fit matches 133

## Hindu woman's maintenance-based limited interest enlarged to absolute ownership (rule M8, 13 members)

Does a Hindu woman's limited interest in property, granted in recognition of a pre‑existing right to maintenance, become absolute ownership despite any restriction in the granting instrument?

`{will, testamentary, compromise, decree, partition, arbitration, letter, settlement, instrument} x {widow, wife, daughter, woman, women, female Hindu} x {pre-existing, pre-existed, maintenance, in lieu of}`

A Hindu woman holds a limited interest in property, granted by will, decree, compromise, partition, or other instrument in recognition of a pre-existing maintenance right, and the question is whether that interest becomes absolute ownership under the Hindu Succession Act, 1956.

member recall 1.00 · precision 0.29 · train_fit matches 45

## Mortgagee-created tenancy after redemption (rule 38.0, 12 members)

Does a tenancy created by a mortgagee in possession survive the redemption of the mortgage and give the tenant any statutory rent‑control or occupancy protection against the mortgagor?

`{mortgagee, mortgagor, mortgaged} x {redemption, redeemed, redeeming, extinguished, mortgaged} x {tenant, tenancy, tenants, subtenants, possession, inducted, occupants, lease} x {prudent management, rent-control, rent-restriction, statutory right, statutory status, independent right, concurrence, raiyati}`

A tenant inducted by a mortgagee in possession, without the mortgagor's concurrence or an independent statutory right, must yield possession once the mortgage is redeemed or extinguished, and the tenancy does not bind the mortgagor.

member recall 1.00 · precision 0.63 · train_fit matches 19

## Circumstantial-evidence murder conviction requiring a complete chain (rule 7.2, 12 members)

When can a conviction based on circumstantial evidence be sustained?

`{circumstantial evidence, circumstantial, circumstances, proved circumstances, circumstance} x {complete chain, reasonable doubt, innocence, reasonable hypothesis, reasonable explanation}`

Where no eyewitness exists, a conviction rests on proved circumstances (motive, recoveries, forensic or medical findings, conduct after the incident) that must form a complete chain pointing to guilt beyond reasonable doubt and excluding reasonable hypotheses of innocence.

member recall 0.92 · precision 0.26 · train_fit matches 43

## Valid public-purpose acquisition undone by later event (rule 3.3, 12 members)

Does a land acquisition that was validly made for a public purpose remain valid despite subsequent events such as a change in the designated public use, release of the land, diversion to another public purpose, exclusion of other notified land, prior requisition, or a partial quashing of the acquisition for some owners?

`{acquisition, acquire, acquired, acquiring} x {invalidate, preclude, bar, illegal, colourable, quashed} x {change, release, diversion, exclusion, requisition, purpose, attempt, representation, abandoned, permission}`

A land acquisition validly made for a public purpose is challenged on the ground that a later event, such as a change of use, release, diversion, exclusion, requisition, attempt, representation, or abandonment, invalidates it, and the courts hold that the later event does not invalidate the original acquisition.

member recall 1.00 · precision 0.20 · train_fit matches 59

## Retrospective operation of substituted or deleted provisions (rule 11.1, 12 members)

Do amendments that substantively alter rights apply to legal proceedings that were pending when the amendment came into force, unless the amendment expressly or necessarily implies retroactive operation?

`{substituted provision, replaced the earlier provision, replaces an earlier provision, deleted by amendment, amendment did not purport} x {operate retrospectively, expressly or implied, express or implied indication, plain and unmistakable language}`

Matches Supreme Court of India cases where an amendment substitutes or deletes a provision and the question is whether it operates retrospectively to pending proceedings or vested rights, absent express or necessarily implied intent. Excludes cases where the amendment only affects how a pending case is decided, or where retrospectivity is about reclassification, enhanced compensation, res judicata, or eviction protection.

member recall 0.25 · precision 1.00 · train_fit matches 3 · refined in iteration 2

## Retrospective legislative change overtaking a pending appeal or proceeding (rule 11.2, 12 members)

Does an express‑retrospective legislative amendment that is stated to apply to pending proceedings govern a pending appeal (or other pending proceeding) and thereby displace any substantive right or remedy that existed under the earlier law?

`{pending, still pending, remained pending, pending appeal, pending when} x {amendment, legislation, law, enactment, prohibition, ordinance} x {decree, judgment, suit, litigation, petition, application, proceedings}`

A retrospective amendment, enactment, or prohibition that applies to pending matters is used to decide an undecided appeal or proceeding, displacing a right or decree that rested on the earlier law.

member recall 1.00 · precision 0.05 · train_fit matches 229

## Will or codicil execution and attestation proof (rule 19.2, 12 members)

When is the execution and attestation of a will (or codicil) proved under the Indian Succession Act, 1925 and the Indian Evidence Act, 1872?

`{will, codicil, testamentary instrument} x {execution, executed, attested, attesting, attestation} x {signed, signature, proved, proves, proof} x {attesting witness, witnesses, scribe, beneficiary}`

Courts decide whether a testamentary instrument (a will or codicil) was duly executed and attested by proving the testator's signature and the attesting witnesses' signatures, usually through an attesting witness, scribe, or beneficiary.

member recall 1.00 · precision 0.17 · train_fit matches 71

## Retrospective reach of later tenancy and rent-control legislation on accrued rights (rule 11.3, 12 members)

Does a later statute or amendment that alters substantive rights extinguish a right or status that had already accrued before its commencement absent an express or necessarily implied retroactive intent?

`{repealed, amendment, amended, enactment, later law, came into force} x {accrued, acquired, vested, status, protection, substantive rights, entitlement, dispossession} x {tenant, tenancy, landlord, landholders, eviction, ejectment, occupant, mortgagees, rent}`

A later statute, amendment, or repeal changes tenancy, rent, or eviction rights, and the question is whether rights, status, or entitlements that already accrued before it took effect survive, absent express or necessarily implied retrospective intent.

member recall 1.00 · precision 0.09 · train_fit matches 140

