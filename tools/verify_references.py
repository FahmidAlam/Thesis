#!/usr/bin/env python3
"""
tools/verify_references.py

Check a BibTeX file against primary metadata sources so that no wrong reference
reaches a draft. Standard library only.

For each entry:
  * DOI      -> Crossref (api.crossref.org); if Crossref does not know it, the DOI
                resolver (doi.org handle API) confirms the DOI at least exists.
  * arXiv ID -> arXiv export API.
  * Compares the bib title (and year, when available) with the source record.

Also, with --sections, checks that every [@key] cited in Markdown drafts exists
in the bib file.

Usage:
    python tools/verify_references.py thesis/review_paper/references.bib
    python tools/verify_references.py refs.bib --sections thesis/review_paper/sections
    python tools/verify_references.py refs.bib --offline      # parse + citation-key check only

Exit code 0 = no problems; 1 = at least one MISMATCH / NOT_FOUND / NO_ID / missing key.
Statuses:
  OK        title (and year) match the source
  CHECK     title similar but not identical, or year differs -> look manually
  MISMATCH  the identifier points to a different paper
  NOT_FOUND identifier does not resolve
  EXISTS    DOI resolves but no title metadata available -> look manually
  NO_ID     entry has neither doi nor arXiv id -> cannot be verified automatically
  ERROR     network or parsing error -> re-run or check manually
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

USER_AGENT = "thesis-reference-verifier/1.0 (academic use; python-urllib)"
TIMEOUT = 20


# --------------------------------------------------------------------------- bib parsing
def parse_bibtex(text: str) -> list[dict[str, str]]:
    """Minimal BibTeX parser: handles nested braces and quoted values."""
    entries = []
    i = 0
    while True:
        m = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.S).search(text, i)
        if not m:
            break
        etype, key = m.group(1).lower(), m.group(2)
        j = m.end()
        depth = 1
        k = j
        while k < len(text) and depth:
            if text[k] == "{":
                depth += 1
            elif text[k] == "}":
                depth -= 1
            k += 1
        body = text[j : k - 1]
        i = k
        if etype in ("comment", "string", "preamble"):
            continue
        fields = {"ENTRYTYPE": etype, "ID": key}
        p = 0
        field_re = re.compile(r"\s*,?\s*(\w[\w-]*)\s*=\s*", re.S)
        while p < len(body):
            fm = field_re.match(body, p)
            if not fm:
                break
            name = fm.group(1).lower()
            p = fm.end()
            if p >= len(body):
                break
            if body[p] == "{":
                d, q = 1, p + 1
                while q < len(body) and d:
                    if body[q] == "{":
                        d += 1
                    elif body[q] == "}":
                        d -= 1
                    q += 1
                value = body[p + 1 : q - 1]
                p = q
            elif body[p] == '"':
                q = p + 1
                while q < len(body) and body[q] != '"':
                    q += 1
                value = body[p + 1 : q]
                p = q + 1
            else:
                vm = re.compile(r"[^,]+").match(body, p)
                value = vm.group(0).strip() if vm else ""
                p = vm.end() if vm else p + 1
            fields[name] = " ".join(value.split())
        entries.append(fields)
    return entries


def normalise_title(t: str) -> str:
    t = unicodedata.normalize("NFKD", t)
    t = re.sub(r"\\[a-zA-Z]+\s*", " ", t)  # latex commands
    t = re.sub(r"[{}$\\]", "", t)
    t = re.sub(r"[^a-z0-9 ]", " ", t.lower())
    return " ".join(t.split())


def similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, normalise_title(a), normalise_title(b)).ratio()


def arxiv_id_of(entry: dict[str, str]) -> str | None:
    for field in ("eprint", "arxiv", "arxivid"):
        if entry.get(field):
            return entry[field].strip()
    for field in ("url", "journal", "note", "howpublished"):
        m = re.search(r"arxiv[:./\s]*(?:abs/)?(\d{4}\.\d{4,5}(?:v\d+)?)", entry.get(field, ""), re.I)
        if m:
            return m.group(1)
    doi = entry.get("doi", "")
    m = re.search(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", doi, re.I)
    return m.group(1) if m else None


# --------------------------------------------------------------------------- lookups
def http_get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read()


def lookup_crossref(doi: str) -> dict | None:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/:;()._-")
    try:
        data = json.loads(http_get(url))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    msg = data.get("message", {})
    title = (msg.get("title") or [""])[0]
    year = None
    for k in ("published-print", "published-online", "issued", "created"):
        parts = msg.get(k, {}).get("date-parts")
        if parts and parts[0] and parts[0][0]:
            year = str(parts[0][0])
            break
    venue = (msg.get("container-title") or [""])[0]
    return {"title": title, "year": year, "venue": venue, "source": "crossref"}


def doi_exists(doi: str) -> bool:
    url = "https://doi.org/api/handles/" + urllib.parse.quote(doi, safe="/:;()._-")
    try:
        data = json.loads(http_get(url))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return False
        raise
    return data.get("responseCode") == 1


def lookup_arxiv(aid: str) -> dict | None:
    base = re.sub(r"v\d+$", "", aid)
    url = "http://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(base)
    root = ET.fromstring(http_get(url))
    ns = {"a": "http://www.w3.org/2005/Atom"}
    entry = root.find("a:entry", ns)
    if entry is None:
        return None
    title = (entry.findtext("a:title", default="", namespaces=ns) or "").strip()
    if not title or title.lower() == "error":
        return None
    published = entry.findtext("a:published", default="", namespaces=ns) or ""
    return {"title": " ".join(title.split()), "year": published[:4] or None, "venue": "arXiv", "source": "arxiv"}


# --------------------------------------------------------------------------- verification
def judge(entry: dict[str, str], record: dict) -> tuple[str, str]:
    bib_title = entry.get("title", "")
    if not bib_title:
        return "CHECK", f"bib entry has no title; source title: {record['title']!r}"
    sim = similarity(bib_title, record["title"])
    detail = f"source title: {record['title']!r} ({record['source']}, sim={sim:.2f})"
    if sim < 0.75:
        return "MISMATCH", detail
    status = "OK" if sim >= 0.93 else "CHECK"
    bib_year = (entry.get("year") or "").strip()
    if bib_year and record.get("year") and bib_year != record["year"]:
        # arXiv year is first-version year; a later venue year is normal -> CHECK not MISMATCH
        status = "CHECK"
        detail += f"; year bib={bib_year} source={record['year']}"
    return status, detail


def verify_entry(entry: dict[str, str]) -> tuple[str, str]:
    doi = entry.get("doi", "").strip()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi, flags=re.I)
    aid = arxiv_id_of(entry)
    try:
        if doi:
            rec = lookup_crossref(doi)
            if rec and rec["title"]:
                return judge(entry, rec)
            if aid:
                rec = lookup_arxiv(aid)
                if rec:
                    return judge(entry, rec)
            if doi_exists(doi):
                return "EXISTS", f"DOI {doi} resolves but has no Crossref title; check manually"
            return "NOT_FOUND", f"DOI {doi} does not resolve"
        if aid:
            rec = lookup_arxiv(aid)
            if rec is None:
                return "NOT_FOUND", f"arXiv {aid} not found"
            return judge(entry, rec)
        return "NO_ID", "add doi = {...} or eprint = {arXiv id} so it can be verified"
    except Exception as e:  # network/parse problems should not crash the whole run
        return "ERROR", f"{type(e).__name__}: {e}"


def cited_keys(sections_dir: Path) -> dict[str, list[str]]:
    keys: dict[str, list[str]] = {}
    for md in sorted(sections_dir.rglob("*.md")):
        text = re.sub(r"<!--.*?-->", "", md.read_text(encoding="utf-8"), flags=re.S)
        for k in re.findall(r"@([A-Za-z0-9_:.\-]+)", " ".join(re.findall(r"\[[^\]]*@[^\]]*\]", text))):
            keys.setdefault(k.rstrip(".:"), []).append(md.name)
    return keys


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify BibTeX references against Crossref/arXiv.")
    ap.add_argument("bibfile", type=Path)
    ap.add_argument("--sections", type=Path, help="folder of Markdown drafts using [@key] citations")
    ap.add_argument("--offline", action="store_true", help="skip network lookups")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between lookups (be polite to APIs)")
    args = ap.parse_args()

    if not args.bibfile.exists():
        print(f"ERROR: {args.bibfile} not found", file=sys.stderr)
        return 1
    entries = parse_bibtex(args.bibfile.read_text(encoding="utf-8"))
    print(f"Parsed {len(entries)} entries from {args.bibfile}")
    problems = 0

    seen: dict[str, int] = {}
    for e in entries:
        seen[e["ID"]] = seen.get(e["ID"], 0) + 1
    for key, n in seen.items():
        if n > 1:
            print(f"  [DUPLICATE] {key} appears {n} times")
            problems += 1

    if not args.offline:
        for idx, e in enumerate(entries):
            status, detail = verify_entry(e)
            print(f"  [{status:9}] {e['ID']}: {detail}")
            if status in ("MISMATCH", "NOT_FOUND", "NO_ID", "ERROR"):
                problems += 1
            if idx + 1 < len(entries):
                time.sleep(args.delay)

    if args.sections:
        keys = {e["ID"] for e in entries}
        cites = cited_keys(args.sections)
        missing = {k: v for k, v in cites.items() if k not in keys}
        for k, files in sorted(missing.items()):
            print(f"  [MISSING  ] [@{k}] cited in {', '.join(sorted(set(files)))} but not in bib")
        problems += len(missing)
        unused = sorted(keys - set(cites))
        if unused:
            print(f"  [info] {len(unused)} bib entries not cited in sections: {', '.join(unused[:20])}")

    print("RESULT:", "no problems found" if problems == 0 else f"{problems} problem(s) — fix before submission")
    print("Note: OK means the identifier matches the title; it does not prove the claim you cite it for.")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
