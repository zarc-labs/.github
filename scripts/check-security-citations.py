#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Resolve every citation the organisation security documents publish, and fail on a dead one.

Part of the ZARC Labs organisation repository (`.github`). Companion to
`security/citations.json`, the register this script checks.

WHY THIS EXISTS
    SECURITY.md routes a third-party reporter from the organisation profile to per-repository
    intake channels, and it does so by publishing Git object identifiers: branch tips, blob
    digests, commit ids, and `path:line` anchors inside ZARC, ZARC-Studio and OAIF. Register
    X2-025 found a row that cited a governance draft the OAIF repository had already deleted,
    and a row that described conditional wording OAIF no longer used. Both were invisible to
    every check that existed: this repository had no script or workflow that resolves a cited
    path at the revision printed beside it. This script is that check.

TWO PHASES, BOTH GATING
    Phase 1 (offline, always runs, no network) keeps the register welded to the prose:
      * every citation token in `security/citations.json` must co-occur in the named source
        document, so the register cannot assert a pairing the documents do not publish, and
        cannot invent a quotation;
      * every 40-hex object id and every `path:line` anchor that appears in the documents must
        be carried by some register entry, so a citation added to prose without being checked
        fails the build instead of passing it.
      Without the second limb a green run would prove nothing: an extractor that stops matching
      prose shrinks silently and a checker over a shrunken set is vacuously green.
    Phase 2 (online, read-only) resolves each entry against the platform: path at revision,
    blob digest, byte size, anchor inside the resolved blob's line count, quoted literal on the
    anchored lines, commit existence, and -- for a deleted-path citation -- that the commit the
    document names actually records that path as removed.

FAILURE SEMANTICS
    exit 0  every blocking entry resolved as asserted, and the census actually measured something
    exit 1  at least one blocking entry is dead, mismatched, or the register and prose disagree
    exit 2  the check could not reach a verdict (no network, API rate limit, malformed register,
            or an empty census -- nothing was measured, which is never a clean verdict);
            an inconclusive run never reports success

READ-ONLY CONTRACT
    Nothing in this script writes to a repository, to the checkout, or to the platform. Every
    HTTP request is a GET against the public REST API. The only file it opens for writing is
    `$GITHUB_STEP_SUMMARY`, and only when that variable is set. Credentials come from
    `GITHUB_TOKEN`/`GH_TOKEN` if the runner provides one, and their values are never printed.

USAGE
    python3 scripts/check-security-citations.py [--offline] [--self-test] [--json]
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTER_PATH = "security/citations.json"
ORG = "zarc-labs"
API = "https://api.github.com"
USER_AGENT = "zarc-labs-org-citation-check"
MAX_BYTES = 1_000_000  # GitHub returns file contents inline only below this size

#: Distance, in characters, within which a register entry's tokens must appear together in the
#: source document. A table row in these documents is one physical line of up to ~9k characters,
#: so this is generous on purpose; the point is to bind a path to the revision printed beside it.
CO_OCCURRENCE_WINDOW = 1200

RE_HEX40 = re.compile(r"(?<![0-9a-fA-F])([0-9a-f]{40})(?![0-9a-f]{4})")
RE_PATH_ANCHOR = re.compile(
    r"`(?P<path>[A-Za-z0-9._][A-Za-z0-9._/+-]*\.[A-Za-z][A-Za-z0-9]*)(?::(?P<lines>\d+(?:-\d+)?))?`")
RE_BARE_ANCHOR = re.compile(r"`:(?P<lines>\d+(?:-\d+)?)`")
RE_LINE_SPEC = re.compile(r"^(?P<start>\d+)(?:-(?P<end>\d+))?$")

#: The assertion each register entry makes, and the phase-2 resolver for it.
ASSERTIONS = {
    "file-at-revision": "path resolves at the pinned revision, with the published digest",
    "file-at-branch": "path resolves on the branch named (advisory: a branch is not pinned)",
    "blob-object": "40-hex digest exists as a blob object in that repository",
    "commit-object": "40-hex id resolves to a commit in that repository",
    "removed-at-commit": "path is recorded as removed by exactly that commit",
    "local-file": "path exists in this repository at the checkout being validated",
    "platform-route": "private vulnerability reporting is enabled on that repository",
}

#: The only assertion kinds the register's own semantics permit to be non-blocking. `blocking:
#: false` describes unpinned or owner-controlled state; a pinned object identifier is neither, so a
#: `file-at-revision` entry marked advisory would be reported and then never gate. Used as the
#: fallback when `security/citations.json` declares no `semantics.advisory_kinds` of its own.
DEFAULT_ADVISORY_KINDS = frozenset({"file-at-branch", "platform-route"})


class Inconclusive(Exception):
    """Raised when the check cannot reach a verdict; never reported as success."""


# --------------------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------------------

def norm(text: str) -> str:
    """Fold markdown decoration, unicode punctuation and case so quoted literals can be compared.

    These documents quote remote prose while re-wrapping it, and they adjust a leading capital to
    fit their own sentence ("Report suspected vulnerabilities..." becomes "report suspected
    vulnerabilities..."). The claim being verified is that the *wording* is present at the cited
    lines, not that its capitalisation or emphasis markup survived transcription, so those are
    folded here. Whitespace is folded for the same reason: the remote files hard-wrap sentences.
    """
    out = text.replace("`", "").replace("**", "")
    for src, dst in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'),
                     ("–", "-"), ("—", "-"), ("…", "...")):
        out = out.replace(src, dst)
    return re.sub(r"\s+", " ", out).strip().casefold()


def paragraphs(lines: list[str]) -> list[tuple[str, int, int]]:
    """Group hard-wrapped lines into (normalised text, first line, last line).

    A `path:line` citation in these documents points at a *sentence*, while the cited files wrap
    that sentence across several physical lines. Matching a paragraph that intersects the cited
    line range is what a reader means by "the wording at :17-18"; matching only the single physical
    line would report live citations as dead.
    """
    out: list[tuple[str, int, int]] = []
    buf: list[str] = []
    start = 1
    for i, line in enumerate(lines, 1):
        if line.strip():
            if not buf:
                start = i
            buf.append(line)
        elif buf:
            out.append((norm(" ".join(buf)), start, i - 1))
            buf = []
    if buf:
        out.append((norm(" ".join(buf)), start, len(lines)))
    return out


def parse_anchor(spec: str) -> tuple[int, int]:
    m = RE_LINE_SPEC.match(spec)
    if not m:
        raise Inconclusive(f"malformed line anchor in register: {spec!r}")
    start = int(m.group("start"))
    return start, max(start, int(m.group("end") or start))


def line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def printed_at(text: str, needle: str) -> str:
    """Where a citation token is printed, or `line ?` when only a longer form of it appears.

    A bare `:7` anchor can be published as `path:7` instead, in which case the exact
    backtick-bracketed form is absent; the gap still has to be reported with a usable location.
    """
    hits = occurrences(text, needle)
    return f"line {line_of(text, hits[0])}" if hits else "line ?"


# --------------------------------------------------------------------------------------
# HTTP layer
# --------------------------------------------------------------------------------------

