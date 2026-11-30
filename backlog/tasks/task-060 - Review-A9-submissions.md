---
id: TASK-060
title: Review A9 submissions
status: Done
assignee: []
created_date: '2026-11-30 11:07'
updated_date: '2026-11-30 12:30'
labels:
  - feedback
  - A9
dependencies: []
priority: high
type: task
ordinal: 60000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Assignment 9 has six real team submissions (Teams 1, 2, 3, 5, 6, 9) and three empty submission directories (Teams 4, 7, 8) that are non-submissions. No compliance report exists for any A9 team yet, so the batch needs one full review per team against the Week 9 snapshot and cutoff, then one semantic companion per team because A9 defines the Results, Handoff, Plan, Customer loop, and Publication dimensions. The reports must pass validation and privacy checks before the batch gate and extraction regenerate dev.md and feedback_release.csv.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All six A9 compliance reports are written in full review mode with all 15 segments judged at the Week 9 cutoff
- [x] #2 Every report passes scripts/check_compliance_feedback.py, markdownlint-cli2, and the report privacy scan with no findings
- [x] #3 Every A9 team with a final report gets a semantic review companion that passes scripts/check_semantic_feedback.py with its ledger and the companion privacy scan
- [x] #4 The pre-extraction gate passes for all six teams, and A9/extract_feedback.py regenerates dev.md and feedback_release.csv without warnings
- [x] #5 Teams 4, 7, and 8 are reported as non-submissions and no feedback directory is created for them
- [x] #6 The final status counts per team and any resumable failures are recorded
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
Six real A9 submissions were reviewed (Teams 1, 2, 3, 5, 6, 9); Teams 4, 7, and 8 are empty submission directories and were treated as non-submissions, with no feedback directory created for them. No A9 report existed before the batch, so every team got one `full review` against the Week 9 snapshot and `ISSUE_CUTOFF` 2026-11-29T23:59:59+03:00.

Compliance: all six reports were written with all 15 segments judged. Every agent died silently around 14:17 (the documented provider/turn failure mode); each was resumed once in the same session with `record_resume.py` (1/4) and the budget cleared with `--done`. Team 1 had already written and validated its report before dying, so it needed no resume. Teams 2, 3, 5, 6, 9 resumed cheaply from the saved snapshot and dumps, writing payload and rendering incrementally.

Semantic: six `semantic review` companions were written; 123 supported claims, zero conflicts after resolution. Team 5's companion recorded one conflict (S12 `met` vs #31/#32 still carrying the SPRINT-04 milestone and field values). A partial regrade of S12 kept `met` and added an evidence bullet that scopes #31/#32 out of S12 (they are in the closed SPRINT-04 milestone, not SPRINT-09 and not the unscheduled backlog, and remain an S2 finding); the report hash changed, so the companion was rerun in `semantic regrade` mode and the conflict was withdrawn.

Final counts (met/partial/missing/unverified, manual review, semantic adequate/thin/not-yet-adequate):
- Team 1: 0/10/5/0, manual no, 0/0/5
- Team 2: 1/11/3/0, manual yes (missing recording link is an access-check gap for S5), 0/4/1
- Team 3: 6/7/2/0, manual no, 0/1/4
- Team 5: 8/7/0/0, manual no, 1/3/1
- Team 6: 7/8/0/0, manual no, 1/4/0
- Team 9: 3/9/3/0, manual no, 0/2/3

Validation: all six reports pass `check_compliance_feedback.py`; all six companions pass `check_semantic_feedback.py --ledger`; report and companion privacy scans report no findings; `markdownlint-cli2` on the 12 A9 feedback files reports 0 issues; `check_batch_ready.py A9` is ready; `A9/extract_feedback.py` wrote 6 rows to each export with no warnings; `uv run pytest` 499 passed. Repo-wide markdownlint still reports pre-existing errors outside A9 (A4/A5/A8 danila-feedback files and TODO.md), untouched by this batch. Changes are uncommitted in the feedback submodule and the parent checkout.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Graded all six A9 submissions in one compliance batch plus six semantic companions. One silent-turn failure episode per unfinished session was recovered with a single recorded resume, and Team 5's semantic S12 conflict was resolved by a partial regrade and a semantic regrade. All 12 files validate and are privacy-clean, the batch gate is ready, both exports have 6 rows and no warnings, and 499 tests pass.
<!-- SECTION:FINAL_SUMMARY:END -->
