# 261130-twx RESULTS — classifier robustness spike

Measured 2026-12-01 on `golden_set_v3.json` (79 items) using `pipeline/experiments/eval_classifier.py`.
Two modes: chat completions with the production prompt, and the new `--decisions` adapter
(`POST /api/alpha/decisions`). Both are scored with the harness's `score_fidelity`.
Each model got one pass. Total spend was **$0.19** (sum of the ledgers in `ab/` and `dec/`).
Gates were declared in `261130-twx-PLAN.md` before any measurement and none was lowered.

Raw outputs:
- `ab/run-*.json` (LLM per-item) and `ab/probe-*.json`.
- `dec/decisions-*.json` (per-item rows) and `dec/raw-*.json` (full API responses with
  probabilities and `usage.cost`).
- `results.json` holds the machine-readable tables below. Regenerate with `python summarize.py`.

## Noise floor (read first)

The incumbent `deepseek/deepseek-v4.1-flash` with today's prompt has scored:

| Source | family /41 | not_crime /24 |
|---|---|---|
| Phase-36 ITER1 | 40 | 19 |
| Phase-36 ITER2 | 41 | 20 |
| Phase-36 ITER3 | 40 | 18 |
| This run | 38 | 19 |

Today's misses are the boundary cases gs-004, gs-016 and gs-046.

So one model swings about ±2 between runs. Any single-pass difference of 1–2 items is
inside that noise. The incumbent itself fails the P2 family gate (>=40) on this run.
This is reported, not corrected: the gate stays at 40.

## P2 + baseline — LLMs (chat completions, production prompt)

| model | family /41 | commune /41 | not_crime /24 | parse_err | transient | p95 ms | spend USD | gate P2 |
|---|---|---|---|---|---|---|---|---|
| deepseek/deepseek-v4.1-flash (incumbent) | 38 | 41 | 19 | 0 | 0 | 2296 | 0.0225 | (baseline) |
| qwen/qwen3.7-flash | 39 | 41 | 2 (23*) | 25 | 0 | 2830 | 0.0037 | NO-GO |
| google/gemma-3-12b-it | 36 | 41 | 14 | 1 | 1 | 6371 | 0.0385 | NO-GO |
| z-ai/glm-5.3-flash (reasoning mandatory) | 36 | 37 | 17 | 0 | 16 | 9101 | 0.0376 | NO-GO |
| openai/gpt-oss-120b (reasoning mandatory) | 35 | 35 | 2 | 6 | 28 | 6255 | 0.0400 | NO-GO |

\* qwen returns `family: null` on non-crime items. That breaks the schema, so the item counts
as a parse_error. 24 of its 25 parse errors are items with no crime family in the ground truth
(21 of them flagged not_crime). Production rejects parse_errors (`scrape_news.py:507`), so the
effective rejection would be 23/24. It still fails the gate on "JSON valid 100%" and family 39 < 40.

