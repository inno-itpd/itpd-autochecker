# Assignment 10 Grading Criteria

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
If the checked-out submodule differs from that commit, read each file with `git -C assignments/A10/itpd show 33e889a8617d04a1c31c4ab395c75cf15224ad4e:<path>`.

- `assignments/A10/itpd/assignments/assignment-10.md` — the student-facing brief: Parts 1–6, What Good Looks Like, the repository report, the Moodle report, the submission procedure, and the checklist.
- `assignments/A10/itpd/requirements/customer-meetings-requirements.md` — the final in-person review, the handoff and its `handoff.md` rows, the 60-minute script, the meeting report, and the transcript.
- `assignments/A10/itpd/requirements/weekly-report-requirements.md` — the final report, the threshold-of-success results table, the project reflection, the AI usage report, declaring deviations, and the Submission 10 wrapper.
- `assignments/A10/itpd/requirements/repository-requirements.md` — the root `README.md`, permalinks and snapshots, the environments and the VM shutdown, the final repository state, and the code freeze.
- `assignments/A10/itpd/requirements/planning-requirements.md` — the `SPRINT-10` plan, the `#### REL-10` block, the release fields, the milestones, and the threshold of success.
- `assignments/A10/itpd/requirements/releases-requirements.md` — `CHANGELOG.md`, Semantic Versioning, the protected tag, the release body, and the final release.
- `assignments/A10/itpd/requirements/user-acceptance-tests-requirements.md` — the handoff UAT session, the test record's `SPRINT-10` column and run rows, and the missing-handoff rule.
- `assignments/A10/itpd/requirements/visibility-requirements.md` — the Week 10 privacy rules and deleting private usability data.
- `assignments/A10/itpd/requirements/sprint-ceremonies-requirements.md` — the final sprint planning, refinement, retrospective, and its final-sprint rule.
- `assignments/A10/itpd/requirements/issue-tracking-requirements.md` — the final issue disposition, the milestone closes, and the handoff's Issues-page link.
- `assignments/A10/itpd/requirements/general-requirements.md` — the final report and reflection terms, artifact locations, and traceability into Week 10.
- `assignments/A10/itpd/guides/final-sprints.md` — the method for planning Sprint 10, releasing the MVP, conducting the handoff, recording the results, writing the reflection, and closing the sprint.
- `assignments/A10/itpd/course/syllabus.md` — the Week 10 objectives and deliverables, the Friday 27 November to Thursday 3 December class week, the Sunday 6 December deadline, and the Week 11 exam.
- `assignments/A10/itpd/course/rules.md` — the course contract, the AI policy, the submission channel, and the deadline policy.

Apply every rule marked `**Since: W1**` through `**Since: W10**`.
No later marker exists in the pinned materials: Week 11 is the final exam and the individual reflection and peer evaluation, and their absence is never an Assignment 10 shortfall.

## Assignment parameters

- Report title: `# Assignment 10 Compliance Feedback`
- Week: `W10`
- Course materials: `assignments/A10/itpd` at `33e889a8617d04a1c31c4ab395c75cf15224ad4e`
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

Use the status vocabulary of `docs/compliance-feedback-format.md` and the evidence states of `docs/grading-policy.md`.
A segment is `met` only when every `met` criterion below holds on verified evidence.
A segment is `partial` when its core artifact exists and at least one verified shortfall remains.
A segment is `missing` when the `missing` criterion below holds.
A segment is `unverified` when its core evidence could not be read, such as S10 when the tags and releases cannot be read at all, or S6 when neither the report, the UAT record, nor the PDF settles whether the handoff took place.
Recommended items and the What Good Looks Like points are quality notes for the instructor, and they never cause a shortfall unless they coincide with a Required rule.

### S1 — Sprint plan and milestones

**Check:**

- `docs/project-plan.md`'s `### SPRINT-10` section in the snapshot, and its `### SPRINT-09` section for the close that S11 judges.
- `milestones.json` and the raw `gh api "repos/$REPO/milestones?state=all&per_page=100"` for `SPRINT-10`'s title, due date, state, and issues.
- `issue-fields.json` for the `Story Points` of the product stories scheduled in `SPRINT-10`.
- `reports/week-09/README.md`'s `## Handoff preparation` for the work the Sprint 10 plan schedules.

**met:**

- `### SPRINT-10` carries the sprint's real goal in one sentence, replacing the provisional goal, and the goal states the result the handoff leaves the customer rather than a list of the week's deliverables.
- `### SPRINT-10` carries `**Due:** 2026-12-06`, a `**Sprint Backlog:**` link to its own GitHub milestone, and `**Planned Velocity:**` set at planning.
- `**Planned Velocity:**` is a whole number computed by hand from the `Story Points` of the product stories scheduled in `SPRINT-10`'s milestone, and it equals their sum.
- A sprint that schedules only the release, the review and handoff, the UAT re-run, the final report, the reflection, the README rewrite, the final repository state, the retrospective, and the AI usage has a planned velocity of `0`, and its goal says what that work delivers.
- The GitHub milestone `SPRINT-10` exists exactly once with the due date `2026-12-06`, and its issues are the sprint's work.
- The plan's figure and the scheduled stories agree: no product story counted in the planned velocity sits outside `SPRINT-10`'s milestone, and no product story inside it is left out of the figure.
- `SPRINT-10` sits outside every `MLS-nn` run, and no `MLS-10` is invented.
- The sprint was planned after the Sprint 9 review, and the provisional goal the Week 9 plan carried is replaced.

**What does not count:**

- `### SPRINT-10` still carrying its provisional goal, a goal that is a task list, or a goal that names the week's artifacts instead of a result.
- A missing `**Due:**`, a due date other than `2026-12-06`, or a `**Sprint Backlog:**` link to an issue list, the GitHub project, or a milestone that is not the sprint's.
- A planned velocity copied from `SPRINT-09`, guessed, or computed from the release, handoff, UAT, report, or other task work.
- `**Planned Velocity:**` added after the sprint closed, or a figure that counts a story the sprint did not have at planning.
- A missing GitHub milestone, a duplicate `SPRINT-10` milestone, or a scheduled product story absent from the milestone.
- An `MLS-10` run invented to cover `SPRINT-10`.
- A `SPRINT-10` plan written before the Sprint 9 review settled the handoff expectations.

**partial:**

- `### SPRINT-10` carries a goal and its `**Due:**` and at least one other `met` criterion fails.
- Typical shortfalls: a provisional goal left in place; a missing backlog link; a planned velocity that does not equal the scheduled product stories; a task-only sprint with a non-zero figure; a wrong or missing milestone due date; a duplicate milestone.

**missing:**

- `### SPRINT-10` is absent, or it carries neither its goal nor its `**Due:**`, or `docs/project-plan.md` is absent at the snapshot.

**Guardrails:**

- The plan's Week 3 to Week 9 parts, its older sprints, `REL-03` to `REL-09`, and the provisional plan section are not re-graded; this segment judges `SPRINT-10`, its milestone, and the goal that replaced the provisional one.
- The Sprint 9 milestone's close and the unfinished Sprint 9 issues' disposition belong to S11, not to this segment.
- Velocity is computed by hand from the `Story Points` values, because a single-select field holds one option and cannot be added up.
- The planned velocity is the product stories selected at planning; when a story moves out during the sprint, the move is judged from the issues in S2 and the actual velocity in S11.
- The GitHub milestone's due date is the week's hard deadline; the milestone's close and the issues in it are S11's.
- A plan edited after `ISSUE_CUTOFF` is a caveat in `**Evidence:**` and never repairs the state at the cutoff.
- Avoiding new user stories is Recommended, not Required: a refined new story in `SPRINT-10` is allowed when it is counted in the planned velocity and judged in S2.

### S2 — Backlog refinement and task scheduling

**Check:**

- `issue-fields.json`, `issues.json`, and the saved timelines for the open story and task issues, their types, their milestones, their `Priority`, `Responsible`, and `Accountable` values, their assignees, and their `Story Points` and `MoSCoW` values.
- `docs/project-plan.md`'s `### SPRINT-10` and the issues scheduled in its milestone.
- `reports/week-09/README.md`'s `## Handoff preparation` and `reports/week-10/meeting-script.md` for the work the schedule must make room for.

**met:**

- The week's task work is scheduled in `SPRINT-10`'s milestone: `REL-10`, the combined review and handoff, the UAT re-run, the final report, the project reflection, the README rewrite, the final repository state, the retrospective, and the AI usage.
- The combined in-person review and handoff is scheduled by 6 December, early enough to leave several hours after it for the handoff updates, the checks, and the Moodle upload before 23:59.
- Any new product story is refined: its scope is settled, its acceptance criteria are runnable, its `Story Points` is set and at most `13SP`, and it is scheduled in `SPRINT-10`'s milestone and counted in the planned velocity.
- Each refined item that is not yet scheduled sits in no sprint's GitHub milestone, with no `Responsible` value, no `Accountable` value, and no assignee.
- Every scheduled task issue carries its `### Requirements` section, at least one `AC-nn`, its `Priority`, its milestone, its `Responsible` and `Accountable` values, and the matching assignees.
- A task that serves no requirement says `None: repository upkeep`; a release, handoff, UAT, report, reflection, final-state, retrospective, or AI-usage task may say so, and a product task never does.
- The tasks that update the UAT record, the threshold goals, `handoff.md`, and the `REL-10` block are scheduled before the cutoff.

**What does not count:**

- A story or task the sprint needs absent from `SPRINT-10`'s milestone.
- A UAT re-run, a review, or a handoff with no task issue.
- A story scheduled with no `Story Points`, with a `Story Points` above `13`, or with acceptance criteria that are not runnable.
- A scheduled task issue with no `### Requirements`, no acceptance criterion, no `Priority`, no milestone, no `Responsible` or `Accountable` value, or no assignee.
- A product task whose `### Requirements` says `None: repository upkeep`.
- A refined item that still carries a milestone, a `Responsible` or `Accountable` value, or an assignee.
- A handoff scheduled so late that the handoff updates, the checks, and the upload cannot be done by the cutoff.

**partial:**

- The Sprint 10 task work is scheduled and at least one other `met` criterion fails.
- Typical shortfalls: one task absent from `SPRINT-10`; the review unscheduled or scheduled without time after it; a task issue lacking a field or a criterion; a refined item still carrying a milestone or assignees; a new story without a points value.