class GitHub:
    """Read-only GitHub REST client with a per-process response cache."""

    def __init__(self, *, offline: bool = False) -> None:
        self.token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
        self.offline = offline
        self.cache: dict[str, dict | None] = {}
        self.calls = 0
        self.rate = "unauthenticated" if not self.token else "authenticated"

    def get(self, path: str) -> dict | None:
        """Return the decoded JSON body, or None for an authoritative 404.

        401/403 (rate limit or permission loss) and transport failure raise: a check that
        silently reads "absent" because it was throttled would report a dead citation.
        """
        if path in self.cache:
            return self.cache[path]
        if self.offline:
            raise Inconclusive(f"offline mode cannot resolve {path}")
        url = path if path.startswith("http") else API + path
        req = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": USER_AGENT,
            "X-GitHub-Api-Version": "2022-11-28",
        })
        if self.token:
            req.add_header("Authorization", "Bearer " + self.token)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310 - fixed host
                body = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                self.cache[path] = None
                return None
            remaining = exc.headers.get("X-RateLimit-Remaining") if exc.headers else None
            raise Inconclusive(
                f"HTTP {exc.code} from {url}"
                + (f" (rate limit remaining {remaining})" if remaining is not None else "")) from exc
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise Inconclusive(f"cannot reach {url}: {exc}") from exc
        self.calls += 1
        self.cache[path] = body
        return body

    def head_sha(self, repo: str) -> str | None:
        data = self.get(f"/repos/{ORG}/{repo}/commits/main")
        return data.get("sha") if data else None


# --------------------------------------------------------------------------------------
# Register integrity: a census that measured nothing is not a clean verdict
# --------------------------------------------------------------------------------------

def _advisory_kinds(register: dict) -> set[str]:
    """The assertion kinds the register itself declares may be non-blocking.

    Read from `semantics.advisory_kinds` so the bound lives in the file that states it; falls back to
    the kinds whose documented semantics are unpinned or owner-controlled when the field is absent,
    not a list, or empty. An entry cannot widen this set without also rewriting the register's own
    semantics block, which is the point of reading it rather than hard-coding a permissive default.
    """
    declared = register.get("semantics")
    kinds = declared.get("advisory_kinds") if isinstance(declared, dict) else None
    if isinstance(kinds, list) and kinds and all(isinstance(k, str) for k in kinds):
        return set(kinds)
    return set(DEFAULT_ADVISORY_KINDS)


def validate_register(register: object) -> list[str]:
    """Structural faults that would otherwise surface as a traceback, not a verdict.

    `consistency` indexes `register["entries"]` and each entry's `id`/`repo`/`asserts` directly, so a
    register that parses as JSON but is missing them raises KeyError/TypeError out of `main` and exits
    1 -- which the workflow's step summary reads as "a citation is dead". The documented contract is
    that a malformed register exits 2, because no verdict was reached about any citation.
    """
    faults: list[str] = []
    if not isinstance(register, dict):
        return [f"register is a {type(register).__name__}, not an object"]
    for field in ("documents", "entries"):
        if field not in register:
            faults.append(f"register has no {field!r} key")
    documents = register.get("documents")
    if "documents" in register:
        if not isinstance(documents, list) or not documents:
            faults.append("'documents' must be a non-empty list of paths to sweep")
        elif not all(isinstance(d, str) and d for d in documents):
            faults.append("every element of 'documents' must be a non-empty string")
        elif len(set(documents)) != len(documents):
            faults.append("'documents' lists the same path more than once")
    entries = register.get("entries")
    if "entries" in register and not isinstance(entries, list):
        faults.append(f"'entries' must be a list, got {type(entries).__name__}")
    elif isinstance(entries, list):
        seen: set[str] = set()
        for i, entry in enumerate(entries):
            if not isinstance(entry, dict):
                faults.append(f"entry #{i} is a {type(entry).__name__}, not an object")
                continue
            for field in ("id", "repo", "asserts"):
                value = entry.get(field)
                if not isinstance(value, str) or not value:
                    faults.append(f"entry #{i}: required field {field!r} is missing or not a string")
            if isinstance(entry.get("id"), str):
                if entry["id"] in seen:
                    faults.append(f"duplicate entry id {entry['id']}")
                seen.add(entry["id"])
            if isinstance(entry.get("anchors"), str) or isinstance(entry.get("quotes"), str):
                faults.append(f"entry {entry.get('id', i)}: anchors/quotes must be lists, not a string")
            kind = entry.get("asserts")
            # An entry that names no resolver target would reach the network with None interpolated
            # into the URL path and be reported as a dead citation rather than a malformed register.
            if kind in ("file-at-revision", "file-at-branch", "removed-at-commit", "local-file"):
                if not entry.get("path"):
                    faults.append(f"entry {entry.get('id', i)}: {kind} asserts a path but carries none")
                if kind != "local-file" and not entry.get("revision"):
                    faults.append(f"entry {entry.get('id', i)}: {kind} asserts a revision but carries none")
            elif kind == "blob-object" and not entry.get("blob"):
                faults.append(f"entry {entry.get('id', i)}: blob-object asserts a digest but carries none")
            elif kind == "commit-object" and not (entry.get("commit") or entry.get("revision")):
                faults.append(f"entry {entry.get('id', i)}: commit-object names neither a commit nor a revision")
            # `blocking: false` is the register's only way to exempt an entry from gating, so it has to
            # be confined to the assertion kinds whose semantics file says cannot decay. Without this
            # bound, marking one pinned `file-at-revision` entry advisory hides a dead citation from
            # the exit status entirely: `dead` filters on Verdict.blocking, so nothing else reports it.
            if entry.get("blocking") is False:
                advisory = _advisory_kinds(register)
                if isinstance(kind, str) and kind not in advisory:
                    faults.append(f"entry {entry.get('id', i)}: asserts {kind!r} against a pinned object "
                                  "identifier but sets blocking false; only the kinds named in "
                                  "semantics.advisory_kinds (" + ", ".join(sorted(advisory)) +
                                  ") may be advisory, because a dead citation cannot be reclassified "
                                  "as owner-controlled state by editing this file")
    return faults


def census_gaps(register: dict, sources: dict[str, str]) -> list[str]:
    """Reasons this run has measured nothing, and therefore may not report success.

    Phase 1's second limb is what keeps a green run meaningful: every object id and every
    `path:line` anchor the swept documents print must be carried by an entry. That limb only bites
    when there is something to compare on both sides. Empty `documents`, empty `entries`, or a
    document set that yields no citation tokens at all leaves the cross-check comparing two empty
    sets, which is vacuously satisfied -- and `main` would then print PASSED and exit 0. This
    function turns that state into a verdict of "not measured" instead of "clean".
    """
    gaps: list[str] = []
    entries = register.get("entries") or []
    if not entries:
        gaps.append("the register carries 0 entries, so no citation was resolved in this run")
    if not any(e.get("blocking", True) for e in entries if isinstance(e, dict)):
        gaps.append("no entry in the register is blocking, so phase 2 cannot fail this run whatever "
                    "it resolves -- every citation has been marked advisory")
    swept = sum(len(ids) + len(anchors) + len(pairs)
                for ids, anchors, pairs in (citation_tokens(text) for text in sources.values()))
    if sources and not swept:
        gaps.append(f"none of the {len(sources)} swept document(s) yielded a single object id, path "
                    "anchor or line anchor, so the extractor matched nothing and a green phase 1 would "
                    "be vacuous rather than clean")
    return gaps


# --------------------------------------------------------------------------------------
# Phase 1: register <-> prose consistency
# --------------------------------------------------------------------------------------

def citation_tokens(text: str) -> tuple[set[str], set[str], set[tuple[str, str]]]:
    """Every 40-hex id, every line anchor and every (path, anchor) pair the document publishes."""
    ids = set(RE_HEX40.findall(text))
    anchors: set[str] = set()
    pairs: set[tuple[str, str]] = set()
    for m in RE_PATH_ANCHOR.finditer(text):
        if m.group("lines"):
            anchors.add(m.group("lines"))
            pairs.add((m.group("path"), m.group("lines")))
    for m in RE_BARE_ANCHOR.finditer(text):
        anchors.add(m.group("lines"))
    return ids, anchors, pairs


