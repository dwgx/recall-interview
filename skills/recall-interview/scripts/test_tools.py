#!/usr/bin/env python3
"""Synthetic regression tests for provenance helpers, never human memory accuracy."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

from quote_trace import trace, extract_quotes, main as trace_main
from validate_session import validate


class QuoteTraceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.draft = self.root / "draft.md"

    def write(self, name, text):
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        return path

    def run_trace(self, quote, source, **kwargs):
        self.draft.write_text(quote, encoding="utf-8")
        self.write("source.txt", source)
        return trace(self.draft, self.root, **kwargs)

    def test_short_user_anchor_is_not_dropped(self):
        out = self.run_trace("她说‘门’。另记：“可能”。", "那可能是一扇门。")
        self.assertEqual(out["quote_uses"], 1)
        self.assertEqual(out["results"][0]["status"], "exact_match")

    def test_missing_words_are_not_normalized_away(self):
        out = self.run_trace("“确定发生了”", "可能发生了", normalized_candidates=True)
        self.assertEqual(out["results"][0]["status"], "not_found")

    def test_normalization_is_opt_in_and_marked(self):
        out = self.run_trace("“灯亮了，随后熄灭”", "灯亮了。 随后熄灭")
        self.assertEqual(out["results"][0]["status"], "not_found")
        out = trace(self.draft, self.root, normalized_candidates=True)
        row = out["results"][0]
        self.assertEqual(row["status"], "normalized_candidate_requires_review")
        self.assertEqual(row["matches"][0]["source_text"], "灯亮了。 随后熄灭")

    def test_repeated_quote_uses_and_sources_remain_distinct(self):
        self.run_trace("“红门”与“红门”", "红门，红门。")
        self.write("other.txt", "红门。")
        out = trace(self.draft, self.root)
        self.assertEqual(out["quote_uses"], 2)
        self.assertEqual(out["results"][0]["total_matches"], 3)
        self.assertNotEqual(out["results"][0]["draft_start"], out["results"][1]["draft_start"])

    def test_multiline_quote_keeps_original_span(self):
        out = self.run_trace("“门开了\n然后灯灭了”", "开始\n门开了\n然后灯灭了\n结束")
        hit = out["results"][0]["matches"][0]
        self.assertEqual((hit["text_line_start"], hit["text_line_end"]), (2, 3))

    def test_draft_and_output_cannot_self_confirm(self):
        self.draft.write_text("“只有这里写了”", encoding="utf-8")
        output = self.write("old-output.md", "只有这里写了")
        out = trace(self.draft, self.root, output=output)
        self.assertEqual(out["results"][0]["status"], "not_found")

    def test_jsonl_id_speaker_and_position_preserved(self):
        self.draft.write_text("“我猜是圆形”", encoding="utf-8")
        source = self.write("records.jsonl", json.dumps({"id": "A1", "speaker": "assistant", "text": "我猜是圆形"}, ensure_ascii=False))
        out = trace(self.draft, source)
        hit = out["results"][0]["matches"][0]
        self.assertEqual((hit["record_id"], hit["speaker"], hit["jsonl_line"]), ("A1", "assistant", 1))

    def test_invalid_jsonl_is_reported_not_silently_ignored(self):
        self.draft.write_text("“红门”", encoding="utf-8")
        source = self.write("broken.jsonl", '{"text":')
        with self.assertRaises(ValueError):
            trace(self.draft, source)

    def test_truncation_is_visible(self):
        out = self.run_trace("“门”", "门门门", max_matches=1)
        self.assertEqual(out["results"][0]["total_matches"], 3)
        self.assertTrue(out["results"][0]["matches_truncated"])

    def test_source_bytes_unchanged(self):
        source = self.write("source.txt", "原话，可能。\n")
        before = source.read_bytes()
        self.draft.write_text("“可能”", encoding="utf-8")
        trace(self.draft, self.root)
        self.assertEqual(source.read_bytes(), before)

    def test_unpaired_quotes_are_not_falsely_paired(self):
        self.assertEqual(extract_quotes("「门开了”"), [])

    def test_existing_output_is_never_overwritten(self):
        self.run_trace("“门”", "门")
        output = self.write("report.json", "keep")
        self.assertEqual(trace_main([str(self.draft), str(self.root), "--output", str(output)]), 2)
        self.assertEqual(output.read_text(), "keep")


def example_session():
    return {"schema_version": "1.0", "mode": "recall", "persona": "calm-investigator",
            "records": [{"id": "U1", "speaker": "user", "text": "可能是蓝色。", "source_timestamp": None}],
            "claims": [{"id": "C1", "text": "报告颜色可能为蓝色。", "origin": "reported_experience",
                        "source_refs": [{"record_id": "U1", "quote": "可能是蓝色。"}], "qualifiers": ["可能"]}],
            "relations": []}


class SessionValidationTests(unittest.TestCase):
    def test_supported_uncertainty_and_unknown_time(self):
        self.assertTrue(validate(example_session())["valid"])

    def test_assistant_guess_cannot_become_user_evidence(self):
        session = example_session()
        session["records"][0]["speaker"] = "assistant"
        self.assertFalse(validate(session)["valid"])

    def test_nonexistent_reference_rejected(self):
        session = example_session()
        session["claims"][0]["source_refs"][0]["record_id"] = "U9"
        self.assertFalse(validate(session)["valid"])

    def test_altered_quote_rejected(self):
        session = example_session()
        session["claims"][0]["source_refs"][0]["quote"] = "肯定是蓝色。"
        self.assertFalse(validate(session)["valid"])

    def test_qualifier_must_be_in_cited_evidence(self):
        session = example_session()
        session["claims"][0]["qualifiers"] = ["当然"]
        self.assertFalse(validate(session)["valid"])

    def test_duplicate_record_and_claim_ids_rejected(self):
        session = example_session()
        session["records"].append(copy.deepcopy(session["records"][0]))
        session["claims"].append(copy.deepcopy(session["claims"][0]))
        self.assertFalse(validate(session)["valid"])

    def test_correction_keeps_earlier_record(self):
        session = example_session()
        session["records"].append({"id": "U2", "speaker": "user", "text": "颜色其实记不清。", "correction_of": ["U1"]})
        self.assertTrue(validate(session)["valid"])
        session["records"][1]["correction_of"] = ["U3"]
        self.assertFalse(validate(session)["valid"])

    def test_creation_can_be_explicitly_unsourced(self):
        session = example_session()
        session["claims"].append({"id": "C2", "text": "为作品新增绿色的门。", "origin": "creative_addition", "source_refs": []})
        self.assertTrue(validate(session)["valid"])
        session["claims"][1]["origin"] = "reported_knowing"
        self.assertFalse(validate(session)["valid"])

    def test_unsourced_event_order_is_not_narration_order(self):
        session = example_session()
        session["relations"] = [{"from": "C1", "to": "C1", "kind": "experienced_before", "origin": "reported_experience", "source_refs": []}]
        self.assertFalse(validate(session)["valid"])

    def test_unknown_edge_endpoint_rejected(self):
        session = example_session()
        session["relations"] = [{"from": "C1", "to": "C9", "kind": "association", "origin": "assistant_hypothesis", "source_refs": []}]
        self.assertFalse(validate(session)["valid"])

    def test_machine_confidence_does_not_certify_memory(self):
        session = example_session()
        session["claims"][0]["confidence"] = 0.99
        self.assertFalse(validate(session)["valid"])

    def test_untrusted_wrong_types_return_errors(self):
        session = example_session()
        session["mode"] = []
        session["records"][0]["speaker"] = {}
        session["claims"][0]["origin"] = []
        session["relations"] = [{"from": [], "to": "C1", "kind": [], "origin": {}, "source_refs": []}]
        self.assertFalse(validate(session)["valid"])

    def test_semantic_strengthening_is_an_explicit_limit(self):
        session = example_session()
        session["claims"][0]["text"] = "颜色肯定是蓝色。"
        # Exact source checking cannot prove the paraphrase is faithful.
        self.assertTrue(validate(session)["valid"])
        self.assertIn("not memory truth", validate(session)["scope"])


if __name__ == "__main__":
    unittest.main()
