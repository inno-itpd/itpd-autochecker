---
id: TASK-061
title: Refine the A9 feedback batch for accuracy and actionability
status: Done
assignee: []
created_date: '2026-11-30 20:04'
updated_date: '2026-11-30 20:24'
labels:
  - feedback
  - A9
dependencies: []
priority: high
ordinal: 61000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The six A9 compliance reports and their semantic companions were produced in one batch and pass the checkers, but they have not had a second evidence-backed pass. Re-audit every segment in full regrade mode against the saved snapshot and evidence, correct any wrong status, target, or claim, and tighten the student-facing prose and grounded next steps. Then regrade the semantic companions because every report hash changes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All six A9 compliance reports are re-audited in full regrade mode against the saved SHA and saved evidence, with every status change backed by a verified artifact
- [x] #2 Every report still passes scripts/check_compliance_feedback.py and markdownlint-cli2, and the report privacy scan reports no findings
- [x] #3 Each report hash is refreshed in its semantic companion via semantic regrade, and every companion passes scripts/check_semantic_feedback.py with its ledger
- [x] #4 The pre-extraction gate passes for all six teams, and A9/extract_feedback.py regenerates dev.md and feedback_release.csv without warnings
- [x] #5 The batch diff is reviewed for unexplained status churn, and the final status counts per team are recorded
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are satisfied
- [x] #2 `uv run pytest` passes
- [x] #3 `markdownlint-cli2` passes on the changed Markdown
- [x] #4 Implementation notes record the decisions made and the validation results
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Six full regrades ran in parallel against each team's saved SHA, with the snapshot refetched into an emptied `snapshot/` and `summary.md` / `evidence.sqlite` rebuilt from the saved dumps. Each report was rebuilt through its payload and rendered last.

Compliance: three evidence-backed status changes. Team 3 S8 `met -> partial` (the quality-plan table's Evidence cells link concrete runs/PRs, and the rubric requires the testing plan on every row) and S12 `partial -> missing` (the `SPRINT-09` milestone is still `open` at the cutoff; I re-verified `state=open`, `closed_at=null` against the GitHub API, which matches the prompt's explicit missing bullet). Team 5 S8 `met -> partial` (QR-01/QR-03/QR-06 merge the plan's `Checked` `None` and `Planned for sprint` cells into `None; moved to SPRINT-10` instead of the required `—`). Teams 1, 2, 6, and 9 held every status.

Corrections: about 42 across the six reports, covering wrong targets (Team 1 `docs/project-plan.md#sprint-09` heading, MLS claim, Team 6 release-object date read as tag time, Team 9 S1 due-date caveat and #162 milestone timing), withdrawn shortfalls (Team 1 S10 deck/reflection and S15, Team 2 S3 and S7, Team 5 S6), and new verified findings (Team 2 S8 row grouping, Team 3 issue #452 and #438 dispositions, Team 5 S4 first-commit timing, Team 6 S11 push time and S13 retrospective/velocity timing). Teams 1, 2, and 6 also gained the `## Suggested next steps` section the other three reports already had, so all six render the same section set.

Semantic: six `semantic regrade` companions, 118 supported claims, zero conflicts, every ledger hash matching its refreshed report. One verdict moved: Team 5 Plan `thin -> not yet adequate`, re-grounded on the corrected S8 and the review testing the pre-sprint build. The other five teams' verdicts held after re-verification. Team 5's earlier S12 conflict stayed withdrawn.

Resumes: Team 5 spent one resume in a new episode (recorded, then `--done`) for the targeted S8 partial regrade; the other five sessions needed none. No duplicate writers ran.

Final counts (met/partial/missing/unverified, manual review, semantic adequate/thin/not yet adequate):
- Team 1: 0/10/5/0, no, 0/0/5
- Team 2: 1/11/3/0, yes, 0/4/1
- Team 3: 5/7/3/0, no, 0/1/4
- Team 5: 7/8/0/0, no, 1/2/2
- Team 6: 7/8/0/0, no, 1/4/0
- Team 9: 3/9/3/0, no, 0/2/3

Validation: all six reports pass `check_compliance_feedback.py`, all six companions pass `check_semantic_feedback.py --ledger`, report/companion/ledger privacy scans report no findings, `markdownlint-cli2` on the 13 A9 Markdown files reports 0 issues, `check_batch_ready.py A9` is ready for all six, `A9/extract_feedback.py` wrote 6 rows to each export with no warnings, and `uv run pytest` passes 499. `dev.md` and `feedback_release.csv` differ from the batch only in the three status cells and the refreshed summaries; no gaps flag changed and Team 2 still needs manual review. Changes are uncommitted in the feedback submodule; the parent checkout is unchanged apart from the submodule pointer.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Re-audited all six A9 reports in full regrade mode and regraded all six semantic companions. Three verified status corrections (Team 3 S8 and S12, Team 5 S8), about 42 claim corrections, one semantic verdict movement (Team 5 Plan), zero conflicts. All 12 files validate and are privacy-clean, the gate is ready, both exports regenerated with 6 rows and no warnings, and 499 tests pass.
<!-- SECTION:FINAL_SUMMARY:END -->
