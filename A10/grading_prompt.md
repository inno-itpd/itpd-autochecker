# Assignment 10 Grading Criteria

> **Draft scaffold — not yet a rubric.**
> The segment contract below is fixed, but the per-segment criteria are still to be written from `A10/itpd/assignments/assignment-10.md` and the pinned Week 10 requirements.
> Do not run a compliance review against this file until the draft marker is removed.

This rubric is for the compliance agent that reviews ITPD Assignment 10 team submissions.
ITPD assigns no points: each segment gets one status, `met`, `partial`, `missing`, or `unverified`, and an `Evidence gaps: yes|no` flag, per `docs/compliance-feedback-format.md`.
The instructor assigns the grade from the statuses and the evidence, so this rubric never proposes a grade, a score, or a late penalty.
The shared rules live in `docs/grading-policy.md`: evidence states, verified absence, blocked and conflicting artifacts, snapshot resolution, live GitHub evidence through `gh api`, the single access check for consumer-hosted media, privacy, undeclared deviations, and rule applicability by `Since:` marker.
This file states only what is specific to Assignment 10 and does not repeat those rules.

Week 10 closes the project.
The team plans the final sprint, rewrites the root `README.md` for product users, cuts and deploys `REL-10`, prepares `handoff.md`, and holds the Sprint 10 review and handoff in person.
At the handoff the customer re-runs the active UATs on `REL-10`, the team settles the threshold goals that are still open, and the customer gives the handoff decision.
After the meeting the team records the handoff, writes the final report and the project reflection, closes the sprint and both milestones, clears and unschedules every open issue, freezes the product, deletes its private usability data, shuts down the university VM, closes its pull requests, and submits Submission 10 from the final `main` commit.
The final report, the reflection, `handoff.md`, and the final repository state are the week's deliverables; the pitch deck and the individual reflection are Week 11's and are never Assignment 10 shortfalls.

## Authoritative sources

All paths are in the course-materials submodule, pinned at itpd commit `33e889a8617d04a1c31c4ab395c75cf15224ad4e`.
If the checked-out submodule differs from that commit, read each file with `git -C A10/itpd show 33e889a8617d04a1c31c4ab395c75cf15224ad4e:<path>`.

- `A10/itpd/assignments/assignment-10.md` — the student-facing brief: Parts 1–6, What Good Looks Like, the repository report, the Moodle report, the submission procedure, and the checklist.
- `A10/itpd/requirements/customer-meetings-requirements.md` — the final in-person review, the handoff and its `handoff.md` rows, the 60-minute script, the meeting report, and the transcript.
- `A10/itpd/requirements/weekly-report-requirements.md` — the final report, the threshold-of-success results table, the project reflection, the AI usage report, declaring deviations, and the Submission 10 wrapper.
- `A10/itpd/requirements/repository-requirements.md` — the root `README.md`, permalinks and snapshots, the environments and the VM shutdown, the final repository state, and the code freeze.
- `A10/itpd/requirements/planning-requirements.md` — the `SPRINT-10` plan, the `#### REL-10` block, the release fields, the milestones, and the threshold of success.
- `A10/itpd/requirements/releases-requirements.md` — `CHANGELOG.md`, Semantic Versioning, the protected tag, the release body, and the final release.
- `A10/itpd/requirements/user-acceptance-tests-requirements.md` — the handoff UAT session, the test record's `SPRINT-10` column and run rows, and the missing-handoff rule.
- `A10/itpd/requirements/visibility-requirements.md` — the Week 10 privacy rules and deleting private usability data.
- `A10/itpd/requirements/sprint-ceremonies-requirements.md` — the final sprint planning, refinement, retrospective, and its final-sprint rule.
- `A10/itpd/requirements/issue-tracking-requirements.md` — the final issue disposition, the milestone closes, and the handoff's Issues-page link.
- `A10/itpd/requirements/general-requirements.md` — the final report and reflection terms, artifact locations, and traceability into Week 10.
- `A10/itpd/guides/final-sprints.md` — the method for planning Sprint 10, releasing the MVP, conducting the handoff, recording the results, writing the reflection, and closing the sprint.
- `A10/itpd/course/syllabus.md` — the Week 10 objectives and deliverables, the Friday 27 November to Thursday 3 December class week, the Sunday 6 December deadline, and the Week 11 exam.
- `A10/itpd/course/rules.md` — the course contract, the AI policy, the submission channel, and the deadline policy.

