---
quick_id: 261130-twx
type: spike
source: .planning/handoffs/0002.txt
production_change: false
---

# Quick 261130-twx: classifier robustness spike (OpenRouter decision models + non-DeepSeek LLM backup)

Measurement only. No change to NEWS_MODEL / NEWS_BACKUP_MODEL / classifier.py.
Golden set: `pipeline/tests/fixtures/golden_set_v3.json` (79 items; 41 uncontested v2 labelled, 24 not_crime).

## Gates (declared before measuring — handoff 0002 <reglas>)

- **P1(b) degraded mode** (decision model alone): family >= 36/41 (v2 uncontested) AND not_crime >= 19/24.
- **P1(a) verifier**: confidence calibrated — errors concentrated at confidence < 0.8. Errors at
  confidence >= 0.8 => NO-GO. Operationalised: on family + crime questions, precision of answers
  with confidence >= 0.8 must be >= 95% and they must not reject >5% of baseline-LLM-correct items.
- **P2 LLM backup**: family >= 40/41, not_crime >= 19/24, JSON valid 100% (parse_errors 0), p95 latency < 30 s
  (REQUEST_TIMEOUT_S).

## Tasks

1. Baseline: `eval_classifier.py --provider openrouter --model deepseek/deepseek-v4.1-flash --reasoning enabled_false`
   on golden v3, then `--score` (score_fidelity).
2. P1: add a `--decisions` adapter to `eval_classifier.py` (same golden loader, same ledger,
   same score_fidelity rows) calling `POST /api/alpha/decisions` with one request per item:
   noul `is_crime`, choice `family` (7 CEAD + sexuales + other), choice `region` (16 + fuera_de_chile).
   Up to 8 models: the 5 the owner named + 3 others. Raw responses saved alongside.
3. P2: probe + full run of qwen/qwen3.7-flash, z-ai/glm-5.3-flash, openai/gpt-oss-120b, google/gemma-3-12b-it.
4. RESULTS.md: one row per model (family, not_crime, region, confidence on hits vs errors, usage.cost);
   verdict GO/NO-GO per track and role. Owner decides any wiring.

Spend: one pass per model; ledger cap $0.50.
