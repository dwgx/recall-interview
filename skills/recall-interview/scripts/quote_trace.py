#!/usr/bin/env python3
"""Locate quotations; matching text does not establish truth or faithful meaning.

Adapted from parents-memoir/scripts/quote_tracer.py, commit
4a7736df1cf81245b8d78b7004371b2de2da2caa.
Copyright (c) 2026 龚建新 (Gong Jianxin), MIT.
See ../references/third-party-notices.md for the complete upstream notice.

Changes: exact matching by default; short and multiline quotes; every occurrence;
multiple source matches; JSONL message IDs and speakers; explicit normalization
candidates; strict decoding; self-exclusion; no source edits or network calls.
"""
import argparse
import json
import re
import sys
from pathlib import Path

QUOTE_PATTERNS = [
    re.compile(r'“([^”]{1,4096})”'),
    re.compile(r'"([^"\n]{1,4096})"'),
    re.compile(r'「([^」]{1,4096})」'),
]
PUNCT = re.compile(r"[\s，。、；：？！…—·“”‘’「」『』（）()《》<>.,;:!?—-]")
NOTICE = (
    "Text matches locate possible sources only. They do not verify memory, "
    "speaker attribution, context, completeness, or paraphrase fidelity. "
    "A missing match is not proof of fabrication."
)


def normalize_with_offsets(text):
    chars, offsets = [], []
    for index, char in enumerate(text):
        if not PUNCT.fullmatch(char):
            chars.append(char)
            offsets.append(index)
    return "".join(chars), offsets


def extract_quotes(text):
    found = []
    for pattern in QUOTE_PATTERNS:
        for match in pattern.finditer(text):
            if match.group(1).strip():
                found.append({"quote": match.group(1), "draft_start": match.start(1),
                              "draft_end": match.end(1)})
    # Preserve repeated quotations as separate uses in the draft.
    return sorted(found, key=lambda item: (item["draft_start"], item["draft_end"]))


def load_sources(source_path, excluded):
    source_path = Path(source_path)
    if not source_path.exists():
        raise ValueError("Source path does not exist")
    boundary = source_path.resolve() if source_path.is_dir() else source_path.resolve().parent
    paths = sorted(source_path.rglob("*")) if source_path.is_dir() else [source_path]
    excluded = {Path(p).resolve() for p in excluded}
    records, warnings = [], []
    for path in paths:
        if path.suffix.lower() not in {".md", ".txt", ".jsonl"} or not path.is_file():
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(boundary):
            warnings.append({"file": str(path), "issue": "symlink_or_outside_scope_skipped"})
            continue
        if path.resolve() in excluded:
            continue
        raw = path.read_text(encoding="utf-8-sig")
        if path.suffix.lower() == ".jsonl":
            for line_no, line in enumerate(raw.splitlines(), 1):
                if not line.strip():
                    continue
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSONL at {path}:{line_no}: {exc.msg}") from exc
                if not isinstance(entry, dict) or not isinstance(entry.get("text"), str):
                    raise ValueError(f"JSONL record needs a text string at {path}:{line_no}")
                records.append({"file": str(path.resolve()), "record_id": entry.get("id"),
                                "speaker": entry.get("speaker", entry.get("role", "unknown")),
                                "jsonl_line": line_no, "text": entry["text"]})
        else:
            records.append({"file": str(path.resolve()), "record_id": None,
                            "speaker": "unknown", "jsonl_line": None, "text": raw})
    return records, warnings


def all_offsets(haystack, needle):
    if not needle:
        return
    at = 0
    while True:
        at = haystack.find(needle, at)
        if at < 0:
            return
        yield at
        at += 1


def make_hit(source, start, end, match_kind):
    text = source["text"]
    return {
        "file": source["file"], "record_id": source["record_id"],
        "speaker": source["speaker"], "jsonl_line": source["jsonl_line"],
        "text_line_start": text.count("\n", 0, start) + 1,
        "text_line_end": text.count("\n", 0, max(start, end - 1)) + 1,
        "start": start, "end": end, "source_text": text[start:end],
        "context": text[max(0, start - 60):min(len(text), end + 60)],
        "match_kind": match_kind,
    }


def trace(manuscript, source_path, output=None, normalized_candidates=False, max_matches=100):
    manuscript = Path(manuscript)
    if not manuscript.is_file():
        raise ValueError("Draft does not exist")
    if max_matches < 1:
        raise ValueError("max_matches must be positive")
    if output and Path(output).resolve() == manuscript.resolve():
        raise ValueError("Output must not overwrite the draft")
    excluded = [manuscript] + ([Path(output)] if output else [])
    sources, warnings = load_sources(source_path, excluded)
    results = []
    for item in extract_quotes(manuscript.read_text(encoding="utf-8-sig")):
        quote, hits = item["quote"], []
        for source in sources:
            for start in all_offsets(source["text"], quote):
                hits.append(make_hit(source, start, start + len(quote), "exact"))
        status = "exact_match" if hits else "not_found"
        if not hits and normalized_candidates:
            needle, _ = normalize_with_offsets(quote)
            for source in sources:
                normalized, offsets = normalize_with_offsets(source["text"])
                for start in all_offsets(normalized, needle):
                    end = start + len(needle)
                    hits.append(make_hit(source, offsets[start], offsets[end - 1] + 1,
                                         "normalized_candidate"))
            if hits:
                status = "normalized_candidate_requires_review"
        results.append({**item, "status": status, "total_matches": len(hits),
                        "matches_truncated": len(hits) > max_matches,
                        "matches": hits[:max_matches]})
    return {"schema_version": "1.0", "notice": NOTICE,
            "source_records_scanned": len(sources), "warnings": warnings,
            "quote_uses": len(results), "results": results}


def main(argv=None):
    parser = argparse.ArgumentParser(description=NOTICE)
    parser.add_argument("draft", type=Path)
    parser.add_argument("sources", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--normalized-candidates", action="store_true")
    parser.add_argument("--max-matches", type=int, default=100)
    parser.add_argument("--require-exact", action="store_true",
                        help="Exit 1 if any extracted quotation has no exact match; not a truth check.")
    args = parser.parse_args(argv)
    try:
        if args.output and args.output.exists():
            raise ValueError("Output already exists; choose a new output path")
        report = trace(args.draft, args.sources, args.output,
                       args.normalized_candidates, args.max_matches)
        payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8") as stream:
                stream.write(payload)
        else:
            print(payload, end="")
        return 1 if args.require_exact and any(
            row["status"] != "exact_match" for row in report["results"]) else 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