**missing:**

- No Sprint 10 task is scheduled in `SPRINT-10`'s milestone, or neither the refined backlog nor the schedule can be read at the cutoff.

**Guardrails:**

- Scheduling is the single act that sets the milestone, `Responsible`, `Accountable`, and the assignees; an issue missing one of them is not scheduled.
- The assignment is task-only by design: no new product story is required, and `0` planned velocity is correct for a task-only sprint.
- The deadline-day handoff and its compressed schedule are declared under `## Deviations` in the final report, which S16 judges; this segment judges only that the meeting is scheduled with time after it.
- The plan's own list may name the tasks; the issues are the schedule, so a task named in the plan but not scheduled in the milestone is a shortfall here.
- Task issues opened in Week 9 for Sprint 10 work count when they sit in `SPRINT-10`'s milestone; the week an issue was opened is not itself the criterion.
- A story that moves out of the sprint is judged at S11's disposition; a story completed in Sprint 10 stays in the closed milestone.

### S3 — User-facing README

**Check:**

- `README.md` in the snapshot, and the commit that last changed it.
- `reports/week-10/README.md` in the snapshot and in the commit history, for the placeholder the team merged before the handoff.
- `docs/setup.md` and `docs/deployment.md`, whose links the README carries.
- The week-10 report's `## Course information` target link.

**met:**

- `README.md` is rewritten for product users: it describes what the product does in product terms rather than as a course or team working note.
- It links `docs/setup.md` and `docs/deployment.md`, and both links resolve at the snapshot.
- It ends with `## Course information` carrying the project name, the team number, a note that the product was built for ITPD, and a link to `reports/week-10/README.md`.
- A placeholder `reports/week-10/README.md` carrying only its section headings was merged before the handoff, and the `## Course information` link resolves both before the handoff and at the snapshot.
- The README carries no private value, no credential, and no address.
- The README's install or run statements agree with `docs/setup.md`; a product user following it reaches the setup path rather than a course instruction.

**What does not count:**

- A README that is still the Week 1 course front door, a work-in-progress note, or a team-process description with no product description.
- A README with no setup or deployment link, or a link that does not resolve at the snapshot.
- A `## Course information` section missing the project name, the team number, the ITPD note, or the Week 10 report link, or pointing at another week's report.
- A placeholder report left as the final report at the snapshot.
- A private address, credential, or recording link in the README.

**partial:**

- The README carries a product description and `## Course information` and at least one other `met` criterion fails.
- Typical shortfalls: one required link missing or broken; the ITPD note absent; the placeholder report merged only after the handoff; the setup statements disagreeing with `docs/setup.md`.

**missing:**

- `README.md` is absent at the snapshot, or it carries neither a product description nor `## Course information`.

**Guardrails:**

- The Week 1 and Week 3 README requirements are superseded by the Week 10 rewrite; the earlier README history is not re-graded.
- The placeholder's section headings may be the final report's headings, and the placeholder may be completed after the handoff; the final report's content is S16's.
- The documentation site and the maintained `docs/` content are S12's final-state items; this segment judges the root README and its links.
- A broken external link in the README is judged here when it belongs to the README's content, and its link-check configuration is S12's.
- The README's length, tone, and screenshot choices are Recommended points and never shortfalls on their own.

### S4 — Sprint 10 review and handoff script

**Check:**

- `reports/week-10/meeting-script.md` in the snapshot, and the commit that first added it against the meeting date.
- The assignment's Part 2 item 3 and Part 3 item 1, the `Meeting Script` requirement, and the Sprint 10 script example.
- The UAT record's three active tests and `docs/threshold-of-success.md`, whose contents the agenda and questions must cover.
- `reports/week-09/meeting-report.md` for the earlier action points and open questions the script must settle.

**met:**

- The script exists at `reports/week-10/meeting-script.md` and was written before the meeting: its first commit is on or before the meeting date.
- It carries exactly `## Context`, `## Agenda`, `## Questions`, `## Roles`, and `## Key improvements`, in that order, and a section with nothing in it says `None`.
- `## Context` states the problem-space sentence, what the team already believes, and the meeting's target in one sentence: check the MVP and obtain the customer's handoff decision.
- `## Agenda` is a numbered list of the 60-minute meeting, each part with its timebox, what is shown, and the numbers of the questions asked there; the timeboxes add up to the planned length.
- The agenda's first part asks the three permission questions, and its last part reads back the decisions and action points.
- The agenda gives the three active UATs the time to run on the deployed `REL-10`, walks through `handoff.md`, and names the tested build.
- `## Questions` is numbered and each question is tagged open or closed, and the questions cover the three active UATs, the handoff acceptance question, every earlier action point this meeting must settle, and every threshold goal still open.
- `## Roles` names the moderator, the note taker, and the observer, and says the customer runs the tests with the team-run fallback stated.
- `## Key improvements` gives at least one rewritten question as the before, the after, and the principle behind the rewrite.

**What does not count:**

- A script written after the meeting, or a script whose only commit after the meeting rewrote its content.
- A missing, extra, or reordered section; an empty section saying anything other than `None`.
- An agenda whose timeboxes do not add up, that omits the permission questions or the read-back, or that names no build.
- Questions that do not serve the target, or that leave out a threshold goal still open or an action point this meeting must settle.
- `## Roles` without a moderator, a note taker, or an observer, or without the customer-run and team-run fallback.
- A `## Key improvements` section with no rewrite.
- A script that names a tested build other than `REL-10`.

**partial:**

- The script carries its sections and target and at least one other `met` criterion fails.
- Typical shortfalls: the agenda missing a part it needs; one question group missing; the roles naming only the moderator; the rewrite stated without its principle; the tested build unnamed.

**missing:**

- `reports/week-10/meeting-script.md` is absent at the snapshot.

**Guardrails:**

- The general meeting-script rules apply: the script is preparation, so it is not rewritten after the meeting apart from a formatting-only change.
- The 60 minutes is the planned length, not a stopwatch the file must record; the report's `## Metadata` records the actual duration.
- The written or asynchronous variant's exception to `## Roles` never applies, because the final review and handoff are in person.
- The meeting itself, its UAT runs, and its acceptance decision are S6's; the report that records them is S7's.
- The Week 9 review script is not re-graded; it is read only for the action points and threshold goals this script must carry.
- A script that repeats a UAT's steps in the questions is acceptable when the question asks what the customer observes, not when it restates the test record in place of running it.

### S5 — Handoff package

**Check:**

- `handoff.md` in the snapshot and its `Item`, `Status`, and `Where it lives` table.
- `reports/week-09/README.md#handoff-preparation`, the Sprint 10 meeting report, and the decision that records the customer's handoff verdict.
- The Moodle PDF's `## For customer` section for the private values the package must refer to rather than carry.
- `reports/week-10/README.md#handoff-results`, which links the package.

**met:**

- The root `handoff.md` exists and carries a table with the columns `Item`, `Status`, and `Where it lives`.
- Every required row is present: MVP and `REL-10`, Repository, Deployment instructions, Handoff UAT results, Deployed data, Product documentation, Dashboards and access, Credentials, Limitations, Open issues, Private usability-data deletion, and Usability results, plus any additional item agreed with the customer in Sprint 9.
- It links the Week 9 `#handoff-preparation` section and the Sprint 10 meeting report, and it links the customer's handoff decision when the customer gave one.
- The MVP and `REL-10` row links the release and its protected tag; Deployment instructions links `docs/deployment.md`; Product documentation links the user README and setup instructions; Open issues is one link to the repository's Issues page with no per-issue list.
- `Limitations` describes what the product cannot do, including every unresolved UAT `Fail` or `Not run`, with a workaround where one exists.
- Deployed data says how any export, access, retention, and deletion is handled.
- The Dashboards and access and the Credentials rows point to the PDF's `## For customer` rather than carrying the private values.
- The Private usability-data deletion row records the team's deletion status, and the Usability results row links the sanitized public results.
- The package existed before the handoff and was completed after it: the customer's verdict and the meeting report link are in place at the snapshot.
- Its public links resolve at the snapshot.

**What does not count:**

- A package that lists or links each open issue instead of the single Issues-page link.
- A `Limitations` row that says `None` while a UAT failed or was not run.
- A private address, credential, recording link, or participant identity in the public package.
- A missing Week 9 preparation link, a missing meeting report link, or no link to a given handoff decision.
- A deletion recorded as done with no dated confirmation in the PDF.
- A handoff that could not take place without the package marked missing and linked to the final report's declaration.

**partial:**

- The package exists with its table and what it records, and at least one other `met` criterion fails.
- Typical shortfalls: one required row missing; the Issues page replaced by an issue list; a failed UAT absent from `Limitations`; one private value in the public package; the Week 9 preparation not linked.

**missing:**

- `handoff.md` is absent at the snapshot.

**Guardrails:**

- The package is public; the private values live in the Moodle wrapper, which S16 judges, and the package refers to it by section.
- The deletion confirmation's date and the shutdown date are S16's PDF items; this segment judges the package's status row and the sanitized results link.
- The Week 9 handoff preparation itself is Assignment 9's and is not re-graded; this segment judges only that the package reaches it.
- A package prepared before the meeting and completed after it is correct; a package written only after the cutoff is a caveat in `**Evidence:**` and cannot repair the handoff's timing.
- The limitations may name unfinished `Must Have` stories; the stories themselves are not re-graded here.

### S6 — Sprint 10 review and UAT re-run

**Check:**

- `reports/week-10/meeting-report.md`, its date and format, its `## User acceptance tests` table, and its `## Decisions`.
- `reports/week-10/meeting-script.md` for the planned format, and the PDF's recording link or its reason there is none.
- `tags.json` and `releases.json` for the tested `REL-10` tag and its commit, and the deployment record in `docs/deployment.md` and the report.
- `reports/week-09/meeting-report.md` for the earlier action points and open questions this meeting must settle.
- `docs/threshold-of-success.md` for the goals still open at the handoff.

**met:**

