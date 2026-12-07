# ITPD Autochecker — Agent Guide

## Repo structure

```text
/
├── flake.nix, flake.lock      # Nix dev shell (python, uv, gh, pdftotext, markdownlint-cli2, backlog)
├── pyproject.toml, uv.lock    # Python project, managed with uv
├── uv.toml                    # uv config: cache-dir inside the checkout (.local/)
├── AGENTS.md, CLAUDE.md       # This file (CLAUDE.md imports it)
├── opencode.json              # opencode config (loads AGENTS.md)
├── .dsh/cordis.patch.yml      # dsh MCP overlay (Backlog + codebase-memory), passed with --patch
├── grading.json               # {"team_batch_size": N, "max_agent_resumes": M} for parallel reviews
├── agents/                    # Role prompts and the handoff contract
│   ├── README.md              # Roles, handoff, launch order
│   ├── compliance-agent.md    # Canonical one-team compliance prompt
│   └── semantic-agent.md      # Canonical semantic feedback prompt
├── .opencode/agents/          # opencode wrappers → agents/*.md
├── .claude/agents/            # Claude Code wrappers → agents/*.md
├── .agents/skills/commit-itpd/ # commit skill for this repo's Git conventions
├── .opencode/command/commit.md # /commit command → commit-itpd skill
├── docs/
│   ├── grading-policy.md            # General grading policy
│   ├── compliance-feedback-format.md  # Canonical feedback report format
│   └── semantic-feedback-format.md # Companion semantic feedback file
├── assignments/
│   └── A<N>/
│       ├── grading_prompt.md      # Segments and status guide for the assignment
│       ├── extract_feedback.py    # Feedback → dev.md + feedback_release.csv
│       └── itpd/                  # Course repo submodule pinned to the reviewed commit
├── tools/autochecker/        # Report parsing, rendering, validation, extraction, PDF/evidence/privacy/link logic
├── scripts/                   # Per-team fetch, evidence, check, privacy, link, render, and regrade CLIs
├── tests/                     # pytest suite
├── backlog/                   # Backlog.md tasks for this repo
└── itpd-assignments-feedback/ # Submodule: assignment data and feedback
    └── A<N>/
        ├── submissions/       # Moodle export, committed: <team_dir>/*.pdf
        ├── work/<team_dir>/   # (gitignored, disposable) per-team agent work, so parallel workers never collide
        │   ├── pdf-info.json  # PDF metadata, permalink, member tokens (mode 0600)
        │   ├── *.json         # GitHub evidence dumps: labels, issues, prs, runs, commits
        │   ├── evidence.sqlite # SQLite projection of the dumps, rebuilt by --summary
        │   ├── semantic-claims.json # semantic agent's verified-claim ledger
        │   ├── resume-count.json # resume attempts spent per team, so a restart keeps the budget
        │   └── snapshot/      # repository fetched from GitHub at the permalink SHA
        ├── feedback/<team_dir>/agent-compliance-feedback.md
        ├── feedback/<team_dir>/agent-semantic-feedback.md  # optional judgement companion
        ├── dev.md             # Instructor triage table
        └── feedback_release.csv
```

## Stack

- Nix flake dev shell: run `nix develop`, or `direnv allow` once and let `.envrc` load it.
  It provides Python 3.13, uv, gh, pdftotext, unzip, jq, ripgrep, markdownlint-cli2, lychee, backlog, and codebase-memory-mcp.
- Python with no runtime dependencies; `pytest` as the dev dependency, managed with `uv`.
- uv keeps its cache inside the checkout: `uv.toml` sets `cache-dir = ".local/uv-cache"`, which uv resolves against the project root, so a plain `uv run` works even when the default cache (`~/.cache/uv`) is on a read-only mount.
  `.local/` is gitignored, and an explicit `UV_CACHE_DIR` still overrides the file.
- The dev shell pins `UV_PYTHON` to its Python, so no `uv.lock`-driven download or different interpreter is involved.
  `UV_PYTHON_DOWNLOADS` may also be set to `never` in the shell (for example by direnv); it then comes from the environment, not from `flake.nix`.
  It would block `uv python install` and is not needed for `uv run`.
- `GITHUB_TOKEN` in `.env` (see `.env.example`), loaded by direnv.
  Agents never read `.env`.

## Course specifics

- ITPD assignments are not scored with points.
  Each segment gets a status: `met`, `partial`, `missing`, or `unverified`.
  The instructor decides the grade.
- The compliance agent gets only the Moodle PDF; there is no ZIP.
  The PDF carries a permalink to `reports/week-NN/README.md` at the full SHA, and the compliance agent fetches the snapshot from GitHub at that SHA.
