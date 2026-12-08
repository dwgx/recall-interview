#!/usr/bin/env python3
"""Check record/reference integrity, not the truth or completeness of memories."""
import argparse
import json
from pathlib import Path

MODES = {"recall", "organize", "create", "research", "pause"}
ORIGINS = {"reported_experience", "reported_knowing", "waking_interpretation",
           "assistant_hypothesis", "creative_addition", "unclear"}
USER_ORIGINS = {"reported_experience", "reported_knowing", "waking_interpretation"}
RELATIONS = {"narration_order", "experienced_before", "simultaneous", "reported_cause",
             "association", "contradiction", "identity_hypothesis"}


def member(value, choices):
    return isinstance(value, str) and value in choices


def validate(session):
    errors = []
    if not isinstance(session, dict):
        return {"valid": False, "errors": ["session must be an object"]}
    if session.get("schema_version") != "1.0":
        errors.append("schema_version must be 1.0")
    if not member(session.get("mode"), MODES):
        errors.append("invalid mode")
    records, claims, relations = (session.get(key, []) for key in ("records", "claims", "relations"))
    if not all(isinstance(value, list) for value in (records, claims, relations)):
        return {"valid": False, "errors": errors + ["records, claims, relations must be lists"]}
    known_records = {}
    for number, record in enumerate(records):
        where = f"record[{number}]"
        if not isinstance(record, dict):
            errors.append(where + " must be an object")
            continue
        rid = record.get("id")
        if not isinstance(rid, str) or not rid or rid in known_records:
            errors.append(where + " needs a unique nonempty id")
            continue
        if not member(record.get("speaker"), {"user", "assistant", "unknown"}):
            errors.append(where + " invalid speaker")
        if not isinstance(record.get("text"), str):
            errors.append(where + " text must be a string")
        stamp = record.get("source_timestamp")
        if stamp is not None and (not isinstance(stamp, str) or not stamp.strip()):
            errors.append(where + " source_timestamp must be a nonempty string or null")
        reply = record.get("reply_to")
        if reply is not None and (not isinstance(reply, str) or reply not in known_records):
            errors.append(where + " reply_to must reference an earlier record")
        corrections = record.get("correction_of", [])
        if not isinstance(corrections, list) or any(
            not isinstance(key, str) or key not in known_records for key in corrections):
            errors.append(where + " correction_of must reference earlier records")
        known_records[rid] = record

    def check_refs(item, where, required):
        refs = item.get("source_refs", [])
        if not isinstance(refs, list):
            errors.append(where + " source_refs must be a list")
            return []
        if required and not refs:
            errors.append(where + " requires source references")
        quotes = []
        for index, ref in enumerate(refs):
            loc = f"{where}.source_refs[{index}]"
            if not isinstance(ref, dict):
                errors.append(loc + " must be an object")
                continue
            rid = ref.get("record_id")
            if not isinstance(rid, str) or rid not in known_records:
                errors.append(loc + " unknown record_id")
                continue
            record, quote = known_records[rid], ref.get("quote")
            raw = record.get("text")
            if not isinstance(quote, str) or not quote or not isinstance(raw, str) or quote not in raw:
                errors.append(loc + " quote is not an exact nonempty substring")
                continue
            if member(item.get("origin"), USER_ORIGINS) and record.get("speaker") != "user":
                errors.append(loc + " user-reported claim cannot use assistant/unknown as its source")
            if item.get("origin") == "unclear" and record.get("speaker") == "assistant":
                errors.append(loc + " assistant-only evidence needs an assistant origin")
            quotes.append(quote)
        return quotes

    known_claims = set()
    for number, claim in enumerate(claims):
        where = f"claim[{number}]"
        if not isinstance(claim, dict):
            errors.append(where + " must be an object")
            continue
        cid = claim.get("id")
        if not isinstance(cid, str) or not cid or cid in known_claims:
            errors.append(where + " needs a unique nonempty id")
        else:
            known_claims.add(cid)
        if not isinstance(claim.get("text"), str) or not claim.get("text"):
            errors.append(where + " needs text")
        origin = claim.get("origin")
        if not member(origin, ORIGINS):
            errors.append(where + " invalid origin")
        quotes = check_refs(claim, where, not member(origin, {"assistant_hypothesis", "creative_addition"}))
        qualifiers = claim.get("qualifiers", [])
        if not isinstance(qualifiers, list) or any(
            not isinstance(q, str) or not q or not any(q in quote for quote in quotes) for q in qualifiers):
            errors.append(where + " qualifiers must occur in exact source quotes")
        if "confidence" in claim and not (claim["confidence"] is None or isinstance(claim["confidence"], str)):
            errors.append(where + " confidence must be user wording or null, never a model score")

    for number, relation in enumerate(relations):
        where = f"relation[{number}]"
        if not isinstance(relation, dict):
            errors.append(where + " must be an object")
            continue
        for endpoint in ("from", "to"):
            value = relation.get(endpoint)
            if not isinstance(value, str) or value not in known_claims:
                errors.append(where + " unknown " + endpoint + " claim")
        if not member(relation.get("kind"), RELATIONS):
            errors.append(where + " invalid kind")
        if not member(relation.get("origin"), ORIGINS):
            errors.append(where + " invalid origin")
        required = relation.get("kind") != "narration_order" and not member(relation.get("origin"), {
            "assistant_hypothesis", "creative_addition"})
        check_refs(relation, where, required)

    return {"valid": not errors, "errors": errors,
            "records_checked": len(records), "claims_checked": len(claims),
            "relations_checked": len(relations),
            "scope": "Structural and exact-source-reference checks only; not memory truth, semantic fidelity, or clinical validation."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path)
    args = parser.parse_args(argv)
    try:
        result = validate(json.loads(args.session.read_text(encoding="utf-8-sig")))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        result = {"valid": False, "errors": [str(exc)]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