- The combined in-person review and handoff took place on or after 27 November 2026 and by `ISSUE_CUTOFF`, in person.
- The build tested is `REL-10`: the report identifies the tested SemVer tag and its commit, the tag is the released MVP tag, and the deployed build matches the tag when the deployment can be read.
- The customer ran the three active UATs on the deployed `REL-10`, or the team ran them live during the meeting for the customer to observe and judge.
- Each result row names the actual runner and links its `DEC-nnn`, and each `Fail` and `Not run` carries its reason.
- The customer's handoff decision, accept or decline, is recorded as a separate `DEC-nnn`; when the customer gave no verdict, the report states that acceptance is pending.
- The meeting walked through `handoff.md` and reviewed the threshold goals still open, and the review produced the action points the report records.
- The earlier action points due by this meeting and the open questions not yet closed were followed up with the customer, not closed in the table alone.
- A review that could not take place is declared missing in the final report and linked from the UAT index, and no run or verdict was invented.

**What does not count:**

- A review held before 27 November 2026 or after `ISSUE_CUTOFF`.
- An online-only or asynchronous review, or a handoff held separately from the Sprint 10 review.
- A build tested that is a local build, a commit other than the tagged one, or a tag other than `REL-10`.
- A customer who neither ran nor observed the tests.
- A claimed review with no report, or a report whose UAT table has no build.
- A `Pass` with no runner or no decision, an acceptance recorded without a decision entry, or a `Not run` reported as a `Fail`.

**partial:**

- The review took place and its build and UAT evidence exist, and at least one other `met` criterion fails.
- Typical shortfalls: one test's runner not named; the tested commit not identified; the acceptance decision recorded only in the summary; the threshold review or the earlier action points not followed up; a missing handoff declared but not linked.

**missing:**

- No review is recorded and the report, the UAT record, and the PDF do not declare a missing handoff.

**Guardrails:**

- The team-run fallback is fully compliant when the customer observes and judges; it is not a shortfall and the report must say so.
- The deployed build's equality with the tag is judged from the report, the release, and the deployment record; the VM is shut down after the handoff, so the live address is not required.
- A failed UAT alone does not trigger a rollback: the release stays available until the planned shutdown, and the failures are S5 and S9 evidence.
- A review that could not take place is a declared shortfall, not a missing submission: the submission carries the available evidence and the declaration, and the deadline still applies.
- The three permission questions are asked at this meeting; a recording refused here is not a shortfall and the report is the record.
- `ISSUE_CUTOFF` bounds the meeting: a meeting on 6 December 2026 is in scope, and the compressed schedule it implies is S16's deviation.

### S7 — Meeting report, decisions, and transcript

**Check:**

- `reports/week-10/meeting-report.md` in the snapshot for its sections and their contents.
- `docs/decisions.md` for every `DEC-nnn` the report's `## Decisions` and its UAT rows cite.
- `reports/week-09/meeting-report.md#action-points` and `#open-questions` for the rows the Week 10 report closes.
- `reports/week-10/meeting-transcript.md` when it exists, and the PDF's recording and transcript statement.
- The report's `## Metadata` commit history for the meeting date and the script link.

**met:**

- The report exists at `reports/week-10/meeting-report.md` and carries `## Metadata`, `## Previous action points`, `## Previous open questions`, `## Summary`, `## User acceptance tests`, `## Decisions`, `## Action points`, `## Open questions`, and `## Disagreements`, in that order, and a section with nothing says `None`.
- `## Metadata` is a bulleted list with the date, the duration, the participants by GitHub username with the customer as `Customer`, what was presented, the answer to each of the three permission questions, the transcript link or `None` with the reason, and the script link.
- `## Metadata` identifies the tested SemVer tag and commit when available.
- `## Previous action points` has one row per earlier action point due by this meeting or already carried out and not yet closed, with `Action` citing the Week 9 report's path and `#action-points` anchor and quoting the action, `Outcome` linking each artifact it changed, and `Decision` linking each `DEC-nnn` or saying `None`.
- `## Previous open questions` has one row per open question not yet closed, with the question cited the same way, the answer linking the artifact it changed, and the decision.
- `## Summary` gives 3 to 5 bullets on what the meeting settled or changed, not on what was on the agenda.
- `## User acceptance tests` carries the build tested and one row per test with its actual runner and a link to its `DEC-nnn`.
- `## Decisions` lists each decision the meeting made as `DEC-nnn: <the decision>`, quoting the entry's first line, and the customer's acceptance or refusal is a separate `DEC-nnn`.
- `## Action points` has the columns `Action`, `Owner`, and `Due`, with a GitHub username and a due date inside a named week.
- `## Open questions` has the columns `Question`, `What it would change`, and `Follow-up`, and a question whose answer would change nothing is absent.
- `## Disagreements` has the columns `Your position`, `Customer's position`, and `What you changed`, and says why a position was kept when nothing changed.
- A published transcript uses one sentence per line with a timestamp and a speaker label, carries the date and participants as metadata bullets above the first line, and removes private material; a refused transcript has no file and the report gives the reason.

**What does not count:**

- A report generated from the transcript and pasted in unchecked, or a report that restates the transcript line by line.
- A missing, extra, or reordered section; a decision that has no `DEC-nnn` entry.
- An action point with no owner, with an owner who is not a GitHub username, or with a due date outside a named week.
- A `## Disagreements` table that hides a changed position, or an open question whose answer would change nothing.
- A transcript published without permission, or one that keeps a private value, a participant identity, or a real address.
- A `## Previous action points` row with no artifact link, or an earlier report edited to close the action.

**partial:**

- The report carries every section and the meeting's decisions and at least one other `met` criterion fails.
- Typical shortfalls: one decision not entered; one previous row without its artifact link; the summary restating the agenda; an action owner given as a name rather than a username; the transcript metadata missing.

**missing:**

- `reports/week-10/meeting-report.md` is absent at the snapshot.

**Guardrails:**

- The report is the record and the transcript is supporting evidence; a customer's refusal to record is not a shortfall.
- An earlier report is not edited; the Week 10 report carries its closing row, and an outcome recorded only in the table has not been carried out.
- Permission is per meeting: an earlier meeting's recording permission never covers this one.
- The three permission questions are the three separate questions of the permission rule, and `## Metadata` records each answer.
- The report's UAT rows are judged with the UAT record in S8; a row present here but missing from the record is S8's shortfall, not a reason to fail this segment twice.
- The handoff decision's `DEC-nnn` is the customer's decision, not the team's; a team resolution recorded as the customer's decision is a shortfall in S6 and here.

### S8 — UAT results and run history

**Check:**

- `docs/user-acceptance-tests.md` in the snapshot: the index under `## The Tests`, the three `## UAT-nn` sections, and their run tables.
- `reports/week-10/meeting-report.md#user-acceptance-tests` and the `DEC-nnn` entries each result row cites.
- `reports/week-09/README.md` and the Sprint 9 run history for the baseline the Sprint 10 rows extend.
- `handoff.md` and the final report for the results they claim.

**met:**

- The index under `## The Tests` has the columns `Test`, `Journey`, `Status`, `SPRINT-09`, and `SPRINT-10`, each test's section linked, and the `SPRINT-10` cell gives the result or the reason the test has no result in that session.
- Every active test carries a Sprint 10 run row, and a dropped test keeps its heading, identifier, run history, and `**Dropped:**` field.
- Each run row has the columns `Sprint`, `Date`, `Runner`, `Build`, `Result`, `Evidence`, and `DEC-nnn`.
- The runner is the actual `Customer` or `Team`, the build is the `REL-10` tag or commit, and the result is `Pass` or `Fail` against the expected result.
- A `Not run` row gives the reason, uses `—` for the runner and the build when none was available, and links the missing-handoff or missing-run record.
- `Evidence` links the sanitized meeting report at `#user-acceptance-tests`, and each result cites its Sprint 10 run by sprint, test section, and decision.
- The `SPRINT-10` column and the run rows agree, and the three active tests were checked on the deployed `REL-10`, as S6 found.
- If the review could not take place, the index links the final report's missing-handoff record, and no run row is invented.

**What does not count:**

- Results recorded only in the meeting report or the final report, with no run row.
- A `SPRINT-10` cell filled from the plan, from the previous session, or with a result no run row supports.
- A runner given as `Team` without saying the customer observed and judged, or a runner given as `Customer` when the team ran the tests.
- A `Pass` or `Fail` with no `DEC-nnn`, or a `Not run` with no reason.
- A dropped test rewritten, or a test replaced without keeping the original's identifier and history.
- A private address, credential, participant identity, or recording link in the public record.

**partial:**

- The index and the run rows exist and at least one other `met` criterion fails.
- Typical shortfalls: one run row missing its decision; the Sprint 10 cell disagreeing with the row; a `Not run` row without the reason; the build named by a branch rather than a tag or commit.

**missing:**

- `docs/user-acceptance-tests.md` is absent at the snapshot, or it carries no Sprint 10 run history.

**Guardrails:**

- The record is public and sanitized: it carries the participant-free journey and the synthetic test account, and no private value.
- The tests are maintained in the record; a test whose only record is an issue body or a meeting report has no UAT record.
- The Sprint 9 history is not re-graded; it is the baseline the Sprint 10 rows extend.
- `Fail` is a result, not a shortfall, and `Not run` with its reason is a declared result; the segment judges whether the record is complete, traceable, and honest.
- The meeting report's rows and the record's rows are the same facts; a disagreement between them is judged here and in S7 at the cell that differs.

### S9 — Threshold of success results

**Check:**

- `reports/week-10/README.md`'s `## Threshold of success results` in the snapshot.
- `docs/threshold-of-success.md` for each goal's `**Status:**`, `**Measure:**`, `**Outcome:**`, `**Changed:**`, and `**Dropped:**`.
- `reports/week-09/README.md`'s `## Threshold review` for the statuses the handoff started from.
- `docs/decisions.md` for each `DEC-nnn` a change or a drop cites.

**met:**

- The section carries one linked row per `TOS-nn`, grouped by `Achieved`, `Missed`, `Open`, and `Dropped`, in identifier order within each group.
- Each row gives the final status and the final observed result when one is available, and a result supported by earlier evidence links it.
- After the table, one status sentence per goal still `Open`; a settled goal has no status sentence.
- Each goal's `**Status:**` in `docs/threshold-of-success.md` agrees with the report's row.
- Each `Achieved` or `Missed` goal carries `**Outcome:**` with what was found and a link to the evidence and any `DEC-nnn`.
- Each `Dropped` goal carries `**Dropped:**` with the date, the reason, and the customer's `DEC-nnn`.
- Each change made while a goal was `Open` carries `**Changed:**` with what changed and the customer's `DEC-nnn`.
- At the handoff the goals still `Open` were checked against their existing measures: a met measure became `Achieved`, a passed deadline without achievement became `Missed`, and a goal whose measure lands later stays `Open`.
- No bar moved without the customer's `DEC-nnn`, and no settled goal was edited or moved.

