"""Read the Moodle submission PDF and fetch the snapshot it permalinks to.

The PDF is the only per-team submission artifact.  This module extracts the
permalink to the primary index (organization, repository, and full 40-character
SHA), the recording link, the page count, and the member table from it, checks
the commit on GitHub, fetches the tarball at the permalink SHA into
``itpd-assignments-feedback/<A>/work/<team_dir>/snapshot/``, and writes
``itpd-assignments-feedback/<A>/work/<team_dir>/pdf-info.json`` for the other
grader helpers.
"""

from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path

from tools.autochecker.assignment_config import ASSIGNMENT_CONFIG, FEEDBACK_ROOT

PDF_INFO_FILENAME = "pdf-info.json"
SNAPSHOT_DIRNAME = "snapshot"
WORK_SUMMARY_FILENAME = "summary.md"
PDF_SUFFIX = ".pdf"
PAGE_NUMBER_PATTERN = re.compile(r'<page\s+number="(\d+)"')
PDFINFO_PAGES_PATTERN = re.compile(r"^Pages:\s+(\d+)\s*$", re.MULTILINE)
HTML_LINK_PATTERN = re.compile(r'<a\s+href="([^"]+)"')
PDF_URI_STRING_PATTERN = re.compile(rb"/URI\s*\(((?:\\.|[^\\()])*)\)")
PDF_URI_HEX_PATTERN = re.compile(rb"/URI\s*<([0-9A-Fa-f\s]+)>")
URL_PATTERN = re.compile(r"https?://[^\s\"'<>()\[\]]+")
URL_TAIL_PATTERN = re.compile(r"https?://\S*$")
GITHUB_PERMALINK_PATTERN = re.compile(
    r"https?://github\.com/(?P<org>[^/\s]+)/(?P<repo>[^/\s]+)/(?:blob|tree)/(?P<sha>[0-9a-f]{40})(?P<path>/[^\s\"'<>()\[\]]*)?"
)
GITHUB_REPO_PATTERN = re.compile(r"https?://github\.com/(?P<org>[^/\s]+)/(?P<repo>[^/\s]+)")
BARE_SHA_PATTERN = re.compile(r"(?<![0-9a-fA-F])(?P<sha>[0-9a-f]{40})(?![0-9a-fA-F])")
WEEK_SEGMENT_PATTERN = re.compile(r"(?:^|/)week-(?P<week>\d{1,2})(?:/|$)")
REPO_AT_SHA_PATTERN = re.compile(r"(?P<org>[A-Za-z0-9_.-]+)/(?P<repo>[A-Za-z0-9_.-]+)\s+at\s+(?P<sha>[0-9a-f]{40})")
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
RECORDING_HINT_PATTERN = re.compile(r"record|kickoff|meeting|validation|drive|zoom|youtu", re.IGNORECASE)
RECORDING_HOST_PATTERN = re.compile(
    r"https?://(?:[^/\s]+\.)*(?:zoom\.us|drive\.google\.com|docs\.google\.com|youtube\.com|youtu\.be|"
    r"vimeo\.com|meet\.google\.com|teams\.microsoft\.com|webex\.com|dropbox\.com|disk\.yandex\.[a-z]+|"
    r"vk\.com|rutube\.ru)(?::\d+)?(?:/|$)",
    re.IGNORECASE,
)
RECORDING_DOWNLOAD_PATTERN = re.compile(r"/(?:sdownload|download)(?:/|$|\?)", re.IGNORECASE)
RECORDING_SHARE_PATTERN = re.compile(r"/(?:rec/share|rec/play|watch|view)(?:/|$|\?)", re.IGNORECASE)
RECORDING_DASHBOARD_PATTERN = re.compile(
    r"/(?:web/)?dashboards?(?:/|$|\?)|[?&]dashboard=|/grafana(?:/|$|\?)|/explore(?:/|$|\?)",
    re.IGNORECASE,
)
BARE_SHA_SOURCE = "bare-sha"
GH_SEARCH_SOURCE = "gh-search-commits"
OPERATOR_SOURCE = "operator"
SEARCH_COMMITS_JQ = "map(.repository.fullName) | unique"
REPO_FULL_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
URL_CONTINUATION_CHARS = frozenset(
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._~:/?#[]@!$&'()*+,;=%-"
)


class SubmissionPdfError(RuntimeError):
    """The submission PDF is missing or cannot be read."""


