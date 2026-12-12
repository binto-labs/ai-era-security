# Changelog

## 0.3 (2026-12-12)

- **Rule 13 added:** watch for trouble, rehearse your response. P13, pattern 13, controls DR-01 to DR-14. Closes the top gap from the v0.1 review.
- **Rule 14 added:** keep less data, guard what you keep. P14, pattern 14, controls DP-01 to DP-14. Weakest part: no study shows holding less reduces loss, and the AI-specific evidence is mostly vendor data.
- **Sources re-read.** With wider network access, the three v0.2 briefs were checked against opened primaries. 60 findings opened at source, 19 corrected. Every finding now carries an F, P or S marker. ASD and CISA sites still refuse automated readers.
- **Wording changed after verification:** P11, pattern 11 and T9 (the opened studies show people beat chance slightly, and one found training made staff more susceptible); pattern 12 standards list; T4.
- **VR-02 tightened.** Benchmarking found three Baseline rows looser than NCSC NZ and UK NCSC guidance: 72 hours to 48, 7 days to 72 hours, 30 days to 14.
- **CR-06 revised.** It required rotating sender-constrained refresh tokens, which the FAPI 2.0 final profile says not to do.
- **AC-07 and AC-08 retired**, superseded by DR-08 and DR-11. IDs stay in the table, struck through.
- **Theses:** T10 (detection and response) and T11 (data as a liability) proposed.
- **Decision recorded:** Baseline stays one tier. The small-organisation edition covers smaller organisations.

## 0.2 (2026-12-12)

- **Rule 11 added:** design so one fooled person can't cause serious harm. Principle P11, pattern 11, controls HD-01 to HD-12. Adopted because it's a distinct design idea (identity proves who's at the keyboard, not that what they believe is true) and payment controls had no home. Weakest part: AI's measured share of this fraud is small, and no trial evidence that the process controls work.
- **Rule 12 added:** protect the AI itself. Principle P12, pattern 12, controls MS-01 to MS-14. Adopted narrowly. About two thirds is rules 1, 5 and 8 applied to a new asset. The new idea is that data shaping an AI's behaviour needs write control like code. Weakest part: the AI-specific attacks are lab results with no prevalence data.
- **Small-organisation edition added** under `manual/editions/`.
- **Fact-check of v0.1.** Ten errors in cited standards and technical claims fixed in patterns 03, 04, 06, 07, 08, 10 and the VR-02 note. Review, weak controls and ranked gaps in `reviews/`.
- **Theses:** T4 written up from research. T9 (human deception) proposed. Noted that P2 and P4 rest on no thesis.
- **Baseline tier:** note added that most tier-B controls assume IT staff. Not yet restructured.
- **Claude config:** `CLAUDE.md`, three skills (research-sweep, evolve-manual, review-manual), two agent definitions.
- **Caveat:** all new research was by web search only. No primary source was opened in full.

## 0.1 (2026-12-12)

First draft.

- Ten rules across four layers: start here, principles, patterns, controls.
- Evidence folder with tagged copy of the 12 December 2026 assessment and the standing theses (T1–T6 carried, T7–T8 proposed).
- Rule 1 (inventory and attack surface) added to the eight architectural priorities from the assessment. Rule 2 (identity) separated out as its own rule.
- Control catalogue is untested. VR-02 time targets and the EC-02 propagation target are proposals.