**What does not count:**

- A table with a missing goal, a duplicate goal, or a grouping outside the four statuses.
- A report status that differs from the file, or an `Open` goal with no status sentence.
- An `Achieved` with no measure evidence, a `Missed` with no outcome, a `Dropped` with no decision, or a change with no decision.
- A bar moved silently, or a settled goal re-opened or rewritten.
- A report that reprints the file's rows without linking the goals, or that links the table to another week's report.

**partial:**

- The table covers every goal and at least one other `met` criterion fails.
- Typical shortfalls: one outcome or dropped field missing; one goal's status disagreeing with the file; the status sentences missing for an `Open` goal; one change citing no decision.

**missing:**

- The `## Threshold of success results` section is absent, or `docs/threshold-of-success.md` is absent at the snapshot.

**Guardrails:**

- Settled statuses are final: a `Missed` is a result, not a shortfall, and the rubric never asks for the goal to be met again.
- The Week 6 to Week 9 proposal rounds are not repeated; the handoff applies the same check to the goals still `Open`.
- The Week 9 `## Threshold review` is Assignment 9's and is not re-graded; this segment judges the final table and the file's final state.
- A goal whose deadline is the 6 December cutoff and whose measure is still pending at the snapshot may stay `Open`; `Open` is not a shortfall by itself.
- A `**Changed:**` bullet that cites no decision is a bar move without the customer's agreement, whatever its wording.

### S10 — REL-10 release

**Check:**

- `docs/project-plan.md`'s `#### REL-10` block and the `### SPRINT-10` section that holds it.
- `tags.json` and `releases.json`, the rendered release page or raw `gh api "repos/$REPO/releases?per_page=100"`, and `gh api "repos/$REPO/git/refs/tags/<tag>"`.
- `gh api "repos/$REPO/compare/<tag>...main" --jq '.status'` and `gh api "repos/$REPO/rulesets"` for the tag's position and protection.
- `CHANGELOG.md` in the snapshot, the testing plan's rows, and the UAT record's Sprint 10 run rows.
- `docs/deployment.md` and the meeting report for the documented deployed build.

**met:**

- The GitHub release is published for a `v`-prefixed SemVer tag on the final product commit, the tag is on `main`, and the release title equals the tag.
- The tag is protected from being moved or deleted.
- The `#### REL-10` block carries `**Released:**` with the tag linked and the day it was cut.
- The block carries `**Checked QRs:**` listing every `QR-nn` with at least one test checked in Sprint 10, each linked to its requirement file, followed by one sentence linking the plan's Quality Requirement Testing Plan once; a sprint with none says `None` and keeps the sentence.
- The block carries `**Checked UATs:**` listing each test checked in Sprint 10, linked and naming its sprint; when no test ran it says `None` and links the meeting evidence, and when the review could not take place it states that beside `None`.
- `CHANGELOG.md` moves the included entries into a dated released section linked to the release or the tagged source, opens a new empty `[Unreleased]`, and records notable changes only, compiled from pull requests.
- The release body is the upgrade note, says whether the upgrade needs anything beyond deploying this version or that it does not, and ends with `[Full changelog](<absolute url>)` with nothing after it.
- `REL-10` was cut and deployed before the handoff, and the build deployed to the university VM matches the tag when the deployment can be read.
- `**Checked QRs:**` is built from the testing plan's `Checked` cells naming `SPRINT-10`, and `**Checked UATs:**` from the UAT record's Sprint 10 rows; a requirement or test not checked is not listed.

**What does not count:**

- A release missing, published after the handoff, or titled with a nickname instead of the tag.
- A tag that is not SemVer, not `v`-prefixed, not on `main`, or not the commit the release names.
- An unprotected tag, or a tag that was moved or deleted.
- A missing release body, a body without the `[Full changelog]` line, or text after that line.
- A changelog whose entries sit outside a dated section, or an `[Unreleased]` that was not opened empty.
- A `**Checked QRs:**` or `**Checked UATs:**` list copied from the plan, from `REL-09`, or naming a check that did not run.
- A release body that repeats the changelog section.

**partial:**

- The release, tag, and block exist and at least one other `met` criterion fails.
- Typical shortfalls: the release body missing its upgrade statement; one checked requirement missing; a `Not run` test listed as checked; the block's release line naming the wrong day; the deployed build not stated.

**missing:**

- No `REL-10` release or tag exists, or the plan has no `#### REL-10` block.

**Guardrails:**

- `REL-03` to `REL-09` are not re-graded; `REL-09`'s block is read only as the baseline this block's form follows.
- The tag identifies the product the customer checked, and the snapshot includes the evidence merged afterwards; the report and the release need not name the same commit, but the tested build must be the tag.
- The deployed build's equality with the tag is judged from the report, the release, and `docs/deployment.md`, because the VM is shut down by submission time.
- A release cut after the handoff is not the MVP the customer checked, even when its tag is the final one.
- A hotfix after `REL-10` makes `REL-10` no longer the final product commit; follow the release that the plan records as `REL-10` and say in `**Evidence:**` which is the final one.
- The changelog's earlier released sections and the plan's earlier release blocks are not re-graded on their own rules.

### S11 — Sprint close and issue disposition

**Check:**

- `docs/project-plan.md`'s `**Actual Velocity:**` and the completed stories in `SPRINT-10`'s milestone.
- `issues.json` and `issue-fields.json` at `ISSUE_CUTOFF`: each open issue's milestone, `Responsible`, `Accountable`, assignees, `Priority`, and `MoSCoW`.
- `milestones.json` for the `SPRINT-09` and `SPRINT-10` milestones' states and the issues left in them.
- `evidence.sqlite`'s `issue_state_at_cutoff` view when a demilestoning or a field clear needs its timeline.

**met:**

- `**Actual Velocity:**` is a whole number computed by hand from the `Story Points` of the stories completed in `SPRINT-10`, and it equals their sum.
- Its sentence states that there is no later sprint and that unfinished work remains open in the unscheduled product backlog.
- Issues completed in Sprint 10 remain in the closed `SPRINT-10` milestone.
- Every issue open at the close has no milestone, no `Responsible` value, no `Accountable` value, and no assignee, and keeps its `Priority`, including `MoSCoW` for a story.
- The `SPRINT-09` and `SPRINT-10` milestones are closed, each with no open issue left in it.
- An issue is closed only when its work was done; no issue is closed merely to empty a milestone.
- The issues left open at the close are the product backlog, and the handoff links the repository's Issues page, as S5 found.

**What does not count:**

- A velocity copied from the planned figure, or one that counts task work.
- An `**Actual Velocity:**` sentence with no statement about the later sprint or the unscheduled backlog.
- An open issue carrying a milestone, a `Responsible` value, an `Accountable` value, or an assignee.
- A priority cleared, or a story's `MoSCoW` removed.
- An unfinished issue closed as completed, or a completed issue moved out of the closed milestone.
- A sprint milestone left open, or closed with an open issue still in it.

**partial:**

- The sprint is closed with a velocity and a milestone state and at least one other `met` criterion fails.
- Typical shortfalls: one open issue keeping its milestone; one field not cleared; the velocity sentence missing its second half; one milestone left open.

**missing:**

- `SPRINT-10` has no `**Actual Velocity:**` and neither milestone is closed, or the issue dumps cannot be read at the cutoff.

**Guardrails:**

- The close happens after the review, the handoff, and the release; a close written before them cannot carry the actual velocity.
- A task-only sprint's actual velocity is `0` when no story was completed, and the sentence still states where unfinished work remains.
- The Sprint 9 close's earlier disposition is Assignment 9's and is not re-graded; this segment judges the final close.
- A milestone's close and the issues in it are judged from the milestone's state and the issues' milestones at `ISSUE_CUTOFF`, not from the plan's prose.
- An issue closed as `NOT_PLANNED` at the close is judged where a criterion names it; a deliberate closure with its reason is not a shortfall.
- The stories completed in Sprint 10 are those closed as completed inside `SPRINT-10`'s milestone; their points come from `issue-fields.json`, because the field cannot be summed by the API.

### S12 — Final repository state and code freeze

**Check:**

- The snapshot tree and `commits.json` after the `REL-10` tag for any product-code change.
- `prs.json` for the open pull requests at the snapshot.
- `runs_main.json` and `runs_sha.json` for the link check, the Markdown check, `actionlint`, and the product-code CI on the final `main` commit.
- `tags.json` and the tag rulesets for the final tag's protection.
- The maintained `docs/` tree, the documentation site, and the files the final state must keep current.
- `lychee.toml` and the workflow files for the checks' configuration.

**met:**

- Product code is frozen at the final release tag: no product-code commit after it, and only documentation, reports, the reflection, the changelog, and release blocks merged through the `ISSUE_CUTOFF`.
- No pull request remains open at the snapshot.
- The latest `main` run of the link check, the Markdown check, `actionlint`, and the product-code CI are green on the final `main` commit.
- The final tag is protected from being moved or deleted.
- The documentation site, the setup guide, the deployment runbook, the architecture, the functional and quality requirements, the tests and results, the configuration plan, the features, the glossary, the risks, the team `AGENTS.md`, the UAT record, and the user-facing README are current at the snapshot.
- The links in the final report and the handoff resolve at the snapshot.
- The final snapshot is taken after the final evidence and the link cleanup merged.

**What does not count:**

- A product-code commit after the final tag, or a product branch merged after it.
- An open pull request at the snapshot, including a draft or a bot pull request.
- A required check whose latest `main` run is failing or absent on the final commit.
- An unprotected final tag, or one that moved after the release.
- A maintained document contradicted by the final state, such as a stale setup guide, a deployment runbook naming a closed VM outside the shutdown note, or a quality plan that does not reflect the final results.
- A final report that claims a frozen state a later commit breaks.
- A final snapshot taken before the link cleanup merged.

**partial:**

- The repository is frozen and closed and at least one other `met` criterion fails.
- Typical shortfalls: one maintained document stale; one required check absent on the final commit; one link in the final report broken; the tag protection not readable but the rest of the state closed.

