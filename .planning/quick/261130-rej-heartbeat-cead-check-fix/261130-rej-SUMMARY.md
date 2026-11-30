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