- `assignments/A<N>/itpd` pins the course repository (`inno-itpd/itpd`) at the commit the assignment is reviewed against.
  A1 is pinned to `fe58ba7`, the version published at the Week 1 deadline; A2 to `a949e8d`, A3 to `23b22a6`, the merge of `week-3` on 2026-10-14, A4 to `35c9294`, the merge of `week-4` on 2026-10-21, A5 to `0173b82`, the merge of `week-5` on 2026-10-28, A6 to `312fb2f`, the merge of `week-6` on 2026-11-04, A7 to `d7bcb1b`, the merge of `week-7` on 2026-11-12, A8 to `753d81e`, the merge of `week-8` on 2026-11-17, and A9 and A10 to `33e889a`, the merge of `week-9` on 2026-11-26, which carries the final Week 10 materials.
  A4's Week 4 deadline was extended after the pin: Sunday 25 October 2026 for every team except `Team 2 - OK_10938_assignsubmission_file`, which has Monday 26 October 2026.
  Week 6's deadline is Sunday 8 November 2026 for every team, and `SPRINT-06`'s due date follows it rather than the usual Saturday.
  Week 7's deadline is Sunday 15 November 2026 for every team, and `SPRINT-07`'s due date follows it too.
  Week 9's deadline is Sunday 29 November 2026 for every team, and `SPRINT-09`'s due date follows it.
  Week 10's deadline is Sunday 6 December 2026 for every team, and `SPRINT-10`'s due date follows it.
  `assignments/A4/grading_prompt.md`, `assignments/A6/grading_prompt.md`, `assignments/A7/grading_prompt.md`, and `assignments/A9/grading_prompt.md` record the deadline exceptions and `assignment_config.py` carries the cutoffs.

## Workflow

Every Python command in the workflow, the helper scripts, and the regrades is `uv run python`, run from the repository root or any subdirectory of it.

uv works only inside the checkout.
`uv.toml` keeps uv's cache in `.local/uv-cache`, because the default `~/.cache/uv` is on a read-only mount in this environment.
Outside the repository uv does not discover `uv.toml` and fails with `Could not acquire lock` / `Read-only file system (os error 30)` before it ever reaches the interpreter, so do not `cd` away from the repository to run these commands.
If a command must run from elsewhere, pass `--config-file <repo>/uv.toml` or set `UV_CACHE_DIR` to a writable directory.

1. Unpack the Moodle export into `itpd-assignments-feedback/A<N>/submissions/`, one directory per team.
2. Run `uv run python scripts/preflight.py` before a review batch; it prints the `grading.json` batch size and resume cap, then checks `gh` auth, `pdftotext`, and `markdownlint-cli2`.
3. Review teams with the compliance agent (see below).
   **Keep every team's `work/<team_dir>/` until the batch has been extracted in step 7**, because the final `scripts/scan_privacy.py` run reads `pdf-info.json` and the fetched snapshot, and the semantic pass reads them too when the assignment has one.
4. Validate changed reports with `uv run python scripts/check_compliance_feedback.py A<N> <agent-compliance-feedback.md>`, then run `markdownlint-cli2 --fix "itpd-assignments-feedback/A<N>/feedback/**/*.md"`.
5. For an assignment that defines `semantic_dimensions`, run one semantic agent per team after its report is final (see below).
   Launch `semantic review` when the team has no companion and `semantic regrade` when it has one.
   Validate each companion with `uv run python scripts/check_semantic_feedback.py A<N> <agent-semantic-feedback.md> --ledger "itpd-assignments-feedback/A<N>/work/<team_dir>/semantic-claims.json"` and scan it for private-only material.
   The semantic file is report-only: the extractor ignores it.
6. Check batch readiness before extraction: run `list_agents` and stop while any compliance or semantic agent for the batch is still running, then run `uv run python scripts/check_batch_ready.py A<N> [--active "<team_dir>" ...]`, passing every team `list_agents` still reports as running or registered.
   Refuse extraction while the gate exits non-zero.
7. Run `uv run python assignments/A<N>/extract_feedback.py` to regenerate `dev.md` and `feedback_release.csv`.
   A team whose resume budget was spent and never finished is left out of both exports and named in the extractor warnings.
   A team with no submission file under `submissions/<team_dir>/` (no PDF and no Markdown wrapper) is a non-submission: the extractor omits it from both exports and names it in the warnings.
8. Review the extractor warnings and fix malformed reports.

## Re-grading a batch

A regrade is a first-class compliance mode, not a re-render of the saved report.
`agents/compliance-agent.md` defines four modes: `full review` (a first review), `full regrade` (re-audit every segment of a saved report), `partial regrade` (named segments), and `segment inspect` (read-only).

1. Launch one compliance agent per team in `full regrade` mode, passing the assignment directory, the exact team directory name, and the absolute `{TEAM_WORK}` path.
   A full regrade must preserve `work/<team_dir>/`: it reuses `pdf-info.json`, re-fetches only `snapshot/` at the saved SHA, and rebuilds `summary.md` and `evidence.sqlite` from the saved dumps.