**missing:**

- The snapshot is not on `main`, the repository is not closed at the snapshot, or the required checks cannot be read at all.

**Guardrails:**

- Week 1 to Week 9 repository setup, branch protection, link-check configuration, Dependabot, and the documentation site's build are not re-graded on their own rules; this segment judges the final state they produce.
- The documentation site's completeness is judged at the assignment's level: a site that builds and links the maintained docs is enough, and its design is Recommended.
- After the deadline, an approved change to repository visibility is the only permitted change; it is not a code-freeze shortfall.
- The VM shutdown is S13's, the release and its block are S10's, and the submission snapshot is S16's; this segment judges the frozen repository state.
- A post-cutoff commit is a caveat in `**Evidence:**` and never repairs the state at the cutoff.
- "`main` green" means the required checks' runs on the final `main` commit, not the most recent run of any kind.
- A bot pull request that remains open is still an open pull request; closing it is part of the final state.

### S13 — Private data deletion, VM shutdown, and link cleanup

**Check:**

- The private usability-data repository's existence and visibility, and the recordings folder's state in the record the team can show.
- The snapshot's links to the deleted repository or recordings folder, and `lychee.toml`'s exclusions.
- `handoff.md`'s Private usability-data deletion and Usability results rows.
- The Moodle PDF's dated deletion confirmation and the university-VM shutdown date.
- `reports/week-09/README.md` and the maintained documentation for the earlier links the cleanup touches.

**met:**

- By the deadline the team deleted the private usability-data repository and its history, the recordings folder, and every other copy of private usability-test data it controls, including local clones, downloads, and copies in survey, recording, or telemetry tools.
- The final `main` replaces links to the deleted repository or recordings folder with a brief deletion note and a link to the sanitized usability results, including in earlier weekly reports and maintained documentation.
- The link-check exclusions that existed only for the retired links are removed.
- The handoff records the team's deletion status and any approved repository privatisation, and points to the sanitized results.
- The university VM is shut down after the handoff and any final exam demo that uses it, and before the submission, including when the handoff could not take place.
- The Moodle PDF records the deletion date and the VM shutdown date under `## For customer`.
- Earlier submission snapshots and commit-hash permalinks may still contain the original links, and that is not a shortfall.

**What does not count:**

- A private usability-data repository still readable at the cutoff without an approved reason.
- A public recording link, private repository link, or recordings folder link left on `main`.
- A deletion claimed with no dated confirmation.
- A sanitized-results link that does not resolve.
- The VM still running at submission, or a shutdown claimed with no date in the PDF.
- A link-check exclusion retained only for a retired private link.

**partial:**

- The deletion and shutdown are recorded and at least one other `met` criterion fails.
- Typical shortfalls: one earlier report still linking the private repository; one retired exclusion left in place; the sanitized results link broken; the shutdown date missing from the PDF.

**missing:**

- The private usability data still exists at the cutoff with no approved retention, or the VM shutdown is neither recorded nor claimed and the repository state does not settle it.

**Guardrails:**

- The deletion is judged from the PDF's dated confirmation and the repository's link state; an agent cannot prove a cloud-folder deletion, so an unverifiable claim is an evidence gap for that check and not a shortfall.
- The instructors' deletion of their own copies is not the team's item.
- The sanitized public usability record stays for grading; deleting it is a shortfall.
- A dead production or dashboard link is correct because the VM is shut down, and it is never a broken-link shortfall of its own.
- Repository privatisation is allowed only as the repository requirements approve it, and the handoff records it.
- The deletion date is on or before the deadline; a deletion after the cutoff is a caveat in `**Evidence:**` and does not repair the state at the cutoff.

### S14 — Retrospective

**Check:**

- `reports/week-10/sprint-retrospective.md` in the snapshot and the commit that first added it against the handoff date.
- `reports/week-09/sprint-retrospective.md`'s `## Actions` rows marked `Carried: Yes`.
- `docs/project-plan.md`'s `**Actual Velocity:**` for the close the retrospective follows.
- The final report's link to the retrospective.

**met:**

- The file exists at `reports/week-10/sprint-retrospective.md` and was written at the Sprint 10 close, after the handoff and the release.
- `## What Went Well` has 3 or more rows, each one sentence naming what happened.
- `## What Did Not` has 2 or 3 rows with the columns `Problem` and `Root cause`.
- `## Actions` has 3 or 4 rows with the columns `Action`, `Owner`, `Impact`, `Reason`, and `Carried`; the owner is a GitHub username, `Impact` is `High`, `Medium`, or `Low`, and `Carried` is `Yes` or `No`.
- `## Carried Actions` has one row per action the Week 9 file marked `Carried: Yes`, with `Action` citing that file's path and `#actions` anchor and quoting the action, and `Outcome` `Done`, `Not done`, or `Dropped` saying what was found or why not.
- The final-sprint rule holds: a Sprint 9 action with `Outcome: Not done` stays in `## Carried Actions` with `Outcome: Not done` and is not re-listed in `## Actions`, and every new action carries `Carried: No`.
- A Sprint 9 action with `Outcome: Done` or `Dropped` is not re-listed in `## Actions`.

**What does not count:**

- A missing column, a missing row count, an owner who is not a GitHub username, or an `Impact` outside the three values.
- A `Done` or `Dropped` action re-listed in `## Actions`.
- A `Not done` action re-listed in `## Actions` instead of staying in `## Carried Actions`.
- `Carried: Yes` on a new final-sprint action.
- A `Done` outcome reported with no evidence that the action was carried out.
- A retrospective written before the handoff or the release.

**partial:**

- The file carries its four sections and at least one other `met` criterion fails.
- Typical shortfalls: one carried action's outcome unsupported; one new action marked `Carried: Yes`; one `What Went Well` row not naming what happened; the final-sprint rule broken for one action.

**missing:**

- `reports/week-10/sprint-retrospective.md` is absent at the snapshot, or it carries none of its four sections.

**Guardrails:**

- This is the final retrospective, so the general rule that a `Not done` action is re-listed in `## Actions` is overridden by the final-sprint rule; there is no later sprint to carry it into.
- A Week 9 retrospective with no `Carried: Yes` action leaves `## Carried Actions` empty or saying there is none, and that is not a shortfall.
- The retrospective is the record of its sprint and is not rewritten; the reflection may cite it, and that citation is S17's.
- The file's authoring date is judged from its first commit against the handoff and release dates; a later formatting-only change is not a rewrite.
- The `**Actual Velocity:**` and the sprint close are S11's; this segment judges the retrospective's own content.

### S15 — AI usage

**Check:**

- `reports/week-10/ai-usage.md` in the snapshot.
- The team's `AGENTS.md`, its commits, and the artifacts the report says the tools touched, where a claim is checkable.
- The course rules' AI policy.

**met:**

- The file exists at `reports/week-10/ai-usage.md`.
- It names the tools the team used and the kind of work it used them for: research, drafting, code, analysis, transcription, images, or anything else.
- It says how the team used them: what it asked for, how it worked with what came back, and how it checked the result before it went into an artifact.
- It says what worked and how the team could tell, and what did not work and what the team did instead.
- If the team used no AI tools, the file says so explicitly in one line.

**What does not count:**

- An inventory of every prompt or output rather than a short account of how the tools were used.
- Generic claims such as "AI helped us write the report" with no tool, work, or check named.
- A file copied from an earlier week with no Week 10 evidence.
- A claim that generated text was checked when the commit or the artifact contradicts it.
- A missing weekly file.

**partial:**

- The file names the tools and the work and at least one other `met` criterion fails.
- Typical shortfalls: what did not work missing; the check on the output not stated; the file naming tools but no kind of work.

**missing:**

- `reports/week-10/ai-usage.md` is absent at the snapshot.

**Guardrails:**

- The report is a short account of how the team worked with the tools, not an audit of every output; a one-line "no AI tools were used" is complete.
- The course allows AI tools, and using them is never a shortfall; unchecked generated text in an artifact is the shortfall the course names.
- Earlier weeks' AI usage files are not re-graded.
- The project reflection is a separate artifact and is not the AI usage report.

### S16 — Final report and submission

**Check:**

- `reports/week-10/README.md` in the snapshot: its sections, summary, coverage table, contribution table, deviations, and privacy line.
- `pdf-info.json` for the permalink, the SHA, the snapshot commit time, `on_main`, and the page count.
- The Moodle PDF: the member table, the two commit-hash permalinks, the `## For customer` section, and the closing privacy line.
- `handoff.md`, the UAT record, `REL-10`, the retrospective, the AI usage report, and the reflection for the links the report must carry.
- `reports/week-09/README.md` and the PDF for an earlier review that slipped its deadline.

**met:**

- `reports/week-10/README.md` is both the weekly report and the final project report, with `## Summary`, `## Handoff results`, `## Threshold of success results`, `## Coverage`, `## Contribution`, `## Deviations`, and `## Privacy`, in that order.
- `## Summary` names the MVP, the handoff result, the available UAT outcomes, the open work, and the frozen product state.
- `## Handoff results` links `handoff.md` once and identifies the tested tag and commit when available; it links the UAT record and its run, `REL-10`, the retrospective, the AI usage report, and the reflection; it links the Sprint 10 meeting report and the UAT session when the review took place; and it reaches the Week 9 preparation through the handoff package.
- The coverage table has one row per deliverable of Assignment Report In The Repository, each row linking its artifact by repository-root path with the anchor the row names, and the repository-evidence row links the workflow pages or the Actions list filtered to `main`.
- The report carries no separate repository evidence section and no second list of the links the coverage table carries.
- The contribution table maps each member's GitHub username to the work they did, with links to their commits, pull requests, or reviews where possible.
- `## Deviations` declares a deadline-day handoff and its compressed schedule, a missing handoff, every `Fail` or `Not run` UAT with its reason, a declined acceptance linked to the customer's decision, and a Sprint 9 review that slipped its deadline linked to the missing-review record; a week with none says `None`.
- `## Privacy` states in one line that no private-only material was committed.
- The report is at `reports/week-10/README.md` at the snapshot commit, and the commit named in the PDF's report permalink is that snapshot commit and is on `main`.
- The Moodle PDF is the Submission 10 wrapper: it identifies the project and team, carries the member table with GitHub usernames, real names, and university emails, and links the final report and reflection at full commit-hash permalinks on the final `main` commit.
- Under `## For customer` the PDF carries the production address used at the handoff and the test access, the analytics and observability dashboards and backends with their credentials and the observability query access, the university-VM shutdown date, the dated deletion confirmation of the private usability data, and any other private value agreed with the customer.
- The PDF carries the permitted recording link for the Sprint 10 review and handoff, accessible to the instructors, or the reason there is none, and any permitted private transcript.
- The PDF and the ZIP snapshot both name the same final `main` commit.
- When the review could not take place, the report declares the missing handoff under `## Deviations`, distinguishes the released build from any tested build in `## Handoff results`, and the submission carries the available evidence.

