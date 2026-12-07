# Assignment 9 Grading Criteria

This rubric is for the compliance agent that reviews ITPD Assignment 9 team submissions.
ITPD assigns no points: each segment gets one status, `met`, `partial`, `missing`, or `unverified`, and an `Evidence gaps: yes|no` flag, per `docs/compliance-feedback-format.md`.
The instructor assigns the grade from the statuses and the evidence, so this rubric never proposes a grade, a score, or a late penalty.
The shared rules live in `docs/grading-policy.md`: evidence states, verified absence, blocked and conflicting artifacts, snapshot resolution, live GitHub evidence through `gh api`, the single access check for consumer-hosted media, privacy, undeclared deviations, and rule applicability by `Since:` marker.
This file states only what is specific to Assignment 9 and does not repeat those rules.

Week 9 closes the product against the customer's journeys and begins the handoff.
The week defines three user acceptance tests, deploys the Sprint 9 increment on the university VM, and has the customer run the tests, or observes the team run them live, at the in-person Sprint Review.
The review also reads the recorded quality plan results, settles every threshold goal the evidence can settle, and asks what the customer expects to receive at the handoff.
Sprint 9 then closes around the review: the UAT results and the threshold outcomes are recorded, `REL-09` is cut, the sprint's actual velocity and retrospective are written, and the Week 9 report records what is ready for the handoff and what Sprint 10 still needs.
The pitch deck, the final handoff, the project reflection, and the final repository state are Week 10 and Week 11 deliverables, and their absence from an Assignment 9 submission is never a shortfall.

## Authoritative sources

All paths are in the course-materials submodule, pinned at itpd commit `33e889a8617d04a1c31c4ab395c75cf15224ad4e`.
If the checked-out submodule differs from that commit, read each file with `git -C assignments/A9/itpd show 33e889a8617d04a1c31c4ab395c75cf15224ad4e:<path>`.

- `assignments/A9/itpd/assignments/assignment-9.md` — the student-facing brief: Parts 1–4, What Good Looks Like, the repository report, the Moodle report, the submission procedure, and the checklist.
- `assignments/A9/itpd/requirements/user-acceptance-tests-requirements.md` — where the UAT record lives, the three initial tests and their replacement, the test record's fields, the run table, the two review sessions, the Sprint 10 rerun, and the full example.
- `assignments/A9/itpd/requirements/weekly-report-requirements.md` — the weekly public report, the quality plan results, the threshold review, the AI usage report, declaring deviations, and the Submission 9 wrapper.
- `assignments/A9/itpd/requirements/customer-meetings-requirements.md` — the meeting artifacts, every meeting's rules, showing working software, the final reviews, the permission questions, the script, the report, and the transcript.
- `assignments/A9/itpd/requirements/planning-requirements.md` — `docs/project-plan.md` and `docs/threshold-of-success.md`: the `SPRINT-09` and `SPRINT-10` sections and their fields, the `REL-09` block, the quality requirement testing plan, and the threshold review rules.
- `assignments/A9/itpd/requirements/releases-requirements.md` — `CHANGELOG.md`, Semantic Versioning, tags and their protection, the release title, the upgrade note, and the `Full changelog` line.
- `assignments/A9/itpd/requirements/repository-requirements.md` — the environments and the Sprint 9 deployment, permalinks and snapshots, and the final repository state that Week 10 owns.
- `assignments/A9/itpd/requirements/visibility-requirements.md` — the sensitive-information reference, the Week 9 visibility table, the usability-data repository, and the plan for deleting private usability data.
- `assignments/A9/itpd/requirements/general-requirements.md` — artifact locations, the `UAT-nn` identifier rules, the Week 9 report table, and the handoff terminology.
- `assignments/A9/itpd/requirements/issue-tracking-requirements.md` — scheduling, the UAT task issues, and the Sprint 9 close's issue disposition.
- `assignments/A9/itpd/requirements/task-issues-requirements.md` — the task issue's form, acceptance criteria, `Responsible` and `Accountable`, and closing pull request.
- `assignments/A9/itpd/requirements/sprint-ceremonies-requirements.md` — the Sprint 9 planning and refinement, the Sprint Review, and the retrospective.
- `assignments/A9/itpd/requirements/quality-requirements-requirements.md` — the `QR-nn` file, the `QRT-nn` test, its levels, and the testing plan's evidence.
- `assignments/A9/itpd/requirements/decisions-requirements.md` — the `DEC-nnn` entry and how a decision is quoted.
- `assignments/A9/itpd/guides/final-sprints.md` — the method for the Sprint 9 plan, script, review, results, release, and close.
- `assignments/A9/itpd/course/syllabus.md` — the Week 9 objectives and deliverables, the Friday 20 November to Thursday 26 November class week, the Sunday 29 November deadline, and the Week 10 deadline.
- `assignments/A9/itpd/course/rules.md` — the course contract, the AI policy, the submission channel, and the deadline policy.

Apply every rule marked `**Since: W1**` through `**Since: W9**`.
A rule marked `**Since: W10**` is outside this rubric: the final handoff package, the final report, the project reflection, the UAT rerun at the handoff, the deletion of private usability data, the code freeze, and the final repository state are Week 10 deliverables.
Their absence is never an Assignment 9 shortfall, and the same rule is never borrowed to grade a Week 9 artifact.

## Assignment parameters

- Report title: `# Assignment 9 Compliance Feedback`
- Week: `W9`
- Course materials: `assignments/A9/itpd` at `33e889a8617d04a1c31c4ab395c75cf15224ad4e`
- Primary index artifact: `reports/week-09/README.md` at the snapshot, as named in Assignment Report In The Repository and in the Moodle item 2 of `assignment-9.md`.
- Week window: from Friday 20 November 2026, 00:00 Innopolis time, `2026-11-20T00:00:00+03:00`.
  The syllabus gives the Week 9 class week as 20 to 26 November 2026; the review may be held through the days after the class week, and the submission is due on Sunday 29 November.
- Soft deadline: none; `course/rules.md` gives every group submission its deadline, and `course/syllabus.md` and `assignments/assignment-9.md` state Sunday 29 November 2026 at 23:59.
- Hard deadline: Sunday 29 November 2026, 23:59, as the pinned `course/syllabus.md` and `assignments/assignment-9.md` state it.
  Week 9 is the Sunday deadline the syllabus gives the final sprint weeks; no per-team override exists.
- No per-team deadline override exists for Week 9: every team's deadline is Sunday 29 November 2026, 23:59.
- `ISSUE_CUTOFF`: `2026-11-29T23:59:59+03:00` for every team.
  Every later reference to `ISSUE_CUTOFF` means that cutoff, and `**Evidence:**` states the cutoff used.
- Hard deadline of the following week: Sunday 6 December 2026, 23:59, the Submission 10 cutoff `course/syllabus.md` gives and the due date `SPRINT-10`'s GitHub milestone carries.
  `SPRINT-10` starts on Monday 30 November 2026, after the Sprint 9 close.
  An action point due in Week 10 carries a date from 27 November through 6 December 2026.
- The time zone is not stated in the materials; read every deadline as Innopolis time (UTC+3).
- Submission inputs: the Moodle PDF under `itpd-assignments-feedback/A9/submissions/<team_dir>/`; the Moodle export carries no ZIP, so the snapshot upload to Moodle is not judged.
  The snapshot is fetched from GitHub at the permalink SHA into `itpd-assignments-feedback/A9/work/<team_dir>/snapshot/`.
