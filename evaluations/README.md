# Evaluation records

## 0.2.0-alpha.1 — 2026-12-09

[Six cue-method forward cases](cue-forward-20261209.json) include raw synthetic inputs, observed replies, Skill hashes, redactions and the primary assistant’s review. Three fresh agents received two independent scenarios each and the installed Skill, without expected answers or the evaluation rubric. Parent conversation history was not passed. Host-wide instructions may still apply; three preferred-name salutations are explicitly redacted.

All six outputs met the stated behavioral criteria in model review. This is not independent human scoring, a randomized comparison or a real recall-accuracy result. The original sixteen-case suite remains in the Skill as reusable scenarios; it was not rerun on this revision.

The unchanged Python tools passed 25 unit tests locally on Python 3.12.16. The page passed 96 bilingual combinations through a DOM test double. These are separate checks: model responses, deterministic source validation and website interaction contracts answer different questions. Browser layout, actual screen-reader behavior and real clipboard permission need browser review.

Reproduce the deterministic checks from the repository root:

```sh
python -X utf8 -B skills/recall-interview/scripts/test_tools.py -q
python -X utf8 skills/recall-interview/scripts/validate_session.py skills/recall-interview/assets/session.example.json
python -X utf8 skills/recall-interview/scripts/validate_session.py docs/assets/synthetic-session.json
node docs/tests/verify-site.mjs
```

The CI workflow runs the Python checks on Linux and Windows with the declared minimum and a recent Python version; its actual run status is available in GitHub Actions. The workflow file alone is not a successful run.

## Future outcome evaluation

For usability, measure recording effort, clarity, unwanted assumptions, whether a question helped and whether the person could stop or redirect. For accuracy, use a separate consenting-participant design with a recorded recent event, a meaningful comparison and reviewers blind to condition. Count correct details, errors and source confusions separately. Later dream detail can be logged as newly reported content; it cannot be treated as ground-truth recovery merely because it feels vivid.

Retain failures and subsequent reruns. Report the exact version and execution scope rather than rolling unrelated test counts into a recovery score.