class SnapshotFetchError(RuntimeError):
    """The GitHub commit check or the snapshot fetch failed."""


@dataclass(frozen=True)
class PdfPermalink:
    """A snapshot link read from the submission PDF.

    ``org`` and ``repo`` are ``None`` when the PDF carries a bare 40-character
    SHA and no repository URL; the repository is then resolved separately.
    """

    url: str
    org: str | None
    repo: str | None
    sha: str
    path: str
    source: str

    @property
    def repo_full(self) -> str | None:
        if self.org is None or self.repo is None:
            return None
        return f"{self.org}/{self.repo}"


@dataclass(frozen=True)
class PdfMember:
    github_username: str
    name_tokens: tuple[str, ...]


@dataclass(frozen=True)
class PdfMetadata:
    pdf_path: Path
    page_count: int
    text: str
    links: tuple[str, ...]
    permalink: PdfPermalink | None
    recording_link: str | None
    members: tuple[PdfMember, ...]
    email_tokens: tuple[str, ...]


@dataclass(frozen=True)
class CommandResult:
    returncode: int
    stdout: str
    stderr: str


@dataclass(frozen=True)
class CommitCheck:
    exists: bool
    snapshot_time: str | None
    on_main: bool | None
    on_main_status: str | None


@dataclass(frozen=True)
class SnapshotFetchResult:
    assignment: str
    team_dir: str
    pdf_info: dict[str, object]
    pdf_info_path: Path
    snapshot_dir: Path
    summary_lines: tuple[str, ...]
    week_mismatch: bool = False
    snapshot_fetched: bool = False


def run_command(command: list[str], *, input_bytes: bytes | None = None) -> CommandResult:
    try:
        process = subprocess.run(command, capture_output=True, input=input_bytes)
    except FileNotFoundError as exc:
        raise SubmissionPdfError(f"{command[0]} is not installed") from exc
    return CommandResult(
        returncode=process.returncode,
        stdout=process.stdout.decode("utf-8", errors="replace"),
        stderr=process.stderr.decode("utf-8", errors="replace"),
    )


def run_gh(args: list[str]) -> CommandResult:
    return run_command(["gh", *args])


def parse_pdftohtml_links(xml: str) -> list[str]:
    return _dedupe(html.unescape(match.group(1)) for match in HTML_LINK_PATTERN.finditer(xml))


def _unescape_pdf_string(value: bytes) -> bytes:
    out = bytearray()
    index = 0
    escapes = {ord("n"): b"\n", ord("r"): b"\r", ord("t"): b"\t", ord("b"): b"\b", ord("f"): b"\f"}
    while index < len(value):
        byte = value[index]
        if byte == ord("\\") and index + 1 < len(value):
            following = value[index + 1]
            if following in escapes:
                out.extend(escapes[following])
                index += 2
                continue
            if following in b"()\\":
                out.append(following)
                index += 2
                continue
            if ord("0") <= following <= ord("7"):
                octal = value[index + 1 : index + 4]
                digits = bytes(character for character in octal if ord("0") <= character <= ord("7"))
                out.append(int(digits, 8) & 0xFF)
                index += 1 + len(digits)
                continue
            index += 1
            continue
        out.append(byte)
        index += 1
    return bytes(out)


def parse_pdf_uri_annotations(raw: bytes) -> list[str]:
    urls: list[str] = []
    for match in PDF_URI_STRING_PATTERN.finditer(raw):
        urls.append(_unescape_pdf_string(match.group(1)).decode("utf-8", errors="replace"))
    for match in PDF_URI_HEX_PATTERN.finditer(raw):
        digits = re.sub(rb"\s+", b"", match.group(1))
        if len(digits) % 2:
            digits += b"0"
        payload = bytes.fromhex(digits.decode("ascii", errors="ignore"))
        if payload.startswith(b"\xfe\xff"):
            urls.append(payload[2:].decode("utf-16-be", errors="replace"))
        else:
            urls.append(payload.decode("utf-8", errors="replace"))
    return _dedupe(urls)


def rejoin_wrapped_urls(text: str) -> str:
    lines = text.splitlines()
    joined: list[str] = []
    index = 0
    while index < len(lines):
        current = lines[index].rstrip()
        while True:
            tail = _trailing_url(current)
            if tail is None or index + 1 >= len(lines):
                break
            following = lines[index + 1].strip()
            if not _continues_url(tail, following):
                break
            index += 1
            current += following
        joined.append(current)
        index += 1
    return "\n".join(joined)