**What does not count:**

- A report at another week's path, or a report that is not the one the PDF's permalink names.
- A summary missing the MVP, the handoff result, the UAT outcomes, the open work, or the frozen state.
- `handoff.md` linked twice, or linked from a section other than `## Handoff results`.
- A coverage table with a missing deliverable, a row that does not link its artifact, or a second list of the same links.
- A separate repository evidence section, or a coverage row that links an index page instead of the artifact.
- A contribution table that rates a member or gives no link where one exists.
- A deviations section that omits a `Fail`, a `Not run`, a missing handoff, a deadline-day handoff, or a declined acceptance.
- A missing privacy line.
- A PDF whose permalink uses an abbreviated SHA, names another commit, or disagrees with the ZIP snapshot.
- A PDF that pastes the report instead of linking it, or that carries a private value in its public part.

**partial:**

- The report and the PDF exist and at least one other `met` criterion fails.
- Typical shortfalls: one coverage row missing; one deviation undeclared; the report linking the handoff from its summary; the PDF missing one `## For customer` item; the reflection link absent.

**missing:**

- `reports/week-10/README.md` is absent at the snapshot, or the submission PDF is absent or carries no permalink.

**Guardrails:**

- The `Primary index reviewed` metadata bullet points to `reports/week-10/README.md` at the snapshot whenever the snapshot is inspectable.
- The report is both the final project report and the Week 10 weekly report; it does not repeat the handoff package, the threshold file, or the retrospective.
- A report merged after `REL-10` is correct, because documentation may merge through the deadline, and the snapshot is the final `main` commit rather than the release commit.
- Earlier weekly reports are not re-graded, except for the links the final report uses and the deletion cleanup S13 judges.
- The pitch deck and the individual reflection are Week 11 deliverables and are never Assignment 10 shortfalls.
- A submission after the hard cutoff is the instructor's late-penalty question, not this rubric's; the snapshot commit time is recorded in `**Evidence:**` only.
- A missing handoff does not excuse a missing final report: the submission still carries the available evidence and the declaration.

### S17 — Project reflection

**Check:**

- `reports/week-10/reflection.md` in the snapshot and its commit history.
- The evidence it links: meeting reports, retrospectives, the risks register, and the Week 8 `UT-01` results.
- The final report's `## Coverage` row and its reflection link.
- The public and sanitized state of the file.

**met:**

- `reports/week-10/reflection.md` exists and is public and sanitized.
- It carries `## Lessons learned` summarizing what the team learned about how it ran the project.
- Each lesson has its own `## Lesson N` section with `**What happened:**`, `**Lesson:**`, and `**Next time:**`, in that order.
- `**What happened:**` describes a concrete experience, such as a practice that worked, a difficulty, or a surprise.
- `**Lesson:**` states what the team learned that it could apply to another project.
- `**Next time:**` names a specific practice the team would keep, introduce earlier, or change on another project.
- Relevant evidence is linked where available, such as a meeting report, a retrospective, the risk register, or the Week 8 `UT-01` results.
- It discusses shared working practices, not interpersonal conflicts or individual ratings.
- The final report links it from its coverage table or its `## Handoff results` section.

**What does not count:**

- A generic essay with no project experience or evidence.
- A lesson without `**Next time:**`, or a `**Next time:**` that names no practice.
- A reflection that rates a person, describes an interpersonal conflict, or includes an individual contribution judgement.
- A reflection carrying a private value, a participant identity, or a real name.
- A reflection copied from another team or from an earlier week's file without Week 10 evidence.
- A reflection that its own report does not link.

**partial:**

- The file carries lessons and at least one other `met` criterion fails.
- Typical shortfalls: one lesson missing its `Next time:`; the evidence links absent; the lesson stated as a platitude without what happened; the report link in the wrong section.

**missing:**

- `reports/week-10/reflection.md` is absent at the snapshot.

**Guardrails:**

- The individual reflection and the peer evaluation are the Week 11 exam deliverable and are never Assignment 10 shortfalls.
- The number of lessons is not fixed; one lesson with all three fields satisfies the form, and the summary names the lessons it holds.
- The reflection may cite the Sprint 10 retrospective and the Sprint 10 meeting report; those artifacts' own criteria are S7 and S14.
- The reflection is written after the handoff; a file first committed before the handoff is a caveat in `**Evidence:**` when its content is otherwise complete.
- Interpersonal conflicts and individual ratings stay out of the public reflection, whatever the team recorded privately.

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

Ask whether the UAT re-run, the final threshold results, and the released MVP support the handoff outcome the team claims, and whether failed and not-run checks are presented honestly.
Read each test's definition and index row, its Sprint 10 run row, the meeting report's `## User acceptance tests`, the `REL-10` block and release, the final threshold table against `docs/threshold-of-success.md`, and the decisions the rows cite.

`thin` when the record is complete and the trace is weak: a `Not run` row shares a passing row's evidence, the runner says `Team` where the customer judged without saying so, the release block lists a check the record shows did not run, a threshold goal is `Achieved` from the team's opinion rather than its measure, the report and the record differ in one cell, or the released tag and the tested build are not clearly the same.
`not yet adequate` when the record cannot answer what happened: no run row carries a build, an evidence link, or a decision; a `Pass` is claimed for a test with no run; the threshold table omits goals or claims results the file does not record; the released tag is not the tested build and no record reconciles them; or a `Not run` is reported as a failure or a pass.

### Handoff

Ask whether the package and the meeting give the customer a route from the MVP to the setup, deployment, limitations, and the live Issues page.
Read `handoff.md`'s rows, the Week 9 `#handoff-preparation` section it links, the meeting report's completion of the rows, the README and deployment instructions it points at, and the PDF's private access map.

`thin` when the package is complete but the route is generic: the limitations repeat the issue list, the deployment instructions are a link with no reader, the private values are described without saying where to get them, the Issues-page link points elsewhere, or the meeting report records the customer's decision but not what it was based on.
`not yet adequate` when the route is missing: no package, no deployment or setup path for the customer, a limitations row that hides a failed UAT, a private value in the public package, or a meeting report that records no handoff outcome.

### Plan

Ask whether the final sprint was a forecast the team could steer by, and whether its close leaves a frozen repository with no open work that is not deliberately open.
Read `SPRINT-10`'s goal and velocities, the scheduled release, handoff, UAT, report, reflection, final-state, retrospective, and AI-usage tasks, the `REL-10` tag and its protection, the milestone closes, the open issues' disposition, the freeze after the tag, and the retrospective's carried actions.

`thin` when the plan is complete but the sprint would not steer: the goal is the week's deliverable list, the planned velocity counts task work, the handoff work sits outside `SPRINT-10`, the milestone closes with work still in it, the retrospective records no cause, or the actual velocity sentence sends work to a sprint that does not exist.
`not yet adequate` when the plan and the record contradict each other: no goal or no computed velocity, `REL-10` tags a commit the record does not name, product code changed after the tag, an open issue still carries a milestone or an assignment, no pull request was closed, or the final tag is unprotected.

### Customer loop

Ask whether the script prepared the final review, and whether the handoff actually tested `REL-10` with the customer and settled the acceptance decision.
Read the script's target, agenda, questions, roles, and rewrite, the meeting's date and format, the deployed build, each test's runner and outcome, the customer's decision, and the actions and open questions the meeting left.

`thin` when the meeting happened but the loop is loose: the script was written after the meeting, the agenda leaves no time for the handoff walk-through, the customer neither ran nor observed the UATs, the team showed a local build, the decision is recorded but changes no run, report, or release block, or the earlier action points close in the table only.
`not yet adequate` when the loop is missing: no in-person review and handoff, no deployed `REL-10`, no UAT run or observation, a review after the deadline, a claimed acceptance that no decision records, or a report that claims a review which did not take place.

### Publication

Ask whether a reader who trusts the final snapshot can find the MVP, the handoff, the reflection, the deletion record, and the final repository state.
Read the final report's summary, handoff results, threshold results, coverage rows, contribution table, deviations, and privacy line, the README, `handoff.md`, the reflection, the retrospective, `ai-usage.md`, the deletion note and link cleanup, the PDF's permalinks and private items, and the links the report excludes.

`thin` when the record is complete but the reader still has to ask: the summary restates the outcomes instead of linking them, a coverage row links an index page rather than the artifact, the PDF gives no access detail or deletion confirmation, the reflection's lessons are generic, the AI usage file is an inventory, or the deletion note does not reach the sanitized results.
`not yet adequate` when the public record contradicts the repository or the PDF: the permalink names a different commit, the report is not the one the PDF links, a private-only value or participant identity is in the repository, the coverage table omits a deliverable, the release and the report disagree about what was released, a retired private link remains on `main`, or the privacy line is missing.

### Guardrails

- Ground every claim in an artifact you verified at the saved SHA or a live URL; the compliance report is a map, not evidence.
- Verify the claims your judgement depends on, not every report claim, and do not re-audit the segments.
- Prefer `evidence.sqlite` and the saved dumps; issue, tag, and milestone facts are live, so at most three live `gh` lookups for this file, and record each one.
- Judge the recording, the private usability-data repository and its deletion, the recordings folder, the university-VM deployment, and the dashboards from the record, the UAT runs, the report, and the PDF; they need authentication or the university network, so a failed single access check is not a semantic finding.
- The VM is shut down and the private data is deleted by submission time: a dead production address, an absent recordings folder, and a missing private repository are the final state the week requires, not evidence gaps.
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
- The customer's handoff decision is the customer's: a team resolution presented as the customer's acceptance is a customer-loop finding, and a declined acceptance honestly recorded is not.
- The final report, the reflection, and the handoff are records, not plans: the question is whether they agree with the release, the UAT record, and the threshold file, and declare what they do not know.