def occurrences(text: str, needle: str) -> list[int]:
    return [m.start() for m in re.finditer(re.escape(needle), text)]


def cluster_offsets(text: str, needles: list[str]) -> list[list[int]]:
    """Positions of candidate clusters where every needle appears inside one window.

    A path and a revision are "published together" when all of the entry's tokens fall inside a
    single window of prose. Checking the minimum span rather than the first occurrence of each
    token is what stops an entry from pairing a real path with an unrelated real revision.
    """
    positions = [occurrences(text, n) for n in needles]
    if any(not p for p in positions):
        return []
    seeds = positions[0]
    clusters: list[list[int]] = []
    for seed in seeds:
        span = [seed]
        for others in positions[1:]:
            near = [o for o in others if abs(o - seed) <= CO_OCCURRENCE_WINDOW]
            if not near:
                break
            span.extend(near)
        if len(span) >= len(positions):
            clusters.append(sorted(span))
    return clusters


def anchor_printed(window: str, spec: str) -> bool:
    """Is the line anchor `:spec` printed, without matching a longer anchor that starts alike?

    `:19` must not be satisfied by `:19-20`, and `:1` must not be satisfied by `:13`.
    """
    return re.search(rf"(?<![\d]):{re.escape(spec)}(?!-?\d)(?!\d)", window) is not None


def line_window(text: str, span: list[int]) -> str:
    """The physical lines covering a citation cluster.

    These documents are one Markdown table row or one bullet per line, so a row is the natural
    unit in which a path, its revision, its anchors and its quotations are published together.
    Using the line rather than a fixed character radius is what makes the pairing rule bind a
    citation to the passage that carries it instead of to whatever fell 1200 characters away.
    """
    lo = text.rfind("\n", 0, span[0]) + 1
    hi = text.find("\n", span[-1])
    return text[lo:len(text) if hi < 0 else hi]


def consistency(register: dict, sources: dict[str, str]) -> list[str]:
    """Errors where the register and the documents disagree in either direction."""
    errors: list[str] = []
    ids_seen: set[str] = set()
    entries = register["entries"]

    for entry in entries:
        for field in ("id", "repo", "asserts"):
            if not entry.get(field):
                errors.append(f"entry {entry.get('id', '?')}: missing required field {field}")
        # Reported above, then skipped: `entry["asserts"]` and `entry["id"]` below would raise
        # KeyError here, turning a reportable register defect into a traceback that exits 1 and
        # reads as "a citation is dead" instead of naming the entry that is malformed.
        if not entry.get("id") or not entry.get("asserts"):
            continue
        if entry["asserts"] not in ASSERTIONS:
            errors.append(f"entry {entry['id']}: unknown asserts {entry['asserts']!r}")
        if entry["id"] in ids_seen:
            errors.append(f"duplicate entry id {entry['id']}")
        ids_seen.add(entry["id"])
        source = entry.get("source", "SECURITY.md")
        text = sources.get(source)
        if text is None:
            errors.append(f"entry {entry['id']}: source {source!r} is not a checked security document")
            continue

        # Tokens the entry asserts must be printed together in that document.
        needles = [x for x in (entry.get("revision"), entry.get("blob"), entry.get("commit"),
                               entry.get("path")) if x]
        if needles:
            clusters = cluster_offsets(text, needles)
            if not clusters:
                errors.append(
                    f"entry {entry['id']}: the register pairs "
                    + " + ".join(repr(n) for n in needles)
                    + f", but those tokens never appear within {CO_OCCURRENCE_WINDOW} characters of "
                      "each other in " + source + "; the register asserts a citation the prose does not publish")
                continue
            # A long table row can carry the same citation shape more than once. Score every
            # candidate passage and hold the entry to the passage that fits it best, so a second
            # occurrence of a revision cannot make a real citation look invented.
            scored = []
            for span in clusters:
                window = line_window(text, span)
                problems = []
                # Bound to any entry that names a path, not only to entries that also name a
                # revision. `local-file` entries cite this repository's own files and carry no
                # revision, so gating on a revision left their anchors and quotations unchecked in
                # phase 1: a register entry could attribute a quotation to a line the documents
                # never print beside that path and still report "no register entry asserts a
                # pairing or a quotation the prose does not print".
                if entry.get("path"):
                    for a in entry.get("anchors", []):
                        if not anchor_printed(window, a):
                            problems.append(
                                f"anchor :{a} is not printed beside this citation in {source}")
                    for q in entry.get("quotes", []):
                        literal = q["text"]
                        if norm(literal) not in norm(window):
                            problems.append(
                                f"the quoted literal {literal[:48]!r} is not printed in the passage of "
                                f"{source} that carries this citation; the register would be inventing "
                                "a quotation")
                        elif not anchor_printed(window, q["anchor"]):
                            problems.append(
                                f"the quotation {literal[:40]!r} is attributed to line {q['anchor']} "
                                f"but no `:{q['anchor']}` anchor is printed beside it in {source}")
                    for f in entry.get("forbidden", []):
                        if norm(f) not in norm(window):
                            problems.append(
                                f"the register asserts {f!r} is absent from the cited file, but "
                                f"{source} never quotes that wording here, so the retraction being "
                                "verified is not the one the document publishes")
                if entry.get("size") is not None and str(entry["size"]) not in window:
                    problems.append(f"byte size {entry['size']} is not printed beside the citation")
                scored.append((len(problems), window, problems))
            nbad, _window, problems = min(scored, key=lambda x: x[0])
            for problem in problems:
                errors.append(f"entry {entry['id']}: {problem}")

    # The other direction: nothing in the documents may escape the register.
    for source, text in sources.items():
        reg_ids: set[str] = set()
        reg_pairs: set[tuple[str, str]] = set()
        reg_anchors: set[str] = set()
        for e in entries:
            if e.get("source", "SECURITY.md") != source:
                continue
            for field in ("revision", "blob", "commit"):
                if e.get(field):
                    reg_ids.add(e[field])
            for a in e.get("anchors", []):
                reg_anchors.add(a)
                if e.get("path"):
                    reg_pairs.add((e["path"], a))
        doc_ids, doc_anchors, doc_pairs = citation_tokens(text)
        for missing in sorted(doc_ids - reg_ids):
            errors.append(f"{source} ({printed_at(text, missing)}): 40-hex object id {missing} is cited "
                          "in the document but carried by no register entry, so it would never be resolved")
        for path, anchor in sorted(doc_pairs - reg_pairs):
            errors.append(f"{source} ({printed_at(text, '`' + path + ':' + anchor)}): citation "
                          f"`{path}:{anchor}` is published in the document but carried by no register entry")
        for anchor in sorted(doc_anchors - reg_anchors):
            # A bare `:N` continues the nearest preceding path; the register must carry it under
            # whichever file the prose is anchoring, so an unlisted bare anchor is still a gap.
            if anchor not in reg_anchors and not any(a == anchor for _p, a in reg_pairs):
                errors.append(f"{source} ({printed_at(text, '`:' + anchor)}): line anchor `:{anchor}` is "
                              "published in the document but carried by no register entry")
    return errors


# --------------------------------------------------------------------------------------
# Phase 2: resolution
# --------------------------------------------------------------------------------------

class Verdict:
    def __init__(self, entry: dict, status: str, detail: str) -> None:
        self.entry = entry
        self.status = status  # PASS | DEAD | MISMATCH | ADVISORY | SKIP
        self.detail = detail

    @property
    def blocking(self) -> bool:
        return self.status in ("DEAD", "MISMATCH") and self.entry.get("blocking", True)

    def as_dict(self) -> dict:
        e = self.entry
        return {"id": e["id"], "status": self.status, "blocking": bool(e.get("blocking", True)),
                "repo": e.get("repo"), "path": e.get("path"), "revision": e.get("revision"),
                "asserts": e.get("asserts"), "detail": self.detail}