Apply every rule marked `**Since: W1**` through `**Since: W10**`.
No later marker exists in the pinned materials: Week 11 is the final exam and the individual reflection and peer evaluation, and their absence is never an Assignment 10 shortfall.

## Assignment parameters

- Report title: `# Assignment 10 Compliance Feedback`
- Week: `W10`
- Course materials: `A10/itpd` at `33e889a8617d04a1c31c4ab395c75cf15224ad4e`
- Primary index artifact: `reports/week-10/README.md` at the snapshot, as named in Assignment Report In The Repository and in Moodle item 2 of `assignment-10.md`.
- Week window: from Friday 27 November 2026, 00:00 Innopolis time, `2026-11-27T00:00:00+03:00`.
  The syllabus gives the Week 10 class week as 27 November to 3 December 2026; `SPRINT-10` starts on Monday 30 November 2026, and the window runs from that Friday to `ISSUE_CUTOFF`.
- Soft deadline: none; Submission 10 has a single hard cutoff and no late submission window, as `course/syllabus.md`, `course/rules.md`, and `assignments/assignment-10.md` state.
- Hard deadline: Sunday 6 December 2026, 23:59, as the pinned `course/syllabus.md`, `course/rules.md`, and `assignments/assignment-10.md` state it.
- No per-team deadline override exists for Week 10: every team's deadline is Sunday 6 December 2026, 23:59.
- `ISSUE_CUTOFF`: `2026-12-06T23:59:59+03:00` for every team.
  Every later reference to `ISSUE_CUTOFF` means that cutoff, and `**Evidence:**` states the cutoff used.
- There is no later sprint: `SPRINT-10` is the final sprint, its `**Actual Velocity:**` sentence says so, and unfinished work stays open in the unscheduled product backlog.
- The time zone is not stated in the materials; read every deadline as Innopolis time (UTC+3).
- Submission inputs: the Moodle PDF under `itpd-assignments-feedback/A10/submissions/<team_dir>/`; the Moodle export carries no ZIP, so the snapshot upload to Moodle is not judged.
  The snapshot is fetched from GitHub at the permalink SHA into `itpd-assignments-feedback/A10/work/<team_dir>/snapshot/`.
- Live artifact families: the story and task issues with their types, field values, comments, timelines, and edit history; repository labels; pull requests with their reviews, files, and closing references; Actions runs of the link check, the Markdown check, `actionlint`, and the product code; the repository's tags and releases; the sprint GitHub milestones; the Sprint 10 review and handoff recording; and the university VM's deployed build, read from the review record and the PDF because it needs the university network.
- Story and task issues, their types, their field values, their milestones, and the labels are not in the snapshot, so they are read live and judged as of `ISSUE_CUTOFF`.
  An issue opened after the snapshot commit but by `ISSUE_CUTOFF` counts.
- Tags, releases, and milestones are read live and judged as of `ISSUE_CUTOFF` too.
  An issue-field value has no history in the API: read the current value and read the issue's timeline for what changed after `ISSUE_CUTOFF`, and say so in `**Evidence:**` when the timeline cannot settle it.
- The private usability-data repository, the recordings folder, the Sprint 10 recording, the production and dashboard addresses, and the credentials are private or Moodle-only.
  Judge them from the handoff, the final report, the reflection, the UAT record, and the Moodle PDF's links and access instructions; make the single access check of `docs/grading-policy.md#consumer-hosted-media` only when the agent has the access to reach them, and treat an unverifiable access claim as an evidence gap for that check, not as a shortfall.
