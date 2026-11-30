---
quick_id: 261130-rej
status: complete
commit: a9f088a
---

# 261130-rej Summary

Commit a9f088a `fix(heartbeat): CEAD check keys on national.json and stops failing the job`.
Files: `.github/workflows/heartbeat.yml` (+ cead_hb id, continue-on-error, national.json pathspec, one-off reminder issue step), `DEPLOYMENT.md` (2 spots).

## Verify output
- pytest test_workflow_guards + test_news_deploy_gate: 78 passed
- yaml.safe_load heartbeat.yml: ok
- actionlint / zizmor / scripts/lint-workflows.sh: not available locally (skipped)
- `git log -1 --format=%cI -- data/cead/national.json` = 2026-06-16T15:16:56-04:00
- `check-heartbeat.sh cead <that>`: exit 1 (2 quarterly due dates elapsed; correctly overdue)

## Deviations
None. Not pushed; no gh commands run.

## Follow-up (2026-11-30, owner said "dale" to push / close issues / "elige tú" on CEAD + Iquique host)

- Rebased onto origin (14 news commits) and pushed: code commits are now 12b5f2d, 889c41d; docs 96bef54.
- Live verify: workflow_dispatch run 46532507793 succeeded. CEAD step failed but was contained by continue-on-error, and reminder issue #57 was opened. All alert steps were skipped.
- Closed #47 (all failures were CEAD) and #46 (Actions 403, known); #57 tracks the reminder.
- Local CEAD scrape: crime core identical, only float noise and unranked-entry ordering differed. Reverted per runbook; evidence recorded in DEPLOYMENT.md.
- elreporterodeiquique.com: the R2 ledger shows 28/31 fetched, 3 failed. The host responds locally (200) and from Actions most of the time, so it is transient and not an IP block. No change. The big full-text hole is news.google.com (557 failures, known: JS redirect pages).
