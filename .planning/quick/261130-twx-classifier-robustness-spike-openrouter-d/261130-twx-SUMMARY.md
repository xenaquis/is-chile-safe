---
quick_id: 261130-twx
status: complete
production_change: false
---

# Quick 261130-twx: classifier robustness spike — SUMMARY

## Outcome
The full verdict is in `261130-twx-RESULTS.md`. Spend: $0.19 across 13 model passes (incumbent,
4 LLMs, 8 decision models).

| Track / role | Verdict |
|---|---|
| P1(b) degraded mode | Conditional GO for gemini-decision-1 (37/41, 22/24, region 41/41), gpt-6-luna-decisions and scaledown/classify-1. Commune placement (extractions → resolver) is not measured. |
| P1(a) verifier as a hard reject | NO-GO: high-confidence crime errors and 21–40% false escalation. |
| P1(a) verifier in escalate mode | Open for the owner. scaledown/classify-1 is calibrated (0 errors at ≥0.8) but escalates 34% of items. |
| P2 non-DeepSeek LLM backup | NO-GO for all 4. Near-miss: qwen3.7-flash (family 39; `family:null` breaks the schema on non-crime items). |

Noise floor: the incumbent DeepSeek scored family 38/41 on this run, against 40/41/40 in Phase 36.
That is ±2 between runs.

## What changed (harness only; no production code)
- `pipeline/experiments/eval_classifier.py`:
  - Adds a `--decisions` adapter for `POST /api/alpha/decisions`. It reads pricing from
    `?output_modalities=all`, fails closed on refusals, and saves raw responses.
  - Fixes `choose_probe_variant`: the fallback tier now also requires `api_errors == 0`.
    Reasoning-mandatory endpoints had been 400ing on all 79 calls.
- `pipeline/tests/test_eval_classifier.py`: adds a test for that fix. 44/44 pass.
- `summarize.py` (in this directory): offline table builder that reuses `score_fidelity`.

## Not done
- No change to NEWS_MODEL, NEWS_BACKUP_MODEL or `classifier.py`. That needs a gate pass plus the
  owner's sign-off.
- Commune placement for degraded mode (extractions API) is not measured.