- Live artifact families: the story and task issues with their types, field values, comments, timelines, and edit history; repository labels; pull requests with their reviews, files, and closing references; Actions runs of the link check, the Markdown check, `actionlint`, and the product code; the repository's tags and releases; the sprint GitHub milestones; the Sprint Review's Moodle recording link; and the university VM's deployed build, read from the review record and the PDF because it needs the university network.
- Story and task issues, their types, their field values, their milestones, and the labels are not in the snapshot, so they are read live and judged as of `ISSUE_CUTOFF`, per [procedure step 5](#assignment-specific-procedure-deltas).
  An issue opened after the snapshot commit but by `ISSUE_CUTOFF` counts.
- Tags, releases, and milestones are read live and judged as of `ISSUE_CUTOFF` too.
  An issue-field value has no history in the API: read the current value and read the issue's timeline for what changed after `ISSUE_CUTOFF`, and say so in `**Evidence:**` when the timeline cannot settle it.
- The private usability-data repository, the recordings folder, the Sprint Review recording, and the deployed university-VM address and credentials are private or Moodle-only.
  Judge them from the UAT record, the meeting report, the week report, and the Moodle PDF's links and access instructions; make the single access check of `docs/grading-policy.md#consumer-hosted-media` only when the agent has the access to reach them, and treat an unverifiable access claim as an evidence gap for that check, not as a shortfall.
- The deletion plan in the PDF is a Week 9 item; deleting the private usability data is a Week 10 action, and the data may still exist when the Week 9 snapshot is taken.

The segments, in order:

- S1: Sprint plan and milestones
- S2: Backlog refinement and task scheduling
- S3: UAT definitions and index
- S4: Sprint 9 review script
- S5: Sprint 9 review and UAT runs
- S6: Meeting report, decisions, and transcript
- S7: UAT results and run history
- S8: Quality plan results
- S9: Threshold review
- S10: Handoff preparation
- S11: REL-09 release
- S12: Sprint close and issue disposition
- S13: Retrospective
- S14: Week report and submission
- S15: AI usage

### Segment overview

Every coverage-table row, or named part of a row, and every checklist item, or named part of a checklist item, of `assignment-9.md` has one owning segment; a checklist item quoted by several rows is judged part by part, and a shortfall is reported only in the segment that owns the part.

| Segment | Covers |
|---------|--------|
| S1: Sprint plan and milestones | Part 1 items 1 and 3; the Sprint plan row's `SPRINT-09` and `SPRINT-10` sections; the plan's `### SPRINT-09` goal, `**Due:**`, `**Sprint Backlog:**`, and `**Planned Velocity:**`, and `### SPRINT-10`'s provisional goal, `**Due:**`, and empty `#### REL-10`; the checklist item "Sprint 9 planned, Sprint 10 created provisionally and the in-person review held by 29 November" |
| S2: Backlog refinement and task scheduling | Part 1 items 2 and 4; the scheduled product stories, the three UAT definitions and their live run, handoff preparation, quality plan results, threshold review, release, Week 9 report, retrospective, and AI usage; the checklist item "Sprint 9 planned, Sprint 10 created provisionally and the in-person review held by 29 November" |
| S3: UAT definitions and index | Part 2 item 1; the UAT record row; the checklist item "`UAT-01` through `UAT-03` defined and the meeting script written before the review" |
| S4: Sprint 9 review script | Part 2 item 2 and Part 3 item 1; the Meeting script row; the checklist item "`UAT-01` through `UAT-03` defined and the meeting script written before the review" |
| S5: Sprint 9 review and UAT runs | Part 3 items 2 and 3; the Sprint 9 UAT run row; the checklist item "Meeting report records the reviewed build, UAT outcomes with their runners, decisions, and follow-up on earlier action points and questions, with a transcript or the reason there is none" |
| S6: Meeting report, decisions, and transcript | Part 3 item 4; the Meeting report and Meeting transcript rows; the checklist item "Meeting report records the reviewed build, UAT outcomes with their runners, decisions, and follow-up on earlier action points and questions, with a transcript or the reason there is none" |
| S7: UAT results and run history | Part 4 item 1's UAT half; the UAT record and Sprint 9 UAT run rows; the checklist item "UAT index, run history and threshold goals updated, `REL-09` published and recorded, and Sprint 9 closed with actual velocity, retrospective and AI usage" |
| S8: Quality plan results | Part 3 item 3's recorded quality plan discussion, Assignment Report In The Repository item 2, and the quality-plan-results requirement |
| S9: Threshold review | Part 4 item 1's threshold half, Assignment Report In The Repository item 3, and the threshold-review requirement |
| S10: Handoff preparation | Part 3 item 3's handoff-expectations question, Assignment Report In The Repository item 4; the handoff-preparation part of the checklist item "Week 9 report includes the summary, quality plan results, threshold review, handoff preparation and evidence links" |
| S11: REL-09 release | Part 4 item 2; the `REL-09` row; the checklist item "UAT index, run history and threshold goals updated, `REL-09` published and recorded, and Sprint 9 closed with actual velocity, retrospective and AI usage" |
| S12: Sprint close and issue disposition | Part 4 item 4's unfinished-issue return and milestone close, and the actual-velocity half of Part 4 item 3; the Sprint plan row's close |
| S13: Retrospective | Part 4 item 3's retrospective; the Sprint retrospective row; the checklist item "UAT index, run history and threshold goals updated, `REL-09` published and recorded, and Sprint 9 closed with actual velocity, retrospective and AI usage" |
| S14: Week report and submission | Assignment Report In The Repository items 1, 5–9 and Assignment Report On Moodle; the Submission Procedure; the summary and evidence-links parts of the checklist item "Week 9 report includes the summary, quality plan results, threshold review, handoff preparation and evidence links", the checklist item "Moodle PDF includes the private access details, deletion plan and review evidence", and the PDF part of the checklist item "PDF and ZIP snapshot submitted with a permalink to the same `main` commit" |
| S15: AI usage | Part 4 item 3's AI usage report; the AI usage row; the checklist item "UAT index, run history and threshold goals updated, `REL-09` published and recorded, and Sprint 9 closed with actual velocity, retrospective and AI usage" |

The coverage-table rows map to the segment that judges the artifact in the row.
Whether the table has each row, and whether each row links, is judged in S14.
S8 owns the `## Quality plan results` section and its table, S9 owns the `## Threshold review` section, and S10 owns the `## Handoff preparation` section; S14 owns the summary, the coverage table, the contribution table, the repository evidence, the deviations, the privacy line, and the Moodle PDF.
S3 owns the UAT definitions and S7 their run history; S5 owns the review at which the runs happened, and S6 the report that records them.
S10 owns the handoff preparation, including the report's `## Handoff preparation` section.
S11 owns the tag, its protection, the release body, the changelog, and the plan's block.
S12 owns the actual velocity, the unfinished issues' disposition, and the milestone's close, and S13 the retrospective.

## Status guide

Use the status vocabulary of `docs/compliance-feedback-format.md` and the evidence states of `docs/grading-policy.md`.
A segment is `met` only when every `met` criterion below holds on verified evidence.
A segment is `partial` when its core artifact exists and at least one verified shortfall remains.
A segment is `missing` when the `missing` criterion below holds.
A segment is `unverified` when its core evidence could not be read, such as S11 when the tags and releases cannot be read at all, or S5 when the review cannot be reached and neither the report nor the PDF settles whether it took place.
Recommended items and the What Good Looks Like points are quality notes for the instructor, and they never cause a shortfall unless they coincide with a Required rule.

### S1 — Sprint plan and milestones

**Check:**

- `docs/project-plan.md`'s `### SPRINT-09` and `### SPRINT-10` sections in the snapshot.
- `milestones.json` and the raw `gh api "repos/$REPO/milestones?state=all&per_page=100"` for `SPRINT-09` and `SPRINT-10`, their due dates, their states, and the issues in each.
- `issue-fields.json` for the `Story Points` of the product stories scheduled in `SPRINT-09`.
- `reports/week-08/README.md` and the plan's provisional `SPRINT-09` goal, for the target the week inherits.

**met:**

- `### SPRINT-09` carries the sprint's real goal in one sentence, not the provisional goal the plan carried until now, and the goal is a result rather than a list of tasks.
- `### SPRINT-09` carries `**Due:** 2026-11-29`, `**Sprint Backlog:**` linked to its own GitHub milestone, and `**Planned Velocity:**` set at planning.
- `**Planned Velocity:**` is a whole number computed by hand from the `Story Points` of the product stories scheduled in `SPRINT-09`'s milestone, and it equals their sum.
- The UAT, handoff-preparation, quality-plan, threshold, release, report, retrospective, and AI-usage task work carries no points and is not counted in the planned velocity.
- A `SPRINT-09` that carries only tasks has a planned velocity of `0`, and its goal says what a task-only sprint is for.
- `### SPRINT-10` carries a provisional goal in one sentence that states the final sprint's result or direction, so the last sprint has its target already.
- `### SPRINT-10` carries `**Due:** 2026-12-06` and an empty `#### REL-10` section; its `**Sprint Backlog:**` link appears once the sprint has issues, which is after Week 9 planning.
- The GitHub milestones `SPRINT-09` and `SPRINT-10` exist with the due dates `2026-11-29` and `2026-12-06`, and `SPRINT-10`'s milestone is created exactly once.
- The plan's figure and the scheduled stories agree: no product story counted in the planned velocity sits outside `SPRINT-09`'s milestone, and no product story inside it is left out of the figure.
- `SPRINT-10` sits outside every `MLS-nn` run, and no `MLS-10` is invented for it.

**What does not count:**

- `### SPRINT-09` still carrying its provisional goal, a goal that is a task list, or a goal that names the sprint's artifacts instead of a result.
- A missing `**Due:**`, a due date other than `2026-11-29` apart from the `2026-11-28` caveat in the guardrails, or a `**Sprint Backlog:**` link to an issue list, the GitHub project, or a milestone that is not the sprint's.
- A planned velocity copied from `SPRINT-08`, guessed, or computed from the UAT, handoff, quality-plan, or other task work.
- `**Planned Velocity:**` added after the sprint closed, or a figure that counts a story the sprint did not have at planning.
- A missing GitHub milestone, a due date that is not the syllabus deadline apart from the `2026-11-28` caveat, or a scheduled product story that is absent from the milestone.
- `SPRINT-10` with a missing provisional goal, a missing `**Due:**`, a missing empty `#### REL-10`, or a `**Due:**` other than `2026-12-06`.
- A duplicate `SPRINT-10` milestone created.
- An `MLS-nn` run invented to cover `SPRINT-10`.

**partial:**

- `### SPRINT-09` carries a goal and its `**Due:**` and at least one other `met` criterion fails.
- Typical shortfalls: a provisional goal left in place; a missing backlog link; a planned velocity that does not equal the scheduled product stories; a task-only sprint with a figure; a wrong or missing milestone due date; `SPRINT-10` without its provisional goal, its `**Due:**`, or its empty `#### REL-10`.

**missing:**

- `### SPRINT-09` is absent, or it carries neither its goal nor its `**Due:**`, or `docs/project-plan.md` is absent at the snapshot.

**Guardrails:**

- The plan's Week 3 to Week 8 parts — its milestones, its older sprints, and `REL-03` to `REL-08` — are not re-graded; this segment judges `SPRINT-09` and `SPRINT-10` and the sprint milestones' due dates.
- Velocity is computed by hand from the `Story Points` values, because a single-select field holds one option and cannot be added up.
- The planned velocity is the product stories selected at planning; when a story moves out during the sprint, the move is judged from the issues in S2 and the actual velocity in S12.
- The GitHub milestone's due date is the week's hard deadline; the milestone's close and the issues in it are S12's.
- `SPRINT-09` is due `2026-11-29`; a plan or milestone that still carries `2026-11-28` from Week 8's published schedule is a caveat in `**Evidence:**`, never a shortfall, because Assignment 8 told teams that date. Treat the plan's and the milestone's due-date criteria as met for `2026-11-28`, and keep the A9 deadline at `2026-11-29`.
- `SPRINT-09` is the review week's sprint and may carry only tasks, so a planned velocity of `0` is correct and is never a shortfall.
- `SPRINT-10`'s `**Sprint Backlog:**` appears only once the sprint has issues, and that is Week 10's planning; its absence while the milestone is empty is correct.
- The empty `#### REL-10` is the heading alone with nothing under it, per the release rule for an unpublished release.
- A plan edited after `ISSUE_CUTOFF` is a caveat in `**Evidence:**` and never repairs the state at the cutoff.

### S2 — Backlog refinement and task scheduling

**Check:**

- `issue-fields.json`, `issues.json`, and the saved timelines for the open story and task issues, their types, their milestones, their `Priority`, `Responsible`, and `Accountable` values, their assignees, and their `Story Points` and `MoSCoW` values.
- `docs/project-plan.md`'s `### SPRINT-09` and `### SPRINT-10`, and the sprint milestones the issues sit in.
- `docs/user-acceptance-tests.md` and the task issues that define the tests and schedule their run.
- `prs.json` for the Week 9 pull requests that closed the UAT, handoff, quality-plan, threshold, release, report, retrospective, and AI-usage task issues.

**met:**

- Sprint 9's work and the work that may enter `SPRINT-10` are refined: each story's scope is settled, its acceptance criteria are runnable, its `Story Points` is set, and it is at most `13SP`.
- Each refined item that is not yet scheduled sits in no sprint's GitHub milestone, with no `Responsible` value, no `Accountable` value, and no assignee, so it is ready to schedule and not yet scheduled.
- The week's task work is scheduled in `SPRINT-09`'s milestone: the three UAT definitions and their live run, handoff preparation, quality plan results, threshold review, `REL-09`, the Week 9 report, the retrospective, and the AI usage.
- The product stories the sprint plans are scheduled in `SPRINT-09`'s milestone, and any story that moves out carries its move in the plan and the velocity record.
- The UAT definitions and the review session are task issues scheduled in `SPRINT-09`, and the tests themselves are maintained in `docs/user-acceptance-tests.md` rather than copied into issue bodies as their only record.
- The in-person Sprint 9 review is scheduled as task work in `SPRINT-09`, with time after it for the release and the report.
- Every scheduled task issue carries its `### Requirements` section, at least one `AC-nn`, its `Priority`, its milestone, its `Responsible` and `Accountable` values, and the matching assignees.
- A task that serves no requirement says `None: repository upkeep`; a UAT, report, retrospective, AI-usage, or release task may say so, and a product task never does.

**What does not count:**

- A story that sits in `SPRINT-09` or `SPRINT-10`'s milestone, or that carries `Responsible`, `Accountable`, or assignees, and is called refined: scheduling is what leaves the product backlog.
- A story with no `Story Points`, with a `Story Points` above `13`, or with acceptance criteria that are not runnable.
- A UAT, handoff, quality-plan, threshold, release, report, retrospective, or AI-usage task absent from `SPRINT-09`'s milestone.
- A UAT definition or review session with no task issue, or a test whose only record is an issue body.
- No review task scheduled in `SPRINT-09`.
- A scheduled task issue with no `### Requirements`, no acceptance criterion, no `Priority`, no milestone, no `Responsible` or `Accountable` value, or no assignee.
- A product task whose `### Requirements` says `None: repository upkeep`.

**partial:**

- The UAT, handoff, and close task work is scheduled and at least one other `met` criterion fails.
- Typical shortfalls: one refined item still carries a milestone or assignees; one task absent from `SPRINT-09`; the review unscheduled; a task issue lacking a field or a criterion; a product task saying `None: repository upkeep`.

**missing:**

- No UAT, handoff, or close task is scheduled in `SPRINT-09`, or neither the refined backlog nor the task schedule can be read at the cutoff.

**Guardrails:**

- The schedule is read at `ISSUE_CUTOFF`; a task rescheduled after the cutoff is a caveat and never repairs the state at the cutoff.
- The week's task work need not be eleven separate issues; a task may cover two artifacts the assignment names together, but each of the three UAT definitions, their run, handoff preparation, quality plan results, threshold review, `REL-09`, the Week 9 report, the retrospective, and the AI usage must be scheduled work.
- Week 9's refinement is narrower than the earlier weeks': it refines the Sprint 9 work and the work that may enter `SPRINT-10`, not the next two sprints' worth of the course.
- A story's `MoSCoW` is set when the story is written and its `Story Points` at refinement, per the Week 4 rules; a refined story that is ready carries both.
- The GitHub project's table view, the issue forms, and the label set are Week 1 to Week 4 mechanics and are not re-graded; this segment checks the scheduled task issues' shape where Assignment 9 requires it.
- A story larger than `13SP` is split before it is scheduled, so a `13SP` story is the largest scheduled story, and a larger one is a shortfall wherever it sits.
- An issue opened after `SNAPSHOT_TIME` but by `ISSUE_CUTOFF` counts; an issue opened after the cutoff is not judged.

### S3 — UAT definitions and index

**Check:**

- `docs/user-acceptance-tests.md` in the snapshot, read whole.
- `docs/decisions.md` when the record cites a `DEC-nnn` for a dropped or replaced test.
- `reports/week-09/meeting-script.md` and the Moodle PDF only for the build and access the tests name, not for the tests' prose.

**met:**

- `docs/user-acceptance-tests.md` exists at the snapshot, is public, and starts with `## The Tests`.
- The index is one table with the columns `Test`, `Journey`, `Status`, `SPRINT-09`, and `SPRINT-10`, in that order, one row per test, each test linked to its section.
- The `SPRINT-09` and `SPRINT-10` cells give the result for each session or the reason the test has no result in that session, such as `Not yet defined`.
- Exactly three initial tests are defined before the review, `UAT-01`, `UAT-02`, and `UAT-03`.
- The identifiers are two digits, headed `## UAT-nn`, project-wide, and never renumbered or reused.
- Each `## UAT-nn` section states the journey in one sentence, then gives `**Status:**`, `**Start state:**`, `**Steps:**`, and `**Expected result:**`, in that order.
- The `**Status:**` is `Active` or `Dropped`; a `Dropped` test keeps its heading, its identifier, and its run history, sets `**Status:** Dropped`, and adds `**Dropped:**` with the date and reason after the status.
- A replaced journey is a new test with the next unused identifier, and the dropped original keeps its history; a replacement is never a rewrite of the original heading.
- The start state is reproducible, with synthetic seed data and a test account, and the steps use `<production-url>` or a placeholder rather than a private address.
- The access details are not in this public file: the test account, the credentials, and the production address are in the Moodle wrapper.
- The record carries no real name, email address, phone number, private address, credential, participant identity, or recording link.

**What does not count:**

- A missing `docs/user-acceptance-tests.md`, a file that does not start with `## The Tests`, or a missing index table.
- An index with different columns, a missing test row, or a row whose test link does not resolve.
- A test section missing its journey sentence, its `**Status:**`, its `**Start state:**`, its `**Steps:**`, or its `**Expected result:**`, or one with the fields out of order.
- A status other than `Active` or `Dropped`, or a dropped test whose heading disappeared, was renumbered, or lost its run history.
- A replacement test that reuses the dropped identifier, or a dropped test rewritten into the replacement.
- A start state that needs real customer data, a test account that is not synthetic, or a step against a private address.
- An access detail, a real name, an email address, a phone number, a credential, a recording link, or a participant identity in the public record.

**partial:**

- The record exists with its index and the three initial sections, plus any replacement, and at least one other `met` criterion fails.
- Typical shortfalls: one test missing its start state or its expected result; the index's `SPRINT-10` column blank rather than `Not yet defined` or a reason; one field out of order; an access detail left in the public file.

**missing:**

- `docs/user-acceptance-tests.md` is absent at the snapshot, or it defines no `## UAT-nn` test at all.

**Guardrails:**

- The three initial tests are the week's design; the Sprint 10 rerun, its results, and any test added for the handoff are Week 10's and are not graded here.
- A `SPRINT-10` cell that says `Not yet defined`, `—`, or the reason the rerun has no result yet is correct in Week 9 and is never a shortfall.
- The tests' prose, their step granularity, and their order are the team's; the criteria are the index, the three initial identifiers and any replacement, the fields and their order, the start state, and the sanitization.
- A recommended limit of ten minutes per test is quality advice and never a shortfall.
- The build and the access details are checked in S5, S7, and S14; this segment judges the record's definitions and its index.
- A test that was defined after the review is a shortfall here only when the review used it; the definition must precede the review that runs it.
- A formatting-only edit after the submission is not a rewrite, per the artifact rules.

### S4 — Sprint 9 review script

**Check:**

- `reports/week-09/meeting-script.md` in the snapshot, read whole.
- The script's first commit and pull request, and the meeting date in `reports/week-09/meeting-report.md`, for whether the script came before the meeting.
- `docs/user-acceptance-tests.md` for the tests the agenda names.
- The Week 8 meeting report's action points and open questions, for the items the agenda has to settle.

**met:**

- `reports/week-09/meeting-script.md` exists, is public, and was written before the meeting: its first commit or pull request predates the meeting's date.
- It contains exactly the sections `## Context`, `## Agenda`, `## Questions`, `## Roles`, and `## Key improvements`, in that order, and nothing else; a section with nothing in it says `None`.
- `## Context` gives the problem-space sentence, what the team already believes, and the target in one sentence: what this review has to settle.
- `## Agenda` is a numbered list of the meeting's parts in the order they run, each part with its timebox, what is shown, and the numbers of the questions asked there.
- The first agenda part asks the three permission questions, and the last part reads back this meeting's decisions and action points.
- The planned length is 30 minutes, or 60 when the customer agrees to give it, and the timeboxes add up to that length.
- Every question appears in exactly one part.
- The agenda shows the deployed Sprint 9 increment, the three UATs as the customer will run or observe them, the recorded quality plan results, the open threshold goals, and the handoff expectations question.
- The agenda puts only the earlier action points and open questions this meeting has to settle with the customer, and does not carry the whole Week 8 list.
- `## Questions` is a numbered list, each question tagged open or closed, covering what the review has to settle: each UAT's outcome, the quality plan results, the open threshold goals, and what the customer expects at the handoff.
- Every question serves the target: an answer could change what the team builds, writes, or asks next.
- `## Roles` names a moderator, a note taker, and an observer.
- `## Key improvements` gives at least one rewritten question with the before, the after, and the principle behind the rewrite.
- The script was not rewritten after the meeting, apart from a formatting-only change.

**What does not count:**

- A missing script, a script written after the meeting, or one whose first commit is the meeting day or later.
- A section missing, out of order, or an extra content section outside the five.
- An agenda with no timeboxes, no parts, no shown artifact, or no question numbers.
- An agenda that does not start with the permission questions or does not end with the read-back.
- A timebox total that does not match the planned meeting length, or a question that appears in two parts or in none.
- An agenda that omits the UATs, the quality plan results, the open threshold goals, or the handoff expectations question.
- An agenda that carries every earlier action point and question, including ones this meeting cannot settle.
- A question that no answer could change, or a question that restates the agenda item.
- A missing `## Roles`, or a role list that names no moderator, no note taker, or no observer.
- No rewritten question, or a `## Key improvements` entry with no before, no after, or no principle.
- A script that omits the review's target, its timeboxes, or its handoff question.

**partial:**

- The script exists and was written before the meeting with the review's content, and at least one other `met` criterion fails.
- Typical shortfalls: one agenda part out of order; one question not tagged; the handoff question missing; the timeboxes not adding up; one rewrite missing its principle.

**missing:**

- `reports/week-09/meeting-script.md` is absent at the snapshot, or it carries none of the five sections.

**Guardrails:**

- The script is preparation; what the meeting actually produced is the report, judged in S6.
- A formatting-only change after the meeting is allowed, and a script edited for substance after the meeting is this segment's shortfall; it never changes the review's own status, which S5 judges.
- A later meeting's script needs one rewrite, not the kickoff's per-area minimum; the number of questions follows the target.
- The three permission questions are per meeting and are never carried over; the agenda must ask them again.
- The script's prose, the allocation of the planned 30 or 60 minutes, and the order within a part are the team's; the criteria are the sections, the order, the permission questions, the read-back, the content the review has to settle, and the rewrite.
- The in-person requirement is the final reviews' rule: both final reviews require a live, in-person meeting, and the written fallback does not apply.
- A script that is present but thin is `partial`, never `missing`, when it carries the target and the agenda.

### S5 — Sprint 9 review and UAT runs

**Check:**

- `reports/week-09/meeting-report.md`'s `## Metadata`, `## Summary`, and `## User acceptance tests` sections.
- `docs/user-acceptance-tests.md`'s run tables and index for the runners and results the review recorded.
- The `DEC-nnn` entries in `docs/decisions.md` that each UAT run and each story verdict cites.
- The Moodle PDF's recording link or its reason there is none, and its production address and test access.
- `pdf-info.json` and the snapshot time, for when the reviewed build was merged.

**met:**

- At least one customer meeting was held in the Week 9 window, on or after Friday 20 November 2026 and by `ISSUE_CUTOFF`, and it is the sprint's Sprint Review, not a second meeting.
- The review was held in person, and a review on or before Sunday 29 November 2026 is inside the window the syllabus gives.
- The Sprint 9 build was deployed on the university VM, and the review showed that deployed increment, not only a local build or a slide.
- The customer ran the three UATs, or the team ran them live during the review for the customer to observe and judge when the customer could not access production.
- Each of the three tests has a recorded outcome from its documented start state: `Pass`, `Fail`, or `Not run` with the reason.
- Each run names the actual runner as `Customer`, `Team`, or `—` for `Not run`, the reviewed build by its tag or commit, and the meeting evidence.
- A test that still could not run was rescheduled within the review window or recorded `Not run` with its reason, and the deviation is declared in the report.
- The review discussed the recorded quality plan results and checked every open threshold goal against its current measure.
- The review asked what the customer expects to receive at the handoff, and the report records the answer.
- Each UAT run is recorded as its own `DEC-nnn`, and each story shown at the review carries its verdict as a `DEC-nnn` naming the `US-nn`.
- The report's `## Metadata` lists every team member among the attendees, because the whole team attends the customer meeting.
- If the review could not take place, the submission identifies the missing review and the report declares it, rather than presenting a meeting that did not happen.

**What does not count:**

- No customer meeting in the Week 9 window, a meeting held online instead of in person, or a meeting after `ISSUE_CUTOFF`.
- A review that showed no deployed Sprint 9 build, or that showed the build only on a laptop while the university VM was available.
- A review where the customer neither ran the tests nor observed the team run them and judge them.
- A UAT outcome with no runner, no build, no evidence, or no `DEC-nnn`.
- A `Not run` test with no reason, or a `Not run` presented as a failure or a pass.
- A failure described as a success, or a result the run table and the report describe differently.
- A review that did not discuss the quality plan results, did not check the open threshold goals, or did not ask the handoff question.
- A story verdict without its `DEC-nnn`, or a decision that names no `US-nn`.
- A missing-review report that claims the review took place, or one that names the slip only in the Week 10 materials.

**partial:**

- The review took place with the build and the UAT outcomes, and at least one other `met` criterion fails.
- Typical shortfalls: one test run by the team without the customer observing; one `Not run` without its reason; a missing build tag; the handoff question not recorded; the threshold goals not checked; one run without its `DEC-nnn`.

**missing:**

- `reports/week-09/meeting-report.md` is absent, or no Week 9 customer review is recorded, or none of the three UATs has an outcome.

**Guardrails:**

- The review is the Sprint Review, so a second review meeting is not required; a team that held one Sprint 9 review has met the ceremony.
- A review held after the class week ends on 26 November but by `ISSUE_CUTOFF` is in the Week 9 window and is a caveat in `**Evidence:**` rather than a shortfall, because the submission deadline closes the window.
- A review before Friday 20 November is Week 8's review, not this week's, and does not satisfy the Week 9 ceremony.
- The in-person requirement is explicit for the final reviews: an online-only review is a shortfall, and a written exchange does not replace it.
- The customer may be unable to access production through the university network; the documented fallback is the team running the tests live while the customer observes and judges, not a reason to skip the run.
- A `Fail` and a declared `Not run` are results, not shortfalls: the shortfall is a result with no runner, no build, no evidence, or no decision.
- The recording is Moodle-only and its absence is correct when the customer refused; the report's `None` with the reason is complete.
- The meeting follows the 30-minute plan, or the 60 minutes the customer gives; the allocation of that time, the agenda's content, and the customer's availability are the team's and the customer's, and the criteria are the in-person review, the deployed build, the three runs, the runners, the decisions, the quality-plan discussion, and the handoff question.
- A review or a report written after `ISSUE_CUTOFF` is a caveat; the state at the cutoff is what the snapshot shows.

### S6 — Meeting report, decisions, and transcript

**Check:**

- `reports/week-09/meeting-report.md` in the snapshot, read whole.
- `reports/week-09/meeting-transcript.md` when it exists, and the Moodle PDF's recording link and transcript claim.
- The `DEC-nnn` entries the report cites in `docs/decisions.md`.
- `reports/week-08/meeting-report.md`'s `## Action points` and `## Open questions`, and any earlier meeting report those rows cite.
- The UAT record's sections and run tables, for the report's `## User acceptance tests` rows.

**met:**

- `reports/week-09/meeting-report.md` exists and contains the applicable sections in this order, and nothing else: `## Metadata`, `## Previous action points`, `## Previous open questions`, `## Summary`, `## User acceptance tests`, `## Decisions`, `## Action points`, `## Open questions`, `## Disagreements`; a section with nothing in it says `None`.
- `## Metadata` is a bulleted list with the date, the duration, the attendees by GitHub username with the customer shown as `Customer`, what was presented, the answer to each of the three permission questions, the transcript link or `None` with the reason, and the script link.
- `## Previous action points` has the columns `Action`, `Outcome`, and `Decision`, one row per earlier action point due by this meeting or already carried out and not yet closed, citing the earlier report's path and `#action-points` anchor with the action quoted.
- An action point's `Outcome` says whether it was carried out and what was found, or why it was not, and links every artifact and task issue the outcome changed; its `Decision` links each `DEC-nnn` the outcome produced, or says `None`.
- An action point that was not carried out, and was not dropped by the team or the customer, reappears in this report's `## Action points` with a new due week, and its `Outcome` says so.
- `## Previous open questions` has the columns `Question`, `Answer`, and `Decision`, one row per earlier open question not yet closed, citing the earlier report's path and `#open-questions` anchor with the question quoted, and a question still unanswered reappears in this report's `## Open questions`.
- `## Summary` has 3 to 5 bullets on what the meeting settled or changed, not on what was on the agenda.
- `## User acceptance tests` names the build tested and carries one result row per test, with the actual runner and a link to its decision.
- `## Decisions` lists each decision with a `DEC-nnn` entry whose first line the link text quotes, each UAT run has its own `DEC-nnn`, and the Sprint 9 story verdicts are recorded with the decision that names the `US-nn`.
- `## Action points` has the columns `Action`, `Owner`, and `Due`; the owner is a GitHub username, and each due date falls inside a named week.
- `## Open questions` has the columns `Question`, `What it would change`, and `Follow-up`; each row's `What it would change` names a change the answer could produce, and a question whose answer would change nothing is not in the table.
- `## Disagreements` has the columns `Your position`, `Customer's position`, and `What you changed`, and a row where the team changed nothing says why it kept its position.
- The report records the customer's handoff expectations.
- A transcript exists when the meeting was recorded or held in writing; it is in English with one sentence per line and a timestamp and speaker label, carries the date and the attendees above the first line, and is sanitized.
- When the customer refused publication, the transcript is not committed and the report says so; when the meeting was held in writing, the written exchange is the transcript.
- The report is the team's own account in its own words, not a line-by-line restatement of the transcript, and not a tool's output pasted in unchecked.
- The report is the record of the meeting and is not rewritten afterwards, apart from a formatting-only change.
- The report claims no UAT result, threshold outcome, or story verdict that its cited artifact does not carry: the UAT record for a run, `docs/threshold-of-success.md` for a goal's status, and `docs/decisions.md` for a `DEC-nnn` and a story verdict.

**What does not count:**

- A missing report, a report missing a section the meeting required, or sections out of order.
- A `## Metadata` without the date, the duration, the attendees, the permissions, the transcript status, or the script link.
- A previous action point or open question that was due and is not in its table, or a row that does not quote the earlier item or cite its anchor.
- An `Outcome`, an `Answer`, or a `Decision` that links nothing it changed, or a `Decision` that omits a `DEC-nnn` the outcome produced.
- A summary with fewer than 3 or more than 5 bullets, or one that lists the agenda instead of what changed.
- A `## User acceptance tests` row with no runner, no result, or no decision link.
- A decision without its `DEC-nnn`, a `DEC-nnn` whose link text does not quote the entry's first line, or a UAT run with no decision of its own.
- A story verdict with no `DEC-nnn` or no `US-nn`.
- An action point with no owner, no due week, or a due date with no named week.
- A missing `## Open questions` or `## Disagreements` section when the meeting had one.
- A transcript that restates raw notes, carries a real name, an email address, a phone number, a private address, or a recording link, or is committed after the customer refused publication.
- A report that restates the transcript line by line, or that a tool generated and the team pasted in unchecked.
- A report rewritten after the meeting for anything but formatting.
- A report that claims a UAT result, a threshold outcome, or a story verdict the owning artifact does not record.

**partial:**

- The report and its sections exist with the review's content, and at least one other `met` criterion fails.
- Typical shortfalls: one `## Metadata` item missing; one due action point missing from the previous table; a decision without its `DEC-nnn`; a summary bullet count outside 3 to 5; the handoff expectations thin; the transcript unsanitized or missing when the meeting was recorded.

**missing:**

- `reports/week-09/meeting-report.md` is absent, or it carries neither `## Metadata` nor `## User acceptance tests`.

**Guardrails:**

- The report's prose and its summary's wording are the team's; the criteria are the sections, the previous-item closure, the UAT rows, the decisions, the action points' shape, the handoff expectations, the transcript's existence and hygiene, and the supported claims.
- The report is written after the meeting and before `ISSUE_CUTOFF`; a report written after the cutoff is a caveat, and the state at the cutoff is what the snapshot shows.
- The earlier report is not edited; the Week 9 `## Previous` rows are the closing record of the Week 8 items.
- A Week 8 report with no action point due by Week 9 or no open question makes `None` in the matching `## Previous` section correct.
- A decision the review records is judged here for its agreement and citation; what the team did with it is S7 and S11's.
- The recording is private and Moodle-only; the public report names it and never links a private recording into the repository.
- The UAT record is the record of the tests and runs, and the report's `## User acceptance tests` section cites it rather than replacing it; a report row that adds an observation the record does not carry is a caveat, not a second shortfall.
- A transcript appendix does not count toward the wrapper's length, and the wrapper's content is S14's.

### S7 — UAT results and run history

**Check:**

- `docs/user-acceptance-tests.md`'s index and each `## UAT-nn` run table in the snapshot, read whole.
- `reports/week-09/meeting-report.md`'s `## User acceptance tests` table and its build.
- The `DEC-nnn` entries the run rows cite.
- `tags.json` and `releases.json` when the run's build is named by a tag, and `reports/week-09/README.md` when the reviewed build and the released tag differ.

**met:**

- Each `## UAT-nn` ends with a run table whose columns are `Sprint`, `Date`, `Runner`, `Build`, `Result`, `Evidence`, and `DEC-nnn`, in that order.
- The table keeps one row per run, including a `Not run` row for a check that could not run at a review that took place.
- The `Runner` is the actual runner, `Customer` or `Team`, and `—` on a `Not run` row when no runner applies.
- The `Build` identifies the reviewed build by its tag or commit, and is `—` only on a `Not run` row with no build available.
- The `Result` is `Pass` or `Fail` against the test's expected result, or `Not run` with the reason.
- The `Evidence` links the sanitized meeting report at `#user-acceptance-tests`, and the `DEC-nnn` links the separate decision that records the result.
- Each run is cited by its sprint, its test section, and its decision, so a reader can trace it from the index and the report to the run row and the decision.
- The index's `SPRINT-09` cell gives the same result as the run table, or the reason there is no result, and the two never disagree.
- The index and the run tables are updated from the review, and the record's status for each active test is consistent with the run.
- A dropped test keeps its earlier rows and its `**Dropped:**` note, and its replacement has its own rows.
- When the review did not take place, the index links the weekly report's missing-review record instead of inventing a run.
- When same-sprint rework changed what `REL-09` contains, the run row stays attached to the build the customer checked.
- The `SPRINT-10` cells stay `Not yet defined`, `—`, or a stated reason, because the handoff rerun is Week 10's.

**What does not count:**

- A test with no run table, or a run table with different columns or no rows.
- A `Not run` outcome with no reason, or a review that took place with no `Not run` row for a test that could not run.
- A `Runner` cell that names a person or a role instead of `Customer`, `Team`, or `—`.
- A `Build` that is a branch, a `main` without a commit, or an unnamed build.
- A `Result` outside `Pass`, `Fail`, or `Not run`, or a result that does not match the expected result.
- An `Evidence` link that does not resolve to the meeting report's `#user-acceptance-tests` anchor.
- A run row with no `DEC-nnn`, or a `DEC-nnn` that does not record that run.
- An index result that differs from the run table, or a record still saying `Not yet defined` after a run.
- A dropped test whose rows were deleted, or a replacement that inherited the dropped test's rows.
- A missing-review record that invents a run, or a missing-review report with no link from the index.

**partial:**

- The record has a run row for each test and the table's shape is right, and at least one other `met` criterion fails.
- Typical shortfalls: one row missing its build or its decision; a `Not run` row without its reason; the evidence pointing at the report rather than its anchor; the index and the run table disagreeing in one cell; the run row not attached to the build the customer checked after rework.

**missing:**

- No `## UAT-nn` section carries a run table, or no Sprint 9 run is recorded anywhere in the record.

**Guardrails:**

- The run table is the run's record; the meeting report's `## User acceptance tests` table and the index must agree with it, and a disagreement is reported once, in this segment.
- A `Not run` result is a valid outcome and is never a shortfall by itself; the shortfall is an invented run or a missing reason.
- The reviewed build may differ from `REL-09` when same-sprint rework changed it; the Week 9 report names both, and the run stays attached to the build the customer actually checked.
- The test definitions, their identifiers, and their dropped form are S3's; this segment judges the runs the record carries.
- The review itself, its date, and its in-person form are S5's; this segment judges the record's run history, not the meeting.
- The Sprint 10 rerun and its results are Week 10's and are not graded here; a `SPRINT-10` cell that says `Not yet defined` is correct.
- A run row added after `ISSUE_CUTOFF` is a caveat in `**Evidence:**` and never repairs the state at the cutoff.

### S8 — Quality plan results

**Check:**

- `reports/week-09/README.md`'s `## Quality plan results` section in the snapshot.
- `docs/project-plan.md#quality-requirement-testing-plan`'s rows, their `Status`, `Checked`, and `Evidence`.
- The `QR-nn` files under `docs/quality-requirements/qr/` and their `QRT-nn` sections, for which pair each row names.
- The quality plan results requirement in `weekly-report-requirements.md`.

**met:**

- The report carries `## Quality plan results`, and the section links the testing plan at `docs/project-plan.md#quality-requirement-testing-plan`.
- The section carries one table with one row per `QR-nn QRT-nn` pair in the testing plan, and no pair is omitted or invented.
- The rows are grouped by `Passes`, `Fails`, `Not verified`, and `Dropped`, and within each group they follow the testing plan's identifier order.
- The table gives, for each row, the result, the last check, and a link to the testing plan, so a reader reaches the row's evidence from the report.
- Each row's result is the testing plan's `Status` for that pair, each last check is the plan's `Checked` sprint or `—` where the plan has none, and the two artifacts never disagree.
- A `Fails` row keeps its last check, a `Not verified` row and a `Dropped` row have `—` for the last check, and the report table's evidence cell links the testing plan on every row.
- The table distinguishes a failed check from a check with no result: a `Fails` row is not grouped with `Not verified`, and a `Not verified` row is never presented as passing.
- The section is the report's index of the plan, not a second copy: it carries no output, screenshot, or raw evidence in place of the plan's link.
- The section's grouping and its rows are consistent with the testing plan, and they claim no result the plan does not record.

**What does not count:**

- A missing `## Quality plan results` section, or a section with no table.
- A table that omits a pair, invents a pair, or carries a row for a test the plan does not have.
- Rows not grouped by the four results, or grouped in an order other than the testing plan's identifier order within a group.
- A table missing the result, the last check, or the plan link, or a plan link that points at a test file instead of the testing plan.
- A result that differs from the plan's `Status`, or a last check that differs from the plan's `Checked` cell.
- A `Fails` row with no last check, a `Not verified` row presented as `Fails` or as passing, or a `Dropped` row with a check.
- A section that copies the plan's output or a screenshot instead of linking the row.
- A table that claims a result the testing plan does not record, or that hides a failed row by grouping it with `Not verified`.

**partial:**

- The quality plan results table exists with the plan's rows and at least one other `met` criterion fails.
- Typical shortfalls: one pair missing; the grouping or the identifier order wrong; one row's result or last check out of step with the plan; the section's plan link pointing at a test; a `Not verified` row placed among the failures.

**missing:**

- The report carries no `## Quality plan results` section, or it carries no row for any `QR-nn QRT-nn` pair.

**Guardrails:**

- The testing plan is the source of every result, check, and evidence link; this segment judges the report's index of it, and a disagreement is reported once, here.
- The quality plan results are a report, not a rerun: no test is re-run for this segment, and a `Fails` or `Not verified` row is a result rather than a shortfall.
- The plan's own rows are judged for their currency only where the report's table depends on them; the Week 5 to Week 8 testing-plan history is not re-graded.
- The report's prose, the table's extra columns, and its exact heading levels are the team's; the criteria are the section, the pairs, the grouping, the three facts, and the plan link.
- The `QR/QRT` verdicts the plan records are the testing results' own; a `Fails` row is not a shortfall in this segment, and a `Not verified` row is not a pass.
- The summary's quality findings are S14's; this segment judges the table and its agreement with the plan.
- A report or a plan edited after `ISSUE_CUTOFF` is a caveat in `**Evidence:**`, and the state at the cutoff is what the snapshot shows.

### S9 — Threshold review

**Check:**

- `reports/week-09/README.md`'s `## Threshold review` section in the snapshot.
- `docs/threshold-of-success.md`'s `## TOS-nn` goals, their `**Status:**`, `**Measure:**`, `**Outcome:**`, `**Changed:**`, and `**Dropped:**` fields.
- `docs/decisions.md` for the `DEC-nnn` a changed, dropped, achieved, or missed goal cites.
- The UAT record, the quality plan results, and any analytics, observability, or usability record a settled goal's evidence names.

**met:**

- The report carries `## Threshold review`, and its table has one linked row per goal that was `Open` when the Sprint 9 review began.
- The rows link each goal to its section in `docs/threshold-of-success.md`, such as `docs/threshold-of-success.md#tos-01`.
- Each row records the observed result or evidence the review found and the goal's status after the review.
- At the review, every `Open` goal was evaluated against its existing `**Measure:**`: a goal whose measure is met is `Achieved`, a goal whose deadline has passed without achievement is `Missed`, and a goal whose deadline is still ahead may stay `Open`.
- The status in the report agrees with the goal's `**Status:**` in `docs/threshold-of-success.md`, and each settled goal carries its `**Outcome:**` with the evidence and any `DEC-nnn` linked.
- A goal dropped at the review carries `**Dropped:**` with the date, the reason, and the customer's `DEC-nnn`, and the report's row says `Dropped`.
- A goal whose bar or text changed carries a `**Changed:**` bullet citing the customer's `DEC-nnn`; no bar moves silently.
- A goal settled in an earlier week is not in the table and needs no status sentence, and no goal is invented to fill the section.
- A settled goal's `**Outcome:**` says what was found and links the evidence, and carries no re-argument of the goal.
- The section names the evidence the team used, and does not claim a measure its cited evidence does not support.

**What does not count:**

- A missing `## Threshold review` section, or a section with no table.
- A goal that was `Open` when the review began and is missing from the table, or a goal already settled in an earlier week that appears in it.
- A row that does not link its goal.
- A row with no observed result or evidence, or a status outside `Open`, `Achieved`, `Missed`, and `Dropped`.
- A status that differs from the goal's `**Status:**`, or an `Achieved`/`Missed` goal with no `**Outcome:**`.
- An `**Outcome:**` with no evidence, or one that does not link the evidence the review used.
- A goal moved `Achieved`, `Missed`, `Dropped`, or changed without the customer's `DEC-nnn` where the rule requires it.
- A goal whose deadline is still ahead marked `Missed`, or a settled goal left `Open` after its measure was settled.
- A table that names a measure or a result its cited evidence does not support.

**partial:**

- The threshold review table exists with its rows and at least one other `met` criterion fails.
- Typical shortfalls: one open goal missing; a row's status not matching the file; a settled goal with no evidence link; a dropped goal without its date or reason.

**missing:**

- The report carries no `## Threshold review` section, or `docs/threshold-of-success.md` is absent at the snapshot.

**Guardrails:**

- Week 9 evaluates the goals against their existing measures; the Week 6 to Week 8 proposal table, the analytics data, and a proposed new measure are not required this week.
- A goal whose deadline is still ahead may stay `Open`, and that is not a shortfall; a goal kept `Open` after its measure was settled is.
- `Missed` is a result, not a shortfall: the shortfall is a settled goal with no outcome, no evidence, or no customer decision where the bar moved.
- The failure and success statements and the threshold's earlier history are not re-graded; this segment judges the open goals' settlement.
- The report's prose, the table's extra columns, its row order, and the reason a measure was chosen are the team's; the criteria are the rows, the observed result, the status, and the file's fields.
- A goal's outcome belongs to `docs/threshold-of-success.md`; the report's table states the verdict and links the goal rather than restating the outcome.
- A report or a file edited after `ISSUE_CUTOFF` is a caveat in `**Evidence:**`, and the state at the cutoff is what the snapshot shows.

### S10 — Handoff preparation

**Check:**

- `reports/week-09/README.md`'s `## Handoff preparation` section in the snapshot.
- `reports/week-09/meeting-report.md`'s handoff expectations and its `## Summary`.
- The public artifacts the section calls ready: the repository, the deployment and setup documentation, the UAT record, `REL-09`, and the report.
- The Moodle PDF's `## For customer` section, for whether an access value the section needs is supplied privately rather than committed.

**met:**

- The report carries `## Handoff preparation`, and the section links the Sprint 9 meeting report for what the customer expects.
- The section records what the customer expects to receive at the handoff, taken from the review rather than invented.
- The section separates what is ready from what is missing, so a reader can tell which items the customer can already use and which Sprint 10 still has to deliver.
- The section names what Sprint 10 still needs, and the report's summary says the same without contradicting the section.
- A ready item is supported by a public artifact or is named as an access value the wrapper carries privately; a missing item is not presented as ready.
- The section links the meeting report at a resolving anchor, and its account of the customer's expectations agrees with the report's record.
- The section carries no private address, credential, token, participant identity, real name, or email address.

**What does not count:**

- A missing `## Handoff preparation` section.
- A section that lists the team's own tasks without recording what the customer expects.
- A section with no distinction between what is ready and what is missing, or one that presents a missing item as ready.
- A section whose expectations contradict the meeting report, or one that invents an expectation the review did not record.
- A section with no link to the meeting report, or one whose link does not resolve.
- A section that omits what Sprint 10 still needs while the summary claims the handoff is complete.
- A private address, a credential, a token, a participant identity, a real name, or an email address in the public section.

**partial:**

- The handoff preparation section exists with the customer's expectations and the ready and missing items, and at least one other `met` criterion fails.
- Typical shortfalls: the link to the meeting report missing; the ready and missing items mixed; one missing item presented as ready; Sprint 10's remaining work unstated; one expectation not traceable to the review.

**missing:**

- The report carries no `## Handoff preparation` section.

**Guardrails:**

- This section is preparation for the Week 10 handoff, not the handoff package: `handoff.md`, the customer's acceptance decision, the UAT rerun, and the final report are Week 10's and are never required here.
- The section's shape, its length, and its item names are the team's; the criteria are the customer's expectations, the ready and missing split, the Sprint 10 needs, the meeting-report link, and the sanitization.
- A customer expectation may be an access value, a document, a procedure, or a known limitation; the rubric does not prescribe the list.
- A ready item that the owning segment finds absent is a shortfall here only when the section presents it as ready; the artifact's own absence is reported in the segment that owns it.
- An access value belongs in the Moodle PDF's private section, and the public section names the kind of value rather than copying it.
- The section is read at the snapshot; a later edit is a caveat and never repairs the state at the cutoff.

### S11 — REL-09 release

**Check:**

- `tags.json` and `releases.json`, and the raw `gh api "repos/$REPO/releases?per_page=100"` and `gh api "repos/$REPO/git/refs/tags/<tag>"` responses for the title, the body, and the commit.
- `CHANGELOG.md`'s `[Unreleased]` section and its dated released section.
- `docs/project-plan.md`'s `#### REL-09` block under `### SPRINT-09`.
- The testing plan's `Checked` cells, for the `**Checked QRs:**` list.
- `docs/user-acceptance-tests.md` and `reports/week-09/meeting-report.md#user-acceptance-tests`, for the `**Checked UATs:**` list.
- `gh api "repos/$REPO/rulesets"` and each tag ruleset, for the tag's protection.
- `reports/week-09/README.md` for the release's record and its build.
- The tag's push time and the merge times of the changelog's released section, the plan's block, and the report.
- The `SPRINT-09` GitHub milestone's state and the issues rescheduled out of it.

**met:**

- The tag is named `v<major>.<minor>.<patch>`, it points at a commit on `main`, and that commit is the final production commit the week's record names.
- The release title is the tag, so the title and the tag match.
- The tag is protected against being moved or deleted, by a repository ruleset that covers tag pushes or an equivalent tag-protection rule.
- `CHANGELOG.md` follows Keep a Changelog: `[Unreleased]` was kept through the week, the released entries moved into a dated section such as `[0.9.0]` with the week's changes, that section links the release, and a new empty `[Unreleased]` is opened at the top of the file, above the dated section.
- The release body is the upgrade note: it states whether the upgrade requires anything beyond deploying this version, or that it does not, and says what the upgrade requires when it does.
- The body ends with the line `[Full changelog](<absolute url>)` linking the changelog's released section, and nothing comes after it; the body carries no address, credential, token, or other private-only value.
- `### SPRINT-09` carries a `#### REL-09` block with `**Released:**`, `**Checked QRs:**`, and `**Checked UATs:**`.
- `**Released:**` gives the tag as link text and the day it was cut.
- `**Checked QRs:**` lists every `QR-nn` with at least one test whose testing-plan row is `Checked` in `SPRINT-09`, one bullet each linked to its requirement file, or says `None` when none was checked, and the block carries one sentence linking the plan's `## Quality Requirement Testing Plan` once, after the checked-requirement list or after the block's last bullet.
- `**Checked UATs:**` links each UAT that ran in `SPRINT-09` to its section in `docs/user-acceptance-tests.md` and names its sprint, or says `None` and links the meeting evidence when no test ran.
- When the review could not take place, the `**Checked UATs:**` line states that alongside `None`.
- The tag was cut at the Sprint 9 close, after the review and any same-sprint rework, and before the changelog's released section, the plan's `REL-09` block, and the report were merged.
- The changelog's released section was merged before the release body was published, so the body's `Full changelog` link resolves; the plan's block and the report followed.
- `REL-09` includes the Sprint 9 product work the week merged.

**What does not count:**

- A tag on a commit that is not the week's final production commit, a tag on a branch name, or a tag on a commit that is not on `main`.
- A release title that is a nickname while the tag is the version, or a version without the `v` prefix.
- An unprotected tag, or one that a force push or a deletion could move.
- A body that lists the changelog's entries instead of the upgrade note, a body with no upgrade statement, or a body that ends with anything other than the `Full changelog` line.
- A relative changelog link, a body carrying a dashboard address, a credential, or the query endpoint.
- A changelog section that does not link the release, a missing `[Unreleased]`, or a released section with no dated heading.
- A `REL-09` block outside `### SPRINT-09`, or one missing its `**Released:**`, its `**Checked QRs:**`, or its `**Checked UATs:**`.
- A `**Checked QRs:**` list copied from `REL-08`, built from a requirement's status rather than its tests' `Checked` cells, missing a checked requirement, or missing the one sentence that links the testing plan.
- A `**Checked UATs:**` list that names a test which did not run, omits one that did, gives no sprint, or carries no meeting evidence when it says `None`.
- A tag pushed after the changelog's released section, the plan's block, or the report was merged, or a release body published before the changelog section it links was merged.

**partial:**

- `REL-09` exists with a tag and a released changelog section, and at least one other `met` criterion fails.
- Typical shortfalls: a tag on a commit that is not the week's final production commit; an unprotected tag; a title that does not match the tag; a changelog section that does not link the release or a missing `[Unreleased]`; a body missing the upgrade statement or the `Full changelog` line; a private-only value in the body; a missing `**Released:**`; a `**Checked QRs:**` or `**Checked UATs:**` list that is wrong; the merge order inverted.

**missing:**

- No `REL-09` tag or release exists at the cutoff, or the plan has no `#### REL-09` block.

**Guardrails:**

- The version number is the team's SemVer choice; the criteria are the tag's shape, its target, its protection, and the record's completeness.
- A docs-only release is correct: the week may land no product change, and the body's statement that no upgrade is required satisfies the upgrade note.
- `**Checked QRs:**` is built from the testing plan's `Checked` cells and from nothing else: a requirement with a checked test belongs, whatever the row's `Status`, and a requirement with none does not.
- `**Checked UATs:**` is built from the UAT record's Sprint 9 runs: a test that ran belongs, whether it passed or failed, and a `Not run` test does not.
- The tag's and the release's timing is read against `ISSUE_CUTOFF`; a tag placed after the cutoff is a caveat in `**Evidence:**` and never repairs the state at the cutoff, and a release page edited after the cutoff is drift.
- The changelog's `[Unreleased]` upkeep through the week is judged here as part of the released section, and the Week 3 to Week 8 released sections are not re-graded.
- The sprint milestone's close is S12's; this segment judges the release's record, its protection, and its order.
- The release body's exact shape is the team's, and the two required facts are the upgrade action (or that none is needed) and the `Full changelog` line; a body that states them in a different order is correct.
- `REL-08`'s tag, body, and changelog section are Week 8's and are not re-graded.
- A release page that cannot be read is an evidence gap for that check only; the tag and the changelog are still judged.

### S12 — Sprint close and issue disposition

**Check:**

- `docs/project-plan.md`'s `### SPRINT-09` section and its `**Actual Velocity:**` field.
- The `User Story` issues closed as completed in `SPRINT-09`'s milestone at `ISSUE_CUTOFF`, and their `Story Points` from `issue-fields.json`.
- The open issues that sat in `SPRINT-09`'s milestone at the close, their milestones, their `Responsible`, `Accountable`, and `Priority` values, and their assignees.
- `milestones.json` and the raw milestones API for `SPRINT-09`'s state.
- `prs.json` and `commits.json` for the product pull requests merged by the cutoff.

**met:**

- `### SPRINT-09` carries `**Actual Velocity:**` as a whole number, and it equals the sum of the `Story Points` of the stories closed as completed in `SPRINT-09`'s milestone.
- One sentence after the figure says where the unfinished work goes, and it goes to the unscheduled product backlog rather than to a sprint the team has not planned.
- A sprint that carried only tasks has `0`, and the sentence says where the unfinished work went.
- Every unfinished Sprint 9 issue was returned to the unscheduled product backlog: it sits in no sprint and no plan milestone, its `Responsible` and `Accountable` values are cleared, its assignees are removed, and it stays open.
- The unfinished issue keeps its `Priority`, and a story among them keeps its `MoSCoW`.
- A completed issue stays in the closed `SPRINT-09` milestone, and its values and assignees stay as the record of who did the work.
- `SPRINT-09`'s GitHub milestone is closed after the review, the release, and the triage of the unfinished issues.
- No open Sprint 9 issue remains in the milestone, and no open issue in the unscheduled product backlog carries a `Responsible` value, an `Accountable` value, or an assignee.
- The week's product work is merged into `main` by the cutoff, and nothing the release includes is left on an unmerged pull-request branch.

**What does not count:**

- An `**Actual Velocity:**` copied from `**Planned Velocity:**`, or a figure that does not match the completed stories' points.
- A velocity figure with no sentence on where the unfinished work goes, or a sentence that sends it to a sprint that is not planned yet.
- An unfinished Sprint 9 issue left in the `SPRINT-09` milestone, or one moved into `SPRINT-10`'s milestone instead of the unscheduled backlog.
- An unfinished issue whose `Responsible` or `Accountable` value remains, or whose assignees remain.
- An unfinished issue closed to make the milestone look empty, or one whose `Priority` or `MoSCoW` was cleared.
- A completed issue moved out of the closed milestone, or one whose values were cleared.
- `SPRINT-09`'s milestone left open, or closed with issues still in it.
- An open issue in the product backlog carrying a milestone, a `Responsible` value, an `Accountable` value, or an assignee.
- A release or a report that names product work left on an unmerged branch.

**partial:**

- `**Actual Velocity:**` is set and the milestone is closed, and at least one other `met` criterion fails.
- Typical shortfalls: a velocity figure that does not equal the completed stories' points; a vague destination for the unfinished work; one issue left in the milestone; one issue still carrying its values or assignees; the milestone closed after the cutoff.

**missing:**

- `**Actual Velocity:**` is absent from `### SPRINT-09`, or `SPRINT-09`'s milestone is still open with its issues, or the unfinished issues' disposition cannot be read at the cutoff.

**Guardrails:**

- Velocity is computed by hand from the stories' `Story Points`, because the single-select field cannot be added up; the segment checks the arithmetic against the completed stories at the cutoff.
- A story is completed when it is closed as completed in `SPRINT-09`'s milestone by `ISSUE_CUTOFF`; a story moved out before the close does not count, and the sentence on the unfinished work names it.
- A run sprint that carries only UAT, handoff, and report tasks has `0`, and that is correct.
- Week 9 returns unfinished work to the unscheduled backlog; scheduling it into `SPRINT-10` is Week 10 planning and is not required here.
- The Sprint 10 milestone's existence is S1's, and its contents begin in Week 10; an empty `SPRINT-10` is correct.
- `**Planned Velocity:**` belongs to S1 and the `REL-09` block to S11; a plan whose figures disagree is reported in the segment that owns the wrong field.
- An issue's state and fields are read at `ISSUE_CUTOFF`; a later reschedule is a caveat and never repairs the state at the cutoff.

### S13 — Retrospective

**Check:**

- `reports/week-09/sprint-retrospective.md` in the snapshot.
- `reports/week-08/sprint-retrospective.md`'s `## Actions` rows with `Carried: Yes`.
- `docs/project-plan.md`'s `### SPRINT-09` for the `**Actual Velocity:**` the retrospective follows.
- The pull requests in the Week 9 window that added the retrospective.

**met:**

- `reports/week-09/sprint-retrospective.md` exists at the snapshot and was written at the sprint's close, after `**Actual Velocity:**` was set.
- It carries `## What Went Well`, `## What Did Not`, `## Actions`, and `## Carried Actions`, in that order.
- `## What Went Well` lists 3 or more items, each one sentence naming what happened.
- `## What Did Not` lists 2 or 3 items with the problem and its root cause.
- `## Actions` lists 3 or 4 actions with the columns `Action`, `Owner`, `Impact`, `Reason`, and `Carried`; the `Owner` is a GitHub username, `Impact` is `High`, `Medium`, or `Low`, and `Carried` is `Yes` or `No`.
- `## Carried Actions` carries each Week 8 action marked `Carried: Yes`, cites `reports/week-08/sprint-retrospective.md#actions` with the action quoted, and gives each an `Outcome` of `Done`, `Not done`, or `Dropped` that says what was found or why not.
- Every `Not done` action is re-listed in this file's `## Actions` with `Carried: Yes`, so Week 10's retrospective reports it again.
- An action `Done` or `Dropped` is not re-listed as if it were open.
- The retrospective is the record of Sprint 9, and the file was not rewritten for another week.

**What does not count:**

- A missing retrospective, or one written before the sprint's close or before `**Actual Velocity:**` was set.
- A retrospective missing one of the four headings, or with the headings out of order.
- Fewer than 3 `What Went Well` items, or fewer than 2 or more than 3 `What Did Not` items.
- A `What Did Not` item with no root cause.
- Fewer than 3 or more than 4 actions, or an action with no `Owner`, no `Impact`, no `Reason`, or no `Carried` flag.
- An `Impact` outside `High`, `Medium`, and `Low`, an `Owner` that is not a GitHub username, or a `Carried` value other than `Yes` or `No`.
- A carried action with no quoted action, no anchor citation, or no `Outcome`.
- A `Not done` action that is not re-listed in `## Actions`, or a `Done` action re-listed as if it were open.
- An `Outcome` other than `Done`, `Not done`, or `Dropped`.

**partial:**

- The retrospective exists with its four sections and at least one other `met` criterion fails.
- Typical shortfalls: a missing root cause; a row count short of the minimum; an action without its `Owner`, its `Impact`, or its `Reason`; a carried action missing its citation, its quote, or its `Outcome`; a `Not done` action not re-listed.

**missing:**

- `reports/week-09/sprint-retrospective.md` is absent at the snapshot.

**Guardrails:**

- The retrospective's prose, its exact action wording, and its root causes' depth are the team's; the criteria are the four sections, the row counts, the columns, and the carried actions' shape.
- The Week 8 retrospective's own shape is not re-graded; this segment judges the actions it marked `Carried: Yes` and what the Week 9 file does with them.
- A Week 8 retrospective with no action marked `Carried: Yes` makes the `## Carried Actions` table's `None` correct.
- The Sprint 9 retrospective is written at its close; the final retrospective after the handoff is Week 10's and is not graded here.
- The retrospective is the record of its sprint and is not rewritten; Week 10's file carries the history.
- A retrospective written after the cutoff is a caveat in `**Evidence:**`, not a shortfall, unless the file plainly copies the report's summary.

### S14 — Week report and submission

**Check:**

- `reports/week-09/README.md` in the snapshot, read whole, and every repository file it links.
- The Moodle PDF under `itpd-assignments-feedback/A9/submissions/<team_dir>/`, read once, for its items and its private section.
- `pdf-info.json` for the repository, the permalink, the SHA, the page count, the recording link, and the permalink-week check.
- `runs_main.json` and `runs_sha.json` for the latest link-check, Markdown-check, `actionlint`, and product-code runs on `main`, and the merged pull requests in the Week 9 window.
- `prs.json` for the merged pull requests the report cites.
- `scripts/check_snapshot_links.py` for the report's links and anchors.
- The submission procedure's merge and snapshot.
- `docs/threshold-of-success.md` and `docs/project-plan.md#quality-requirement-testing-plan` for the links the report's sections name.

**met:**

- `reports/week-09/README.md` exists at the snapshot, is merged into `main`, and the snapshot is taken from that commit.
- The report identifies the week, the project, the team, and the covered scope.
- The summary covers the Sprint 9 increment, the three UAT outcomes, the quality plan and threshold findings, the handoff preparation, and what Sprint 10 still needs.
- When same-sprint rework changed the build, the summary names the reviewed build and the released tag.
- The summary links the Sprint 9 meeting report, the UAT record and run, `REL-09`, the retrospective, and the AI usage report.
- The summary links the Week 8 report only where earlier usability evidence supports the work, and does not copy its results.
- The report carries all of these sections: `## Summary`, `## Coverage`, `## Contribution`, `## Repository evidence`, `## Deviations`, and `## Privacy`; their order is the team's.
- The `## Coverage` table carries the nine rows of `assignment-9.md`, and each artifact cell links its artifact: a repository file by its path from the repository root and the heading anchor when the row names a section, and anything else with descriptive link text.
- A coverage row whose artifact is not public, or whose absence the report explains, says so instead of linking it; when the customer refused publication, the Meeting transcript row says so and gives the reason there is no public transcript.
- No second list of the same links follows the coverage table.
- `## Contribution` maps each member's GitHub username to the work the member did, using links to commits, pull requests, or reviews where possible, and the report does not assess an individual.
- `## Repository evidence` links the merged pull requests and the latest green link-check, Markdown-check, `actionlint`, and product-code CI runs on `main`, each by its run URL.
- Each cited run's `conclusion` is `success`, its branch is `main`, and its `head_sha` is an ancestor of the snapshot.
- `## Deviations` declares any missing UAT result or missing review, and the compressed schedule when the review falls on the deadline day.
- `## Privacy` states in one line that no private-only material was committed to the repository, and no participant identity was committed to it.
- Every link in the report resolves, and every link the link check excludes is justified in prose.
- The Moodle PDF carries its six items: the project and team with the member table of GitHub usernames, real names, and university emails; the full commit-hash permalink to `reports/week-09/README.md`; the permitted private Sprint Review recording link or the reason there is none, with any permitted transcript; under `## For customer` the production address and test access, the analytics and observability dashboard and backend addresses and credentials, and the observability query access; the plan for deleting private usability data; and the one-line privacy confirmation.
- The PDF's permalink points at `reports/week-09/README.md` at the same full 40-character SHA the snapshot uses; a bare SHA with no repository permalink does not satisfy it.
- The report and every repository file it links are merged into `main` at the snapshot; nothing the assignment requires is left on an unmerged pull-request branch.
- The report's own text and the snapshot carry no real address, credential, token, real name, email address, or participant identity.

**What does not count:**

- A report that is not on `main`, or a permalink that names a branch, a tag, a short SHA, or a bare SHA with no URL.
- A report at the snapshot that differs from the merged `main` report the permalink names.
- A summary that omits the increment, the three UAT outcomes, the quality and threshold findings, the handoff preparation, or the work Sprint 10 still needs.
- A summary that claims a UAT result the record does not carry, or one that presents a `Not run` test as a pass.
- A missing `## Coverage`, `## Contribution`, `## Repository evidence`, `## Deviations`, or `## Privacy` section.
- A coverage table that omits a row or has a row whose link does not resolve; a row that neither links its artifact nor says why it is not public or absent.
- A report without a contribution table, or one that rates or explains a member's contribution.
- A workflow's run list page, a branch's run history, or a job URL as the run link: the report needs the individual green run's URL.
- A green run on a branch other than `main`, a pull-request run, or a run on a commit that is not an ancestor of the snapshot.
- A red, cancelled, or in-progress run cited as green; read `conclusion`, not the run's existence.
- A repository-evidence claim with no merged pull request, or with no green `main` run.
- A missing or thin `## Deviations` when a UAT did not run, the review did not take place, or the review fell on the deadline day.
- A missing privacy line, or a report that commits a private-only value.
- A Moodle PDF with a missing item, a missing private access detail, a missing recording link or its reason, a missing deletion plan, or no member table with university emails.
- A PDF whose permalink points at another week's report, a short SHA, or a branch.
- A private-only value committed in the repository, including a real address in the report's prose, a participant identity, or a screenshot that carries one.
- A Markdown wrapper instead of the PDF.

**partial:**

- `reports/week-09/README.md` and the Moodle PDF exist, and at least one other `met` criterion fails.
- Typical shortfalls: a report not merged or a permalink with a short or bare SHA; a summary missing one of its five parts; a missing `## Coverage`, `## Contribution`, `## Repository evidence`, `## Deviations`, or `## Privacy` section; a missing coverage row or a non-resolving link; a missing contribution table or an individual assessment; missing repository evidence or a red `main` run; a missing or thin `## Deviations`; a missing privacy line; a PDF missing an item, its recording status, or its deletion plan; a wrong-week permalink.

**missing:**

- `reports/week-09/README.md` is absent at the snapshot, or the Moodle PDF is absent.

**Guardrails:**

- The primary index is `reports/week-09/README.md`; a permalink to another week's report is the wrong-week shortfall, and the fetcher's `permalink_week_mismatch` records it.
- The report's prose, its section order, and its length are the team's; the criteria are the required content, the links, and the evidence.
- The Moodle PDF under `submissions/<team_dir>/` and the tokenized metadata in `work/<team_dir>/pdf-info.json` stay out of feedback; a finding is reported by path and kind, such as "the PDF names the private repository but gives no access instructions".
- The Week 9 report is Submission 9's record and is preserved; the final report after the handoff is Week 10's, and a team that keeps this report as the submission record is correct.
- The pitch deck, the reflection, and the final repository state are Week 10 and Week 11 deliverables, so their absence is never a shortfall here.
- A `Pass` or `Fail` claim in the report is not re-judged here; the UAT record is S7's, and the report's summary is judged for its link and its no-copy rule.
- The snapshot's commit time against the deadline is a caveat in `**Evidence:**`, never a status change; a submission after the deadline is the instructor's late-penalty question, not this rubric's.
- A Markdown wrapper instead of a PDF is a shortfall here, and the fetcher's Markdown path records it.
- The deletion plan is a Week 9 submission item; deleting the private usability data itself is Week 10's, so the PDF's plan is judged and the data's continued existence is not a shortfall.
- A coverage row for an artifact the owning segment finds missing says so and is not a second shortfall here; the missing artifact is judged in its own segment.

### S15 — AI usage

**Check:**

- `reports/week-09/ai-usage.md` in the snapshot.
- The report's AI usage coverage row and its `## Summary`.
- The team's root `AGENTS.md` and the Week 9 commits and pull requests' trailers and messages, when a claim is checkable.
- The AI policy in `course/rules.md`.

**met:**

- `reports/week-09/ai-usage.md` exists at the snapshot and names each AI tool the team used and the kind of work it was used for.
- It says how the team used each tool: what it asked for, how it worked with what came back, and how the output was checked before it went into an artifact.
- It says what worked, where a tool helped, and how the team could tell.
- It says what did not work, where a tool was wrong, slow, or misleading, and what the team did instead.
- When the team used no AI tools, the file says so explicitly in one line, and that line is complete.
- The file is the Week 9 report and carries Week 9 content, not an unchanged copy of an earlier week's file.
- The report's coverage table links the file, and the link resolves to the file the report names.
- The file carries no private-only material, no participant identity, no real name, no address, no credential, and no prompt that contains personal data.
- The file does not present generated text as an analysis the team did not check.

**What does not count:**

- A missing `reports/week-09/ai-usage.md`.
- A file that names a tool with no use and no disposition.
- A generic "we used AI for coding and writing" with no accepted, changed, or rejected output.
- A rejection with no reason, or an accepted output that no artifact reflects.
- A file copied unchanged from an earlier week with no Week 9 content.
- A coverage row that links a file other than `reports/week-09/ai-usage.md`, or no row at all.
- A file that carries a participant identity, a real name, an address, a credential, or a prompt with personal data.
- A file that presents unchecked generated text as checked.

**partial:**

- `reports/week-09/ai-usage.md` exists with the tools and their uses, and at least one other `met` criterion fails.
- Typical shortfalls: one tool with no disposition; a rejection with no reason; the coverage row missing or pointing at another file; the file mostly copied from an earlier week.

**missing:**

- `reports/week-09/ai-usage.md` is absent at the snapshot.

**Guardrails:**

- The file's language, its shape, and the number of tools are the team's; the criteria are the tools and their uses, the disposition of the output, the no-AI line when it applies, and the coverage row.
- The team is never required to have used an AI tool; a one-line no-tools answer is complete and is never a shortfall.
- The course's AI policy requires disclosure and the team's responsibility for what it submits; this segment judges the report, not the amount of AI use.
- The file's own account is the evidence; the team's `AGENTS.md` and its commit messages may corroborate a claim but are never required to name a tool.
- The Week 8 AI usage file and its claims are Week 8's and are not re-graded; this segment judges the Week 9 file.
- Generated text submitted unchecked, or filler passed off as analysis, is a shortfall where a criterion names it, and it is never a reason to lower a status that the substance already meets.
- Assignment 9 adds no agent-and-UAT or agent-and-handoff question beyond the standing AI usage report; a file that answers the standing rules is complete.

## Semantic feedback

`agent-semantic-feedback.md` is the optional companion file defined in `docs/semantic-feedback-format.md`.
The semantic agent writes it after the compliance report is final.
The compliance agent does not write the companion file.
The semantic agent starts from the report as a map, verifies each claim its verdict rests on against the snapshot at the saved SHA or the saved evidence, and never edits `agent-compliance-feedback.md`.
It never changes a status, an `Evidence gaps` flag, `Manual review required`, the overall assessment, or the grade; a segment may be `met` while its dimension is `thin`.

The five dimensions, in this order:

| Dimension | Segments | The question |
|-----------|----------|--------------|
| Results | S3, S7, S8, S9 | Do the UAT record, the runs, the quality plan results, and the threshold review support the outcome the team claims, and are failed and not-run checks presented honestly? |
| Handoff | S6, S10 | Does the review become a usable map of what the customer expects, what is ready, and what Sprint 10 still has to deliver? |
| Plan | S1, S2, S11, S12, S13 | Is the review sprint a forecast the team could steer by, and does its close leave Week 10 a clean start? |
| Customer loop | S4, S5 | Did the script prepare the review, and did the review actually test the increment with the customer? |
| Publication | S14, S15 | Can a reader who trusts the public record find the increment, the UAT outcomes, the quality and threshold results, the release, and the handoff preparation? |

### Results

Ask whether the UAT record, the runs, the quality plan results, and the threshold review support the outcome the team claims, and whether failed and not-run checks are presented honestly.
Read each test's definition and index row, its Sprint 9 run table, the meeting report's `## User acceptance tests` table, the quality plan results table against the testing plan, the threshold review table against `docs/threshold-of-success.md`, and the decisions the rows cite.

`thin` when the record is complete and the trace is weak: a `Not run` row shares a passing row's evidence, the runner says `Team` where the customer judged without saying so, the quality plan results table groups a `Fails` row with `Not verified`, a threshold goal is `Achieved` from the team's opinion rather than its measure, the index result and the run table differ in one cell, or a dropped test's history is hard to follow.
`not yet adequate` when the record cannot answer what happened: no run row carries a build, an evidence link, or a decision; a `Pass` is claimed for a test with no run; the quality plan results table omits pairs or claims results the testing plan does not record; a settled threshold goal contradicts the file; or a `Not run` is reported as a failure or a pass.

### Handoff

Ask whether the review turns into a usable map of what the customer expects, what is ready, and what Sprint 10 still has to deliver.
Read the meeting report's handoff expectations and its `## Summary`, the report's `## Handoff preparation` and its summary, the artifacts the section calls ready, and the PDF's private section for the values the public page must not carry.

`thin` when the expectations are recorded but generic: "documentation" with no reader or purpose, a ready list that is the team's task list, a missing list with no owner, or a Sprint 10 need that repeats the whole backlog.
`not yet adequate` when the section is not a map: it records no customer expectation, it does not separate ready from missing, it presents a missing artifact as ready, or it puts an access value, an address, or a participant identity in the public report.

### Plan

Ask whether the review sprint was a forecast the team could steer by, and whether its close leaves Week 10 a clean start.
Read `SPRINT-09`'s goal and velocities, the scheduled UAT, handoff, quality-plan, threshold, release, report, retrospective, and AI-usage tasks, the reviewed build, the `REL-09` tag and its protection, the release block's checked lists, the milestone's close, the unfinished issues' disposition, and the retrospective's carried actions.

`thin` when the plan is complete but the sprint would not steer: the goal is a list of the week's deliverables, the planned velocity counts task work, the UAT or handoff work sits outside `SPRINT-09`, `REL-09` claims no checked UAT while the record says tests ran, the milestone is closed with work still in it, the retrospective records no cause, or the velocity sentence sends unfinished work to a sprint that is not planned.
`not yet adequate` when the plan and the record contradict each other: the sprint has no goal or no computed velocity, `REL-09` tags a commit the record does not name, the milestone is closed while open Sprint 9 issues remain in it, the actual velocity cannot be reconciled with the completed stories, or unfinished issues still carry a milestone, a `Responsible` value, an `Accountable` value, or an assignee.

### Customer loop

Ask whether the script prepared the review and whether the review actually tested the increment with the customer.
Read the script's target, agenda, questions, roles, and rewrite, the review's date and format, the deployed build, each test's runner and outcome, the decisions each run produced, and the actions the review left for the handoff.

`thin` when the review happened but the loop is loose: the script was written after the meeting, the agenda carries no handoff question, the customer neither ran nor observed the UATs, the team showed a local build, the decisions are recorded but change no run, report, or plan, or the earlier action points close in the table only.
`not yet adequate` when the loop is missing: no in-person review, no deployed Sprint 9 build, no UAT run or observation, a review after the deadline, or a report that claims a review which did not take place.

### Publication

Ask whether a reader who trusts the public record can find the increment, the UAT outcomes, the quality and threshold results, the release, and the handoff preparation.
Read the report's summary, its quality plan results, threshold review, handoff preparation, coverage rows, contribution table, repository evidence, deviations, and privacy line, the UAT record, the meeting report and script, `REL-09`, the retrospective, `ai-usage.md`, the PDF's permalink and private items, and the links the report excludes.

`thin` when the record is complete but the reader still has to ask: the summary restates the outcomes instead of linking them, a coverage row links an index page rather than the artifact, the PDF gives no access detail or deletion plan, the AI usage file is generic, or the recording's publication status is unclear.
`not yet adequate` when the public record contradicts the repository or the PDF: the permalink names a different commit, the report is not the one the PDF links, a private-only value or a participant identity is in the repository, the coverage table omits a deliverable, the release and the report disagree about what was released, or the report names another week's report.

### Guardrails

- Ground every claim in an artifact you verified at the saved SHA or a live URL; the compliance report is a map, not evidence.
- Verify the claims your judgement depends on, not every report claim, and do not re-audit the segments.
- Prefer `evidence.sqlite` and the saved dumps; issue, tag, and milestone facts are live, so at most three live `gh` lookups for this file, and record each one.
- Judge the recording, the private usability-data repository, the recordings folder, and the university-VM deployment from the record, the UAT runs, the report, and the PDF; they need authentication or the university network, so a failed single access check is not a semantic finding.
- Write `work/<team_dir>/semantic-claims.json` and mark each claim `supported`, `contradicted`, or `unverifiable`; only supported claims feed the semantic file.
- Do not copy an address, a credential, a participant identity, a recording link, a real name, or an email address from the PDF into the semantic file.
- Do not use status vocabulary (`met`, `partial`, `missing`, `unverified`), a grade, a score, a rank, or a cross-team comparison.
- Do not repeat the `## Main issues to fix` list; say what the artifact can and cannot do yet, and what breaks first.
- A `partial` or `missing` segment does not make its dimension `not yet adequate` by itself; judge the artifact, not the count.
- If a judgement contradicts a status, record the conflict in the ledger and return it; the status wins until the operator regrades the report.
  Never edit the report to fit the judgement, and never soften the judgement to fit the status.
- Omit a dimension only when all of its segments are `unverified`; keep at least three.
  If fewer than three dimensions remain, do not write the file.
- A UAT result is a result: a `Fail` or a declared `Not run` is not a weakness of the evidence, and the question is whether it is recorded, traceable, and honest.
- The quality plan results and the threshold review are records, not reruns: a `Fails`, `Not verified`, `Missed`, or `Open` goal is a result, and the question is whether the record agrees with its source and declares what it does not know.
- The Week 10 handoff package, the final report, the project reflection, and the final repository state are out of scope; judge the Week 9 preparation, not the later delivery.

## Assignment-specific procedure deltas

1. Take the team set from the directory names under `itpd-assignments-feedback/A9/submissions/`.
   A directory that holds no PDF and no Markdown wrapper is a non-submission, not a rubric shortfall.
   Re-read the directory listing at review time and treat it as authoritative, because submissions may arrive between setup and the batch; do not use a list copied from an earlier export.
   Do not launch a compliance agent for an empty directory, create no feedback directory for it, and report it to the operator.
   When a directory holds several files, the fetcher's preferred-permalink rule selects the PDF, and the others are kept as evidence.
2. Read the Moodle PDF with the submission fetcher, which prefers the PDF that carries the full-SHA permalink to `reports/week-09/README.md` when there are several:

   ```console
   uv run python scripts/fetch_team_snapshot.py A9 "<team_dir>"
   ```

   The fetcher writes `itpd-assignments-feedback/A9/work/<team_dir>/pdf-info.json` with the repository, the permalink, the SHA, the page count, the member tokens, the recording link, and the permalink-week check, and fetches the snapshot into `itpd-assignments-feedback/A9/work/<team_dir>/snapshot/`.
   It reads the PDF's links from its annotations as well as its text, so a permalink shown only as a hyperlink is still found; a bare 40-character SHA is resolved with `gh search commits` and adopted only when one repository matches.
   The primary index is `reports/week-09/README.md`; a permalink to another week's report records `permalink_week_mismatch`, and the fetcher prints a `warn:` line, repeats it in `work/<team_dir>/summary.md`, skips the commit check and the snapshot fetch, and exits 1 with a rerun command.
   Do not grade the wrong-week target; the wrong week is the S14 shortfall, and the operator supplies the right permalink with `uv run python scripts/fetch_team_snapshot.py A9 "<team_dir>" --permalink <url>`, recorded as `permalink_source=operator`, so the snapshot fetched from that permalink governs every file check.
   When the PDF carries neither a usable permalink nor a bare SHA that resolves to exactly one repository, the fetcher stops and names the command; ask the operator for the permalink rather than guessing one, and do not invent a snapshot.
3. Read the snapshot commit time and the on-`main` result from `pdf-info.json` (`snapshot_time`, `on_main`, `on_main_status`), or re-check them with `REPO=<org>/<repo>` and `SHA=<full SHA>`:

   ```sh
   gh api "repos/$REPO/commits/$SHA" --jq '.commit.committer.date'
   gh api "repos/$REPO/compare/$SHA...main" --jq '.status'
   ```

   A status of `identical` or `ahead` puts the commit on `main`; `behind` or `diverged` does not, which is an S14 shortfall.
   Call the first value `SNAPSHOT_TIME`, and record the snapshot commit time against the deadline in `**Evidence:**`; it never changes a status.
4. Collect the live evidence into the work directory and keep it beside, not inside, the fetched snapshot.
   Preferred, one mode per run:

   ```console
   uv run python scripts/collect_github_evidence.py A9 "<team_dir>"
   uv run python scripts/collect_github_evidence.py A9 "<team_dir>" --issue-fields
   ```

   Both read `itpd-assignments-feedback/A9/work/<team_dir>/pdf-info.json`.
   The first writes `labels.json`, `issues.json`, `prs.json`, `runs_main.json`, `runs_sha.json`, `commits.json`, `milestones.json`, `releases.json`, `tags.json`, and a bounded `summary.md` there, printing counts and paths only.
   The second writes `issue-fields.json` alone, one row per issue with its type, milestone, assignees, and field values, and rebuilds `evidence.sqlite`; run it after the first, because it writes none of the first run's dumps.
   The drill-down dumps are their own runs too: `--issues <n> ...` adds `issues/<n>.comments.json`, `issues/<n>.timeline.json`, and `issues/<n>.edits.json`; `--paths <path> ...` adds `paths/<path>.json`; `--timelines [<n> ...]` adds `issues/<n>.timeline.json` at one paginated request per issue, and a bare `--timelines` collects every issue's timeline, so name the issues when only a few need it.
   Read `summary.md` first: it carries the issue counts, the pull-request numbers, the failing runs, the tags, and each milestone's due date with its open and closed issue counts, in at most 60 lines.
   Open a dump only through a bounded projection that prints at most about 40 lines (`head -n 40`, a `jq` projection, or an `rg` match); never `cat` a full dump, because `commits.json` reached 1.35 MB and `prs.json` 284 KB in an earlier batch.
   `--summary` rebuilds the digest from the saved dumps without calling `gh`.
   `--issue-fields` is its own mode: it is not combined with `--summary`, `--issues`, `--paths`, or `--timelines`.
   The raw fallback commands are:

   ```sh
   gh label list --repo "$REPO" --limit 200 --json name,description
   gh issue list --repo "$REPO" --state all --limit 1000 \
     --json number,title,labels,state,stateReason,createdAt,closedAt,body,url,author,issueType,closedByPullRequestsReferences
   gh pr list --repo "$REPO" --state all --limit 500 \
     --json number,title,author,headRefName,baseRefName,state,createdAt,mergedAt,closedAt,body,closingIssuesReferences,reviews,files,url
   gh run list --repo "$REPO" --branch main --limit 100 \
     --json databaseId,workflowName,headSha,event,status,conclusion,createdAt,url
   gh api "repos/$REPO/actions/runs?head_sha=$SHA" \
     --jq '.workflow_runs[] | [.name, .event, .conclusion, .html_url] | @tsv'
   ```

   For each story and task issue a check needs, read its comments, its timeline of label, rename, milestone, and close events, and its body edit history:

   ```sh
   gh api "repos/$REPO/issues/<n>/comments" --paginate
   gh api "repos/$REPO/issues/<n>/timeline" --paginate
   gh api graphql -F owner='<org>' -F name='<repo>' -F n=<n> -f query='
     query($owner: String!, $name: String!, $n: Int!) {
       repository(owner: $owner, name: $name) {
         issue(number: $n) {
           milestone { title dueOn }
           assignees(first: 10) { nodes { login } }
           lastEditedAt
           userContentEdits(first: 100) { nodes { editedAt diff } }
         }
       }
     }'
   ```

   The REST `body` stays in `issues.json`, and the GraphQL fields add the milestone, the assignees, and the edit history beside it.
   For the history of a repository path and the pull request behind each commit:

   ```sh
   gh api "repos/$REPO/commits?sha=$SHA&path=<path>&per_page=100" \
     --jq '.[] | [.sha, .commit.committer.date, (.commit.message | split("\n")[0])] | @tsv'
   gh api "repos/$REPO/commits/<commit>/pulls" --jq '.[] | [.number, .title, .merged_at] | @tsv'
   gh pr diff <n> --repo "$REPO"
   ```

5. Judge every issue as of `ISSUE_CUTOFF`, `2026-11-29T23:59:59+03:00`, for every team:

   - Count only issues whose `createdAt` is at or before `ISSUE_CUTOFF`.
     An issue opened after `SNAPSHOT_TIME` but by `ISSUE_CUTOFF` counts like any other, and an issue opened after the cutoff is not judged.
   - Take an issue's labels at `ISSUE_CUTOFF` from its timeline's `labeled` and `unlabeled` events, its title from `renamed` events, and its open or closed state and close reason from `closed` and `reopened` events.
   - Take its body from the last edit at or before `ISSUE_CUTOFF` when the edit history allows it; otherwise judge the current body and say so in `**Evidence:**`.
   - Take its milestone from the `milestoned` and `demilestoned` events when the issue has them, and its current milestone otherwise, noting in `**Evidence:**` which was read.
   - The `issue_state_at_cutoff` view in `evidence.sqlite` answers the label set, milestone, and close or reopen state at the cutoff for every collected timeline in one query; `issue_events` answers when the question needs the events themselves or a time other than the cutoff, such as the planning time for S1.
   - A comment or edit made after `ISSUE_CUTOFF` is a caveat, never a shortfall.
   - Post-cutoff file state is a caveat and never a status change, except in a segment that judges the snapshot, which reads the file at `SNAPSHOT_TIME`.
   - Set `Evidence gaps: yes` only when the state at `ISSUE_CUTOFF` cannot be read and the difference could change the status.
   - Pull requests, Actions runs, repository files, tags, releases, and milestones stay judged as of `ISSUE_CUTOFF`, and the snapshot stays the evidence for files.
6. Identify the Week 9 pull requests: every pull request created on or after Friday 20 November 2026, 00:00 Innopolis time, the start of Week 9 in `course/syllabus.md`, and by `ISSUE_CUTOFF`.
   A pull request merged at or before the team's Assignment 8 snapshot commit is part of the Week 8 submission, not a Week 9 pull request.
   Read that SHA from the saved A8 feedback report's `Primary index reviewed` link at `itpd-assignments-feedback/A8/feedback/<team_dir>/agent-compliance-feedback.md`, or from the A8 submission PDF.
   When neither is available, use the team's A8 cutoff as the boundary, `2026-11-21T23:59:59+03:00`, and say in `**Evidence:**` which boundary was used.
   The in-scope pull requests for the UAT record, the review, the quality plan, the threshold, the release, the close, and the report's evidence run from the start of Week 9 to `ISSUE_CUTOFF`, without Dependabot pull requests and pull requests a workflow opened.
7. Gather the pull-request facts below as evidence. These are Week 1 and Week 2 mechanics and are not re-graded in Assignment 9, except where a criterion names them: S2's task-issue shape and S14's repository-evidence pull request. Record an anomaly in `**Evidence:**` only; never make it a shortfall unless a criterion names it.

   ```sh
   gh pr list --repo "$REPO" --state all --limit 500 \
     --json number,headRefName,author,state,mergedAt,closingIssuesReferences,reviews,milestone \
     --jq '.[] | {n: .number, branch: .headRefName, author: .author.login, state, merged: .mergedAt,
                  closes: [.closingIssuesReferences[].number],
                  approvers: [.reviews[] | select(.state == "APPROVED") | .author.login] | unique,
                  milestone: .milestone.title}'
   ```

   - `closes` has exactly one number, and that issue carries the `Task` issue type.
   - `branch` matches `^<that number>-[a-z0-9]+(-[a-z0-9]+)*$`.
   - A merged pull request has an approver other than its author, its task's body has every criterion ticked as `- [x] AC-nn:`, and the task's `stateReason` is `COMPLETED`.
   - A pull request closed without merging left its task `NOT_PLANNED` with a comment that gives the reason and links the pull request.
8. Read the refined backlog and the scheduled tasks from the issue dumps at `ISSUE_CUTOFF`:

   ```sh
   jq -r '.[] | [.number, (.type // "-"), (.milestone // "-"),
                   ((.field_values // []) | map(select(.name == "MoSCoW") | .value) | join(",")),
                   ((.field_values // []) | map(select(.name == "Story Points") | .value) | join(",")),
                   ((.field_values // []) | map(select(.name == "Priority") | .value) | join(",")),
                   ((.field_values // []) | map(select(.name == "Responsible") | .value) | join(",")),
                   ((.field_values // []) | map(select(.name == "Accountable") | .value) | join(",")),
                   ((.assignees // []) | join(","))]
                  | @tsv' "{TEAM_WORK}/issue-fields.json" | head -n 60
   jq -r '.[] | select(.number == <n>) | .body' "{TEAM_WORK}/issues.json" | head -n 40
   ```

   - The first projection answers the type, the milestone, the five field values including `Priority`, and the assignees for the issues in the page it prints; narrow it with `select(...)` when the list is long.
   - The body projection answers the criteria and the `### Requirements`; read it for each scheduled task and each refined story, and use `issues/<n>.edits.json` when the body changed at the cutoff.
   - The stories and tasks opened on or after `2026-11-20T00:00:00+03:00` are the week's; the open stories and tasks in no milestone are the product backlog, and the ones the team places in `SPRINT-09` are the ones refinement and planning must have made ready.
   - Every `FR-nnn` and `ADR-nnn` a task's `### Requirements` names must resolve in the snapshot, and a task that serves none says `None: repository upkeep`.
9. Read the UAT record and its artifacts at the snapshot:

   ```sh
   find "{TEAM_WORK}/snapshot/docs" -maxdepth 1 -name 'user-acceptance-tests.md' -type f
   uv run python scripts/check_snapshot_links.py "{TEAM_WORK}/snapshot" --issue-bodies "{TEAM_WORK}/issues.json"
   ```

   - Read `docs/user-acceptance-tests.md` whole: the index, the three `## UAT-nn` sections, and each run table.
   - The link check answers the record's links and anchors, the meeting report's `#user-acceptance-tests` anchor, and the report's own links; a broken link is the shortfall of the segment that owns the file, and the report's own links are S14's.
   - Check the definitions and the index against S3, the Sprint 9 runs against S7, and the meeting report's `## User acceptance tests` rows against both.
   - The record is public and sanitized: it carries the participant-free journey and the synthetic test account, and no private address, credential, identity, or recording link.
10. Check the Sprint 9 review:

    ```sh
    head -n 40 "{TEAM_WORK}/snapshot/reports/week-09/meeting-report.md"
    head -n 40 "{TEAM_WORK}/snapshot/reports/week-09/meeting-script.md"
    ```

    - Compare the meeting date with the Week 9 window and the cutoff; a meeting on or after 20 November and by 29 November is correct, and a meeting after the cutoff is a shortfall.
    - Find the script's first commit and the report's, and compare them with the meeting date; a script written after the meeting is S4's shortfall.
    - Read the report's `## User acceptance tests`, its `## Decisions`, its `## Previous action points`, and its `## Previous open questions`; check each UAT run's `DEC-nnn` and each story verdict's `US-nn`.
    - Read the Week 8 report's action points and open questions for the rows the Week 9 report closes.
    - Read the PDF's recording link or its reason there is none, and the permitted transcript's claim.
11. Check the quality plan results against the testing plan:

    ```sh
    rg -n "^## Quality plan results|^## Threshold review|^## Handoff preparation" "{TEAM_WORK}/snapshot/reports/week-09/README.md"
    rg -n "^## Quality Requirement Testing Plan|^\| .*QRT-|^\| .*QR-" "{TEAM_WORK}/snapshot/docs/project-plan.md" | head -n 40
    ```

    - The first projection answers the report's three W9 sections; read each in full.
    - The second answers the testing-plan row's `Status`, `Checked`, `Planned for sprint`, and `Evidence`; read the table in full when a row's result or linkage matters.
    - The report's `## Quality plan results` table is a different table from the plan's six-column table: it carries one row per `QR-nn QRT-nn` pair, grouped by the four results, with the result, the last check, and the plan link.
12. Check the threshold review against the threshold file:

    ```sh
    rg -n "^## TOS-|^(?:- )?\*\*(?:Status|Measure|Outcome|Changed|Dropped):\*\*" "{TEAM_WORK}/snapshot/docs/threshold-of-success.md" | head -n 80
    ```

    - The projection answers each goal's status, measure, outcome, changes, and drop; read the goal in full when its verdict matters.
    - Confirm the report's `## Threshold review` table covers every goal that was `Open` when the review began, and that each status agrees with the file.
    - Check each `Achieved` or `Missed` goal's `**Outcome:**`, each `Dropped` goal's `**Dropped:**`, and each `**Changed:**` bullet against the customer's `DEC-nnn`.
13. Check the release against the tag:
    - Read `releases.json` for the tag names and dates; read the release title and body from the rendered release page or the raw `gh api "repos/$REPO/releases?per_page=100"` response, because the collector's dump omits them; read `gh api "repos/$REPO/git/refs/tags/<tag>"` for the commit the tag names.
    - Confirm that the tag's commit is an ancestor of `main`, with `gh api "repos/$REPO/compare/<tag>...main" --jq '.status'`, which is `ahead` or `identical` when it is.
    - Read the changelog's dated section, the plan's `REL-09` block, and `reports/week-09/README.md` at the snapshot, and find, for each, the pull request that first added it, with the commits API over the file's path.
    - Compare the merge time of those three pull requests with the tag; the tag must be first, the changelog's dated section must be merged before the release body is published, and the plan's block and the report follow. Use the tag's push time when it can be read; otherwise use the tag's commit date and say so in `**Evidence:**`.
    - Read `gh api "repos/$REPO/rulesets"` and each tag ruleset for the protection that covers tag pushes.
    - Build `**Checked QRs:**` from the testing plan's `Checked` cells: a requirement belongs when at least one of its tests has `SPRINT-09` there, whatever the row's `Status`.
    - Build `**Checked UATs:**` from the UAT record's Sprint 9 run rows: a test that ran belongs, and a `Not run` test does not.
    - Read `SPRINT-09`'s milestone state and the issues rescheduled out of it.
14. Check the sprint close and the retrospective from the issue dumps and the plan:
    - From `issues.json`, take the stories closed as completed at `ISSUE_CUTOFF` in `SPRINT-09`'s milestone and their `Story Points` from `issue-fields.json`; add them by hand and compare the total with `**Actual Velocity:**`.
    - Read the unfinished Sprint 9 issues at the close: their milestone must be empty, their `Responsible` and `Accountable` values cleared, their assignees removed, their `Priority` kept, and a story's `MoSCoW` kept.
    - Read `reports/week-09/sprint-retrospective.md`'s four sections, their columns, and their row counts, and check each `## Carried Actions` row against `reports/week-08/sprint-retrospective.md`'s `Carried: Yes` actions.
    - Confirm every `Not done` action is re-listed in `## Actions` with `Carried: Yes`.
15. Check the handoff preparation and the AI usage report:
    - Read the report's `## Handoff preparation` whole, and the meeting report's handoff expectations; confirm the section separates what is ready from what is missing and names what Sprint 10 still needs.
    - Read `reports/week-09/ai-usage.md` whole, and check it against the standing AI usage rules and the team's `AGENTS.md` and Week 9 commits when a claim is checkable.
16. Check the private usability data's declaration against the PDF:

    ```console
    gh repo view "<organization>/<repo>-usability-data" --json isPrivate,visibility 2>&1 | head -n 5
    ```

    - The call answers whether the repository exists and is private when the agent has access; when it fails, judge the declaration in the UAT record, the report, and the PDF, and record the unverifiable access as an evidence gap for that check only.
    - The PDF's items carry the recording link or its reason, the production and telemetry access under `## For customer`, and the plan for deleting private usability data; read them once here and in S14, and never copy a value into feedback.
    - The deletion plan is the Week 9 item: deleting the private data itself is Week 10's, and the data may still exist at the Week 9 snapshot.
17. Scan the snapshot for private-only material:

    ```console
    uv run python scripts/scan_privacy.py A9 "<team_dir>"
    ```

    It reads `itpd-assignments-feedback/A9/work/<team_dir>/pdf-info.json`, strips inline `data:...;base64,` payloads, and checks email addresses, phone numbers, `.env` and key files, recording links outside meeting artifacts, and the real names from the PDF member table, including hits in meeting artifacts.
    It reports one line per file with a count, such as `docs/user-acceptance-tests.md: email address (x2)`, plus per-rule hit and file totals; the exit code is 1 when it finds any.
    Its rules do not include participant identity, private addresses in prose, or credentials in the PDF, so check the public UAT record, the meeting artifacts, the report, and the deployment documentation for a participant name, a raw note, a private address, a credential, or a recording link; report a hit by path and kind.
    The raw fallback is email addresses with `grep -rnE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'`, phone numbers, the real names from the PDF member table, recording links in the submission and outside the meeting artifacts, `.env` files, and the addresses and credentials from the PDF searched over the snapshot.
    Report each finding by path and kind only, with the number of hits per file.
18. Grade each of the 15 segments independently, and report each shortfall only in the segment that owns it in the [segment overview](#segment-overview).

## Assignment-specific constraints

- The `Primary index reviewed` metadata bullet points to `reports/week-09/README.md` at the snapshot whenever the snapshot is inspectable.
- Moodle-only items are judged from the PDF, and their absence from the repository is correct: the member table with real names and university emails, the permitted Sprint Review recording link and its access, the production address and test access, the analytics and observability dashboard and backend addresses and credentials, the observability query access, the plan for deleting private usability data, and a transcript the customer refused to publish.
- Never copy a real name, an email address, a dashboard or backend address, a credential, a recording link, or a participant identity from the PDF into feedback; refer to people by GitHub username, to the customer as `Customer`, to a participant by `P-nn`, and to an address or credential by the placeholder or by the kind of finding.
- A recording, a private repository, a recordings folder, or an external view that fails its single access check is an evidence gap for that check only, and the surrounding evidence is still judged.
- Week 1 to Week 8 artifacts are not re-graded on their own requirements: repository setup, branch protection, the link-check configuration, Dependabot, the research content, the vision, the assumptions, the issue forms and fields, the project's table view, the risk register's older risks, the threshold of success's earlier goals and statements, the plan's Week 3 to Week 8 parts, the Definition of Done, `CONTRIBUTING.md`, `docs/setup.md`, the documentation site, the functional requirements, the architecture document, the ADR records, the glossary's older terms, the team's `AGENTS.md`'s Week 4 requirements, `REL-03` to `REL-08`, the usability test's design, sessions, results, and instrumentation, the configuration plan and evaluation, and the Week 1 to Week 8 meeting artifacts, reports, and retrospectives.
- Week 1 to Week 8 artifacts are checked only where Assignment 9 requires it: the plan's `### SPRINT-09` and `### SPRINT-10` (S1), the stories, task issues, and refinement (S2), the three UAT definitions (S3), the Week 8 meeting report's action points and open questions (S6), the UAT record and its Sprint 9 runs (S3, S7), the testing plan's rows and statuses (S8, S11), `docs/threshold-of-success.md` (S9), the `REL-08` release block read only as the baseline S11 compares `**Checked QRs:**` against, never re-graded, the Week 8 retrospective's `Carried: Yes` actions (S13), `CHANGELOG.md`'s `[Unreleased]` and released section (S11), the link check and the Markdown check, `actionlint`, and the product-code CI green on `main` (S14), and the `SPRINT-09` milestone and the issues in it (S2, S11, S12).
- When a Week 8 artifact Assignment 9 builds on is absent, such as a Week 8 meeting report with no action points or a Week 8 retrospective with no file, judge the Assignment 9 item against what exists, report the absence in the segment that owns the artifact it should contain, and do not report the Week 8 absence again.
- A Week 8 report with no action point due by Week 9 or no open question makes `None` in the matching `## Previous` section correct, and it is never a shortfall.
- The Week 8 deadline does not move Week 9: the A8 cutoff `2026-11-21T23:59:59+03:00` bounds the Week 8 submission only, and the Week 9 cutoff stays `2026-11-29T23:59:59+03:00` for every team.
- The Week 9 Sunday deadline is the submission's date, not the class week's end: `SPRINT-09`'s `**Due:**` and its GitHub milestone are `2026-11-29`, while the class week ends on 26 November.
  `SPRINT-10` starts on Monday 30 November 2026 and is due `2026-12-06`.
- Both final customer reviews require a live, in-person meeting, and the written fallback for an ordinary meeting does not apply: an asynchronous or online-only Sprint 9 review is a shortfall.
- A review held on or after 20 November and by `ISSUE_CUTOFF` is in the Week 9 window; a review before 20 November is Week 8's, and a review after the cutoff is a shortfall.
- A review that could not take place is a declared shortfall, not a missing submission: the submission identifies the missing review, the UAT index links the weekly report's missing-review record, and the deviation is declared, rather than a review or a run being invented.
- A UAT that could not run is a declared `Not run` with its reason, or a rescheduled run within the review window; a `Fail` is a result and not a shortfall.
- Exactly three initial UATs are defined, `UAT-01` through `UAT-03`; a dropped test keeps its heading, identifier, and history, and a replacement takes the next unused identifier, never the dropped one.
- The quality plan results are the report's index of the testing plan, not a rerun: a `Fails` or `Not verified` row is a result, and the rubric never asks for the test to be run again.
- The threshold review evaluates every `Open` goal against its existing `**Measure:**`; a goal whose deadline is still ahead may stay `Open`, `Missed` is a result, and the Week 6 to Week 8 proposal round is not repeated.
- The handoff preparation is the Week 9 report's record of what the customer expects, what is ready, and what is missing; the `handoff.md` package, the customer's acceptance decision, and the UAT rerun are Week 10's and are never required here.
- The plan for deleting private usability data is a Week 9 submission item; deleting the data itself is a Week 10 action, so the private repository and the recordings folder may still exist at the Week 9 snapshot, and their continued existence is not a shortfall.
- The pitch deck is a separate Moodle submission with no repository copy; the project reflection and the final repository state are Week 10's and Week 11's. Their absence is never an Assignment 9 shortfall.
- The product code, its tests, the deployed university VM, the analytics and observability dashboards, and the environments are earlier weeks' deliverables: their absence is never excused as "not this week's" where the UAT runs or the quality plan results need them.
- The course-materials submodule is Recommended; excluding its directory from both checks is allowed, and its absence is never a shortfall.
- A submission after the deadline is the instructor's late-penalty question, not this rubric's; read the snapshot's commit time against the deadline in `**Evidence:**` only.
- A commit, comment, tag, deploy, or edit after `ISSUE_CUTOFF` is a caveat and never repairs the state at the cutoff; it is a shortfall only where a criterion names the cutoff, such as S11's tag date.
- Use the course's terminology in feedback: `Customer` for the person the team answers to, user acceptance test, UAT record, journey, start state, steps, expected result, runner, reviewed build, run, review session, handoff preparation, handoff, quality plan results, threshold review, threshold of success, goal, measure, outcome, dropped, sprint, sprint planning, product backlog refinement, sprint backlog, sprint review, sprint milestone, story points, velocity, retrospective, release, changelog, weekly report, weekly public report, private-only artifact, deviation, action point, open question, decision, recording, transcript, private usability-data repository, recordings folder, and telemetry.