2. The compliance agent audits every segment, rebuilds `itpd-assignments-feedback/A<N>/work/<team_dir>/payload.json`, renders the report last, validates it, and runs both privacy scans.
   It returns the standard report line plus `changes: S<n> <old> -> <new> (<reason>)` and `corrections: <saved claim> -> <what the evidence shows>`.
3. After the report is final, rerun the semantic agent in `semantic regrade` mode when the team has a companion file.
   The report hash changed, so the saved semantic file is stale; the compliance agent never edits it.
4. Keep one writer per team: interrupt a duplicate before resuming a session, and never run a second regrade beside one that is still running.
5. Check batch readiness as in the workflow above, passing every team `list_agents` still reports as running or registered with `--active`.
6. Validate the changed reports, run `markdownlint-cli2 --fix`, and re-run `assignments/A<N>/extract_feedback.py`.
   The optional `## Suggested next steps` section is report-only: `dev.md` and `feedback_release.csv` keep exporting `## Summary` alone.
   The semantic companion is report-only too.

## Reviewing teams with the compliance agent

`agents/compliance-agent.md` is the executable prompt for one team.
It uses `{ASSIGNMENT_DIR}` (the assignment id, for example `A1`; its directory is `assignments/{ASSIGNMENT_DIR}`), `{TEAM_DIR}` (the exact submission directory name, including spaces and parentheses), and `{TEAM_WORK}` (the absolute path of `itpd-assignments-feedback/{ASSIGNMENT_DIR}/work/{TEAM_DIR}`) as placeholders.

When the user asks to review or re-review teams:

1. Read `agents/compliance-agent.md`.
2. Read `grading.json` and use `team_batch_size` as the batch size and `max_agent_resumes` as the per-team resume cap.
   Default to `8` and `4` if the file or a value is missing or invalid.
   The cap is the compliance budget: a semantic resume is not recorded against it.
3. Pick the teams: the ones the user names, or every directory in `itpd-assignments-feedback/A<N>/submissions/` that has no `feedback/<team_dir>/agent-compliance-feedback.md` yet.
   A directory under `submissions/` that holds no PDF and no Markdown wrapper is a non-submission: skip it, report it to the operator, and create no feedback directory for it.
   A segment count always comes from `ASSIGNMENT_CONFIG[A<N>]["segment_defs"]` in `tools/autochecker/assignment_config.py`, never from another assignment's number.
4. For each batch, launch one subagent per team in parallel:
   - Claude Code: the `compliance-agent` agent (`.claude/agents/compliance-agent.md`).
   - opencode: the `compliance-agent` subagent (`.opencode/agents/compliance-agent.md`) via the `task` tool.
   - Pass the assignment directory, the exact team directory name, the absolute path of the team work directory (`itpd-assignments-feedback/A<N>/work/<team_dir>`), and the mode in the prompt.
   - Tell the compliance agent to quote the team directory name and every path built from it: team names contain spaces and parentheses.
   - Workers write disjoint paths (feedback and `work/` per team), so they need no coordination.
5. When a compliance run fails, do not launch a fresh subagent first.
   Check `list_agents`: if the team's session still exists and is resumable, continue it with `send_message`, telling it to read the saved report and payload and continue rather than start over.
   Resume at most `max_agent_resumes` times per team, counting only the `send_message` resumes you send; each resume must leave progress on disk (payload rewritten, report re-rendered) before the next one.
   Record every resume first with `uv run python scripts/record_resume.py A<N> "<team_dir>"`; it persists the count in `work/<team_dir>/resume-count.json` and exits 1 once the budget is spent.
   When a resume produced the final report, run the same command with `--done` so the block is cleared.
   When the cap is spent, stop resuming: keep the partial `payload.json` and report and report the team to the operator as blocked.
   Launch a replacement subagent only when that session cannot be resumed and no writer for the team is active, or when the resume cap is spent and the operator asks for a replacement.
   Never run two writers for one team: interrupt the duplicate before resuming, because two writers on one report and payload leave a half-rendered report that `scripts/check_batch_ready.py` refuses.
6. If subagents are unavailable, review sequentially without asking.
7. After all compliance batches, run the semantic pass for assignments with `semantic_dimensions`, then the pre-extraction gate, the lint, and the extraction steps from the workflow above.

## Reviewing semantic feedback

`agents/semantic-agent.md` is the executable prompt for one semantic pass.
It uses the same `{ASSIGNMENT_DIR}`, `{TEAM_DIR}`, and `{TEAM_WORK}` placeholders.

1. Run it only for an assignment that defines `semantic_dimensions` in `tools/autochecker/assignment_config.py`, currently A5, A6, A7, A8, A9, and A10.
   The team's `agent-compliance-feedback.md` must be final and must pass `scripts/check_compliance_feedback.py`.
