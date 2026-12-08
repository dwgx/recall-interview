# Recall Interview

**Turn scattered recollections into an account you can keep exploring.**

[中文说明](README.zh-CN.md) · [Interactive guide](https://dwgx.github.io/recall-interview/) · [Skill](skills/recall-interview/SKILL.md) · [Research](research/README.md)

Recall Interview is an open, source-aware interviewing Skill for dreams, lived experiences, oral history and event debriefs. It helps an assistant follow the person's own clues, organize fragments and ask a useful next question. Deliberate storytelling is a separate, fully supported mode.

**Status: 0.2.0-alpha.1 — an experimental interviewing workflow, not a trained model or a validated memory-recovery treatment.**

## What it does

- Continues from the available account instead of restarting an intake interview.
- Uses optional scene, time, people and directly-known-content views when structure helps.
- Offers one grounded retrieval cue at a time: a person's words, an optional sketch, a known event anchor or an authorized existing record.
- Preserves uncertain wording, corrections and the distinction between remembering and learning something from a record.
- Supports calm-investigator, warm-listener, precise-recorder and custom styles.
- Switches naturally between recall, organization, research, creation and pause.
- Keeps quotations and working interpretations connected to their sources.

An unknown can remain unknown. Increased detail, vividness and confidence are different outcomes; none by itself establishes what originally happened.

## Try it

Open the [interactive guide](https://dwgx.github.io/recall-interview/). Its cue workbench is a **synthetic, offline rule demonstration**. It uses prepared examples; it does not call an AI service or recover a visitor's memories.

To use the real Skill with a compatible assistant, install or load [`skills/recall-interview/`](skills/recall-interview/) using that host's supported Skill mechanism, then ask:

> Use recall-interview. Continue from what I have already described, in a calm investigator style. When a follow-up would help, ask about one grounded target at a time.

Ordinary instructions still control the conversation: “let me finish,” “organize this first,” “study the method,” and “let's write fiction now.” You do not have to learn mode commands.

The optional [Agent contract](skills/recall-interview/references/records-and-agent.md) describes a host application's inputs and outputs. This repository does not configure an external model, API key, autonomous background service or voice transcription provider.

## Offline tools

Python 3.9+; standard library only. From the repository root:

```bash
python -X utf8 skills/recall-interview/scripts/quote_trace.py draft.md raw/ --output new-report.json
python -X utf8 skills/recall-interview/scripts/validate_session.py skills/recall-interview/assets/session.example.json
python -X utf8 -B skills/recall-interview/scripts/test_tools.py -q
```

The quote tracer locates exact quoted spans in authorized `.txt`, `.md` and `.jsonl` sources. `--normalized-candidates` optionally returns punctuation/whitespace candidates for review. It excludes the draft and output from its source set and will not overwrite an existing output file.

The session validator checks identifiers, source quotations, correction order and supported provenance relationships. Neither tool establishes event truth or guarantees semantic fidelity. Unquoted prose is outside the quote tracer's coverage.

## How we develop it

Evidence has different roles. Original studies inform method choices and boundaries. Community accounts reveal friction and generate hypotheses. Repository source and licenses establish what can actually be reused. Synthetic dialogues check assistant behavior. These sources are not interchangeable.

Read the [research guide](research/README.md), the Skill's [evidence notes](skills/recall-interview/references/evidence-and-reuse.md), and the [evaluation method](skills/recall-interview/references/evaluation.md). Baseline observations are recorded under [`evaluations/`](evaluations/); each record states its version, execution scope and reviewer. Synthetic compliance does not demonstrate improved real-world recall.

For cue-based interviewing, the current engineering hypothesis is: **choose a useful representation for the person's present difficulty, then follow one of their own anchors.** A scene map can help describe space; a timeline can help relate reported events; person cards can help keep speakers and actions distinct. A large form with every field required is not the goal.

## Contribute

Useful contributions include reproducible behavior failures, primary research with limitations, accessible interaction improvements, language adaptations and small licensed tools. See [CONTRIBUTING.md](CONTRIBUTING.md).

Use synthetic or genuinely redacted examples in public issues. Do not upload another person's testimony, private recordings or identifying material. A public contribution is not consent to use private material for model training.

## License and attribution

Original project code and documentation are MIT licensed. The quotation-tracing tool adapts work by **龚建新 (Gong Jianxin)** from [parents-memoir](https://github.com/420692023-netizen/parents-memoir), pinned to commit `4a7736df1cf81245b8d78b7004371b2de2da2caa`. Its complete MIT notice is preserved in [third-party-notices.md](skills/recall-interview/references/third-party-notices.md).

Other reviewed projects and papers retain their own licenses. They are not automatically dependencies or bundled training data. The project is independent and has no affiliation with the CIA, FBI, NICHD, College of Policing or any model vendor.