- The deletion of the private usability data and the university VM shutdown are judged from the handoff, the dated confirmation in the PDF, and the repository's link cleanup; an unverifiable deletion claim is an evidence gap for that check, not a shortfall.

The segments, in order:

- S1: Sprint plan and milestones
- S2: Backlog refinement and task scheduling
- S3: User-facing README
- S4: Sprint 10 review and handoff script
- S5: Handoff package
- S6: Sprint 10 review and UAT re-run
- S7: Meeting report, decisions, and transcript
- S8: UAT results and run history
- S9: Threshold of success results
- S10: REL-10 release
- S11: Sprint close and issue disposition
- S12: Final repository state and code freeze
- S13: Private data deletion, VM shutdown, and link cleanup
- S14: Retrospective
- S15: AI usage
- S16: Final report and submission
- S17: Project reflection

### Segment overview

Every checklist item, or named part of one, and every coverage-table row, or named part of one, of `assignment-10.md` maps to exactly one segment, and a shortfall is reported only in the segment that owns it.
The mapping below is the fixed contract for the rubric pass.

| Segment | Covers |
|---------|--------|
| S1: Sprint plan and milestones | Part 1 item 1's `SPRINT-10` plan section and its GitHub milestone; the sprint-planning part of the checklist item "Sprint 10 planned with its planned velocity, the user README rewritten and the in-person handoff scheduled" |
| S2: Backlog refinement and task scheduling | Part 1 item 1's refinement and task scheduling: `REL-10`, the review and handoff, the UAT re-run, the final report, the reflection, the README rewrite, the final repository state, the retrospective, and the AI usage; the scheduling part of the same checklist item |
| S3: User-facing README | Part 1 item 3's root `README.md` rewrite and the placeholder `reports/week-10/README.md`; the `User-facing README` coverage row and the README part of the checklist item "Sprint 10 planned with its planned velocity, the user README rewritten and the in-person handoff scheduled" |
| S4: Sprint 10 review and handoff script | Part 2 item 3 and Part 3 item 1's agenda; the `Meeting script` coverage row and the handoff-scheduling and script parts of the first two checklist items |
| S5: Handoff package | Part 2 item 2, Part 4 item 1's handoff completion, and Part 6 item 8's Issues-page link; the `handoff.md` rows, the `## Handoff results` link, and the limitations and Issues-page part of the checklist item "Handoff, UAT record, threshold goals and release block updated from available evidence" |
| S6: Sprint 10 review and UAT re-run | Part 3 items 2 and 3; the `UAT re-run` coverage row and the meeting-evidence part of the checklist item "Meeting report records the available UAT evidence, the customer's handoff decision and follow-up on earlier action points and questions" |
| S7: Meeting report, decisions, and transcript | Part 3 item 4; the `Meeting report` and `Meeting transcript` rows and the report and transcript parts of the same checklist item |
| S8: UAT results and run history | Part 4 item 1's UAT half; the `SPRINT-10` column and run rows of the test record; the UAT-record part of the checklist item "Handoff, UAT record, threshold goals and release block updated from available evidence" |
| S9: Threshold of success results | Part 3 item 3 and Part 4 item 1's threshold half; the `## Threshold of success results` section and the threshold part of the same checklist item |
| S10: REL-10 release | Part 2 item 1 and Part 4 item 2; the `REL-10` coverage row and the release and release-block parts of the checklist items |
| S11: Sprint close and issue disposition | Part 4 item 3's actual velocity and Part 6 items 6 and 7; the issue-disposition part of the checklist item "Final artifacts merged with no open pull request, both sprint milestones closed, and every open issue unscheduled" |
| S12: Final repository state and code freeze | Part 6 item 5; the `Final repository state` coverage row and the repository evidence the `Repository evidence` row links; the artifacts, no-open-PR, main-green, and tag-protection part of the same checklist item |
| S13: Private data deletion, VM shutdown, and link cleanup | Part 6 items 1–4; the checklist item "VM shut down, team-controlled private usability data deleted, earlier links replaced on `main`" |
| S14: Retrospective | Part 4 item 3's retrospective; the `Sprint retrospective` coverage row |
| S15: AI usage | Part 4 item 3's AI usage report; the `AI usage` coverage row |
| S16: Final report and submission | Part 4 item 4 and Part 6 item 9; Assignment Report In The Repository, Assignment Report On Moodle, and the Submission Procedure; the `Final report` and `Moodle PDF` checklist items |
| S17: Project reflection | Part 5; the `Project reflection` coverage row and the reflection checklist item |