2. Read `agents/semantic-agent.md`.
3. Launch one semantic agent per team, passing the assignment directory, the exact team directory name, and the absolute work-directory path.
   Use `semantic review` when `feedback/<team_dir>/agent-semantic-feedback.md` does not exist, and `semantic regrade` when it does; `semantic review` refuses an existing companion rather than keeping or overwriting it.
   Reuse the same `team_batch_size`; a semantic agent is lighter than a compliance agent, but the provider concurrency limit is unchanged.
4. Keep one writer per team: the semantic agent writes only `agent-semantic-feedback.md` and `work/<team_dir>/semantic-claims.json`, and never edits the report.
5. When the semantic agent reports a conflict with a status, schedule a compliance regrade.
   Rerun the semantic agent after the report is final; never edit either file to remove the conflict.
6. Resume a failed semantic session separately with `send_message`.
   A semantic resume does not spend `max_agent_resumes`, which covers compliance sessions only.
   A semantic failure does not invalidate the report; do not rerun the compliance agent for it, and never launch a fresh semantic agent while one is running.
7. Validate the companion with `scripts/check_semantic_feedback.py` and scan it for private-only material.
   Extraction ignores it: the semantic file is report-only.

## Agent helper scripts

All run from the repository root and print counts and paths only.
The compliance and semantic prompts use them and keep the raw `gh` and `jq` commands as fallback.

- `uv run python scripts/preflight.py` — prints the `grading.json` batch size and resume cap, then checks `gh` auth, `pdftotext`, and `markdownlint-cli2` before a batch.
- `uv run python scripts/check_batch_ready.py A<N> [--active "<team_dir>" ...]` — pre-extraction gate: refuses a team whose compliance or semantic agent `list_agents` still reports as running or registered (pass each team on `--active`, because a script cannot call `list_agents`), a non-empty work directory with no report, and a report older than `work/<team_dir>/payload.json`; exit codes 0 ready, 1 not ready, 2 usage error.
- `uv run python scripts/record_resume.py A<N> "<team_dir>" [--show | --done] [--work-root <dir>]` — records one `send_message` resume in `work/<team_dir>/resume-count.json`, prints `resumes n/m - resumable|blocked|finished`, and exits 0 while resumable or finished, 1 once the budget is spent, 2 on a bad assignment; `--show` reads without writing and `--done` clears the block after the final report.
- `uv run python scripts/fetch_team_snapshot.py A<N> "<team_dir>" [--repo org/repo] [--permalink <url>]` — PDF permalink (a bare SHA is resolved with `gh search commits`, or paired with `--repo` and recorded as `permalink_source=operator`), recording, page-count, and member-token extraction; commit and `main` check; snapshot refetch; writes `itpd-assignments-feedback/A<N>/work/<team_dir>/pdf-info.json`.
  It derives `permalink_week` from the permalink path, compares it with the assignment's `week` as `expected_week`, and records both plus `permalink_week_mismatch`.
- `uv run python scripts/fetch_markdown_snapshot.py A<N> "<team_dir>" [--repo org/repo] [--permalink <url>]` — the no-PDF fallback: reads a Markdown submission wrapper, writes `pdf-info.json` with `permalink_source=operator`, the same keys, and the member name/email tokens derived from the wrapper's member table, and fetches the snapshot into `work/<team_dir>/snapshot/`.
  A wrong-week permalink prints a `warn:` line, repeats it in the team's `summary.md`, skips the commit check and the snapshot fetch, and exits 1; the `--permalink <url>` operator override replaces the PDF permalink with a full GitHub blob URL at a 40-character SHA, records `permalink_source=operator`, and lets the run continue.
  Exit codes are 0 success, 1 wrong-week stop, 2 usage, PDF-read, or GitHub error.
- `uv run python scripts/collect_github_evidence.py A<N> "<team_dir>" [--issues <n> ...] [--paths <path> ...] [--timelines [<n> ...]]` — paginated dumps (`labels.json`, `issues.json`, `prs.json`, `runs_main.json`, `runs_sha.json`, `commits.json`, plus `issues/<n>.comments.json`, `issues/<n>.timeline.json`, `issues/<n>.edits.json`, and `paths/<path>.json`) in the same team work directory; `--issue-fields` is a separate run that writes `issue-fields.json` with every issue's `type`, `milestone`, `assignees`, and field values from one paginated REST list call and cannot be combined with the other modes.
  `--timelines` writes `issues/<n>.timeline.json` for the listed issues, or for every issue in `issues.json` when no number is given, at one paginated request per issue; those timelines feed the `issue_events` table and the `issue_state_at_cutoff` view.
  Every write mode also rebuilds the `evidence.sqlite` projection, and `--summary` rebuilds it and the digest from the saved dumps, `issue-fields.json`, and the saved timelines without calling `gh`.