def _trailing_url(line: str) -> str | None:
    match = URL_TAIL_PATTERN.search(line)
    return match.group(0) if match else None


def _continues_url(tail: str, following: str) -> bool:
    if not tail or tail[-1] not in URL_CONTINUATION_CHARS:
        return False
    if not following or following.startswith("http"):
        return False
    if any(character.isspace() for character in following):
        return False
    if following.endswith(":"):
        return False
    return following[0] in URL_CONTINUATION_CHARS


def _dedupe(values: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for value in values:
        if value and value not in seen:
            seen.add(value)
            result.append(value)
    return result


def find_text_urls(text: str) -> list[str]:
    return _dedupe(match.group(0).rstrip(".,;:") for match in URL_PATTERN.finditer(rejoin_wrapped_urls(text)))


def extract_pdf_text(pdf_path: Path) -> str:
    attempts = (["pdftotext", "-q", "-raw", str(pdf_path), "-"], ["pdftotext", "-q", "-layout", str(pdf_path), "-"])
    for command in attempts:
        result = run_command(command)
        if result.stdout.strip():
            return result.stdout
        if result.returncode != 0 and result.stderr.strip():
            raise SubmissionPdfError(f"pdftotext failed for {pdf_path.name}: {result.stderr.strip()}")
    raise SubmissionPdfError(f"pdftotext produced no text for {pdf_path.name}")


def extract_pdf_links(pdf_path: Path) -> list[str]:
    try:
        xml = run_command(["pdftohtml", "-q", "-xml", "-stdout", "-i", str(pdf_path)]).stdout
    except SubmissionPdfError:
        xml = ""
    links = parse_pdftohtml_links(xml) if xml else []
    if not links:
        links = parse_pdf_uri_annotations(pdf_path.read_bytes())
    return links


def extract_pdf_page_count(pdf_path: Path, xml: str = "") -> int:
    try:
        info = run_command(["pdfinfo", str(pdf_path)])
    except SubmissionPdfError:
        info = CommandResult(returncode=1, stdout="", stderr="")
    match = PDFINFO_PAGES_PATTERN.search(info.stdout)
    if match:
        return int(match.group(1))
    if not xml:
        try:
            xml = run_command(["pdftohtml", "-q", "-xml", "-stdout", "-i", str(pdf_path)]).stdout
        except SubmissionPdfError:
            xml = ""
    numbers = [int(number) for number in PAGE_NUMBER_PATTERN.findall(xml)]
    if numbers:
        return max(numbers)
    raise SubmissionPdfError(f"cannot read the page count of {pdf_path.name}")


def find_permalink(
    urls: list[str],
    text: str,
    primary_index: str,
    sources: dict[str, str] | None = None,
) -> PdfPermalink | None:
    """Find the snapshot permalink, preferring the primary index.

    Preference order: a URL that carries ``/blob/<sha>`` (highest primary-index
    score first), then a plain repository URL beside exactly one bare SHA, then
    ``<org>/<repo> at <sha>``, then a bare SHA alone, which leaves the
    repository unresolved for `resolve_bare_sha_repo`.
    """
    sources = sources or {}
    best: tuple[int, int, PdfPermalink] | None = None
    for order, url in enumerate(urls):
        match = GITHUB_PERMALINK_PATTERN.match(url)
        if not match:
            continue
        path = (match.group("path") or "").rstrip(".,;:")
        candidate = PdfPermalink(
            url=url,
            org=match.group("org"),
            repo=match.group("repo"),
            sha=match.group("sha"),
            path=path,
            source=sources.get(url, "text"),
        )
        score = _path_score(path, primary_index)
        if best is None or score > best[0]:
            best = (score, order, candidate)
    if best is not None:
        return best[2]
    return _permalink_from_bare_sha(urls, text, sources)


def _path_score(path: str, primary_index: str) -> int:
    clean = path.split("#", 1)[0].rstrip("/")
    index = f"/{primary_index}"
    if clean == index:
        return 3
    directory = index.rsplit("/", 1)[0]
    if clean == directory or clean.startswith(f"{directory}/"):
        return 2
    return 1 if clean else 0


def permalink_week(path: str | None) -> int | None:
    """Return the week named by a permalink path, or ``None`` when it names none.

    ``/reports/week-02/README.md`` and ``/reports/week-02`` both yield ``2``;
    a path without a ``week-NN`` segment, or no path at all, yields ``None``.
    """
    if not path:
        return None
    match = WEEK_SEGMENT_PATTERN.search(path.split("#", 1)[0])
    return int(match.group("week")) if match is not None else None


def parse_permalink_override(value: str) -> PdfPermalink:
    """Parse the operator's full GitHub permalink, rejecting a malformed URL or SHA."""
    cleaned = value.strip()
    match = GITHUB_PERMALINK_PATTERN.fullmatch(cleaned)
    if match is None:
        raise SubmissionPdfError(
            "--permalink must be a full GitHub permalink with a 40-character SHA, for example "
            "https://github.com/org/repo/blob/<40-character-sha>/reports/week-03/README.md; "
            f"got {value!r}"
        )
    return PdfPermalink(
        url=cleaned,
        org=match.group("org"),
        repo=match.group("repo"),
        sha=match.group("sha"),
        path=(match.group("path") or "").rstrip(".,;:"),
        source=OPERATOR_SOURCE,
    )


def week_mismatch_warning(
    assignment: str,
    permalink_week: int | None,
    expected_week: int | None,
    path: str | None = None,
) -> str:
    """The ``warn:`` line for a permalink that names the wrong assignment week."""
    found = f"week {permalink_week}" if permalink_week is not None else "no named week"
    expected = f"week {expected_week}" if expected_week is not None else "an unknown week"
    where = f" ({path})" if path else ""
    return (
        f"warn: the submission permalink points at {found}{where}, but {assignment} expects {expected}; "
        "stopping before the commit check and the snapshot fetch. "
        "A wrong-week permalink is a submission shortfall in the assignment's "
        "week-report-and-submission segment; the right permalink still governs every file check."
    )


def _rerun_with_permalink(assignment: str, team_dir: str, repo_full: str | None, primary_index: str) -> str:
    """The rerun command that asks the operator for the correct-week permalink."""
    repo = repo_full or "<org>/<repo>"
    permalink = f"https://github.com/{repo}/blob/<40-character-sha>/{primary_index}"
    return (
        f'  rerun: uv run python scripts/fetch_team_snapshot.py {assignment} "{team_dir}" '
        f"--permalink {permalink}"
    )


def _write_week_mismatch_summary(
    work_dir: Path,
    assignment: str,
    team_dir: str,
    warning: str,
    rerun: str,
) -> Path:
    work_dir.mkdir(parents=True, exist_ok=True)
    path = work_dir / WORK_SUMMARY_FILENAME
    text = "\n".join(
        [
            f"# Submission fetch: {assignment} / {team_dir}",
            "",
            warning,
            rerun.strip(),
            "",
        ]
    )
    temporary = path.with_name(f"{path.name}.tmp")
    temporary.write_text(text, encoding="utf-8")
    os.chmod(temporary, 0o600)
    temporary.replace(path)
    return path


def _permalink_from_bare_sha(urls: list[str], text: str, sources: dict[str, str]) -> PdfPermalink | None:
    for url in urls:
        match = GITHUB_REPO_PATTERN.match(url)
        if match:
            shas = {sha_match.group("sha") for sha_match in BARE_SHA_PATTERN.finditer(text)}
            if len(shas) != 1:
                return None
            sha = shas.pop()
            return PdfPermalink(
                url=f"https://github.com/{match.group('org')}/{match.group('repo')}",
                org=match.group("org"),
                repo=match.group("repo"),
                sha=sha,
                path="",
                source=sources.get(url, "text"),
            )
    match = REPO_AT_SHA_PATTERN.search(text)
    if match:
        return PdfPermalink(
            url=f"https://github.com/{match.group('org')}/{match.group('repo')}",
            org=match.group("org"),
            repo=match.group("repo"),
            sha=match.group("sha"),
            path="",
            source="text",
        )
    shas = {sha_match.group("sha") for sha_match in BARE_SHA_PATTERN.finditer(text)}
    if len(shas) != 1:
        return None
    return PdfPermalink(
        url="",
        org=None,
        repo=None,
        sha=shas.pop(),
        path="",
        source=BARE_SHA_SOURCE,
    )


@dataclass(frozen=True)
class BareShaResolution:
    """The repository a bare commit SHA was found in, or why it stayed unknown."""

    repo: str | None
    candidates: tuple[str, ...]
    command: str
    error: str | None = None

    @property
    def detail(self) -> str:
        stop = "stopping repository-dependent checks per docs/grading-policy.md#submission-and-snapshot-rules"
        if self.error is not None:
            return f"`{self.command}` failed: {self.error}; {stop}"
        if self.candidates:
            return f"`{self.command}` matched {len(self.candidates)} repositories ({', '.join(self.candidates)}); {stop}"
        return f"`{self.command}` matched no repository; {stop}"


def search_commits_command(sha: str) -> list[str]:
    """Return the documented gh fallback that finds the repository of one commit."""
    return ["search", "commits", sha, "--json", "repository", "--jq", SEARCH_COMMITS_JQ]


def search_commits_display(sha: str) -> str:
    return "gh search commits " + " ".join(search_commits_command(sha)[1:])


def resolve_bare_sha_repo(sha: str, runner: Callable[[list[str]], CommandResult] = run_gh) -> BareShaResolution:
    """Resolve the repository of a bare SHA with `gh search commits`.

    Exactly one repository is adopted; zero, several, or a failed call keep the
    stop path, so the caller never guesses and the summary can name the
    candidates and the command tried.
    """
    command = search_commits_command(sha)
    try:
        result = runner(command)
    except SubmissionPdfError as exc:
        return BareShaResolution(repo=None, candidates=(), command=search_commits_display(sha), error=str(exc))
    if result.returncode != 0:
        detail = result.stderr.strip() or f"exit code {result.returncode}"
        return BareShaResolution(repo=None, candidates=(), command=search_commits_display(sha), error=detail)
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError:
        return BareShaResolution(
            repo=None,
            candidates=(),
            command=search_commits_display(sha),
            error="gh returned invalid JSON",
        )
    if not isinstance(payload, list):
        return BareShaResolution(
            repo=None,
            candidates=(),
            command=search_commits_display(sha),
            error="gh returned no repository list",
        )
    candidates = tuple(sorted({value for value in payload if isinstance(value, str) and value}))
    if len(candidates) == 1:
        return BareShaResolution(repo=candidates[0], candidates=candidates, command=search_commits_display(sha))
    return BareShaResolution(repo=None, candidates=candidates, command=search_commits_display(sha))


def _recording_score(url: str, text: str) -> int:
    """Score a URL as a recording link.

    A known recording host or a recording word near the URL is strong evidence;
    a share or play endpoint corroborates it.  A download or transcript endpoint
    scores lower than a share or play link, so the recording itself wins.
    """
    position = text.find(url)
    context = text[max(0, position - 160) : position] if position >= 0 else ""
    score = 0
    if RECORDING_HOST_PATTERN.match(url):
        score += 2
    if RECORDING_HINT_PATTERN.search(context):
        score += 2
    if RECORDING_DOWNLOAD_PATTERN.search(url):
        score -= 1
    if RECORDING_SHARE_PATTERN.search(url):
        score += 1
    return score


def find_recording_link(urls: list[str], text: str, permalink: PdfPermalink | None) -> str | None:
    candidates: list[str] = []
    for url in urls:
        if url.startswith("mailto:") or GITHUB_REPO_PATTERN.match(url):
            continue
        if RECORDING_DASHBOARD_PATTERN.search(url):
            continue
        if permalink is not None and url == permalink.url:
            continue
        candidates.append(url)
    if not candidates:
        return None
    scored = [(_recording_score(url, text), -index, url) for index, url in enumerate(candidates)]
    best_score, _, best_url = max(scored)
    # A generic share marker such as `/view` alone is not enough, because a
    # dashboard URL carries one too; a known host or a recording word must
    # corroborate it.
    return best_url if best_score >= 2 else None


def parse_member_table(text: str) -> tuple[list[PdfMember], list[str]]:
    lines = text.splitlines()
    header = _find_table_header(lines)
    members: list[PdfMember] = []
    usernames: set[str] = set()
    if header is not None:
        header_index, username_first = header
        for line in lines[header_index + 1 :]:
            stripped = line.strip()
            if not stripped:
                continue
            parts = stripped.split()
            if len(EMAIL_PATTERN.findall(stripped)) != 1 or not EMAIL_PATTERN.fullmatch(parts[-1].rstrip(".,;:")):
                break
            tokens = [token.rstrip(".,;:") for token in parts[:-1]]
            if not 2 <= len(tokens) <= 5:
                break
            username = tokens[0] if username_first else tokens[-1]
            name_parts = tokens[1:] if username_first else tokens[:-1]
            member = _build_member(username, name_parts, usernames)
            if member is not None:
                members.append(member)
    else:
        for line in lines:
            stripped = line.strip()
            if len(EMAIL_PATTERN.findall(stripped)) != 1:
                continue
            tokens = [token.rstrip(".,;:") for token in stripped.split() if not EMAIL_PATTERN.fullmatch(token.rstrip(".,;:"))]
            if not 2 <= len(tokens) <= 4:
                continue
            member = _build_member(tokens[0], tokens[1:], usernames)
            if member is not None:
                members.append(member)
    email_tokens = _dedupe(token.casefold() for token in EMAIL_PATTERN.findall(text))
    return members, email_tokens


def _find_table_header(lines: list[str]) -> tuple[int, bool] | None:
    for index, line in enumerate(lines):
        lowered = line.casefold()
        if "github" in lowered and "name" in lowered and ("mail" in lowered or "email" in lowered):
            return index, lowered.find("github") < lowered.find("name")
    return None


def _build_member(username: str, name_parts: list[str], seen_usernames: set[str]) -> PdfMember | None:
    clean_username = username.strip().lstrip("@").strip(".,;:")
    if not clean_username:
        return None
    seen_usernames.add(clean_username.casefold())
    tokens: list[str] = []
    for part in name_parts:
        for token in re.split(r"[\s\-]+", part):
            normalized = token.strip(".,;:()'\u2019").casefold()
            if len(normalized) < 3 or normalized == clean_username.casefold():
                continue
            if normalized not in seen_usernames and normalized not in tokens:
                tokens.append(normalized)
    return PdfMember(github_username=clean_username, name_tokens=tuple(tokens))


def read_pdf_metadata(pdf_path: Path, primary_index: str) -> PdfMetadata:
    text = extract_pdf_text(pdf_path)
    links = extract_pdf_links(pdf_path)
    text_urls = find_text_urls(text)
    permalink_sources = {url: "link" for url in links}
    urls = _dedupe([*links, *text_urls])
    permalink = find_permalink(urls, text, primary_index, sources=permalink_sources)
    recording_link = find_recording_link(urls, text, permalink)
    members, email_tokens = parse_member_table(text)
    page_count = extract_pdf_page_count(pdf_path)
    return PdfMetadata(
        pdf_path=pdf_path,
        page_count=page_count,
        text=text,
        links=tuple(links),
        permalink=permalink,
        recording_link=recording_link,
        members=tuple(members),
        email_tokens=tuple(email_tokens),
    )


def select_submission_pdf(submission_dir: Path, primary_index: str) -> PdfMetadata:
    pdfs = sorted(
        path for path in submission_dir.iterdir() if path.is_file() and path.suffix.casefold() == PDF_SUFFIX
    )
    if not pdfs:
        raise SubmissionPdfError(f"no PDF in {submission_dir}")
    parsed: list[PdfMetadata] = []
    errors: list[str] = []
    for pdf_path in pdfs:
        try:
            parsed.append(read_pdf_metadata(pdf_path, primary_index))
        except SubmissionPdfError as exc:
            errors.append(f"{pdf_path.name}: {exc}")
    if not parsed:
        raise SubmissionPdfError(f"no readable PDF in {submission_dir} ({'; '.join(errors)})")
    for metadata in parsed:
        if metadata.permalink is not None:
            return metadata
    return parsed[0]


def check_commit(repo: str, sha: str, runner: Callable[[list[str]], CommandResult] = run_gh) -> CommitCheck:
    commit = runner(["api", f"repos/{repo}/commits/{sha}", "--jq", ".commit.committer.date"])
    if commit.returncode != 0:
        if _is_not_found(commit.stderr):
            return CommitCheck(exists=False, snapshot_time=None, on_main=None, on_main_status=None)
        raise SnapshotFetchError(f"gh api commits/{sha} failed: {commit.stderr.strip()}")
    snapshot_time = commit.stdout.strip() or None
    compare = runner(["api", f"repos/{repo}/compare/{sha}...main", "--jq", ".status"])
    if compare.returncode != 0:
        if _is_not_found(compare.stderr):
            return CommitCheck(exists=True, snapshot_time=snapshot_time, on_main=False, on_main_status="not-found")
        raise SnapshotFetchError(f"gh api compare/{sha}...main failed: {compare.stderr.strip()}")
    status = compare.stdout.strip()
    return CommitCheck(
        exists=True,
        snapshot_time=snapshot_time,
        on_main=status in {"identical", "ahead"},
        on_main_status=status or None,
    )


def _is_not_found(stderr: str) -> bool:
    lowered = stderr.casefold()
    return "404" in lowered or "not found" in lowered


def fetch_snapshot(repo: str, sha: str, snapshot_dir: Path) -> None:
    if snapshot_dir.exists():
        shutil.rmtree(snapshot_dir)
    snapshot_dir.mkdir(parents=True)
    try:
        download = subprocess.run(["gh", "api", f"repos/{repo}/tarball/{sha}"], capture_output=True)
    except FileNotFoundError as exc:
        raise SnapshotFetchError("gh is not installed") from exc
    if download.returncode != 0:
        raise SnapshotFetchError(
            f"gh api tarball/{sha} failed: {download.stderr.decode('utf-8', errors='replace').strip()}"
        )
    try:
        extract = subprocess.run(
            ["tar", "-xz", "--strip-components=1", "-C", str(snapshot_dir)],
            input=download.stdout,
            capture_output=True,
        )
    except FileNotFoundError as exc:
        raise SnapshotFetchError("tar is not installed") from exc
    if extract.returncode != 0:
        raise SnapshotFetchError(
            f"tar extraction failed: {extract.stderr.decode('utf-8', errors='replace').strip()}"
        )


def fetch_team_snapshot(
    assignment: str,
    team_dir: str,
    root: Path = Path("."),
    *,
    repo: str | None = None,
    permalink: str | None = None,
    check_commit_fn: Callable[[str, str], CommitCheck] = check_commit,
    fetch_snapshot_fn: Callable[[str, str, Path], None] = fetch_snapshot,
    resolve_repo_fn: Callable[[str], BareShaResolution] = resolve_bare_sha_repo,
) -> SnapshotFetchResult:
    config = ASSIGNMENT_CONFIG.get(assignment)
    if config is None:
        raise SubmissionPdfError(f"unknown assignment: {assignment}")
    if repo is not None and not REPO_FULL_PATTERN.fullmatch(repo):
        raise SubmissionPdfError(f"--repo must be org/repo, got {repo!r}")
    override = parse_permalink_override(permalink) if permalink is not None else None
    submission_dir = root / FEEDBACK_ROOT / assignment / "submissions" / team_dir
    if not submission_dir.is_dir():
        raise SubmissionPdfError(f"submission directory not found: {submission_dir}")
    metadata = select_submission_pdf(submission_dir, config["primary_index"])
    work_dir = root / FEEDBACK_ROOT / assignment / "work" / team_dir
    snapshot_dir = work_dir / SNAPSHOT_DIRNAME
    pdf_info_path = work_dir / PDF_INFO_FILENAME

    if snapshot_dir.exists():
        shutil.rmtree(snapshot_dir)
    snapshot_dir.mkdir(parents=True)

    link = override or metadata.permalink
    expected_week = config["week"]
    found_week = permalink_week(link.path) if link is not None else None
    week_mismatch = found_week is not None and found_week != expected_week
    commit: CommitCheck | None = None
    fetched = False
    repo_full = link.repo_full if link else None
    permalink_source = link.source if link else None
    summary = [f"{assignment} / {team_dir}", f"  pdf: {metadata.pdf_path.name} ({metadata.page_count} page(s))"]
    if override is not None:
        summary.append(
            f"  permalink: repo={repo_full} sha={link.sha} "
            f"path={link.path or '(root)'} source={permalink_source} (from --permalink)"
        )
        if repo is not None:
            summary.append(f"  note: --repo {repo} ignored; the permalink override names {repo_full}")
    elif link is None:
        summary.append("  permalink: none (no full 40-character SHA in the PDF)")
        summary.append("  commit: not checked; stopping repository-dependent checks per docs/grading-policy.md#submission-and-snapshot-rules")
    elif repo_full is None and repo is not None:
        repo_full = repo
        permalink_source = OPERATOR_SOURCE
        summary.append(f"  permalink: repo={repo} sha={link.sha} path={link.path or '(root)'} source={permalink_source} (from --repo)")
    elif repo_full is None:
        resolution = resolve_repo_fn(link.sha)
        if resolution.repo is None:
            summary.append(
                f"  permalink: repo=unresolved sha={link.sha} path=(root) source={permalink_source}"
            )
            summary.append(f"  repo resolution: {resolution.detail}")
            summary.append("  commit: not checked; stopping repository-dependent checks per docs/grading-policy.md#submission-and-snapshot-rules")
        else:
            repo_full = resolution.repo
            permalink_source = GH_SEARCH_SOURCE
            summary.append(
                f"  permalink: repo={repo_full} sha={link.sha} path=(root) source={permalink_source}"
            )
    else:
        summary.append(
            f"  permalink: repo={repo_full} sha={link.sha} "
            f"path={link.path or '(root)'} source={permalink_source}"
        )
        if repo is not None and repo != repo_full:
            summary.append(f"  note: --repo {repo} ignored; the PDF names {repo_full}")

    if week_mismatch:
        warning = week_mismatch_warning(assignment, found_week, expected_week, link.path)
        rerun = _rerun_with_permalink(assignment, team_dir, repo_full, config["primary_index"])
        summary.append(warning)
        summary.append(rerun)
        _write_week_mismatch_summary(work_dir, assignment, team_dir, warning, rerun)
    elif link is not None and repo_full is not None:
        commit = check_commit_fn(repo_full, link.sha)
        state = "exists" if commit.exists else "missing"
        on_main = "unknown" if commit.on_main is None else ("yes" if commit.on_main else "no")
        summary.append(
            f"  commit: {state}; on_main={on_main} ({commit.on_main_status or 'n/a'}); "
            f"snapshot_time={commit.snapshot_time or 'n/a'}"
        )
        if not commit.exists:
            summary.append("  snapshot: not fetched; stopping repository-dependent checks per docs/grading-policy.md#submission-and-snapshot-rules")
        else:
            fetch_snapshot_fn(repo_full, link.sha, snapshot_dir)
            fetched = True
            summary.append(f"  snapshot: fetched {len(list(snapshot_dir.iterdir()))} top-level entries to {_relative(snapshot_dir, root)}")

    name_tokens = sorted({token for member in metadata.members for token in member.name_tokens})
    summary.append(f"  recording: {'present' if metadata.recording_link else 'not found'}")
    summary.append(
        f"  member tokens: {len(metadata.members)} usernames, {len(name_tokens)} name tokens, "
        f"{len(metadata.email_tokens)} email tokens (values only in {_relative(pdf_info_path, root)})"
    )
    summary.append(f"  pdf-info: {_relative(pdf_info_path, root)}")

    pdf_info: dict[str, object] = {
        "assignment": assignment,
        "team_dir": team_dir,
        "pdf": metadata.pdf_path.name,
        "pdf_path": _relative(metadata.pdf_path, root),
        "page_count": metadata.page_count,
        "recording_link": metadata.recording_link,
        "org": repo_full.split("/", 1)[0] if repo_full else None,
        "repo": repo_full,
        "sha": link.sha if link else None,
        "permalink": (link.url or None) if link else None,
        "permalink_path": (link.path or None) if link else None,
        "permalink_week": found_week,
        "expected_week": expected_week,
        "permalink_week_mismatch": week_mismatch,
        "permalink_source": permalink_source,
        "snapshot_time": commit.snapshot_time if commit else None,
        "commit_exists": commit.exists if commit else None,
        "on_main": commit.on_main if commit else None,
        "on_main_status": commit.on_main_status if commit else None,
        "snapshot_fetched": fetched,
        "snapshot_dir": _relative(snapshot_dir, root),
        "github_usernames": [member.github_username for member in metadata.members],
        "privacy_tokens": {"name_tokens": name_tokens, "email_tokens": list(metadata.email_tokens)},
    }
    write_pdf_info(pdf_info_path, pdf_info)
    return SnapshotFetchResult(
        assignment=assignment,
        team_dir=team_dir,
        pdf_info=pdf_info,
        pdf_info_path=pdf_info_path,
        snapshot_dir=snapshot_dir,
        summary_lines=tuple(summary),
        week_mismatch=week_mismatch,
        snapshot_fetched=fetched,
    )


def write_pdf_info(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f"{path.name}.tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    os.chmod(temporary, 0o600)
    temporary.replace(path)


def _relative(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()
