---
quick_id: 261130-rej
slug: heartbeat-cead-check-fix
mode: quick
planned_by: orchestrator (analysis done upstream by workflow wf_9d5d4a63-b49: 3 investigators + 6 adversarial verifiers)
---

# Quick 261130-rej: Heartbeat CEAD check fix

## Why (measured 2026-11-30)

- Pipeline Heartbeat failed 24/29 runs in Nov 2026. Every failure was the CEAD check only
  ("2 quarterly due dates have elapsed since last evidence (2026-06-19...)"); R2 and news
  checks passed in every run.
- The CEAD check is an owner-local quarterly reminder (CEAD 403s Actions IPs). Per
  DEPLOYMENT.md (~L580-595) a byte-identical scrape must NOT be committed, so when CEAD has not
  published there is no legitimate action that clears the alert -> a job that is red every day,
  which also buries R2 failures as comments on the shared issue #47.
- Since 2026-11-25 the heartbeat is green for the WRONG reason: commit ec85567 (basemap,
  `data/cead/geo/basemap.topo.json`) counted as CEAD evidence because the pathspec is
  `data/cead/`. Other non-scrape commits (ENUSC enrichment ee91f21, composite index) also
  touch `data/cead/`. `data/cead/national.json` is rewritten by `scrape_cead.py`
  (`last_updated`); `git log -1 -- data/cead/national.json` = 7bbe901 2026-06-16.

## Task 1 — heartbeat.yml (single commit)

File: `.github/workflows/heartbeat.yml`

1. CEAD step ("Check CEAD reminder heartbeat ..."):
   - add `id: cead_hb` and `continue-on-error: true` (keep `if: '!cancelled()'`).
   - change `LAST_COMMIT=$(git log -1 --format=%cI -- data/cead/)` to
     `LAST_COMMIT=$(git log -1 --format=%cI -- data/cead/national.json)`.
   - add a comment: why national.json (geo/enrichment commits are not a CEAD refresh; ec85567
     made the check falsely green 2026-11-25), and why continue-on-error (owner-local quarterly
     task that cannot be cleared when CEAD has not published; failing the job daily produced
     24/29 red runs in Nov 2026 and hid R2 alerts). The job now goes red ONLY for R2/news.
   - Update the comment at L44-47 mentioning `'git log -1 -- data/cead/'` accordingly.
2. New step placed after the CEAD step's alerts area (e.g. right before "Ensure alert label
   exists"), named `Open CEAD quarterly reminder issue (once, no daily comments)`:
   - `if: '!cancelled() && steps.cead_hb.outcome == ''failure'''`
   - `continue-on-error: true`
   - env `GH_TOKEN: ${{ github.token }}`
   - run: `gh label create pipeline-failure-cead-reminder --color f59e0b --description "CEAD quarterly local-scrape reminder (heartbeat, non-blocking)" --force || true`;
     then if `gh issue list --label pipeline-failure-cead-reminder --state open --json number --jq '.[0].number // empty'`
     is empty, `gh issue create --label pipeline-failure-cead-reminder --title "[reminder] CEAD quarterly local scrape overdue ($(date -u +%F))" --body "..."`
     where the body says: run `PYTHONPATH=. python pipeline/scrape_cead.py` locally; follow
     DEPLOYMENT.md runbook (commit only if the crime core changed); close this issue after a
     real refresh or after confirming CEAD has not published. Include the run URL.
     If an issue is already open: do nothing (echo a line). Also emit
     `echo "::warning::CEAD quarterly reminder overdue -- see issue"`.
   - Do NOT add the `pipeline-failure` label (that label is for things that are broken).
3. Leave R2 step, news step, both existing alert steps, and the FRESH rebuild step unchanged
   (their `failure()` conditions now only trip on R2/news, which is the intent).

## Task 2 — DEPLOYMENT.md

- L255 (Pipeline Heartbeat row): "since the last `data/cead/` commit" -> "since the last
  `data/cead/national.json` commit (the file `scrape_cead.py` rewrites; geo/ and enrichment
  commits do not count — 2026-11-30)"; add one sentence: the CEAD check is non-blocking
  (`continue-on-error`) since 2026-11-30 and opens a single `pipeline-failure-cead-reminder`
  issue instead of failing the job daily; the job turns red only for R2/news.
- L587: "since the last `data/cead/` commit" -> "since the last `data/cead/national.json` commit".

Same commit as Task 1 (one reversible commit). Message:
`fix(heartbeat): CEAD check keys on national.json and stops failing the job`

## Verify

- `python -m pytest pipeline/tests/test_workflow_guards.py pipeline/tests/test_news_deploy_gate.py -q` passes.
- `python -c "import yaml;yaml.safe_load(open('.github/workflows/heartbeat.yml'))"` parses.
- If `actionlint` / `zizmor` / `scripts/lint-workflows.sh` exist locally, run them on heartbeat.yml.
- `git log -1 --format=%cI -- data/cead/national.json` returns 2026-06-16..., and
  `bash .github/scripts/check-heartbeat.sh cead <that>` exits 1 (correctly overdue; now non-blocking).
- Do NOT push. Do NOT run `gh workflow run`, do not create/close issues.