- `uv run python scripts/check_snapshot_links.py <snapshot_dir> [--issue-bodies <issues.json>]` — broken relative links, missing anchors, and pre-cut research anchors.
- `uv run python scripts/scan_privacy.py A<N> "<team_dir>" [--feedback <agent-compliance-feedback.md>] [--no-snapshot]` — privacy findings grouped per file with a hit count plus per-rule hit and file totals, by path and kind only; `--no-snapshot` with `--feedback` derives the tokens from the submission PDF after `work/<team_dir>/` is cleaned.
- `uv run python scripts/snapshot_inventory.py A<N> "<team_dir>" [--snapshot <dir>] [--output <path>]` — writes `work/<team_dir>/inventory.md`, a bounded digest of the fetched snapshot: the root files, the `QR-nn`, `FR-nnn`, and `ADR-nnn` counts, the `docs/` and `reports/` trees, the workflow names, and the site-config candidates; it prints the path and the counts only, so an agent reads one short file instead of walking the tree.
- `uv run python scripts/check_compliance_feedback.py A<N> <agent-compliance-feedback.md>` — report validation plus `markdownlint-cli2` in one command.
- `uv run python scripts/check_semantic_feedback.py A<N> <agent-semantic-feedback.md> [--ledger <semantic-claims.json>]` — companion-file validation plus `markdownlint-cli2`; it also compares the team, repository, and snapshot with the sibling `agent-compliance-feedback.md`.
  With `--ledger`, it compares the ledger's `report_sha256` with the report and refuses a companion whose report changed after the semantic pass; the ledger is disposable, so omit `--ledger` once the work directory is cleaned.
- `uv run python scripts/render_feedback_report.py A<N> <payload.json>` — renders a complete report from one structured payload.
- `uv run python scripts/image_info.py <files>` — PNG and JPEG dimensions, byte size, and PNG transparency.

The `pdf-info.json` keys and the dump file names are documented under Paths in `agents/compliance-agent.md`.

## Evidence database

`scripts/collect_github_evidence.py` writes `evidence.sqlite` beside the JSON dumps in `itpd-assignments-feedback/<assignment>/work/<team_dir>/`, using only the Python standard library `sqlite3`.
It is disposable like the rest of the work directory: collection rebuilds it from the saved dumps, and `--summary` rebuilds it from those dumps and `issue-fields.json` without calling `gh`.
Open it with the standard-library CLI, which runs SQL statements rather than the `sqlite3` shell's dot commands:

```console
uv run python -m sqlite3 "itpd-assignments-feedback/A3/work/<team_dir>/evidence.sqlite"
uv run python -m sqlite3 "<path>" "SELECT number, state, title FROM issues ORDER BY number;"
```

Tables: `issues`, `labels`, `issue_labels`, `milestones`, `issue_assignees`, `issue_closing_references`, `issue_field_values`, `pull_requests`, `pr_reviews`, `pr_files`, `pr_closing_references`, `issue_events`, and `cutoffs`.
The `issue_projection` view joins them into one row per issue with `number`, `state`, `title`, `type`, `milestone`, `milestone_due_on`, `labels`, `assignees`, and `closing_pull_requests`.
Multi-valued columns are comma-separated and empty (`''`) when the dump held no array, and states are lowercase.
`issue-fields.json` supplies `type`, `milestone`, and the assignees, so those columns stay NULL or empty when it was never collected.
The JSON keys the database reads are the collector's `ISSUE_FIELDS` and `PR_FIELDS` plus the issue-fields projection, and a test keeps them equal.

The saved `issues/<n>.timeline.json` files feed `issue_events`, and the team's cutoff from `issue_cutoff_for` is one row in `cutoffs`.
The `issue_state_at_cutoff` view reconstructs `labels_at_cutoff`, `milestone_at_cutoff`, and `state_at_cutoff` from the events at or before that cutoff, and marks an issue whose timeline was never collected with `has_timeline = 0`.
Type and issue-field values have no timeline history in the API, so the view leaves them to the current value plus the timeline; a missing timeline is marked rather than guessed.

```console
# Labels, milestone, and state at the cutoff, beside the current values
uv run python -m sqlite3 "<path>" \
  "SELECT number, cutoff, has_timeline, labels_at_cutoff, milestone_at_cutoff, state_at_cutoff, labels, milestone, state FROM issue_state_at_cutoff ORDER BY number;"

# The team's cutoff row (Team 2's Monday cutoff works through the same query)
uv run python -m sqlite3 "<path>" "SELECT team_dir, cutoff FROM cutoffs;"
```

Concrete queries for the S6 and S7 evidence:

```console
# S6: issue-field values (Responsible and Accountable) for every issue
uv run python -m sqlite3 "<path>" \
  "SELECT issue_number, name, value FROM issue_field_values ORDER BY issue_number, name;"

# S6: sprint milestones with due dates and open and closed issue counts
uv run python -m sqlite3 "<path>" \
  "SELECT title, due_on, open_issues, closed_issues FROM milestones ORDER BY due_on;"

# S6 and S7: one issue per row, with assignees and the pull requests that close it
uv run python -m sqlite3 "<path>" \
  "SELECT number, state, title, type, milestone, assignees, closing_pull_requests FROM issue_projection ORDER BY number;"

# S7: approving reviews and the issues each pull request closes
uv run python -m sqlite3 "<path>" \
  "SELECT p.number, r.author_login, r.submitted_at, c.issue_number FROM pull_requests AS p JOIN pr_reviews AS r ON r.pull_request_number = p.number AND lower(r.state) = 'approved' LEFT JOIN pr_closing_references AS c ON c.pull_request_number = p.number ORDER BY p.number;"
```

## Segment inspection and targeted regrades

- Inspect the saved state: `uv run python scripts/inspect_feedback_segments.py A<N> <agent-compliance-feedback.md> S<n> ... [--fresh-payload <payload.json>] [--format text|json]`
- Preview a regrade: `uv run python scripts/regrade_feedback_segments.py A<N> <agent-compliance-feedback.md> <payload.json> S<n> ... --dry-run`
- Apply a regrade (patches, validates, lints, and re-extracts): the same command without `--dry-run`.
- Low-level patch: `uv run python scripts/patch_feedback_report.py A<N> <agent-compliance-feedback.md> <payload.json>`
- Validate one report: `uv run python scripts/validate_compliance_feedback.py A<N> <agent-compliance-feedback.md>`

Payload shape:

```json
{
  "segment_updates": {
    "S4": {
      "status": "met",
      "evidence_gaps": false,
      "evidence": ["Instructor-reviewed: the board is public and has two screenshots per ALT."],
      "verified_shortfalls": [],
      "unverified_checks": []
    }
  },
  "unresolved_evidence_gaps": {},
  "sections": {
    "next_steps": ["Read the ADR index next."]
  }
}
```

`sections.next_steps` is optional and takes 0-3 one-line bullets; an empty list removes the optional `## Suggested next steps` section, and the same list is accepted at the top level as `next_steps`.

Decision rules:

- Newly available evidence satisfies the requirement: raise the status and clear the gap.
- Access is restored but the artifact is still weak: keep the status and clear the gap.
- New evidence confirms a failure: turn the blocker into a verified shortfall and clear the gap.
- Keep `Evidence gaps: yes` only while a later review could still change the status.

## Exports

- `dev.md` columns: `team | gaps | gaps section | statuses | feedback`.
- `feedback_release.csv` uses `|` as the delimiter: `group|s1..sN|manual_review|feedback`.
- Only the `## Summary` section goes into the release feedback column.
  The optional `## Suggested next steps` section is report-only, so the extractor ignores it and no export changes.
  The optional `agent-semantic-feedback.md` companion is report-only too: the extractor ignores it, and the full report directory carries it.

## Adding a new assignment

1. `git submodule add https://github.com/inno-itpd/itpd assignments/A<N>/itpd`, then check out the commit the assignment is reviewed against.
2. Write `assignments/A<N>/grading_prompt.md` with `## Authoritative sources`, `## Assignment parameters` (with the `- S<n>: <name>` lines), and `## Status guide`.
   Add a `## Semantic feedback` section only when the assignment has semantic dimensions; the semantic agent reads only that section of the prompt.
3. Add `A<N>` to `tools/autochecker/assignment_config.py`: segment names identical to the prompt, plus `primary_index`, `week_window_start`, and `issue_cutoff` as ISO 8601 Innopolis (UTC+3) strings.
   Add `team_issue_cutoffs`, keyed by the exact `submissions/` directory name, when one team's deadline differs from the assignment's; `issue_cutoff_for` returns the team's value.
   Add `semantic_dimensions` only when the prompt defines the `## Semantic feedback` section; the semantic pass is launched only for those assignments.
   The grading prompt states the same per-team rule, so keep the two in step.
   `scripts/fetch_team_snapshot.py`, `collect_github_evidence.py`, `scan_privacy.py`, `check_compliance_feedback.py`, and `render_feedback_report.py` all read this config.
4. Copy `assignments/A1/extract_feedback.py` to `assignments/A<N>/` and change `ASSIGNMENT`.
5. Create `itpd-assignments-feedback/A<N>/feedback/` when the first report needs it; the report renderer creates the directory, so no placeholder file is needed.
6. Smoke-check the helpers against one submission: `uv run python scripts/preflight.py`, then `uv run python scripts/fetch_team_snapshot.py A<N> "<team_dir>"` and `uv run python scripts/collect_github_evidence.py A<N> "<team_dir>"`.

## Task tracking

Tasks for this repo are tracked with Backlog.md in `backlog/`.

- `backlog task list --plain`
- `backlog task create "Title" -d "Description" --ac "Criterion"`
- `backlog task edit <id> -s "In Progress"`, then `-s Done` with `--notes` recording decisions and validation

Run `backlog` inside the dev shell so `BACKLOG_CWD` points at this repo.

## DSH harness