## Assignment-specific procedure deltas

1. Take the team set from the directory names under `itpd-assignments-feedback/A10/submissions/`.
   A directory that holds no PDF and no Markdown wrapper is a non-submission, not a rubric shortfall.
   Re-read the directory listing at review time and treat it as authoritative, because submissions may arrive between setup and the batch; do not use a list copied from an earlier export.
   Do not launch a compliance agent for an empty directory, create no feedback directory for it, and report it to the operator.
   When a directory holds several files, the fetcher's preferred-permalink rule selects the PDF, and the others are kept as evidence.
2. Read the Moodle PDF with the submission fetcher, which prefers the PDF that carries the full-SHA permalink to `reports/week-10/README.md` when there are several:

   ```console
   uv run python scripts/fetch_team_snapshot.py A10 "<team_dir>"
   ```

   The fetcher writes `itpd-assignments-feedback/A10/work/<team_dir>/pdf-info.json` with the repository, the permalink, the SHA, the page count, the member tokens, the recording link, and the permalink-week check, and fetches the snapshot into `itpd-assignments-feedback/A10/work/<team_dir>/snapshot/`.
   It reads the PDF's links from its annotations as well as its text, so a permalink shown only as a hyperlink is still found; a bare 40-character SHA is resolved with `gh search commits` and adopted only when one repository matches.
   The primary index is `reports/week-10/README.md`; a permalink to another week's report records `permalink_week_mismatch`, and the fetcher prints a `warn:` line, repeats it in `work/<team_dir>/summary.md`, skips the commit check and the snapshot fetch, and exits 1 with a rerun command.
   Do not grade the wrong-week target; the wrong week is the S16 shortfall, and the operator supplies the right permalink with `uv run python scripts/fetch_team_snapshot.py A10 "<team_dir>" --permalink <url>`, recorded as `permalink_source=operator`, so the snapshot fetched from that permalink governs every file check.
   When the PDF carries neither a usable permalink nor a bare SHA that resolves to exactly one repository, the fetcher stops and names the command; ask the operator for the permalink rather than guessing one, and do not invent a snapshot.
3. Read the snapshot commit time and the on-`main` result from `pdf-info.json` (`snapshot_time`, `on_main`, `on_main_status`), or re-check them with `REPO=<org>/<repo>` and `SHA=<full SHA>`:

   ```sh
   gh api "repos/$REPO/commits/$SHA" --jq '.commit.committer.date'
   gh api "repos/$REPO/compare/$SHA...main" --jq '.status'
   ```

   A status of `identical` or `ahead` puts the commit on `main`; `behind` or `diverged` does not, which is an S16 shortfall.
   Call the first value `SNAPSHOT_TIME`, and record the snapshot commit time against the deadline in `**Evidence:**`; it never changes a status.
4. Collect the live evidence into the work directory and keep it beside, not inside, the fetched snapshot.
   Preferred, one mode per run:

   ```console
   uv run python scripts/collect_github_evidence.py A10 "<team_dir>"
   uv run python scripts/collect_github_evidence.py A10 "<team_dir>" --issue-fields
   ```

   Both read `itpd-assignments-feedback/A10/work/<team_dir>/pdf-info.json`.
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

5. Judge every issue as of `ISSUE_CUTOFF`, `2026-12-06T23:59:59+03:00`, for every team:

   - Count only issues whose `createdAt` is at or before `ISSUE_CUTOFF`.
     An issue opened after `SNAPSHOT_TIME` but by `ISSUE_CUTOFF` counts like any other, and an issue opened after the cutoff is not judged.
   - Take an issue's labels at `ISSUE_CUTOFF` from its timeline's `labeled` and `unlabeled` events, its title from `renamed` events, and its open or closed state and close reason from `closed` and `reopened` events.
   - Take its body from the last edit at or before `ISSUE_CUTOFF` when the edit history allows it; otherwise judge the current body and say so in `**Evidence:**`.
   - Take its milestone from the `milestoned` and `demilestoned` events when the issue has them, and its current milestone otherwise, noting in `**Evidence:**` which was read.
   - The `issue_state_at_cutoff` view in `evidence.sqlite` answers the label set, milestone, and close or reopen state at the cutoff for every collected timeline in one query; `issue_events` answers when the question needs the events themselves or a time other than the cutoff, such as the planning time for S1 or the final disposition in S11.
   - A comment or edit made after `ISSUE_CUTOFF` is a caveat, never a shortfall.
   - Post-cutoff file state is a caveat and never a status change, except in a segment that judges the snapshot, which reads the file at `SNAPSHOT_TIME`.
   - Set `Evidence gaps: yes` only when the state at `ISSUE_CUTOFF` cannot be read and the difference could change the status.
   - Pull requests, Actions runs, repository files, tags, releases, and milestones stay judged as of `ISSUE_CUTOFF`, and the snapshot stays the evidence for files.
6. Identify the Week 10 pull requests: every pull request created after the team's Assignment 9 submission and by `ISSUE_CUTOFF`.
   A pull request merged at or before the Assignment 9 snapshot commit is part of the Week 9 submission, not a Week 10 pull request.
   Read that SHA from the saved A9 feedback report's `Primary index reviewed` link at `itpd-assignments-feedback/A9/feedback/<team_dir>/agent-compliance-feedback.md`, or from the A9 submission PDF.
   When neither is available, use the team's A9 cutoff as the boundary, `2026-11-29T23:59:59+03:00`, and say in `**Evidence:**` which boundary was used.
   The in-scope pull requests for the UAT re-run, the review and handoff, the final report, the reflection, the release, the close, and the report's evidence run from the start of Week 10 to `ISSUE_CUTOFF`, without Dependabot pull requests and pull requests a workflow opened.
7. Gather the pull-request facts below as evidence. These are Week 1 and Week 2 mechanics and are not re-graded in Assignment 10, except where a criterion names them: S2's task-issue shape and S16's repository-evidence pull request. Record an anomaly in `**Evidence:**` only; never make it a shortfall unless a criterion names it.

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
   - The Sprint 10 tasks are those in `SPRINT-10`'s milestone; the open stories and tasks in no milestone are the product backlog, and the ones the team refined for the final week are the ones S2 judges.
   - Every `FR-nnn` and `ADR-nnn` a task's `### Requirements` names must resolve in the snapshot, and a task that serves none says `None: repository upkeep`.
9. Read the UAT record and its artifacts at the snapshot:

   ```sh
   find "{TEAM_WORK}/snapshot/docs" -maxdepth 1 -name 'user-acceptance-tests.md' -type f
   uv run python scripts/check_snapshot_links.py "{TEAM_WORK}/snapshot" --issue-bodies "{TEAM_WORK}/issues.json"
   ```

   - Read `docs/user-acceptance-tests.md` whole: the index with its `SPRINT-10` column, the three `## UAT-nn` sections, and each run table.
   - The link check answers the record's links and anchors, the meeting report's `#user-acceptance-tests` anchor, and the report's own links; a broken link is the shortfall of the segment that owns the file, and the report's own links are S16's.
   - Check the definitions and the index against S8, and the meeting report's `## User acceptance tests` rows against both S7 and S8.
   - The record is public and sanitized: it carries the participant-free journey and the synthetic test account, and no private address, credential, identity, or recording link.
10. Check the Sprint 10 review and handoff:

    ```sh
    head -n 40 "{TEAM_WORK}/snapshot/reports/week-10/meeting-report.md"
    head -n 40 "{TEAM_WORK}/snapshot/reports/week-10/meeting-script.md"
    head -n 40 "{TEAM_WORK}/snapshot/handoff.md"
    ```

    - Compare the meeting date with the Week 10 window and the cutoff; a meeting on or after 27 November and by 6 December is in scope, and a meeting after the cutoff is a shortfall.
    - Find the script's first commit and the report's, and compare them with the meeting date; a script written after the meeting is S4's shortfall.
    - Read the report's `## User acceptance tests`, its `## Decisions`, its `## Previous action points`, and its `## Previous open questions`; check each UAT run's `DEC-nnn` and the customer's handoff decision's separate `DEC-nnn`.
    - Read the Week 9 report's action points and open questions for the rows the Week 10 report closes.
    - Read the PDF's recording link or its reason there is none, and the permitted transcript's claim.
11. Check the handoff package:
    - Read `handoff.md` whole: its table's columns, its required rows, its links to the Week 9 preparation and the meeting report, and its private-value references.
    - Confirm the user README and `docs/deployment.md` exist and link from the package's rows, and that the Issues-page link opens the product repository's tracker.
    - Confirm the sanitized usability results the package links resolve at the snapshot, and that the package does not list the open issues one by one.
12. Check the threshold results against the file:

    ```sh
    rg -n "^## TOS-|^(?:- )?\*\*(?:Status|Measure|Outcome|Changed|Dropped):\*\*" "{TEAM_WORK}/snapshot/docs/threshold-of-success.md" | head -n 80
    ```

    - The projection answers each goal's status, measure, outcome, changes, and drop; read the goal in full when its verdict matters.
    - Confirm the final report's table covers every goal, groups the rows by the four statuses, and that each status agrees with the file.
    - Check each `Achieved` or `Missed` goal's `**Outcome:**`, each `Dropped` goal's `**Dropped:**`, and each `**Changed:**` bullet against the customer's `DEC-nnn`.
13. Check the release against the tag:
    - Read `releases.json` for the tag names and dates; read the release title and body from the rendered release page or the raw `gh api "repos/$REPO/releases?per_page=100"` response, because the collector's dump omits them; read `gh api "repos/$REPO/git/refs/tags/<tag>"` for the commit the tag names.
    - Confirm that the tag's commit is an ancestor of `main`, with `gh api "repos/$REPO/compare/<tag>...main" --jq '.status'`, which is `ahead` or `identical` when it is.
    - Read the changelog's dated section, the plan's `REL-10` block, and `reports/week-10/README.md` at the snapshot, and find, for each, the pull request that first added it, with the commits API over the file's path.
    - Compare the merge time of those pull requests with the tag and the handoff: the tag must be first, the release must be published before the handoff, and the changelog's dated section must link the release or the tagged source.
    - Read `gh api "repos/$REPO/rulesets"` and each tag ruleset for the protection that covers tag pushes.
    - Build `**Checked QRs:**` from the testing plan's `Checked` cells naming `SPRINT-10`, and `**Checked UATs:**` from the UAT record's Sprint 10 run rows: a test that ran belongs, and a `Not run` test does not.