The coverage-table rows map to the segment that judges the artifact in the row.
Whether the table has each row, and whether each row links, is judged in S16.
S3 owns the root README, S5 the handoff package, S8 the UAT record's run history, and S9 the final threshold table.
S11 owns the milestone closes and the issue disposition, and S12 the frozen repository state.
S13 owns the deletion, the VM shutdown, and the link cleanup.
S14 owns the final retrospective, and S17 the project reflection.

## Status guide

TODO: per-segment criteria pending the rubric pass.
Each segment below keeps its number and name from `tools/autochecker/assignment_config.py`, and its criteria must use the status vocabulary of `docs/compliance-feedback-format.md` and the evidence states of `docs/grading-policy.md`.

### S1 — Sprint plan and milestones

TODO: criteria pending.

### S2 — Backlog refinement and task scheduling

TODO: criteria pending.

### S3 — User-facing README

TODO: criteria pending.

### S4 — Sprint 10 review and handoff script

TODO: criteria pending.

### S5 — Handoff package

TODO: criteria pending.

### S6 — Sprint 10 review and UAT re-run

TODO: criteria pending.

### S7 — Meeting report, decisions, and transcript

TODO: criteria pending.

### S8 — UAT results and run history

TODO: criteria pending.

### S9 — Threshold of success results

TODO: criteria pending.

### S10 — REL-10 release

TODO: criteria pending.

### S11 — Sprint close and issue disposition

TODO: criteria pending.

### S12 — Final repository state and code freeze

TODO: criteria pending.

### S13 — Private data deletion, VM shutdown, and link cleanup

TODO: criteria pending.

### S14 — Retrospective

TODO: criteria pending.

### S15 — AI usage

TODO: criteria pending.

### S16 — Final report and submission

TODO: criteria pending.

### S17 — Project reflection

TODO: criteria pending.

## Semantic feedback

`agent-semantic-feedback.md` is the optional companion file defined in `docs/semantic-feedback-format.md`.
The semantic agent writes it after the compliance report is final.
The compliance agent does not write the companion file.
The semantic agent starts from the report as a map, verifies each claim its verdict rests on against the snapshot at the saved SHA or the saved evidence, and never edits `agent-compliance-feedback.md`.
It never changes a status, an `Evidence gaps` flag, `Manual review required`, the overall assessment, or the grade; a segment may be `met` while its dimension is `thin`.

The five dimensions, in this order:

| Dimension | Segments | The question |
|-----------|----------|--------------|
| Results | S8, S9, S10 | Do the UAT re-run, the final threshold results, and the released MVP support the handoff outcome the team claims, and are failed and not-run checks presented honestly? |
| Handoff | S5, S7 | Does the package and the meeting give the customer a route from the MVP to the setup, deployment, limitations, and the live Issues page? |
| Plan | S1, S2, S11, S12, S14 | Is the final sprint a forecast the team could steer by, and does its close leave a frozen repository with no open work that is not deliberately open? |
| Customer loop | S4, S6 | Did the script prepare the final review, and did the handoff actually test `REL-10` with the customer and settle the acceptance decision? |
| Publication | S3, S13, S15, S16, S17 | Can a reader who trusts the final snapshot find the MVP, the handoff, the reflection, the deletion record, and the final repository state? |

### Results

TODO: dimension guidance pending.

### Handoff

TODO: dimension guidance pending.

### Plan

TODO: dimension guidance pending.

### Customer loop

TODO: dimension guidance pending.

### Publication

TODO: dimension guidance pending.

### Guardrails

TODO: dimension guardrails pending.