`.dsh/cordis.patch.yml` registers the Backlog and codebase-memory MCP servers as `mcp__backlog__*` and `mcp__codebase-memory-mcp__*`, and `dsh` does not discover it on its own.
Pass the overlay explicitly when launching `dsh` from the checkout root, for example `dsh web --patch .dsh/cordis.patch.yml`; change servers there, not in `~/.dsh`.
`.dsh/README.md` records the launcher form, the restart-after-edit rule, and the `dsh plugin` exception.

## Checks

- `uv run pytest`
- `markdownlint-cli2 "**/*.md"`

## Troubleshooting

- **`uv` ignores `uv.toml`:** uv discovers the project file from the working directory upwards, so a call made from outside the checkout does not see it.
  Run uv from the repository, or pass `--config-file <repo>/uv.toml`; an exported `UV_CACHE_DIR` also overrides the file's `cache-dir`.
- **`direnv` does not pick up a `shellHook` change:** a cached development shell keeps the old hook until it is reloaded.
  Run `direnv reload` (or `direnv allow`) after editing `.envrc` or `flake.nix`.

### Observed failure modes

These are the failure modes the A3 and A4 batches produced, with the remedy for each.

- **Context blowup:** the A3 batch lost 14 compliance agent runs to oversized input; `commits.json` reached 1.35 MB and `prs.json` 284 KB.
  Read `summary.md` first, open a dump only through a projection capped at about 40 lines, and prefer four small projections over one large read.
  If a command's output is unexpectedly large, stop, narrow it, and continue, and never re-read a file you already summarized.
  The same rules are in the `## Context budget` sections of `agents/compliance-agent.md` and `agents/semantic-agent.md`.
- **Provider 403:** four of seven A3 compliance agent runs died within seconds with `403 "Access denied by security policy."` (`code: AUTH`) after running 5 to 10 minutes.
  In the A3 batch the harness auto-resumed them; in the A4 Teams 2 and 9 batch it did not, so the operator resumes them by hand as the next bullet describes.
  Because a fresh retry had already started for two of the A3 teams, Teams 1 and 4 briefly had two writers on the same report and payload; interrupt the duplicate before resuming.
  Every retry at four-way concurrency succeeded, so the limit was the provider, not the batch size: the batch size was not lowered, and the documented batch size stayed at 8.
  Treat a 403 as a resumable session and follow the resume rules in `## Reviewing teams with the compliance agent`; never start a new writer for a team that still has one.
- **Silent turn death, not context overflow:** in the A4 Teams 2 and 9 batch, nine compliance agent turns ended with no closing message: four with the same `403 "Access denied by security policy."` (`AUTH`), plus `Request timed out.` (`TIMEOUT`), `error code: 520` (`SERVER`), and `Connection error.` (`TRANSPORT`).
  Input length is not the explanation, so do not shrink the batch or the prompt on that theory: `request/context` in the transcript gives a 1,048,576-token window, the conversation peaked near 1.6M characters, and the largest-context turns finished while Team 9 died at under half that size.
  The `policyKey` on the `llm/retry` records retries `EMPTY_RESPONSE`, `RATE_LIMIT`, `SERVER`, `TIMEOUT`, and `TRANSPORT` up to five times but never `AUTH`, so a policy 403 ends the turn at once and the subagent is reported as failed rather than auto-resumed.
  Read `~/.dsh/sessions/<workspace>/<agent-id>/session.v4.jsonl.zstd` with `zstdcat` and check the `turn/end` reasons and the `assistant/attempt` failures before blaming the prompt.
  The remedy recovered both teams without a replacement compliance agent: resume the same session with `send_message`, and make each resume cheap:

  1. Have the compliance agent write `work/<team_dir>/payload.json` and render once before deep analysis, so even an empty payload leaves a valid all-placeholder report on disk.
  2. Then judge 2 to 4 segments per batch, rewriting the payload and re-rendering after each one.
  3. Shrink to one or two segments per turn when turns keep dying, and check the judged segment count in the payload before re-sending a batch, because a message that arrives as a turn ends is never executed.
  4. Skip the collector rerun and the snapshot refetch on resume: they add context without adding evidence.
  5. Write `work/<team_dir>/inventory.md` with `scripts/snapshot_inventory.py` and tell the compliance agent to read it instead of exploring the tree.
- **Semantic pass without a clean handoff:** the semantic agent stops when `agent-compliance-feedback.md` is missing or invalid, when the snapshot is gone, when the report's snapshot SHA does not match `pdf-info.json`, or when `summary.md`, `inventory.md`, or `evidence.sqlite` is missing.
  That is a handoff failure, not a semantic finding: finish or repair the compliance run first, and do not let the semantic agent re-fetch the snapshot or edit the report.
  A report that says `Snapshot reviewed: none` has no snapshot to verify against; it cannot carry a verified companion, so record the team and skip or fail the semantic pass rather than writing an unverified file.
  A semantic conflict with a status is a regrade request; the operator schedules the compliance regrade and then reruns the semantic agent.
