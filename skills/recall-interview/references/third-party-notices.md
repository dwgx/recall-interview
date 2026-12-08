# Third-party notices

Recorded as of 2026-12-08. Preserve this notice when distributing the adapted quote tracer or substantial portions of it.

## Adapted code: parents-memoir

- Upstream project: [420692023-netizen/parents-memoir](https://github.com/420692023-netizen/parents-memoir).
- Upstream file: [scripts/quote_tracer.py](https://github.com/420692023-netizen/parents-memoir/blob/4a7736df1cf81245b8d78b7004371b2de2da2caa/scripts/quote_tracer.py).
- Pinned commit: 4a7736df1cf81245b8d78b7004371b2de2da2caa.
- Upstream license: [MIT LICENSE at the pinned commit](https://github.com/420692023-netizen/parents-memoir/blob/4a7736df1cf81245b8d78b7004371b2de2da2caa/LICENSE).
- Local adapted file: scripts/quote_trace.py.
- Upstream copyright holder: 2026 龚建新 (Gong Jianxin).

The local file adapts the quotation-tracing script, including its quotation-pattern and punctuation-normalization approach, with substantial changes to extraction, source loading, matching, and reporting. The full upstream license below is reproduced from the reviewed local LICENSE snapshot without changing its text.

### Modification scope

- Renamed the script and replaced the memoir-specific report with a JSON source-location report and explicit limits on what a match establishes.
- Changed the default from normalized single-line, first-hit matching to exact matching across source text; retained multiple occurrences and source matches, subject to a reported output cap.
- Expanded supported quotation lengths to 1–4096 characters; kept repeated draft uses and draft offsets. Curly and corner quotation forms can span lines; straight double-quote extraction remains single-line.
- Added .jsonl records alongside .md and .txt sources, preserving supplied record IDs and speaker fields instead of inferring them.
- Added full source paths, character spans, text-line ranges, JSONL line numbers, and nearby context.
- Made punctuation/whitespace normalization an optional fallback that produces candidates explicitly requiring review, with offsets mapped to the original text.
- Added strict text decoding and input checks; skipped symlink files and paths outside the selected source boundary; retained exclusion of the draft and report from source matching.
- Added --max-matches and --require-exact options, explicit truncation counts, and exclusive creation of an optional report file. Sources are not edited and the script contains no network calls.

These changes describe the inspected implementation, not test results. Text matching does not establish memory accuracy, event truth, correct speaker attribution, complete context, or faithful paraphrase; a missing match does not establish fabrication.

### Complete upstream MIT license

```text
MIT License

Copyright (c) 2026 龚建新 (Gong Jianxin)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

```

## References reviewed without copied code

- [chaosste/MicroPhenom-AI-1](https://github.com/chaosste/MicroPhenom-AI-1/tree/344796acb875d9a81db6beba20dc9bafd9d2202e): data structures and architecture were reviewed. No importer or upstream code was incorporated, and the application was not built or run.
- [LeoLin990405/oral-interview-transcription-skill](https://github.com/LeoLin990405/oral-interview-transcription-skill/tree/04fd37b0ea074fe908aadc71098c984010674440): provenance and editing-audit ideas were reviewed; no code was incorporated.
- [upmt/upmt](https://github.com/upmt/upmt/tree/3e829ca88a5fd8a0503f5ebec6c9a3971705e48a): source-span and analysis-link concepts were reviewed; no GPL code was incorporated.
- [pyragogy/Cognitive-Interview-Protocol](https://github.com/pyragogy/Cognitive-Interview-Protocol/tree/f03f8cd08dd9ebee5eff0c85207ddfa5515f5126): traceable change proposals were reviewed; no code was incorporated.
- [cppalliance/tools-public, Mentograph](https://github.com/cppalliance/tools-public/blob/69d376cfe69a2a8448955715c94465a11f13658e/agents/mentograph.md): reviewed as a comparison, not adopted as the interview protocol. No code was incorporated; hidden profiling and False Statement techniques were not adopted.
- Other surveyed repositories were screened or reviewed only. Their code, templates, branding, and licenses are not bundled here.

Public research and policing materials are cited in [evidence-and-reuse.md](evidence-and-reuse.md). College of Policing pages have a restrictive [Non-commercial College licence](https://www.college.police.uk/non-commercial-college-licence); their protected text, translations, diagrams, and templates are not reproduced in this Skill. Research citations do not imply endorsement, professional certification, or permission to redistribute third-party works.
