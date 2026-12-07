---
id: TASK-062
title: Finish the A10 rubric pass
status: Done
assignee: []
created_date: '2026-12-07 12:59'
updated_date: '2026-12-07 13:02'
labels: []
dependencies: []
priority: high
ordinal: 62000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The A10 scaffold in f22fbb2 leaves the 17 segment criteria, the five semantic dimensions, and the procedure/constraint sections as TODOs. Write them from the pinned Week 10 materials (assignment-10.md and the W10 requirements), remove the draft marker, extend the prompt tests, and validate.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A10/grading_prompt.md defines criteria for S1-S17 matching assignment_config.py
- [x] #2 The five semantic dimensions and Guardrails carry guidance, in order
- [x] #3 The assignment-specific procedure deltas and constraints sections exist
- [x] #4 The draft scaffold marker is removed
- [x] #5 uv run pytest and markdownlint-cli2 pass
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
Wrote the rubric pass from the pinned Week 10 materials (assignment-10.md, customer-meetings, weekly-report, repository, planning, releases, UAT, visibility, sprint-ceremonies, issue-tracking, and general requirements at 33e889a). Chose 17 segment criteria with Check/met/What-does-not-count/partial/missing/Guardrails, five semantic dimension guidance blocks and Guardrails, and added the assignment-specific procedure deltas (19 steps, ISSUE_CUTOFF 2026-12-06T23:59:59+03:00, Week 10 PR boundary from the A9 snapshot) and constraints. Removed the draft marker. Added four A10 tests: no TODO/draft marker, final report section order, S13 ownership of deletion/shutdown/cleanup, and S11's final disposition. Validation: uv run pytest 509 passed; markdownlint-cli2 clean on A10/grading_prompt.md (repo-wide lint has pre-existing failures in unrelated A8/A9 denis-feedback.md and TODO.md). No A10 submissions exist under itpd-assignments-feedback, so the batch itself is not set up.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
A10/grading_prompt.md is now a complete rubric: 17 segment criteria, 5 semantic dimensions with Guardrails, and procedure/constraint sections, with the draft marker removed. Four A10-specific tests were added. uv run pytest passes (509) and the prompt lints clean.
<!-- SECTION:FINAL_SUMMARY:END -->