- **Bare-SHA PDF:** a submission PDF may carry only `Submission commit: <sha40>` and no GitHub URL.
  `scripts/fetch_team_snapshot.py` resolves it with `gh search commits <sha> --json repository --jq 'map(.repository.fullName) | unique'` and adopts the repository only when exactly one matches; zero or several matches keep the stop path and name the candidates and the command tried.
  The operator override is `scripts/fetch_team_snapshot.py A<N> "<team_dir>" --repo org/repo`, recorded as `permalink_source=operator`.
  When `repo` or `sha` is `null` in `pdf-info.json`, `scripts/collect_github_evidence.py` prints `result: skipped (no snapshot)` and exits 0, so a missing snapshot is a judged outcome, not a tool failure; in A3 the S12 shortfall still stands.
- **Wrong-week permalink:** a submission PDF may permalink `reports/week-02/README.md` while the assignment expects `reports/week-03/README.md`.
  `scripts/fetch_team_snapshot.py` derives `permalink_week`, compares it with the assignment's `week` as `expected_week`, and on a mismatch prints a `warn:` line, repeats it in `work/<team_dir>/summary.md`, records `permalink_week_mismatch=true`, skips the commit check and the snapshot fetch, and exits 1 with a rerun command.
  Do not grade the wrong-week target: the mismatch is a submission shortfall in the week-report-and-submission segment (S16 in A10, S14 in A9, S17 in A8, S18 in A7, S17 in A6, S13 in A5, S15 in A4, S12 in A3), and the operator supplies the right permalink with `scripts/fetch_team_snapshot.py A<N> "<team_dir>" --permalink <url>`, recorded as `permalink_source=operator`; the fetched snapshot then still governs every file check.
  `scripts/collect_github_evidence.py --summary` repeats the warning from `pdf-info.json`, so a later digest does not drop it.
- **Cleaned work directory:** `scripts/scan_privacy.py` needs `pdf-info.json` and the fetched snapshot by default, so deleting `work/<team_dir>/` early breaks the final privacy gate.
  Keep `work/<team_dir>/` until the batch is extracted and, when the assignment has one, the semantic pass is done; when it was already cleaned, scan the report with tokens derived from the submission PDF: `scripts/scan_privacy.py A<N> "<team_dir>" --feedback <report> --no-snapshot`.
  `--no-snapshot` without `--feedback` is an error, because the report scan still needs the PDF for its tokens.
- **`uv` Cause 1 — read-only cache:** `uv run` fails with `Could not acquire lock` / `Read-only file system (os error 30)` at `~/.cache/uv`, and uv never reached the interpreter.
  Run uv from inside the checkout, where `uv.toml` puts the cache in `.local/uv-cache`; outside it, pass `--config-file <repo>/uv.toml`, or set `UV_CACHE_DIR` to a writable directory.
  `uv run --no-cache` is not a substitute: uv still creates its temporary files in the cache directory.
  If the failing path is a stale absolute one, an exported `UV_CACHE_DIR` is overriding `uv.toml`; unset it.
- **`uv` Cause 2 — broken Nix-Python `sysconfig`:** `uv run` fails with `Unknown operating system: ''`, because the Nix Python's `sysconfig` build data is broken: `_get_sysconfigdata_name()` returns `''`, its initialization does `__import__('')`, and `sysconfig.get_platform()`/`HOSTTYPE` come out empty.
  The error text names uv's platform probe, but any caller of `sysconfig` is affected.
  `uv run` does not avoid it: uv's platform probe runs against the same interpreter, so the failure persists even with a writable cache.
  Repair the environment rather than reaching for a different interpreter: run inside the dev shell, which exports `_PYTHON_HOST_PLATFORM` and `_PYTHON_SYSCONFIGDATA_NAME` for the Python directly, and repair the Nix Python if those variables are missing.
  The dev shell provides both, so `uv run` is healthy here.

The two causes are independent: Cause 1 is about where uv keeps its cache, Cause 2 is about the interpreter's build data. A cache override fixes only Cause 1 and is never a complete fix.

## Git conventions

- Use Conventional Commits with a path scope, for example `feat(A1/prompt): ...`, `fix(tools): ...`, `docs(agents): ...`, `chore(deps): ...`.
- Every commit has a body of 2-4 short bullets explaining what changed and why.
- Commits made by an AI agent end with `Harness:` and `Model:` metadata lines instead of a `Co-Authored-By` trailer, with `Model:` holding the exact `<provider>/<model>` identifier.
- Commit feedback in the `itpd-assignments-feedback` submodule first, then bump the submodule here.
- The `commit-itpd` skill (`.agents/skills/commit-itpd/SKILL.md`, also `/commit` in opencode) owns the message format, the staged-changes-only rule, and the model-identity rules.