14. Check the final close and the freeze:
    - From `issues.json`, take the stories closed as completed at `ISSUE_CUTOFF` in `SPRINT-10`'s milestone and their `Story Points` from `issue-fields.json`; add them by hand and compare the total with `**Actual Velocity:**`.
    - Read the open issues at the close: each must have no milestone, its `Responsible` and `Accountable` values cleared, its assignees removed, and its `Priority` kept, with a story's `MoSCoW` kept.
    - Read `milestones.json` for the `SPRINT-09` and `SPRINT-10` milestones: both closed, with the issues completed in Sprint 10 still in the closed `SPRINT-10` milestone.
    - Read `prs.json` for any pull request still open and `runs_main.json` for the required checks' latest `main` runs; read the tag rulesets for the final tag's protection.
    - Compare the `REL-10` tag's commit with the product-code commits after it: the product is frozen at the tag.
15. Check the retrospective and the AI usage report:
    - Read `reports/week-10/sprint-retrospective.md`'s four sections, their columns, and their row counts, and check each `## Carried Actions` row against `reports/week-09/sprint-retrospective.md`'s `Carried: Yes` actions.
    - Apply the final-sprint rule: a `Not done` action stays in `## Carried Actions` and is not re-listed in `## Actions`, and every new action carries `Carried: No`.
    - Read `reports/week-10/ai-usage.md` whole, and check it against the standing AI usage rules and the team's `AGENTS.md` and Week 10 commits when a claim is checkable.
16. Check the deletion, the shutdown, and the link cleanup:
    - Read the PDF's `## For customer` for the dated deletion confirmation and the VM shutdown date, and read `handoff.md` for the deletion status row and the sanitized results link.
    - Search `main` for the retired link and for the link-check exclusions:

      ```sh
      rg -n "usability-data|recordings" "{TEAM_WORK}/snapshot" -g '*.md' -g '*.toml' | head -n 40
      ```

    - A retired private link replaced by a deletion note and the sanitized results link is the required state; an earlier snapshot may still carry it.
    - The private repository's existence is readable with `gh repo view "<organization>/<repo>-usability-data" --json isPrivate,visibility` when the agent has access; when it fails, judge the dated confirmation and the repository's link state, and record the unverifiable access as an evidence gap for that check only.
17. Check the final report and the submission:
    - Read `reports/week-10/README.md` whole: its seven sections, summary, coverage table, contribution table, deviations, and privacy line.
    - Read the PDF's member table, its two commit-hash permalinks, its `## For customer` items, and its transcript and recording statements.
    - Compare the PDF's report permalink with `pdf-info.json`'s SHA and with `reports/week-10/README.md`'s commit; the three must name the same final `main` commit.
    - Read `reports/week-10/reflection.md` whole: its lessons section, each `## Lesson N` with its three fields, and its evidence links.
18. Scan the snapshot for private-only material:

    ```console
    uv run python scripts/scan_privacy.py A10 "<team_dir>"
    ```

    It reads `itpd-assignments-feedback/A10/work/<team_dir>/pdf-info.json`, strips inline `data:...;base64,` payloads, and checks email addresses, phone numbers, `.env` and key files, recording links outside meeting artifacts, and the real names from the PDF member table, including hits in meeting artifacts.
    It reports one line per file with a count, such as `docs/user-acceptance-tests.md: email address (x2)`, plus per-rule hit and file totals; the exit code is 1 when it finds any.
    Its rules do not include participant identity, private addresses in prose, or credentials in the PDF, so check the public UAT record, the meeting artifacts, the report, the handoff, and the deployment documentation for a participant name, a raw note, a private address, a credential, or a recording link; report a hit by path and kind.
    The raw fallback is email addresses with `grep -rnE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'`, phone numbers, the real names from the PDF member table, recording links in the submission and outside the meeting artifacts, `.env` files, and the addresses and credentials from the PDF searched over the snapshot.
    Report each finding by path and kind only, with the number of hits per file.
19. Grade each of the 17 segments independently, and report each shortfall only in the segment that owns it in the [segment overview](#segment-overview).

## Assignment-specific constraints

- The `Primary index reviewed` metadata bullet points to `reports/week-10/README.md` at the snapshot whenever the snapshot is inspectable.
- Moodle-only items are judged from the PDF, and their absence from the repository is correct: the member table with real names and university emails, the production address and test access, the analytics and observability dashboard and backend addresses and credentials, the observability query access, the university-VM shutdown date, the dated deletion confirmation, the permitted Sprint 10 recording link and its access, and a transcript the customer refused to publish.
- Never copy a real name, an email address, a dashboard or backend address, a credential, a recording link, or a participant identity from the PDF into feedback; refer to people by GitHub username, to the customer as `Customer`, to a participant by `P-nn`, and to an address or credential by the placeholder or by the kind of finding.
- A recording, a private repository, a recordings folder, or an external view that fails its single access check is an evidence gap for that check only, and the surrounding evidence is still judged.
- Week 1 to Week 9 artifacts are not re-graded on their own requirements: repository setup, branch protection, the link-check configuration, Dependabot, the research content, the vision, the assumptions, the issue forms and fields, the project's table view, the risk register's older risks, the threshold of success's earlier goals and statements, the plan's Week 3 to Week 9 parts, the Definition of Done, `CONTRIBUTING.md`, `docs/setup.md`, the documentation site, the functional requirements, the architecture document, the ADR records, the glossary's older terms, `REL-03` to `REL-09`, the usability test's design, sessions, results, and instrumentation, the configuration plan and evaluation, and the Week 1 to Week 9 meeting artifacts, reports, and retrospectives.
- Week 1 to Week 9 artifacts are checked only where Assignment 10 requires it: the plan's `### SPRINT-10` (S1), the Sprint 10 tasks and any new story (S2), the Week 9 `#handoff-preparation` section (S5), the Week 9 meeting report's action points and open questions (S7), the UAT record and its Sprint 10 rows (S8), `docs/threshold-of-success.md` (S9), the `REL-09` release block read only as the baseline S10 compares `**Checked QRs:**` and `**Checked UATs:**` against, never re-graded, the Week 9 retrospective's `Carried: Yes` actions (S14), `CHANGELOG.md`'s `[Unreleased]` and released section (S10), the link check and the Markdown check, `actionlint`, and the product-code CI green on `main` (S12), the `SPRINT-09` milestone and the issues in it (S11), and the earlier weekly reports the deletion cleanup touches (S13).
- When an earlier artifact Assignment 10 builds on is absent, such as a Week 9 report with no action points or a Week 9 retrospective with no file, judge the Assignment 10 item against what exists, report the absence in the segment that owns the artifact it should contain, and do not report the Week 9 absence again.
- A Week 9 report with no action point due by Week 10 or no open question makes `None` in the matching `## Previous` section correct, and it is never a shortfall.
- The Week 9 deadline does not move Week 10: the A9 cutoff `2026-11-29T23:59:59+03:00` bounds the Week 9 submission only, and the Week 10 cutoff stays `2026-12-06T23:59:59+03:00` for every team.
- No per-team deadline override exists for Week 10: every team's cutoff is `2026-12-06T23:59:59+03:00`, and the syllabus states one deadline for every team.
- The Week 10 Friday 27 November window start is not `SPRINT-10`'s start: `SPRINT-10` starts on Monday 30 November 2026, after the Sprint 9 review, and is due `2026-12-06`.
- The final review and handoff are one in-person meeting, and the written or online fallback for an ordinary meeting does not apply: an asynchronous, online-only, or separate handoff meeting is a shortfall.
- A handoff held on or after 27 November and by `ISSUE_CUTOFF` is in the Week 10 window; a handoff before 27 November is Week 9's, and one after the cutoff is a shortfall.
- A handoff that could not take place is a declared shortfall, not a missing submission: the final report declares the missing handoff under `## Deviations`, the UAT index links that declaration, `handoff.md` is marked missing, and the `REL-10` block writes `None` under `**Checked UATs:**` with the meeting evidence.
- A UAT that could not run at a review that took place is a declared `Not run` with its reason, and a `Fail` is a result and not a shortfall.
- Exactly three active tests are checked at the handoff; a dropped test keeps its heading, identifier, and history, and a replacement takes the next unused identifier, never the dropped one.
- The threshold results are the final record: a `Missed` or `Open` goal is a result, and the handoff applies the existing measure rather than setting a new one; a bar moves only with the customer's `DEC-nnn`.
- The final report is the weekly report and the final project report at once; it is not a second handoff package, and it links `handoff.md` once from `## Handoff results`.
- The product code is frozen at the final release tag; documentation, reports, the reflection, the changelog, and release blocks may still merge through the deadline, and the snapshot is the final `main` commit rather than the release commit.
- The university VM is shut down and the private usability data is deleted by the submission, so their absence, a dead production address, and a retired private link are the required final state and never shortfalls.
- The deletion confirmation and the shutdown date are PDF items; the repository's link cleanup and the handoff's status row are the public evidence, and an unverifiable cloud deletion is an evidence gap for that check rather than a shortfall.
- The pitch deck, the individual reflection, and the peer evaluation are Week 11 deliverables and are never Assignment 10 shortfalls.
- The course-materials submodule is Recommended; excluding its directory from both checks is allowed, and its absence is never a shortfall.
- A submission after the deadline is the instructor's late-penalty question, not this rubric's; read the snapshot's commit time against the deadline in `**Evidence:**` only.
- A commit, comment, tag, deploy, or edit after `ISSUE_CUTOFF` is a caveat and never repairs the state at the cutoff; it is a shortfall only where a criterion names the cutoff, such as S10's tag date and S11's issue disposition.
- Use the course's terminology in feedback: `Customer` for the person the team answers to, user acceptance test, UAT record, journey, start state, steps, expected result, runner, reviewed build, run, review session, handoff, handoff package, final report, project reflection, threshold of success results, goal, measure, outcome, dropped, sprint, sprint planning, product backlog refinement, sprint backlog, sprint milestone, story points, velocity, retrospective, release, changelog, weekly report, weekly public report, final repository state, code freeze, private-only artifact, deviation, action point, open question, decision, recording, transcript, private usability-data repository, recordings folder, deletion, shutdown, and telemetry.