def api_record(data: dict | None, what: str) -> dict:
    """Assert the payload is the JSON object the resolver indexes.

    The contents endpoint answers with a *list* for a directory path and for some symlink forms.
    Every resolver below then does `data.get("type")` or `data["sha"]`, which raises
    AttributeError/TypeError straight out of `main`'s resolve loop -- the run dies with a traceback
    and prints no verdict for any later entry. A response whose shape the check does not understand
    is inconclusive, which is what exit 2 is for; it is never a pass.
    """
    if not isinstance(data, dict):
        raise Inconclusive(f"the API returned {type(data).__name__} where a {what} object was expected; "
                           "the response shape is not understood, so no verdict was reached")
    return data


def resolve_blob_text(api: GitHub, entry: dict) -> tuple[str | None, str]:
    """The text of the cited blob, plus a short reason when it cannot be fetched."""
    repo, path, ref = entry["repo"], entry["path"], entry["revision"]
    data = api.get(f"/repos/{ORG}/{repo}/contents/{urllib.parse.quote(path)}?ref={urllib.parse.quote(ref)}")
    if data is None:
        return None, f"{repo}/{path} does not resolve at {ref}"
    if isinstance(data, list):
        return None, (f"{repo}/{path} at {ref} is a directory (the contents API returned {len(data)} "
                      "entries), not the file this citation names")
    data = api_record(data, "contents")
    if data.get("type") != "file":
        return None, f"{repo}/{path} at {ref} is a {data.get('type')}, not a file"
    if entry.get("size") is not None and data.get("size") != entry["size"]:
        return None, f"size mismatch: document publishes {entry['size']} bytes, API reports {data.get('size')}"
    if not data.get("content"):
        return None, f"blob is {data.get('size')} bytes, above the inline-content limit; no anchor evidence"
    return base64.b64decode(data["content"]).decode("utf-8", "replace"), ""


def resolve(entry: dict, api: GitHub, root: Path) -> Verdict:
    kind = entry["asserts"]

    if kind == "local-file":
        path = root / entry["path"]
        if not path.is_file():
            return Verdict(entry, "DEAD", f"{entry['path']} is not present in this repository at the "
                                          "revision under validation")
        text = path.read_text(encoding="utf-8", errors="replace")
        return anchor_verdict(entry, text, f"local {entry['path']}")

    if kind == "file-at-branch":
        data = api.get(f"/repos/{ORG}/{entry['repo']}/contents/"
                       f"{urllib.parse.quote(entry['path'])}?ref={urllib.parse.quote(entry['revision'])}")
        if data is None:
            return Verdict(entry, "ADVISORY", f"{entry['repo']}/{entry['path']} does not resolve on branch "
                                              f"{entry['revision']} (branch names are not pinned; reported, not gating)")
        data = api_record(data, "contents")
        return Verdict(entry, "PASS", f"resolves on {entry['revision']} at blob {str(data.get('sha'))[:12]} "
                                      f"({data.get('size')} bytes)")

    if kind == "platform-route":
        data = api.get(f"/repos/{ORG}/{entry['repo']}/private-vulnerability-reporting")
        enabled = isinstance(data, dict) and bool(data.get("enabled"))
        if data is not None and not isinstance(data, dict):
            raise Inconclusive(f"the private-vulnerability-reporting endpoint for {entry['repo']} returned "
                               f"{type(data).__name__}, not an object; enablement was not established")
        return Verdict(entry, "PASS" if enabled else "ADVISORY",
                       "private vulnerability reporting enabled" if enabled else
                       "private vulnerability reporting is DISABLED -- the route this document publishes "
                       "does not deliver; reported, not gating, because it is an owner setting")

    if kind in ("file-at-revision", "removed-at-commit"):
        if kind == "removed-at-commit":
            commit = api.get(f"/repos/{ORG}/{entry['repo']}/commits/{entry['revision']}")
            if commit is None:
                return Verdict(entry, "DEAD", f"commit {entry['revision']} does not exist in {entry['repo']}")
            commit = api_record(commit, "commit")
            files = commit.get("files") or []
            if not isinstance(files, list):
                raise Inconclusive(f"{entry['repo']}@{str(entry['revision'])[:12]} returned "
                                   f"{type(files).__name__} for its file list, not a list")
            status = {f.get("filename"): f.get("status") for f in files if isinstance(f, dict)}
            if entry["path"] in status:
                if status[entry["path"]] != "removed":
                    return Verdict(entry, "MISMATCH", f"{entry['repo']}@{entry['revision'][:12]} records "
                                                      f"{entry['path']} as {status[entry['path']]!r}, not removed")
                return Verdict(entry, "PASS", f"{entry['repo']}@{entry['revision'][:12]} records {entry['path']} removed")
            if len(files) < 300:
                return Verdict(entry, "DEAD", f"{entry['path']} appears in no file record of "
                                              f"{entry['repo']}@{entry['revision'][:12]}; the deletion the "
                                              "document attributes to this commit is not recorded by it")
            # Truncated file list: fall back to resolving the path at the commit and at its parent.
            parent = (commit.get("parents") or [{}])[0].get("sha")
            here = api.get(f"/repos/{ORG}/{entry['repo']}/contents/{urllib.parse.quote(entry['path'])}"
                           f"?ref={entry['revision']}")
            there = api.get(f"/repos/{ORG}/{entry['repo']}/contents/{urllib.parse.quote(entry['path'])}"
                            f"?ref={parent}") if parent else None
            if here is None and there is not None:
                return Verdict(entry, "PASS", f"file list truncated at 300 entries; path absent at "
                                              f"{entry['revision'][:12]} and present at its parent, which "
                                              "confirms the removal")
            return Verdict(entry, "DEAD", f"cannot confirm {entry['path']} was removed by "
                                          f"{entry['repo']}@{entry['revision'][:12]}")

        text, reason = resolve_blob_text(api, entry)
        if text is None:
            return Verdict(entry, "DEAD", reason)
        v = anchor_verdict(entry, text, "remote blob")
        if v.status != "PASS":
            return v
        if entry.get("blob"):
            digest = digest_of(text.encode("utf-8"))
            if digest != entry["blob"]:
                return Verdict(entry, "MISMATCH", f"document publishes blob {entry['blob'][:12]} for "
                                                  f"{entry['repo']}/{entry['path']} at "
                                                  f"{entry['revision'][:12]}, the resolved bytes hash to "
                                                  f"{digest[:12]}")
        return Verdict(entry, "PASS", v.detail)

    if kind == "blob-object":
        data = api.get(f"/repos/{ORG}/{entry['repo']}/git/blobs/{entry['blob']}")
        if data is None:
            return Verdict(entry, "DEAD", f"blob {entry['blob']} does not exist in {entry['repo']}; the "
                                          "document publishes a content digest that is not in that repository")
        data = api_record(data, "blob")
        if entry.get("size") is not None and data.get("size") != entry["size"]:
            return Verdict(entry, "MISMATCH", f"document publishes {entry['size']} bytes for blob "
                                              f"{entry['blob'][:12]}, API reports {data.get('size')}")
        return Verdict(entry, "PASS", f"blob {entry['blob'][:12]} exists in {entry['repo']} "
                                      f"({data.get('size')} bytes)")

    if kind == "commit-object":
        target = entry.get("commit") or entry.get("revision")
        if not target:
            return Verdict(entry, "DEAD", "commit-object entry names neither a commit nor a revision")
        data = api.get(f"/repos/{ORG}/{entry['repo']}/commits/{target}")
        if data is None:
            return Verdict(entry, "DEAD", f"commit {target} does not exist "
                                          f"in {entry['repo']}")
        # A commit message can legitimately be empty -- GitHub does not forbid it -- and
        # `.splitlines()[0]` on "" raises IndexError, killing the whole run partway through phase 2
        # with a traceback and no verdict for any later entry. The subject is decoration on a PASS.
        message = (api_record(data, "commit").get("commit") or {}).get("message") or ""
        subject = (message.splitlines() or ["(no message)"])[0][:72]
        return Verdict(entry, "PASS", f"commit resolves in {entry['repo']}: {subject}")

    return Verdict(entry, "DEAD", f"no resolver for assertion {kind!r}")