glm-5.3-flash and gpt-oss-120b reject `reasoning.enabled=false` with HTTP 400 ("Reasoning is
mandatory"). Their first pass therefore scored 79/79 api_error at no cost. That exposed a harness
bug: the probe's fallback tier ignored api_errors. It is fixed in `choose_probe_variant`, with a
test added. The two models were then re-run with `--reasoning none`. With reasoning on, both
truncate (`finish_length`) or return empty content on 16–28 items.

## P1 — decision models (`/api/alpha/decisions`)

Each item gets one request, with the state set to the headline plus the first 500 characters of
the lead. It asks three questions: noul `is_crime`, choice `family` (7 CEAD families + sexuales +
other), and choice `region` (16 regions + unknown_or_abroad). An item counts as rejected if
noul < 0.5, family = other, or the model refuses (fail closed).

Column notes:
- **region** counts the 41 uncontested items.
- **fam err ≥0.8 (≥0.93)** counts family errors at confidence ≥ 0.8, and in brackets those at
  ≥ 0.93, which survive the documented ±0.13 run-to-run drift [R4].
- **Verifier** columns compare against this run's incumbent output. An LLM answer is "confirmed"
  when the decision model says crime with the same family at confidence ≥ 0.8.

| model | family /41 | not_crime /24 | region /41 | crime acc /79 | fam conf hit/err | fam err ≥0.8 (≥0.93) | fam prec@0.8 (cov /52) | crime err ≥0.8 | verifier: LLM-correct escalated | LLM family errors caught | non-crime published caught | p95 ms | USD/79 | P1(b) | P1(a) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| google/gemini-decision-1 | **37** | **22** | **41** | 70 | 0.91/0.62 | 1 (1) | 0.975 (40) | 8 | 12/47 | 4/4 | 4/5 | 1391 | 0.0083 | **GO** | NO-GO |
| openai/gpt-6-luna-decisions | **36** | **21** | 40 | 69 | 0.96/0.70 | 2 (2) | 0.956 (45) | 10 | 10/47 | 4/4 | 4/5 | 839 | 0.0093 | **GO** | NO-GO |
| scaledown/classify-1 | **36** | **20** | **41** | 69 | 0.84/0.69 | 0 (0) | 1.000 (32) | 0 | 16/47 | 4/4 | 4/5 | 1449 | 0.0119 | **GO** | NO-GO† |
| perplexity/pplx-decider-v1.2 | 35 | 23 | 40 | 72 | 0.91/0.58 | 1 (0) | 0.974 (38) | 2 | 12/47 | 4/4 | 5/5 | 601 | 0.0016 | NO-GO | NO-GO |
| typesafe/jev-1.14 | 35 | 20 | 40 | 68 | 0.95/0.73 | 2 (0) | 0.955 (44) | 8 | 11/47 | 4/4 | 4/5 | 582 | 0.0047 | NO-GO | NO-GO |
| liquid/d1.2-ultra | 34 | 22 | 40 | 69 | 0.87/0.61 | 0 (0) | 1.000 (36) | 5 | 15/47 | 4/4 | 5/5 | 1071 | 0.0029 | NO-GO | NO-GO |
| perplexity/pplx-decider-v1.3:free | 34 | 22 | 39 | 70 | 0.92/0.64 | 1 (0) | 0.976 (41) | 6 | 13/47 | 4/4 | 4/5 | 524 | 0.0000 | NO-GO | NO-GO |
| perplexity/pplx-decider-flash-v1.2 | 31 | 19 | 37 | 69 | 0.87/0.60 | 2 (0) | 0.939 (33) | 5 | 19/47 | 3/4 | 5/5 | 563 | 0.0008 | NO-GO | NO-GO |

† scaledown/classify-1 is the only model that meets the handoff's literal verifier gate: zero
family or crime errors at confidence ≥ 0.8. It fails the PLAN's operational gate because it
escalates 16 of 47 correct LLM answers (34%, the limit is 5%) and is confident on only 32 of 52
items.

## Verdict

| Track / role | Verdict | Why |
|---|---|---|
| **P1(b) degraded mode** | **GO (conditional)** for gemini-decision-1, gpt-6-luna-decisions, scaledown/classify-1 | All three clear family ≥36 and not_crime ≥19. Margins are 0–1 items on family, inside the noise floor. The gate covered family and not_crime only. **Commune placement (extractions span → resolver) was not measured**, and without a CUT nothing can be pinned on the map. |
| **P1(a) verifier (hard reject)** | **NO-GO** for all 8 | Seven of eight make high-confidence crime/not-crime errors (2–10 each). All escalate 21–40% of correct LLM answers, so a reject gate would drop a quarter or more of good news. |
| **P1(a) verifier (escalate to a 2nd LLM, not reject)** | **Open: owner decision** | scaledown/classify-1 is calibrated: no high-confidence errors, and it caught 4/4 LLM family errors and 4/5 published non-crime items. The price is a second LLM call on ~34% of items, roughly +$0.0001 per item plus 1.4 s p95. That is fidelity value, not robustness value. |
| **P2 non-DeepSeek LLM backup** | **NO-GO** for all 4 | None reaches family ≥40 with 100% valid JSON. Closest is qwen3.7-flash: family 39, 6x cheaper, p95 2.8 s, and it fails only on the null-family schema break. |

## Risk and rollback

Nothing is wired. Production is unchanged: NEWS_MODEL, NEWS_BACKUP_MODEL and `classifier.py`
are untouched. The only code change is to the eval harness: the `--decisions` adapter and the
probe fallback fix, with 44/44 tests passing. Rolling back means reverting this quick task's
commit.

## Possible next steps (owner decides; none started)

1. **qwen3.7-flash as backup.** Tolerate `family: null` as not_crime, either through a prompt
   line or a parser change in `classifier.py`, which is a production change. Then re-measure with
   two passes against the gate, because one pass cannot separate 39 from 40.
2. **Decision model as degraded mode.** Measure the extractions span → `resolve_cut` path
   (commune /41) for gemini-decision-1. That is ~$0.01 more. Only then can it publish pins.
3. **Verifier in escalate mode.** Shadow-log scaledown/classify-1 verdicts in the news cron
   without acting on them, then compare after two weeks of real traffic.