def digest_of(data: bytes) -> str:
    """Git's blob object id for these bytes -- the value the contents API publishes as `sha`."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()  # noqa: S324 - object id, not a hash of secrets


def anchor_verdict(entry: dict, text: str, label: str) -> Verdict:
    """Anchors inside the line count, quoted wording on them, and forbidden wording absent."""
    lines = text.splitlines()
    where = f"{entry.get('path')} at {str(entry.get('revision'))[:12]}"
    for spec in entry.get("anchors", []):
        start, end = parse_anchor(spec)
        if end > len(lines):
            return Verdict(entry, "DEAD", f"{label} {where} has {len(lines)} lines, so the cited "
                                          f"anchor :{spec} points past its end")
    paras = paragraphs(lines)
    for q in entry.get("quotes", []):
        start, end = parse_anchor(q["anchor"])
        needle = norm(q["text"])
        hit = any(needle in body and not (body_end < start or body_start > end)
                  for body, body_start, body_end in paras)
        if not hit:
            return Verdict(entry, "DEAD", f"the wording {q['text'][:56]!r} is not on line(s) "
                                          f"{q['anchor']} of {where}; the document attributes wording "
                                          "the file does not carry at that revision")
    for bad in entry.get("forbidden", []):
        folded = norm(bad)
        at = [i for i, line in enumerate(lines, 1) if folded in norm(line)]
        if at:
            return Verdict(entry, "DEAD", f"the document states {bad!r} is absent from {where}, but it "
                                          f"occurs on line(s) {at[:6]}; the row's retraction no longer holds")
    checked = len(entry.get("quotes", [])) + len(entry.get("forbidden", []))
    return Verdict(entry, "PASS", f"{label} resolves; anchors {','.join(entry.get('anchors', [])) or '-'} "
                                  f"within {len(lines)} lines, {checked} wording assertion(s) held")


# --------------------------------------------------------------------------------------
# Tip drift: the decay class the documents keep recording
# --------------------------------------------------------------------------------------

def tip_drift(entries: list[dict], api: GitHub) -> list[str]:
    """Compare every revision the documents label as a branch tip against the live head.

    Reported, never gating: the house rule in these files is to keep a superseded digest as a
    dated sibling rather than to hold a label correct, and the products move their own main
    branches hourly. What matters is that the drift becomes visible instead of silent.
    """
    notes: list[str] = []
    heads: dict[str, str] = {}
    for e in entries:
        if e.get("revision_kind") != "tip" or not e.get("revision"):
            continue
        repo = e["repo"]
        if repo not in heads:
            try:
                heads[repo] = api.head_sha(repo) or "?"
            except Inconclusive:
                heads[repo] = "?"
        live = heads[repo]
        if live != "?" and live != e["revision"]:
            notes.append(f"{repo}: cited as the tip at {e['revision'][:12]}, live main is {live[:12]}"
                         f" (register id {e['id']})")
    return notes


# --------------------------------------------------------------------------------------
# Self-test: prove the gate can fail, without a network or a mutated document
# --------------------------------------------------------------------------------------

class FakeAPI(GitHub):
    """Serves the fixtures below; no request ever leaves the process.

    Covers every assertion kind the register can declare, so each resolver branch -- including the
    ones a malformed or unexpected platform response reaches -- is reachable without a network.
    """

    def __init__(self, blobs: dict[tuple[str, str, str], str], *,
                 dirs: set[tuple[str, str, str]] | None = None,
                 commits: dict[str, dict] | None = None,
                 blobs_meta: dict[str, dict | list | None] | None = None) -> None:
        super().__init__(offline=True)
        self.blobs = blobs
        self.dirs = dirs or set()
        self.commits = commits or {}
        self.blobs_meta = blobs_meta or {}
        self.token = ""

    def get(self, path: str) -> dict | None:
        m = re.match(r"/repos/zarc-labs/([^/]+)/contents/(.+)\?ref=(.+)$", path)
        if m:
            repo, p, ref = m.group(1), urllib.parse.unquote(m.group(2)), m.group(3)
            if (repo, p, ref) in self.dirs:
                # What the contents API really returns for a directory path: a list, not an object.
                return [{"name": "a-file"}]
            text = self.blobs.get((repo, p, ref))
            if text is None:
                return None
            data = text.encode("utf-8")
            return {"type": "file", "size": len(data), "sha": digest_of(data),
                    "content": base64.b64encode(data).decode("ascii")}
        m = re.match(r"/repos/zarc-labs/([^/]+)/commits/([0-9a-f]{40})$", path)
        if m:
            if m.group(2) in self.commits:
                return self.commits[m.group(2)]
            if m.group(2).startswith("dead"):
                return None
            return {"sha": m.group(2), "commit": {"message": "fixture commit"},
                    "parents": [{"sha": "0" * 40}], "files": []}
        m = re.match(r"/repos/zarc-labs/([^/]+)/git/blobs/([0-9a-f]{40})$", path)
        if m:
            if m.group(2) in self.blobs_meta:
                return self.blobs_meta[m.group(2)]
            return None if m.group(2).startswith("dead") else {"size": 12}
        return {"enabled": True}


FIXTURE = "\n".join(f"line {i} of the fixture document" for i in range(1, 12))


def self_test() -> int:
    """Run the resolvers over a fixture where each failure mode is planted on purpose."""
    revision = "a" * 40
    blobs = {("FAKE", "SECURITY.md", revision): FIXTURE}
    api = FakeAPI(blobs)
    base = {"id": "t", "source": "SECURITY.md", "repo": "FAKE", "asserts": "file-at-revision",
            "path": "SECURITY.md", "revision": revision, "anchors": ["3"], "quotes": [],
            "blocking": True}

    cases: list[tuple[str, dict, str, str]] = [
        ("live path at pinned revision passes", {**base}, "PASS", ""),
        ("path missing at the cited revision is DEAD", {**base, "revision": "b" * 40}, "DEAD",
         "does not resolve"),
        ("anchor past end of file is DEAD", {**base, "anchors": ["999"]}, "DEAD", "points past its end"),
        ("quoted wording the file lacks is DEAD",
         {**base, "anchors": [], "quotes": [{"anchor": "3", "text": "if available, contact the team"}]},
         "DEAD", "is not on line"),
        ("quoted wording the file carries passes",
         {**base, "anchors": [], "quotes": [{"anchor": "3", "text": "line 3 of the fixture document"}]},
         "PASS", ""),
        ("hard-wrapped quoted wording still matches its paragraph",
         {**base, "anchors": [], "quotes": [{"anchor": "2", "text": "line 2 of the fixture"}]},
         "PASS", ""),
        ("a forbidden literal that really is absent passes",
         {**base, "anchors": [], "forbidden": ["if available"]}, "PASS", ""),
        ("wording the document says is absent is DEAD when it is present",
         {**base, "anchors": [], "forbidden": ["line 4 of the fixture"]}, "DEAD", "occurs on line"),
        ("digest mismatch is MISMATCH",
         {**base, "blob": "c" * 40, "anchors": []}, "MISMATCH", "hash to"),
        ("published byte size mismatch is DEAD", {**base, "size": 7, "anchors": []}, "DEAD", "size mismatch"),
    ]
    failures = 0
    for label, entry, want, want_detail in cases:
        v = resolve(entry, api, REPO_ROOT)
        ok = v.status == want and (want_detail in v.detail or not want_detail)
        print(f"  [{'ok' if ok else 'FAIL'}] {label}: expected {want}, got {v.status} -- {v.detail[:90]}")
        failures += 0 if ok else 1

    # `local-file` is resolved against the checkout being validated, so the fixture points the
    # resolver at this script's own directory: that path exists whether the self-test runs in the
    # repository or in a scratch copy, and asserting REPO_ROOT would make the case depend on layout.
    here = Path(__file__).resolve().parent
    own_name = Path(__file__).resolve().name
    # Every assertion kind in ASSERTIONS must have at least one negative case, and every resolver
    # branch that indexes a platform response must survive a response shape the API really returns.
    # Before this block the fixture transport served only `file-at-revision`, so a regression in the
    # other six resolvers -- or an IndexError that killed the run halfway through phase 2 -- was
    # invisible to the gate that is supposed to prove the gate can fail.
    removed_rev = "1" * 40
    present_rev = "2" * 40
    empty_msg_rev = "3" * 40
    bad_files_rev = "4" * 40
    live_commit = "5" * 40
    api2 = FakeAPI(
        blobs,
        dirs={("FAKE", "docs", revision)},
        commits={
            removed_rev: {"sha": removed_rev, "commit": {"message": "delete a draft"},
                          "parents": [{"sha": "0" * 40}],
                          "files": [{"filename": "docs/draft.md", "status": "removed"}]},
            present_rev: {"sha": present_rev, "commit": {"message": "edit a draft"},
                          "parents": [{"sha": "0" * 40}],
                          "files": [{"filename": "docs/draft.md", "status": "modified"}]},
            empty_msg_rev: {"sha": empty_msg_rev, "commit": {"message": ""},
                            "parents": [], "files": []},
            bad_files_rev: {"sha": bad_files_rev, "commit": {"message": "odd"}, "files": "not-a-list"},
            live_commit: {"sha": live_commit, "commit": {"message": "a real subject"},
                          "parents": [], "files": []},
        },
        blobs_meta={"9" * 40: [{"not": "an object"}]},
    )
    shape_cases: list[tuple[str, dict, str, str]] = [
        # local-file: the kind nine of the register's entries use.
        ("local-file present in the checkout passes",
         {"id": "t", "repo": ".github", "asserts": "local-file", "path": own_name,
          "anchors": [], "quotes": [], "blocking": True}, "PASS", "local "),
        ("local-file path absent from the checkout is DEAD",
         {"id": "t", "repo": ".github", "asserts": "local-file", "path": "NO-SUCH-FILE-9c3f1a.py",
          "anchors": [], "quotes": [], "blocking": True}, "DEAD", "is not present"),
        # file-at-branch: advisory by design, but it must still notice a missing file.
        ("file-at-branch resolving passes",
         {"id": "t", "repo": "FAKE", "asserts": "file-at-branch", "path": "SECURITY.md",
          "revision": revision, "blocking": False}, "PASS", "resolves on"),
        ("file-at-branch that does not resolve is ADVISORY, never PASS",
         {"id": "t", "repo": "FAKE", "asserts": "file-at-branch", "path": "GONE.md",
          "revision": "main", "blocking": False}, "ADVISORY", "does not resolve on branch"),
        # blob-object.
        ("blob-object digest that exists passes",
         {"id": "t", "repo": "FAKE", "asserts": "blob-object", "blob": "a" * 40,
          "size": 12, "blocking": True}, "PASS", "exists in"),
        ("blob-object digest absent from the repo is DEAD",
         {"id": "t", "repo": "FAKE", "asserts": "blob-object", "blob": "dead" + "a" * 36,
          "blocking": True}, "DEAD", "does not exist"),
        ("blob-object size disagreeing with the published size is MISMATCH",
         {"id": "t", "repo": "FAKE", "asserts": "blob-object", "blob": "a" * 40,
          "size": 999, "blocking": True}, "MISMATCH", "API reports"),
        # commit-object, including an empty commit message -- which used to raise IndexError.
        ("commit-object resolving passes",
         {"id": "t", "repo": "FAKE", "asserts": "commit-object", "commit": live_commit,
          "blocking": True}, "PASS", "a real subject"),
        ("commit-object with an empty message still passes instead of crashing",
         {"id": "t", "repo": "FAKE", "asserts": "commit-object", "commit": empty_msg_rev,
          "blocking": True}, "PASS", "(no message)"),
        ("commit-object id absent from the repo is DEAD",
         {"id": "t", "repo": "FAKE", "asserts": "commit-object", "commit": "dead" + "b" * 36,
          "blocking": True}, "DEAD", "does not exist"),
        # removed-at-commit: the retraction limb.
        ("removed-at-commit that really removed the path passes",
         {"id": "t", "repo": "FAKE", "asserts": "removed-at-commit", "path": "docs/draft.md",
          "revision": removed_rev, "blocking": True}, "PASS", "records docs/draft.md removed"),
        ("removed-at-commit that only modified the path is MISMATCH",
         {"id": "t", "repo": "FAKE", "asserts": "removed-at-commit", "path": "docs/draft.md",
          "revision": present_rev, "blocking": True}, "MISMATCH", "not removed"),
        ("removed-at-commit whose commit records no such file is DEAD",
         {"id": "t", "repo": "FAKE", "asserts": "removed-at-commit", "path": "docs/never.md",
          "revision": removed_rev, "blocking": True}, "DEAD", "appears in no file record"),
        # platform-route: the setting the documents route reporters through.
        ("platform-route with reporting enabled passes",
         {"id": "t", "repo": "FAKE", "asserts": "platform-route", "blocking": False},
         "PASS", "enabled"),
        # Responses whose shape the resolvers do not understand must not raise an unrelated error.
        ("a directory where a file is cited is DEAD, not an AttributeError",
         {**base, "path": "docs"}, "DEAD", "is a directory"),
    ]
    for label, entry, want, want_detail in shape_cases:
        try:
            v = resolve(entry, api2, here)
            ok = v.status == want and (want_detail in v.detail or not want_detail)
            print(f"  [{'ok' if ok else 'FAIL'}] {label}: expected {want}, got {v.status}"
                  f" -- {v.detail[:80]}")
        except Exception as exc:  # noqa: BLE001 - a crash is precisely what these cases rule out
            ok = False
            print(f"  [FAIL] {label}: raised {type(exc).__name__}: {exc}")
        failures += 0 if ok else 1

    # A platform response of an unrecognised shape must reach the driver as inconclusive (exit 2),
    # not as a verdict: treating a body the resolver cannot read as "absent" would call a live
    # citation dead, and treating it as present would certify one it never looked at.
    inconclusive_cases = [
        ("commit whose file list is not a list",
         {"id": "t", "repo": "FAKE", "asserts": "removed-at-commit", "path": "docs/draft.md",
          "revision": bad_files_rev, "blocking": True}),
        ("blob endpoint returning a list instead of an object",
         {"id": "t", "repo": "FAKE", "asserts": "blob-object", "blob": "9" * 40, "blocking": True}),
    ]
    for label, entry in inconclusive_cases:
        try:
            v = resolve(entry, api2, here)
            print(f"  [FAIL] {label}: returned {v.status} instead of raising Inconclusive")
            failures += 1
        except Inconclusive as exc:
            print(f"  [ok] {label}: inconclusive -- {str(exc)[:80]}")

    # Phase 1 must reject a register that has drifted from the prose in either direction.
    doc = ("Row cites `SECURITY.md:3` at `" + revision + "` and blob `" + "d" * 40
           + "`/3262 for **FAKE**, plus an extra anchor `:9` and the id " + "e" * 40 + ".")
    good = [{"id": "a", "source": "SECURITY.md", "repo": "FAKE", "asserts": "file-at-revision",
             "path": "SECURITY.md", "revision": revision, "anchors": ["3", "9"], "quotes": [],
             "blocking": True},
            {"id": "b", "source": "SECURITY.md", "repo": "FAKE", "asserts": "blob-object",
             "path": None, "revision": None, "blob": "d" * 40, "size": 3262, "anchors": [],
             "quotes": [], "blocking": True},
            {"id": "c", "source": "SECURITY.md", "repo": "FAKE", "asserts": "commit-object",
             "path": None, "revision": None, "commit": "e" * 40, "anchors": [], "quotes": [],
             "blocking": True}]
    probes = [
        ("register matching the prose passes", good, 0),
        ("citation in prose with no register entry fails", good[:1], 1),
        ("register pairing a path with an unrelated revision fails",
         [{**good[0], "revision": "f" * 40}] + good[1:], 1),
        ("register asserting a quotation the prose never prints fails",
         [{**good[0], "quotes": [{"anchor": "3", "text": "a quotation nobody wrote"}]}] + good[1:], 1),
    ]
    for label, entries, want_nonzero in probes:
        errs = consistency({"entries": entries}, {"SECURITY.md": doc})
        ok = bool(errs) == bool(want_nonzero)
        print(f"  [{'ok' if ok else 'FAIL'}] {label}: {len(errs)} consistency error(s)"
              + (f" -- {errs[0][:90]}" if errs else ""))
        failures += 0 if ok else 1

    # A `local-file` entry names a path and no revision -- which is nine of the register's entries,
    # including every one that cites this repository's own files. The prose limb used to be gated on
    # a revision being present, so such an entry could attribute a quotation to a line the documents
    # never print beside that path, or claim an anchor nobody published, and phase 1 still reported
    # "no register entry asserts a pairing or a quotation the prose does not print" and exited 0.
    local_doc = ("The org template at `ISSUE_TEMPLATE/org-profile.md` is cited at `:3` for "
                 "`private vulnerability reporting`, and `SECURITY.md` is cited at `:3`.")
    local_ok = {"id": "loc", "source": "SECURITY.md", "repo": ".github", "asserts": "local-file",
                "path": "SECURITY.md", "revision": None, "anchors": ["3"], "quotes": [],
                "blocking": True}
    local_cases = [
        ("local-file entry with an anchor the prose prints passes",
         [local_ok], "SECURITY.md", 0),
        ("local-file entry inventing a quotation the prose never prints fails",
         [{**local_ok, "quotes": [{"anchor": "3", "text": "a quotation nobody wrote"}]}],
         "SECURITY.md", 1),
        ("local-file entry inventing an anchor the prose never prints fails",
         [{**local_ok, "anchors": ["77"], "quotes": []}], "SECURITY.md", 1),
    ]
    for label, entries, key, want_nonzero in local_cases:
        errs = consistency({"entries": entries}, {key: local_doc})
        ok = bool(errs) == bool(want_nonzero)
        print(f"  [{'ok' if ok else 'FAIL'}] {label}: {len(errs)} consistency error(s)"
              + (f" -- {errs[0][:90]}" if errs else ""))
        failures += 0 if ok else 1

    # An entry naming no `asserts` used to raise KeyError from inside the loop that had just appended
    # the error reporting exactly that, so the run died with a traceback instead of printing the
    # finding. The named defect must be reported, and reported without an exception.
    for missing in ("asserts", "id"):
        partial = {"repo": "FAKE", "path": "SECURITY.md", "anchors": ["3"], "quotes": []}
        if missing != "asserts":
            partial["asserts"] = "local-file"
        try:
            errs = consistency({"entries": [partial]}, {"SECURITY.md": local_doc})
            ok = any(f"missing required field {missing}" in e for e in errs)
            print(f"  [{'ok' if ok else 'FAIL'}] entry missing {missing!r} is reported, not raised:"
                  f" {len(errs)} consistency error(s) -- {errs[0][:80] if errs else '(silent)'}")
        except Exception as exc:  # noqa: BLE001 - the point of the case is that this never happens
            ok = False
            print(f"  [FAIL] entry missing {missing!r} raised {type(exc).__name__}: {exc}")
        failures += 0 if ok else 1

    # Census integrity: an empty sweep must read as "not measured", never as "clean". These are the
    # inputs that historically reached the PASSED branch -- a gutted register cross-checked against
    # a gutted document set satisfies both limbs of rule 2 vacuously, because there is nothing on
    # either side to disagree. Every case here asserts a non-empty fault list.
    valid = {"documents": ["SECURITY.md"], "entries": [dict(good[0])]}
    census_cases: list[tuple[str, dict, dict[str, str], str]] = [
        ("a register with no entries is a measurement failure",
         {"documents": ["SECURITY.md"], "entries": []}, {"SECURITY.md": doc},
         "carries 0 entries"),
        ("a register sweeping no documents is a measurement failure",
         {"documents": [], "entries": [dict(good[0])]}, {},
         "non-empty list of paths to sweep"),
        ("the emptied-in-both-directions register is a measurement failure",
         {"documents": [], "entries": []}, {},
         "0 entries"),
        ("swept documents the extractor matches nothing in is a measurement failure",
         {"documents": ["SECURITY.md"], "entries": [dict(good[0])]},
         {"SECURITY.md": "Prose with no backticked paths, no anchors and no object ids."},
         "yielded a single object id"),
        ("no blocking entry left means phase 2 cannot fail",
         {"documents": ["SECURITY.md"],
          "entries": [{**good[0], "asserts": "file-at-branch", "blocking": False},
                      {**good[1], "asserts": "file-at-branch", "blocking": False},
                      {**good[2], "asserts": "platform-route", "blocking": False}]},
         {"SECURITY.md": doc},
         "no entry in the register is blocking"),
        ("a well-formed non-empty census has no integrity fault", valid, {"SECURITY.md": doc}, ""),
    ]
    for label, reg, srcs, want_needle in census_cases:
        faults = validate_register(reg) + census_gaps(reg, srcs)
        # Assert the named fault, not merely that some fault fired: several guards overlap on a gutted
        # register, so a non-empty check alone would keep passing with any one guard deleted.
        ok = (any(want_needle in f for f in faults) if want_needle else not faults)
        print(f"  [{'ok' if ok else 'FAIL'}] {label}: {len(faults)} integrity fault(s)"
              + (f" -- {faults[0][:88]}" if faults else ""))
        failures += 0 if ok else 1

    # A register that parses as JSON but is structurally wrong must reach exit 2 as malformed rather
    # than raising KeyError/TypeError out of main(), which would exit 1 and read as a dead citation.
    shape_cases = [
        ("entries key absent", {"documents": ["SECURITY.md"]}, "has no 'entries' key"),
        ("entries null", {"documents": ["SECURITY.md"], "entries": None}, "must be a list"),
        ("entries not a list", {"documents": ["SECURITY.md"], "entries": {"id": "a"}}, "must be a list"),
        ("entry not an object", {"documents": ["SECURITY.md"], "entries": ["SECURITY.md"]},
         "not an object"),
        ("entry missing asserts", {"documents": ["SECURITY.md"],
                                   "entries": [{"id": "a", "repo": "FAKE"}]},
         "required field 'asserts'"),
        ("documents null", {"documents": None, "entries": [dict(good[0])]},
         "non-empty list of paths to sweep"),
        ("pinned file-at-revision demoted to advisory",
         {"documents": ["SECURITY.md"], "entries": [{**good[0], "blocking": False}]},
         "sets blocking false"),
        ("file-at-revision with no path",
         {"documents": ["SECURITY.md"],
          "entries": [{"id": "a", "repo": "FAKE", "asserts": "file-at-revision",
                       "revision": revision}]},
         "asserts a path but carries none"),
    ]
    for label, reg, want_needle in shape_cases:
        faults = validate_register(reg)
        ok = any(want_needle in f for f in faults)
        print(f"  [{'ok' if ok else 'FAIL'}] malformed register rejected: {label}: {len(faults)} fault(s)"
              + (f" -- {faults[0][:88]}" if faults else ""))
        failures += 0 if ok else 1

    print(("self-test FAILED: the gate cannot detect a dead citation"
           if failures else "self-test passed: every planted dead citation and register drift was caught"))
    return 1 if failures else 0


# --------------------------------------------------------------------------------------
# Driver
# --------------------------------------------------------------------------------------

def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="verify the citations the org security documents publish")
    ap.add_argument("--root", default=str(REPO_ROOT))
    ap.add_argument("--offline", action="store_true",
                    help="run phase 1 only (register vs prose); skip all platform resolution")
    ap.add_argument("--self-test", action="store_true",
                    help="run the resolvers over planted failures and exit non-zero if any escape")
    ap.add_argument("--json", action="store_true", help="emit machine-readable verdicts")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()

    if args.self_test:
        return self_test()

    register_file = root / REGISTER_PATH
    if not register_file.is_file():
        print(f"FATAL: {REGISTER_PATH} is missing", file=sys.stderr)
        return 2
    try:
        register = json.loads(register_file.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        print(f"FATAL: {REGISTER_PATH} is malformed: {exc}", file=sys.stderr)
        return 2

    faults = validate_register(register)
    if faults:
        print(f"FATAL: {REGISTER_PATH} is malformed:", file=sys.stderr)
        for fault in faults:
            print(f"  - {fault}", file=sys.stderr)
        print("No verdict was reached for any citation; this run does not report success.",
              file=sys.stderr)
        return 2

    try:
        sources = {name: (root / name).read_text(encoding="utf-8") for name in register["documents"]}
    except OSError as exc:
        print(f"FATAL: {REGISTER_PATH} names a document this checkout cannot read: {exc}",
              file=sys.stderr)
        return 2

    # A census that swept nothing is a measurement failure, not a clean verdict. Both of these run
    # before phase 1 so an empty register can never reach the "PASSED" branch at the end of main.
    gaps = census_gaps(register, sources)
    if gaps:
        print("MEASUREMENT FAILURE: the citation census is empty, so nothing was verified:",
              file=sys.stderr)
        for gap in gaps:
            print(f"  - {gap}", file=sys.stderr)
        print(f"Register: {len(register['entries'])} entries over {len(register['documents'])} "
              "document(s). This run does not report success.", file=sys.stderr)
        return 2

    verdicts: list[Verdict] = []
    errors = consistency(register, sources)
    api = GitHub(offline=args.offline)
    drift: list[str] = []
    if args.offline:
        for e in register["entries"]:
            if e.get("blocking", True):
                verdicts.append(Verdict(e, "SKIP", "offline mode: phase 2 not run"))
    else:
        try:
            for e in register["entries"]:
                verdicts.append(resolve(e, api, root))
            drift = tip_drift(register["entries"], api)
        except Inconclusive as exc:
            print(f"INCONCLUSIVE: {exc}", file=sys.stderr)
            print("No verdict was reached for the remaining entries; this run does not report success.",
                  file=sys.stderr)
            return 2

    dead = [v for v in verdicts if v.blocking]
    nonblocking = [v for v in verdicts if v.status in ("DEAD", "MISMATCH") and not v.blocking]
    advisories = [v for v in verdicts if v.status == "ADVISORY"]

    if args.json:
        print(json.dumps({"consistency_errors": errors, "verdicts": [v.as_dict() for v in verdicts],
                          "tip_drift": drift, "api_calls": api.calls,
                          "auth": api.rate}, indent=2, ensure_ascii=False))
    else:
        print(f"Citation register: {len(register['entries'])} entries from "
              f"{', '.join(register['documents'])}; {api.calls} API calls ({api.rate}).")
        print("\nPhase 1 -- register against the documents as written:")
        if not errors:
            print("  OK: every cited object id, path:line anchor, published size and quoted literal in "
                  "those documents is carried by a register entry, and no register entry asserts a "
                  "pairing or a quotation the prose does not print.")
        for err in errors:
            print(f"  DRIFT: {err}")
        print("\nPhase 2 -- resolution at the referenced revision:")
        for v in verdicts:
            if v.status == "SKIP":
                continue
            print(f"  {v.status:<9} [{v.entry['repo']}/{v.entry.get('path') or '-'}"
                  f"@{str(v.entry.get('revision') or v.entry.get('commit') or '-')[:12]}] {v.detail}")
        if nonblocking or advisories:
            print("\nAdvisory (reported, never gating):")
            for v in advisories + nonblocking:
                print(f"  {v.status:<9} [{v.entry['repo']}] {v.detail}")
        if drift:
            print("\nTip-label drift (the documents correct these by hand; nothing here can pin a branch):")
            for d in drift:
                print(f"  MOVED: {d}")

    lines = ["## Security citation integrity", "",
             f"{len(register['entries'])} register entries over "
             f"{', '.join(register['documents'])}; {api.calls} read-only API calls ({api.rate}).", ""]
    if errors:
        lines += [f"**Phase 1: register/prose drift ({len(errors)})**", ""]
        lines += [f"- {e}" for e in errors[:40]]
    else:
        lines += ["**Phase 1: clean** -- every object id, `path:line` anchor, published byte size and "
                  "quoted literal in the security documents is carried by a register entry, and every "
                  "entry is printed in the prose it claims to describe.", ""]
    if args.offline:
        lines += ["**Phase 2: skipped (`--offline`)** -- no platform resolution in this mode.", ""]
    else:
        blocked = [v for v in verdicts if v.blocking]
        lines += [f"**Phase 2: {len(blocked)} blocking failure(s)**" if blocked else
                  "**Phase 2: clean** -- every cited path resolved at the revision printed beside it, "
                  "with the published blob digest, byte size, anchor range and quoted wording confirmed.", ""]
        for v in blocked[:40]:
            lines.append(f"- DEAD `{v.entry['id']}` [{v.entry['repo']}/{v.entry.get('path')}] {v.detail}")
        for v in advisories + nonblocking:
            lines.append(f"- advisory `{v.entry['id']}` [{v.entry['repo']}] {v.detail}")
        if drift:
            lines += ["", "Tip labels that no longer name the live head (dated-sibling corrections in these "
                      "documents are expected; listed so the drift is never silent):"]
            lines += [f"- {d}" for d in drift[:40]]
    lines += ["", "This check reads only. It changes no setting, permission or rule, and a failed run "
              "does not block a merge in this repository: branch protection here requires zero checks.", ""]
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as out:
            out.write("\n".join(lines) + "\n")

    if errors:
        print(f"\nFAILED: {len(errors)} register/prose consistency error(s).", file=sys.stderr)
        return 1
    if dead:
        print(f"\nFAILED: {len(dead)} dead or mismatched citation(s) among blocking entries.", file=sys.stderr)
        return 1
    if args.offline:
        print("\nPhase 1 passed; phase 2 was skipped, so no citation was resolved against the platform.")
        return 0
    print("\nPASSED: every citation in the security documents resolves as asserted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
