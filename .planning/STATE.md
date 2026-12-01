---
gsd_state_version: 1.0
milestone: v2.2
milestone_name: Data Integrity & News Recovery
status: planning
last_updated: "2026-11-24T22:30:00.000Z"
last_activity: 2026-11-24
progress:
  total_phases: 0
  completed_phases: 0
  total_plans: 0
  completed_plans: 0
  percent: 0
---

# STATE — Chile Safety Map (ischilesafe.com)

_Last updated: 2026-12-01. Current work: § Todos (NEXT). Pre-2026-12 history (v2.1 run, F-01..F-129, phase outcomes): `archive/STATE-history-to-2026-11.md`._

## Project Reference

See: .planning/PROJECT.md (updated 2026-07-29)

**Core value**: Un mapa nacional interactivo con datos delictivos oficiales reales por comuna, servido en páginas estáticas bilingües que Google indexa — si el mapa con datos CEAD reales y las páginas SEO funcionan, el resto puede esperar.

**Current focus**: v2.2 Data Integrity & News Recovery — restore the news classification layer (dead since 2026-09-04T20:12Z) before current.json's 30-day window empties on 2026-10-05. A /gsd:quick hotfix of the live erroneous cards runs BEFORE Phase 34. Roadmap created 2026-09-22: Phases 34 (News Classification Restore, Fail-Loud Alarm & Outage Backfill — deadline before 2026-10-05), 35 (Honest Freshness Signals, depends on 34), 36 (Classification Fidelity & Attribution, depends on 34), 37 (Dependency & Security Hygiene, depends on 34), 38 (Pipeline, Public-Data, SEO & Docs Hygiene, depends on 34+35). Executed under corrida-autonoma roles: research (Sonnet) -> plan (Opus) -> premortem + adversarial gate (fresh Opus arbiter) -> execution (Sonnet) -> validation against served routes (Opus). **Phase 34 is next.**

## Current Position

Phase: 36 - Classification Fidelity & Attribution (11 plans, premortem + gate GO; execution next)
Plan: 36-01
Status: Phase 35 COMPLETE 2026-09-25 (FRESH-01/02/03/05 Complete; FRESH-04 interim PASS, 7-day check due 2026-10-02, issue #45). Phases 37 and 38 planned and gated GO.
Last activity: 2026-09-25 — 35-07 closed: live no-op run 36198632047 (current.json byte-identical, deploy skipped)

## Progress Bar

```
Phase 18 [████████████████████] 100% complete
Phase 23 [████████████████████] 100% complete
Phase 24 [████████████████████] 100% complete
Phase 22 [█████████████░░░░░░░]  67% in progress (2/3, 22-03 deferred human task)
Phase 21 [████████████████████] 100% complete (4/4)
Phase 25 [████████████████████] 100% complete (9/9)
Phase 26 [████████████████████] 100% COMPLETE (4/4 — Event Clustering Spike: verdict NO-GO, documented)
Phase 27 [████████████████████] 100% COMPLETE (2/2 — 27-01 newsFacets.ts + facets.mjs validator #16 shipped; 27-02 page wiring + phase-close gate 16/16)
Phase 28 [████████████████████] 100% COMPLETE (3/3 — verification PASSED 5/5; facets.mjs at 22 assertions; 15/16 validators, freshness excluded per F-19)
Phase 29 [████████████████████] 100% COMPLETE (2/2 — design loop: 2 gated iterations, 29-DESIGN-SPEC.md accepted; Phase 30 unblocked)
Phase 30 [████████████████████] 100% COMPLETE (6/6 — control shell reworked; c1/c3/c5 baseline FAIL -> PASS; protected Leaflet files byte-identical)
Phase 31 [████████████████████] 100% COMPLETE (4/4 — Docs & Methodology Refresh; verification PASSED 5/5, DOCS-01..06 complete; 5 inverted national_rank claims corrected + shape-based guard over 117 files)
Phase 32 [████████████████████] 100% COMPLETE (3/3 — Cron Consistency; verification PASSED 5/5, CRON-01..07)
Phase 33 [████████████████████] 100% COMPLETE (3/3 — 33-01 SHA-pinning/permissions; 33-02 dependabot.yml + zizmor CI gate + 8/8 artipacked triaged; 33-03 secret-hygiene gate + courtesy delay + pin decision record; pytest 395/1/1. SC3/SC4 discharged by observation — first fully green CI run in repo history.)
```

## Deferred Items

Items acknowledged and deferred at v1.x/v2.0 milestone closes:

| Category | Item | Status |
|----------|------|--------|
| uat | Phase 04 HUMAN-UAT — editorial prose spot-check, GSC submission, footer render, FAQ tone | partial (4 pending) — resolved at Phase 22 |
| uat | Phase 05 HUMAN-UAT — live pipeline run + 50-incident commune-hallucination audit | partial (2 pending) — resolved at GL-03 |
| uat | Phase 06 HUMAN-UAT — live ischilesafe.com cutover + no-rebuild-loop verification | partial (2 pending) — resolved at GL-01/GL-02 |
| todo | adsense-consent-mode — wire AdSense Consent Mode + flip ADSENSE_ENABLED | DEFERRED out of v2.0; monetization is a future cycle |
| todo | GL-04 / Phase 22-03 — Google Search Console sitemap submission | DEFERRED human/manual; carried into v2.1 but NOT a v2.1 requirement or phase |

## Standing Constraints (carried past v2.1 — survive the REQUIREMENTS.md archive)

`.planning/REQUIREMENTS.md` was archived to `milestones/v2.1-REQUIREMENTS.md` at the v2.1 close
and the live file deleted per the GSD milestone flow. These items were live content in it and
are **not** v2.1-scoped, so they are carried here rather than left only in an archive.

**Permanently out of scope — actively reject in design review, do not merely omit:**

- **Heat-map / density visualization of incidents** — functions as an implicit "dangerous zone"
  label regardless of disclaimer; direct conflict with the project's hard editorial constraint.

- **Severity or risk scoring per incident** — no supporting schema field, and it becomes an
  absolute danger label.

- **Real-time / "breaking" badges** — the pipeline is cron-driven; the badge would be false.
- **User-submitted incident reports / social layer** — needs a backend and moderation.
- **Client-side re-filtering library or a new React island for news** — the volume never
  justifies the shipped JS and it would put content behind hydration.

- **Pre-rendered facet URLs (region × family × time)** — thin content plus canonical/hreflang
  burden against the shared 20K-file budget.

- **Declarative react-leaflet layer components** — reintroduces the documented
  re-render-on-hover jank.

**Deferred ideas, revisit when the trigger arrives:**

- Facet-count-aware SEO surfaces (e.g. a curated `/news/robos/`) — once real facet traffic exists.
- Grouped-marker visual treatment for clustered events — moot while clustering is NO-GO (F-61).
- AdSense Consent Mode wiring + flipping `ADSENSE_ENABLED` — a monetization cycle.
- Embeddings-based clustering as a recall improvement — only if lexical pre-filter + LLM
  adjudication proves insufficient, and only after re-verifying embedding pricing.

## Performance Metrics

| Metric | Value |
|--------|-------|
| v2.1 Phases defined | 8 (26–33) |
| v2.1 Phases complete | 4/8 (26 NO-GO documented; 27 News Facet Data Model; 28 News Visualizer UI; 29 Map UX Design Loop) |
| v2.1 Requirements mapped | 54/54 |
| v2.1 Plans created | 6 (Phase 26: 4, Phase 27: 2) |
| v2.1 Plans complete | 6 |
| v2.0 Phases complete | 6/6 (18, 21, 22*, 23, 24, 25 — *22-03 deferred human task) |
| v1.3 Phases complete | 2/2 (shipped 2026-06-19) |
| v1.2 Phases complete | 8/8 (shipped 2026-06-18) |
| v1.1 Phases complete | 3/3 (shipped 2026-06-15) |
| v1.0 Phases complete | 6/6 (shipped 2026-06-13) |
| Build pages (v1.3 close) | 791 pages |
| Validators passing | **16/16** frontend + **344 passed / 1 skipped / 1 xfailed** pytest (as of Phase 27 close; facets.mjs added as validator #16; the old 179 figure was long stale) |
| Phase 23 P01 | 20m | 3 tasks | 5 files |
| Phase 23 P04 | 8m | 3 tasks | 4 files |
| Phase 24 P01 | 12m | 2 tasks | 3 files |
| Phase 24 P03 | 8m | 2 tasks | 3 files |
| Phase 21 P03 | 35m | 3 tasks | 7 files |
| Phase 26 P01 | 35m | 2 tasks | 3 files |
| Phase 26 P02 | 35m | 1 tasks | 6 files |
| Phase 26 P03 | 25m | 2 tasks | 4 files |
| Phase 33 P02 | 35m | 3 tasks | 7 files |

## Accumulated Context

### Roadmap Evolution

- **v2.1 roadmap created 2026-07-29**: 8 phases (26–33), continuing sequential numbering from v2.0's last phase (25). Phase 26 (Event Clustering Spike, high-risk) is independent and gates only the clustering portions of 27/28 — Phase 27 (News Facet Data Model) has zero dependency on Phase 26 and runs in parallel. Phase 28 (News Visualizer UI) depends on 27 and conditionally on 26. Phase 29 (Map UX Design Loop, iterative BrowserOS + Fable) hard-gates Phase 30 (Map Control-Shell Rework, regression-risk — protected Leaflet layer files) via a human acceptance gate. Phases 31 (Docs & Methodology Refresh), 32 (Cron Consistency), 33 (Security Posture) are closing phases sequenced after 26–30's shape is known; 32 audits the pipeline after 28 wires clustering in; 33 runs parallel with or after 32. Mandatory per-phase protocol for all 8 phases: research → plan → premortem → plan review by a Fable agent → implementation by Sonnet → code review by Opus → GSD validation. Carried-over deferred item NOT mapped to any v2.1 phase: v2.0 GL-04 / Phase 22-03 GSC sitemap submission (human/manual).
- Phase 25 added 2026-07-02: **UI/UX 360 remediation** — executes all fixes from `.planning/UI-360-DIAGNOSTIC-260702.md` (prod audit, evidence in `C:\Users\Carlo\bos-shots\`). P0: real 404.html (kill catch-all soft-404), favicon ico+svg+link, tablet 640–1080px overflow (hamburger ≤1100px, stack home lead-table-col ≤900px, "Glossary" nav copy). P1: single `formatNumber(value, locale)` via Intl.NumberFormat (MapIsland/Compare/ES tables), map fitBounds+maxBounds + collapsible mobile legend + pills 2 rows ≤480px + distinctive incident-pin color/shape + legend entry + ?cut= pre-fetch guard, static visuals (top/bottom tables + sparklines from public/data JSON) on /is-santiago-safe/ /is-chile-safe/ /safest-cities-in-chile/, news h2/h3 + comuna/crime chips + date grouping + classifier filter excluding traffic accidents (Python pipeline), compare "Composite Crime Index" label + methodology link + ?a=&b= URL sync (history.replaceState) + popular-comparison chips + verify trend data, map panel year badges + tooltip + drop "~". P2: aria-label on incident markers, global :focus-visible + skip-link, JSON-LD WebSite+Organization on home, 16 region links in /rankings/, directional "#13 of 16 (1 = highest reported)", "(1 cases)" plural, region evolution title 2005–2026. Constraints: never label territories safe/dangerous; rank #1 = MOST reported crime; rates already per-100k; hardcode ES slugs; OneDrive — chain build+validate in one command; verify via astro preview + BrowserOS inline.
- Phase 23 added 2026-06-19: **ENUSC Communal Victimization Layer** (Track 4, VL-01..VL-05) — from SEED-002 feasibility study. Additive INE ENUSC 2024 SAE household-victimization (VHDV) figure on the ~136 covered comuna pages, graceful "no estimate" on the other ~210. **Sequenced BEFORE Phase 22 (Go-Live)** — motivation is to not launch infra-representing reported crime. Depends on Phase 18 + 17. Ingestion = manual/assisted versioned snapshot (no stable URL; behind INE JS widget). Findings: `.planning/research/SEED-002-FINDINGS.md`; spikes 004–007.

### Key Decisions

- Pydantic v2 syntax exclusively across pipeline — no v1 @validator or parse_obj
- PLAUSIBILITY_MAX_RATE raised to 100000 after real CEAD data confirmed micro-communes reach 43369 per-100k (Sierra Gorda, Juan Fernandez)
- Astro 6.4.x + React islands for pre-rendered static HTML (SEO indexability mandatory)
- JSON in repo as data store — no backend/DB; GitHub Actions cron commits trigger Cloudflare Pages via Deploy Hook only (never Git auto-build)
- DeepSeek v4-flash for RSS classification; `deepseek-chat` deprecated 2026-07-24 — never commit that model ID
- Commune canonical list (346 items) must be fixed in prompt at temperature 0.0 to prevent LLM geolocation hallucination
- Rate per 100,000 inhabitants is the single canonical metric; raw counts must never appear in rankings
- CUT codes stored as raw string digits without zero-padding (matches CEAD catalog)
- is_low_population defaults to True for unknown CUT codes (safe exclusion from rankings)
- [Phase 17 Wave 0, 2026-06-18] CEAD host is `cead.minsegpublica.gob.cl`. CEAD `tipoVal` is additive: 1=denuncias, 2=detenciones, 3=aprehendidos; casos policiales = `1,2`. Never naive-sum across measures.
- [Phase 17 Wave 0] Homicide truth = SPD VHC xlsx (`prevenciondehomicidios.cl`, 2018–2025; 2025 is partial/unconsolidated — reference year capped at 2024). Exposure proxy = SII `PUB_COMU.xlsb` (firms + dependent workers per commune; firma domicile/HQ caveat applies).
- [Phase 16] LLM emits commune NAME → deterministic name→CUT resolver (95.45% accuracy). Keep centroid-from-CUT for coords.
- [v1.3 Decisions] Phase 18 number is RESERVED for Composite Crime Index; v1.3 uses phases 19 + 20. COMU-03 `/crime/homicide/` = redirect (not scope note).
- [v2.0 Roadmap, 2026-06-19] Normalization method (winsorized min-max vs percentile rank) is the highest-risk planning decision for Phase 18 — must be locked before any index-driven template is written. Run distribution check on actual featured_rates data first.
- [v2.0 Roadmap, 2026-06-19] A-vs-B priority-pair allowlist exact count must be computed from actual commune data before getStaticPaths is written in Phase 21. Estimate ~3,400 pairs × 2 locales = ~6,800 pages; assert < 18,000 total files.
- [v2.0 Roadmap, 2026-06-19] AdSense activation + Consent Mode v2 DEFERRED out of v2.0 — monetization is a future cycle.
- [v2.0 Roadmap, 2026-06-19] Phase 22 (Go-Live) has no code dependency on Phase 21 — can run in parallel; starts once CF_DEPLOY_HOOK_URL secret is set.
- [Phase 18-01, 2026-06-19] scipy winsorized min-max (D-01) implemented; SII cap=5.0 confirmed; Providencia CUT 13123 (ratio 5.186) is only capped commune; 141 SPD-absent communes get 0.0; SII-absent available_metrics decremented by 1.
- [v2.1 Roadmap, 2026-07-29] Clustering GO gate is locked at 100% pairwise precision / zero false merges on the golden set — recall is unconstrained. A single false merge in the golden set is a NO-GO; exact call pattern (batched vs pairwise) is a Phase 26 planner decision.
- [v2.1 Roadmap, 2026-07-29] Facet URL strategy is locked to query params only (`?family=&region=&window=`) on existing `/news/` + `/es/noticias/` — no new indexable facet URLs, ever.
- [v2.1 Roadmap, 2026-07-29] New dependencies for the whole milestone: `rapidfuzz` (pipeline, Phase 26) + `zizmor` (CI-only, Phase 33). Zero new shipped frontend JS.
- [v2.1 Roadmap, 2026-07-29] Map controls locked to native `<details>`/`<dialog>` + CSS + Leaflet's own `L.Control` — no popover/positioning library, no declarative react-leaflet layer components.

### Critical Pitfalls to Avoid

- **[Phase 18] Normalization without winsorization collapses the choropleth** — Sierra Gorda 43,369 per-100k pushes 95% of communes to the bottom of a raw min-max scale. Use scipy.stats.mstats.winsorize(limits=[0.01,0.01]) then min-max, OR percentile-rank. Add pytest distribution assertion.
- **[Phase 18] Composite index implies absolute safety verdict through IA alone** — a red-to-green choropleth or "A is safer than B" in a comparator communicates a verdict without forbidden words. Extend CI validator to catch "safest / mas segura / most dangerous / mas peligrosa" without "reported" qualifier.
- **[Phase 18] Schema migration breaks 5+ consumers of featured_rates** — commune panel, choropleth, Astro template, figure-registry validator, pytest all read featured_rates. Enumerate all consumers, add TypeScript types, run @astrojs/check, keep old fields present until all consumers verified.
- **[Phase 21] A-vs-B page count explosion blows 20K Cloudflare free-tier limit** — 59,685 pairs × 2 locales = 119,370 pages. Use curated priority-pair allowlist (~3,400 pairs). Assert total_pages < 18,000 at build time.
- **[Phase 21] Thin A-vs-B content triggers Google SpamBrain deindexing** — 95% identical symmetric pages = deindex risk. Minimum 5 uniqueness blocks + 300 non-swappable words per pair; acceptance-check ≥ 10 random pairs before deploy.
- **[Phase 22] CF_DEPLOY_HOOK_URL unset keeps production stale** — set the secret FIRST before any v2.0 code merge depends on a live deploy.
- **OneDrive build desync** — repo is inside OneDrive; always chain build+validate in ONE command (`cd site && npm run build && npm run validate`).
- **Forbidden language** — never an unqualified absolute "safe/dangerous/seguro/peligroso" verdict about any territory; CI validator enforces this.
- **[Phase 26] False merges in LLM event clustering** — two distinct same-day/same-comuna crimes collapsed into one displayed incident is the milestone's single highest-risk failure mode. Mitigate with structured fact-based verdict schema, precision-biased threshold defaulting to no-merge on ambiguity, golden-set pairwise-precision gate before GO.
- **[Phase 26/32] Non-deterministic cluster IDs burning the free-tier build budget** — LLM non-determinism leaking into cluster-ID assignment would trigger spurious deploys against the 500-builds/month ceiling. Cluster IDs must be sha256 of sorted member-ID set, never LLM output.
- **[Phase 27/28] Facet/URL explosion causing thin content** — crossing time × 16 regions × 8 families as new indexable URLs would produce hundreds of near-empty pages against the shared 20K Cloudflare file budget. Keep facets as query-param client state over existing pages only.
- **[Phase 30] Reintroducing the react-leaflet `<GeoJSON>` re-render-on-hover bug** during the control-shell refactor. Explicit Opus code-review acceptance criterion bans `<GeoJSON>`/`<Marker>`-as-JSX-child patterns.
- **[Phase 32/33] Cron billing-lapse / empty-string-secret silent failures recurring** — both have already happened once (a full week of news freshness lost silently). Mitigate with explicit non-empty-secret assertion steps and a freshness/heartbeat guard covering all three data crons.
- **[Phase 31, backlog] Map legend bands never vary by family/index mode** — `MapIsland.tsx:201,290-293`: the legend's numeric bands come from the overall commune rate regardless of the selected crime family or index mode (confirmed pre-existing, out of Phase 31's DOCS scope). No code fix and no reader-facing caveat per F-62; recorded for a future map-code phase.
- **[Phase 31, backlog] `AVAILABLE_YEARS` offers 2026 with no payload on disk** — `mapFilterDefs.ts:45-50` (confirmed pre-existing, out of Phase 31's DOCS scope). Self-resolving once a 2026 map-payload exists; no code fix and no reader-facing caveat per F-62.

**Internal note (not reader-facing): DOCS-04's clustering-documentation clause is N/A** — it is conditioned on Phase 26 returning GO, and Phase 26 returned NO-GO (F-61). The facet-semantics note (Plan 31-03) shipped in its place on `/news/` and `/es/noticias/`, guarded from Plan 31-04 onward by `facets.mjs` assertions 23/23b.

### Research Flags for Planning

- **Phase 18 — plan interactively (NOT autonomous):** Normalization method final decision; SII cap threshold (recommended: sii_workers / ine_population > 5.0 → INE fallback); schema migration consumer enumeration; SPD VHC reference year confirmation (cap at 2024 until SPD confirms 2025 as final); composite_config.py metric weights (homicide 0.30 recommended, then violent families, then property, then incivilidades).
- **Phase 21 — scope prose engine before committing:** buildComparisonProse() must generate substantively different text per pair from real trend data; priority-pair allowlist exact count must be computed from actual commune data before getStaticPaths is written. Scope these two sub-problems in planning before committing to page count.
- **Phase 22 — standard patterns, no research needed:** All steps are documented human actions; see DEPLOYMENT.md and memory `prod-deploy-hook-secret-gap`.
- **Phase 26 — plan interactively (high-risk):** numeric pairwise-precision GO threshold is locked at 100%/zero-false-merges but the LLM call pattern (batched vs. pairwise/iterative) and candidate window size (same-day vs. ±1 day) are Phase 26 planner decisions.
- **Phase 27 — verify at kickoff:** does `data/cead/meta/index.json` carry `region_id` per commune? Must confirm before finalizing the CUT→region derivation. Consider (optional) adding a `facets.mjs` build-time validator to the 14-validator suite.
- **Phase 28 — standard pattern:** SSG faceting is already proven in this codebase (`news.astro`'s `monthGroups`); decide the cluster "primary article" tie-break rule (earliest date? highest confidence?) during planning if Phase 26 was GO.
- **Phase 30 — needs a follow-up read of `IncidentPinLayer.ts`:** whether Phase 28's clustered-event UI needs a new grouped-marker map-pin treatment; explicit decision needed on whether to close the `?region=` gap as part of this rework.
- **Phase 33 — explicit per-action decision needed:** SHA-pin vs. major-version-tag for each third-party action (e.g. `rhysd/actionlint`) — not a blanket rule.

### Todos

- **NEXT (2026-12-01): measure commune placement for degraded mode.** The owner chose «Medir comuna degradado (Recomendado)» from the 4 options in RESULTS § "Possible next steps".
  - Method: run `POST /api/alpha/extractions` with gemini-decision-1 (or the decisions model that wins), take the place span, pass it through `resolve_cut`, and score commune /41 on golden_set_v3. Budget ~$0.01.
  - If the result passes, the degraded mode is ready for the owner's OK before any wiring; wiring stays a production change.
  - Gate (proposed by the orchestrator, not the owner; declared before measuring): commune >= 36/41. This matches the degraded-mode family bar; the LLM scores 41/41.
- **DONE (2026-12-01): owner decision on the classifier spike — MEASURED in quick 261130-twx** (`.planning/quick/261130-twx-classifier-robustness-spike-openrouter-d/261130-twx-RESULTS.md`). Verdicts:
  - P1(b) degraded mode: conditional GO for gemini-decision-1, gpt-6-luna-decisions and scaledown/classify-1. Commune placement is not measured.
  - P1(a) verifier as a hard reject: NO-GO.
  - Verifier in escalate mode with scaledown/classify-1: open for the owner (calibrated, but escalates 34% of items).
  - P2 LLM backup: NO-GO for all 4. Near-miss: qwen3.7-flash, family 39, `family:null` on non-crime items.
  - The incumbent itself scored 38/41 on this run (noise ±2).
  - Nothing wired. Owner chose next step (2026-12-01): measure commune placement for degraded mode, as in the NEXT entry above. Original spike brief follows.
- *(spike brief, superseded by the line above)* **(2026-11-30, owner: "hagamos lo mas robusto"; replanteado tras corrección del owner): news-classifier robustness spike** — handoff `.planning/handoffs/0002.txt` (reemplaza 0001). Two tracks on golden_set_v3 (79 items) via `pipeline/experiments/eval_classifier.py`: (1) OpenRouter **decision models** (`POST /api/alpha/decisions`, listed only with `/api/v1/models?output_modalities=all`) as independent verifier / degraded-mode classifier — noul crime + choice family + choice region, place via extractions span -> existing name->CUT resolver; they cannot generate title_en/summary. (2) a non-DeepSeek LLM backup, because primary `openrouter:deepseek/deepseek-v4.1-flash` and backup `deepseek:deepseek-v4-flash` are the same family. Gate: family >=40/41, not_crime >=19/24 (DeepSeek baseline), calibrated confidence for the verifier role.
- **MOT-01 (pendiente, hasta 2027-02-28): AI-engine catalog.** No `motores` catalog exists for this repo's AI flows (pipeline/news/classifier.py, model_config.py, clustering.py, experiments/*). Build it (handoff-serial `motores.py escanear --borrador` + `references/motores-plantilla.md`) — natural moment: right after the classifier spike, which measures the rows it needs.
- **Held Dependabot PRs (2026-11-30):** #37 openai 2.53 -> 3.7 (major; production classifier SDK — test on golden set before merging), #18 typescript 7 (major, no security value). #35 pydantic 2.13.5 waiting on `@dependabot rebase`.

### Blockers

- **BACKLOG (Phase 32 fix-cycle 1, F-97/H-05): new CEAD data pushed by a maintainer never triggers a production build.** `deploy-on-code.yml` filters on `site/**` only; CF auto-build is disabled. The documented quarterly runbook (local `scrape_cead.py` run, commit, `git push`) lands new CEAD data on `master` but nothing curls the Deploy Hook for it — production keeps serving stale numbers until an unrelated `site/**` push happens to rebuild. Real, pre-existing gap; NOT fixed in Phase 32 because changing production deploy triggers is a live-risk change outside cron-consistency's scope. A future phase that owns deploys should pick a shape: (a) an explicit `curl` step appended to the local runbook, or (b) a `workflow_dispatch`-only `deploy.yml` the maintainer runs after a manual data push. Documented in `DEPLOYMENT.md` § Known Gaps.
- **BACKLOG (Phase 32 fix-cycle 1, F-97/M-07): four `continue-on-error: true` steps in `cead-scraper.yml` can commit and deploy partial CEAD data with a green job.** `fetch_enusc_vhdv.py`, `build_enusc_enrichment.py`, `build_composite_index.py`, `build_map_payload.py` all swallow their exit codes; if one crashes halfway, "Commit data if changed" still stages and pushes whatever `data/` contains. Currently masked by CRON-05/H-02 (the scraper never gets past step 1 on Actions IPs), which is not a defence. This is a data-quality defect in the CEAD enrichment path, not a cron-consistency one — deliberately left to a future phase that owns CEAD's data path. Documented in `DEPLOYMENT.md` § Known Gaps.
- **RESOLVED 2026-07-30 (later the same day): `freshness` is GREEN again — 16/16 validators.** The user returned and authorized `git pull --rebase origin master` (12 remote data-cron commits, rebase clean, 97 local commits preserved; **pushed later the same day — see § Deferred-live list**). `current.json` is now `generated: 2026-07-30T13:50:51Z` with **1392 incidents** (was 1215), and the full gate re-ran green: astro check 4/0, vitest 37, `facets.mjs` 22 assertions (all counts adapted dynamically to the new data — nothing was hardcoded), pytest 344/1/1, **16/16 validators**. The F-19 exclusion is no longer in effect; phases 29–33 close on a plain 16/16 again. Historical record of the exclusion as applied at Phase 28's close follows.
- **[historical] `freshness` validator RED at Phase 28's close — F-19 environmental exclusion APPLIED (2026-07-30).** The phase closed on **15/16 validators, freshness excluded**. Both of F-19's preconditions were checked and hold:
  - (a) The failure output is **exactly** the age assertion, not missing-file and not an unparseable `generated`: `FAIL freshness: data/incidents/current.json is 3.0 days old (generated: 2026-07-27T14:25:05.303451Z)`.
  - (b) `git log -1 --format=%ci origin/master -- data/incidents/current.json` → **2026-07-30 02:02:51 +0000**, i.e. within 3 days. The news cron is alive; this checkout is merely unpulled, because the directive reserves `git pull --rebase` for the user's return.
  Nothing was remediated. None of F-19's BANNED actions was taken: `MAX_AGE_DAYS` unchanged, the validator not edited/skipped/deleted/unregistered, `data/` untouched, no `git pull`/`rebase`/`push`. It was green at 2.7 days when Phase 27 closed and at 3.0 days mid-Phase-28; it flipped purely from elapsed time. **This resolves itself the moment the user pulls** — it is not a code defect and there is nothing for a future phase to fix. Phases 29–33 should expect it to stay red and apply the same branch (F-33/F-34: the gate goes red, the orchestrator decides out of band).

- **Freshness validator (was #15, now #16 counting `facets.mjs`) — RESOLVED at Phase 27 close, watch for recurrence.** At Phase 27's gate run (2026-07-30), `data/incidents/current.json` was 2.7 days old (`generated: 2026-07-27T14:25:05Z`) — under the `MAX_AGE_DAYS=3` threshold, so `freshness` PASSED outright and the phase closed a plain 16/16 (F-19's environmental-exclusion branch was NOT needed). This entry is kept as a standing note: the underlying cause (local checkout behind `origin/master`'s news cron commits, `git pull --rebase` reserved for the user's return) is unchanged, and `freshness` may flip red again in a later phase purely from elapsed time. If it does, F-19's pre-declared branch (STATE.md Fable Decisions) governs — do not improvise.

### Phase 26 Outcome — NO-GO (read this before Phase 27/28)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Phase 27 Outcome — PASSED (read this before Phase 28)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Phase 29 Outcome — PASSED (read this before Phase 30)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Phase 30 Outcome — PASSED (read this before Phase 31)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Phase 31 Outcome — PASSED (read this before Phase 32)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Phase 32 Outcome — PASSED (read this before Phase 33)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Phase 33 Outcome — PASSED (final phase of v2.1; milestone complete)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Phase 28 Outcome — PASSED (read this before Phase 29/30)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Deferred-live list (user actions on return — v2.1 autonomous run)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Fable Decisions — v2.1 Autonomous Run

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

### Quick Tasks Completed

Older rows (22) moved to `archive/STATE-history-to-2026-11.md`.

| # | Description | Date | Commit | Directory |
|---|-------------|------|--------|-----------|
| 260810-kcj | News UX redesign installed on `/news/` + `/es/noticias/` from an external patch package: 28 stacked controls collapse into one 48px bar (search + `<details>` of the SAME region checkboxes + 8 colored family chips), a clickable 30-day histogram adds a `day` filter dimension, and bordered cards become 4-column dense rows (headline · comuna · outlet · date). 3 new files in `src/lib` (`newsDayFacets.ts` + 2 suites), 3 replaced, 6 additive i18n keys. **Premortem (Opus) caught a deterministic blocker before execution**: the package's `parseFilterParams` always returned `day: ''`, which breaks the two `toEqual` asserts in the protected `newsFilterLogic.test.ts` (Vitest ignores `undefined` props, not present-but-empty ones) — fixed by emitting `day` only when truthy, and 4 asserts in the package's own new suite relaxed to `toBeFalsy()`. `newsFacets.ts` and `newsFilterLogic.test.ts` remain diff-free. Gates: astro check 0/0, vitest 82, build 1275 files, facets.mjs 24 assertions (up from 22), 16/16 validators. **Fix round after two independent Opus/Fable reviews converged on the same defect**: the package hid `.news-outlet` under 860px, stripping source attribution on mobile — a CLAUDE.md editorial rule no assertion covers; the row now reflows so outlet+date share a line (`dcd619a`). Also fixed: `day`/`window` mutual exclusion existed in the click handlers but not at bootstrap, so a shared `?day=…&window=today` URL ANDed both into an unexplained empty list (`63e913b`). Open follow-ups, not blocking: crime family is colour-only for sighted users and `vida`/`homicidios` are the same red at 9px; the 258-line script and 528-line stylesheet are byte-identical twins across both locale pages; family palette is duplicated instead of shared with the map pins | 2026-08-10 | 63e913b | [260810-kcj-instalar-rediseno-ux-de-noticias-desde-p](./quick/260810-kcj-instalar-rediseno-ux-de-noticias-desde-p/) |
| 260810-ocs | Comparador v2 (proposal 4b) installed via dynamic workflow (3 Opus premortem reviewers → Fable locked decisions → Sonnet executor → Opus adversarial verifier): 2-3 parallel number tables collapse into one chart (one row per crime family, all communes on a shared per-row scale, national rate as fixed dashed line), headline cards with `--s1…--s5` band chip + composite year, plain-language summary, separate homicide block, third commune via `&c=`, hidden accessible table. **Premortem: 27 findings, 15 fixed pre-gates**, chief: slot color derived from two different indexes (pills vs chart) mis-attributed figures to the wrong commune the moment one fetch lagged (BLOCKER); URL deep-links `?a=&b=` dead because the URL-sync effect erased the query before the preselect effect read it; sort button silently dropped unloaded communes; mixed-years mode labeled figures with the wrong year. Also: rank line now directional+attributed (1 = highest reported incidence, CEAD), methodology link restored, "Tasa nacional·Prom. Chile" double label removed (national.json is population-weighted), CEAD source in captions, 44px targets, hex fallback for oklch dots, retry after failed fetch, URL sync preserves utm_*. Rejected knowingly: CX-C9 (would touch i18n.ts, out of package scope). Gates: astro check 0 errors, vitest 82, build 1275 files, 16/16 validators (re-run independently by verifier). Verdict PASS_WITH_NOTES — 3 LOW documented in SUMMARY (natMissing cosmetics, dead `cmp_avg_column` prop) | 2026-08-10 | 5f6b601 | [260810-ocs-instalar-redise-o-comparador-v2-propuest](./quick/260810-ocs-instalar-redise-o-comparador-v2-propuest/) |
| 260810-l3e | Rankings v2 installed via 10-agent dynamic workflow (Sonnet recon/exec, Opus premortem/review, Fable decisions): hub becomes 8 cards with national mean + top commune, ranking pages gain a 48px control row (search w/ `<mark>` highlight · region · sort · low-pop toggle · year), per-row rate bar with national-mean dashed line, regional panel that filters the table, 60 rows + "Ver más" (all 346 server-rendered). Crime type stays as `<a>` chips — zero URLs lost; hub ES gains the 16-region list (user decision). **Premortem (Opus) caught 9 defects pre-install**, chief: `latestYear` derived from `new Date()` would zero out all 346 rates the moment the clock passes the data (CEAD scraper is quarterly+local) — now derived from the data itself. **Fable locked rank-by-year = '—'** (ties at 0.0 would fabricate ordinal precision; client-recalc fails silently past every validator; keeps `national_rank` as sole authority, consistent with safest-cities). Review round: 24 findings, 1 HIGH fixed (ES H1 gender agreement 'delitos… reportados' → 'incidencia reportada de'). Gates ×2: astro check 0/0, vitest 82, build 834 pages, 16/16 validators, 346 commune links per ranking page verified in dist. Follow-ups (LOW/INFO, in REVIEW.md): regional-panel links swallow ctrl/click, `<th>` lost scope="col", ~220KB of data-rates per page pre-gzip, `/crime/homicide/` down to one inbound link | 2026-08-10 | 6765004 | [260810-l3e-instalar-rediseno-rankings-v2-desde-paqu](./quick/260810-l3e-instalar-rediseno-rankings-v2-desde-paqu/) |
| 260810-pbj | Mapa v2 (proposal 5b) installed via dynamic workflow (3 Opus premortem → Fable locked decisions → Sonnet executor → Opus adversarial verifier → Fable close): the three closed `<details>` (Year/Type/Mode) become an always-visible chip rail (`LayerRail`, 10 sibling layers in `LAYER_DEFS` — mode derived from layer), the passive legend becomes an interactive histogram (`LegendHistogram`: 346-commune distribution, per-band counts, click isolates a band on polygons AND low-zoom dots), and the news toggle gains a context strip (`NewsStrip`: count · family-inherited scope · per-day bars that filter pins). One central restyle effect replaces 3 duplicated recolor blocks; D-12 (choropleth never remounts) preserved. **Premortem: 25 findings (4 HIGH, 0 BLOCKER), all 21 deduped fixes applied**, chief: year effect could go permanently inert via a mount race; band isolation wiped the selected-commune highlight; 10-chip rail shipped with overflow-x — the exact criterion-2 FAIL phase 29/30 fixed (now flex-wrap, no overflow); homicide legend counted 163 zero-rate communes as band 1 while the map deliberately paints them apart (now separate zeroCount row); news strip lost the oldest day (31 real dates in a 30-day window), labeled "Homicidios" while showing `vida` press incidents, and anchored its window to the filtered subset. Verifier (independent gate re-run) caught 1 executor regression: `.sr-only` existed nowhere globally so the day-bars hint rendered visible — fixed in 79bb23c with a day-range cap (2× window) added. Gates ×3: astro check 0 errors, vitest 86/86 (new LAYER_DEFS suite), build green, 16/16 validators (map.mjs gained Check 10: topo↔payload id-set equality). Documented exception: NewsStrip day bars <44px wide (30+ × 44px can't fit 440px; full-height hit area + aria-labels + hidden ≤960px). Follow-ups (LOW): no visual E2E pass on the 10 CSS fixes; `--map-topbar-h: 200px` tablet override is estimated, not measured | 2026-08-10 | 6b0bc92 | [260810-pbj-instalar-redise-o-mapa-v2-propuesta-5b-d](./quick/260810-pbj-instalar-redise-o-mapa-v2-propuesta-5b-d/) |
| 260810-t1k | Home mini-map card removed after user report verified in-browser at 1280px: Chile's 39:1 silhouette rendered as an overlapping dot smear at 110px wide — looked like a bug. Strategist rejected the region-zoom alternative (17 pre-rendered SVGs or client re-projection with lat/lng in the blob; national strip counts inconsistent with the visible region; module hidden <1024px anyway) and kept the function while dropping the geography: the quintile strip (count pills, data-band-label, inset focus rings, overlay dimming, reduced-motion) migrated into the extremes card it actually filters, `home:band` event deleted (emitter and listener now co-located), grid to 2 columns `minmax(0,420px) minmax(0,1fr)`, HomeMiniMap.astro git-rm'd, glance_* orphan strings pruned. Structural bonus: strip counts now eligible-only (52/51/51/51/51 = 256) so band button and extremes note show the same number — the 346-vs-256 contradiction LPX-5 had merely labeled is gone at the root. Opus verify PASS (dist audited: strip SSR disabled baseline, counts = blob tally, scoped CSS no leaks, compiled enhancer clean); Fable visual pass on 1280px preview. Gates: check 0 errors, 86/86, 834 pages, 16/16 validators. 3 LOW noted in SUMMARY (pre-existing search_no_match orphan; dead lat/lng in homeData; vestigial opacity transition) | 2026-08-10 | 348c6e1 | [260810-t1k-quitar-minimapa-franja-quintiles-a-extremos](./quick/260810-t1k-quitar-minimapa-franja-quintiles-a-extremos/) |
| 260810-rdf | Landing v2 (proposal 6b) installed via dynamic workflow (3 Opus premortem → Fable locked decisions → Sonnet executor → Opus adversarial verifier → Fable close): home EN/ES goes from 4 scroll screens to a one-screen dashboard — hero + live search suggestions (6, quintile dot + region + rate, NFD matching), stats strip, explore pills (all guide-card routes survive with verbatim descriptive anchors + map/compare added), build-time SVG mini-map (343 continental dots, quintile strip isolates a band and filters extremes via `home:band`), extremes bar list with Highest/Lowest toggle (7 rows, both lists SSR for no-JS), and a news-pulse module (30-day histogram, top-5 family chips, 4 headlines). Zero `client:*`; GET-form baseline, H1 and "Sobre los datos" prose verbatim. **Premortem: 32 findings, 3 BLOCKERs**: scoped CSS never reaches `createElement` nodes (all runtime classes now `:global()` under SSR ancestors — verified absent from `[data-astro-cid-*]` in dist CSS), `.pulse-card{display:flex}` defeated `[hidden]` (the documented gotcha, again), and a 954px-minimum grid inside the 860px `.page-content` cap (freed via `:global(main.page-content:has(.home-wide)){max-width:1240px}` + `minmax(0,…)` + minimap W 190→110). Also fixed pre-install: chip "sexuales" would render the raw key (FAMILY_LABELS_PAGE lacks it; top-5 real incluye sexuales=49), band counts 346-vs-256 contradiction now labeled "(excl. baja población)", rate-0 communes get neutral band 3, pulse count clipped to its rendered 30-day window, low-pop tag on suggestions, blob `<`-escaped, invalid combobox ARIA simplified to honest list + aria-live, focus rings under `overflow:hidden`, quintile-1 contrast rings, band-count pills, homicidios dot re-hued + ringed vs vida, reduced-motion. Rejected knowingly: C9 (SVG `<title>` tooltips are spec). Executor also fixed 10 astro-check errors shipped in the package itself (implicit-any / null-narrowing, no @ts-ignore). Verifier PASS; its 2 LOW (client-created `<li>` escaped the last-child `:global` rule; "1 comunas" unpluralized aria-live) closed in 5ca58d1. Gates ×3: check 0 errors, vitest 86/86, build 835 pages, 16/16 validators. Follow-ups (LOW, in SUMMARY): family palette now triplicated (news pages / rankingStrings desync / pulse FAM_DOT); Antártica lacks a centroid (345/346); dev-mode 404s on 334 fichas are the rollout gate, not a regression | 2026-08-10 | 5ca58d1 | [260810-rdf-instalar-rediseno-landing-v2-propuesta-6b](./quick/260810-rdf-instalar-rediseno-landing-v2-propuesta-6b/) |
| 260810-pz5 | Tech-debt sweep over the day's four v2 installs, via dynamic workflow (Fable strategist visual pass → 3 sequential Sonnet executors with per-area gates+commits → Opus adversarial verifier → Fable close). Strategist eliminated two debts with a browser, not code: the VERIF-UI gap (all 14 mapa-v2 CSS/strip fixes confirmed live on dist/, EN+ES) and the estimated `--map-topbar-h` (real topbar measured at 9 widths: 343/293/243/217px vs the 200/117px vars — overlap in EVERY ≥481px tier). 21 locked items over 4 commits: mapa+comparador (measured topbar tiers 351/301/251/225; orphan `map_entry_family`/`map_entry_mode` and dead `cmp_avg_column` removed; `cmp_homicide_no_data` no longer claims "Sin casos reportados" for ABSENT data — reword also fixes the 4 [pair] pages), rankings (all 13 REVIEW follow-ups: ctrl/cmd-click respected + aria-current, scope="col", `[hidden]` guard, visible H2s ×16 pages, "Fuente: CEAD" in both hubs, empty-state lowpop hint; the F-01 homicide-hub-link fix was later REVERTED in 769e2d0 — /crime/homicide/ is a TD-04 redirect stub, the vida-card link landed on the wrong category and broke hub-card symmetry ("cuadros" report); crime.mjs floor recalibrated to >=1), news (WR-02: homicidios re-hued + white ring vs vida, title on fam-dots). NWS-02/03 (dedup of twin script/CSS) ABORTED for cause: protected facets.mjs assertion 22 (WR2-01) deliberately requires the replaceState pattern inline per .astro file — extraction reverted byte-clean; recorded as contract, not debt. Verifier PASS_WITH_NOTES; 3 of 4 notes closed in 0056772: `:global(mark)` namespaced to `.dir-table`/`.rk-table`, crime.mjs gained a ≥2 inbound-links floor for /crime/homicide/ + ES (runs at exactly 2/2), topbar tiers re-verified in-browser post-build. Gates ×5 green: check 0 errors, vitest 86/86, build 834 pages, 16/16 validators | 2026-08-10 | bb10c6d | [260810-pz5-eliminar-deuda-tecnica-documentada-de-lo](./quick/260810-pz5-eliminar-deuda-tecnica-documentada-de-lo/) |
| 260810-tqr | Geolocated news section on all commune pages (EN+ES) via dynamic workflow (Fable strategist plan → Sonnet executor → Opus adversarial verifier → Sonnet fixer → Fable close): new CommuneNewsSection.astro renders top-6 recent press incidents per commune from incidents/current.json (module-scope memoized Map<cut,Incident[]> — one parse per build across 692 pages), family color dots (news.astro palette mirror), locale-correct titles, outlet + UTC date, safeUrl source links (noopener), see-all link to /news/?q={comuna}, legal caveat; 0 incidents → section absent (verified: Antártica sin sección, Santiago 6 items EN+ES). Class prefix cnews- avoids facets.mjs .news-card assertions. Opus PASS with 3 MEDIUM fixed (scoped .section-heading was unstyled in component scope; ?q= substring over-match documented — Talca also lists Talcahuano, input shows query text; build-time forbidden-term guard on headlines so a hostile press title degrades to one fewer item, not a red build) + 2 LOW accepted (reference year = newest incident not `generated`; inert homicidios palette rules). Gates: build 834 pages, facets 24 assertions, commune 346+346, forbidden-language 835 pages, astro check 0 errors | 2026-08-10 | 671cc75 | [260810-tqr-seccion-noticias-comuna](./quick/260810-tqr-seccion-noticias-comuna/) |
| 261124-bmp | Own basemap, no API key: the third-party raster tile layer (every tile now an "API KEY REQUIRED" watermark) deleted; sea = container colour, neighbour land = Natural Earth 1:10m (public domain) built offline by `scripts/build-basemap.mjs` into `data/cead/geo/basemap.topo.json` (117,126 B raw / 45,338 B gzip, Chile erased against the commune union; border gaps gated at 0.5 km² per piece, measured 1.169 km² in 946 sub-pixel hairlines), Chile silhouette merged at runtime from the commune topology, bilingual place-name labels anchored on the city (16 capitals) or an interior point of the commune (`site/src/data/commune-label-points.json`); zoom capped at 13 on L.map; validator #8 (`map.mjs`) now also runs as `postbuild`, so `npm run build` itself fails on any tile host in source, bundle or map-page HTML; review round 1: 18 findings, all MEDIUM fixed, HIGH (local master 3 ahead / 187 behind origin — rebase before push) left to the orchestrator; via dynamic workflow | 2026-11-24 | ec85567 | [261124-bmp-mapa-base-propio-sin-api-key](./quick/261124-bmp-mapa-base-propio-sin-api-key/) |
| 261130-rej | Heartbeat CEAD check fix: evidence pathspec `data/cead/` -> `data/cead/national.json` (basemap commit ec85567 had made it falsely green since 2026-11-25); CEAD step `continue-on-error` + one `pipeline-failure-cead-reminder` issue (no daily comments) — it caused 24/29 red runs in Nov 2026 and buried R2 alerts in #47; job now red only for R2/news. Audit (workflow wf_9d5d4a63-b49) also found: repo is PUBLIC, its 491 Nov min bill $0 and do not count toward the 2000-min quota (private repos = exactly 2000); news 6h and R2 daily cadence kept (no billing gain, real coverage loss) | 2026-11-30 | 12b5f2d, 889c41d | [261130-rej-heartbeat-cead-check-fix](./quick/261130-rej-heartbeat-cead-check-fix/) |
| 261130-sjd | Cleared all 41 Dependabot alerts (1 critical, 17 high; all in site/package-lock.json): astro 7.1.6 -> 7.4.13, vitest 4.1.12, @astrojs/react 6.0.6, transitive bumps + scoped overrides; Node 22.12.0 -> 22.23.5 in .nvmrc + site/.nvmrc (astro >= 7.4.7 needs >= 22.23.4); lockfile via npm 11 (npm 10 'edgesOut' crash). Verified: audit 0, 19/19 validators, vitest 212/212, astro check 0 errors, CF deploy successful + prod /map/ bundles changed. Also merged Dependabot #52 #36 #26 #31; held majors #37 (openai 3) and #18 (TS 7) | 2026-11-30 | d7879ab | [261130-sjd-dependabot-security-alerts-site-npm](./quick/261130-sjd-dependabot-security-alerts-site-npm/) |
| 261130-twx | Classifier robustness spike (measurement only, $0.19). OpenRouter decision models via a new `--decisions` adapter in eval_classifier.py, plus 4 non-DeepSeek LLM backups on golden_set_v3. P1(b) degraded mode: conditional GO (gemini-decision-1 37/41 family, 22/24 not_crime). Verifier as hard reject: NO-GO. P2: NO-GO (qwen3.7-flash near-miss at 39/41). Probe fallback bug fixed. Incumbent scored 38/41 this run (noise ±2). Owner decision pending | 2026-12-01 | 84d2573 | [261130-twx-classifier-robustness-spike-openrouter-d](./quick/261130-twx-classifier-robustness-spike-openrouter-d/) |

## Session Continuity

**Last session (2026-11-30)**: account Actions quota audit (this repo is PUBLIC: its 491 Nov min bill $0; the 2000-min quota is eaten by private repos, ming-production 1159) -> quick 261130-rej heartbeat CEAD fix (12b5f2d, 889c41d; CEAD check non-blocking, reminder issue #57; #46/#47 closed; local CEAD scrape #2 identical, reverted) -> quick 261130-sjd cleared all 41 Dependabot alerts (PR #62 d7879ab: astro 7.4.13, Node 22.23.5 in both .nvmrc; prod verified). News 6h + R2 daily cadence deliberately kept. Next: see § Todos NEXT (classifier robustness spike), handoff 0001.txt.
**Last session**: 2026-07-29 — v2.1 roadmap created: `.planning/ROADMAP.md` appended with Phase Details for 26–33, dependency graph (26 gates only clustering-in-27/28; 27 independent; 29 hard-gates 30), risk annotations (26 high-risk, 30 regression-risk), and mandatory per-phase protocol. `.planning/REQUIREMENTS.md` traceability filled: 54/54 requirements mapped to Phases 26–33, 100% coverage, no orphans. `.planning/STATE.md` updated: total_phases=8, Current Position points at Phase 26 as next to plan (Phase 27 can run in parallel — no dependency on 26). Next: `/gsd:plan-phase 26` (and/or `/gsd:plan-phase 27` in parallel).
**Prior session**: 2026-06-20 — Phase 21 Plan 04 complete: avs-b-budget.mjs registered as validator #14 in all.mjs; 14/14 validators green; 1258 dist files (margin 16742 vs 18000 limit); 10/10 prose sample PASS programmatically. Phase 21 COMPLETE (4/4). Pending human: visual prose acceptance + GSC URL Inspection before expanding batch beyond 20 pairs.
**Prior session (2026-06-19, v2.0 roadmap)**: v2.0 milestone roadmap written. 21/21 requirements mapped: CI-01..CI-10 → Phase 18, CMP-01..CMP-07 → Phase 21, GL-01..GL-04 → Phase 22. Phase 18 is the reserved number (intentional gap from v1.3). Hard dependency: Phase 21 depends on Phase 18. Phase 22 parallel with Phase 21. AdSense/Consent Mode deferred.
**Prior session (2026-06-19, v1.3 close)**: v1.3 shipped — Phases 19 (Tech-Debt Sweep) + 20 (Methodology & Sources Hardening). 13/13 validators, 179 pytest green. Milestone archived.
**Known env issue (not code)**: project is inside OneDrive — `dist/` artifacts desync between separate processes; ALWAYS chain build + validate in one command: `cd site && npm run build && npm run validate`.

## Decisions

- [Phase 02-06]: Region pages fall back to national latestCompleteYear when region series is empty
- [Phase 02-06]: Crime page spatialCoverage Country is valid — only top-level Place/@type is prohibited
- [Phase 02-06]: Sitemap filter CUT-to-slug join via index.json at astro config time
- [Phase ?]: corrected path traversal depth
- [Phase ?]: CEAD region_id mapping required for loadCommune regionName
- [Phase ?]: component library
- [Phase ?]: L.canvas renderer scoped to L.geoJSON layer only (Pitfall 6 compliance)
- [Phase ?]: Static aria-label in Astro shell satisfies map validator without SSR
- [Phase ?]: CUT list from comunas filenames; Node TopoJSON decode; 4 hardcoded centroid fallbacks for null-geometry communes
- [Phase ?]: Four-way CUT integrity assertion (missing/orphan/dup/Santiago vs index.json) in Step-5 and Step-8 of build-topojson.mjs
- [Phase ?]: Dual budget gate: raw le 420 KB AND gzip le 140 KB; single mapshaper 10%/q=10000 config
- [Phase ?]: chilemapas GPL-3 boundary source adopted; srcCodeToCut normalizes zero-padded codigo_comuna to CEAD CUT
- [Phase 10-03]: chilemapas attribution added to EN/ES methodology pages (GPL-3, INE/SUBDERE/BCN)
- [Phase ?]: pageType defaults to default in BaseLayout — safe fallback
- [Phase ?]: EditorialLayout defaults pageType=editorial; explicit prop overrides enabling rankings override
- [Phase ?]: jsonLd Props type widened to object|object[]|null in all three layouts
- [Phase ?]: CONFIRMED CEAD param for homicide subgroup 101 is grupo[]=101
- [Phase ?]: Rate (medida=2) and count (medida=1) for homicide require two separate CEAD POST requests per year
- [Phase ?]: CEAD zero-marker is '0,0000000000' — parse_cead_float returns 0.0 not None
- [Phase ?]: crimeIsHomicide set in onFamilyChange handler; exclusive with family via familyIndex null
- [Phase ?]: Column header matching in fetch_enusc_vhdv.py uses accent-normalized NFD comparison — real XLSX omits accents on 'victimas'/'logaritmico'
- [Phase 21-03]: Low-population fallback for comparator pair links — when commune has no non-low-pop same-region neighbors (Arica, region 15), fall back to all same-region communes to guarantee all 346 pages have /compare/ href
- [Phase 21-04]: avs-b-budget.mjs registered as validator #14 in all.mjs; full suite 14/14 green; GSC URL Inspection deferred to human operator before batch expansion beyond 20 enabled pairs
- [Phase ?]: 26-01: rapidfuzz pre-filter threshold 45.0 kept frozen per F-02
- [Phase ?]: Phase 26-02: adjudicate_pair recovers leading JSON via raw_decode when the model appends trailing prose after valid JSON (deterministic bug found during live fill).
- [Phase 26-03, 2026-07-29]: Measured pair-level clustering precision — TP=22, FP=11 over 86 non-excluded golden-set pairs (precision=66.67%, recall=73.33%) — confirms NO-GO against the locked 100%-precision/zero-false-merge gate. `test_golden_set_meets_go_gate` fails by design (honest signal, not weakened); Wave 4 (26-04) quarantines it with `@pytest.mark.xfail(strict=True)`. False-merge failure modes: 10/11 aggregate-vs-component (same operativo, sub-reports merged), 1/11 conflicting-sentence (Tongoy). Full suite: 317 passed, 1 failed-by-design, 1 skipped (opt-in live_llm).
- [Phase 26-04, 2026-07-29]: **CLUS-09 closed NO-GO.** `IncidentRecord.cluster_id`/`is_primary` NOT added; `pipeline/news/schema.py` and `data/` byte-unchanged. `test_golden_set_meets_go_gate` quarantined with `@pytest.mark.xfail(strict=True)` (assertion body untouched). `26-SPIKE-REPORT.md` finalized with confirmed NO-GO verdict, schema-change status, backward-compat sweep, LLM call budget (105 calls total), and Phase 27/28 guidance. **Phase 28 note**: even a future GO would need a producer step — `store.py:merge_and_write` writes raw dicts, so a schema addition alone would never populate `cluster_id`; a clustering-run step after `dedup.deduplicate` inside `scrape_news.py` is the actual Phase 28 (or later) prerequisite, not something Phase 26 was ever going to deliver standalone. Phase 28's NEWSUI-05 degrades to faceting-only per the roadmap's own conditional.
- [Phase ?]: Phase 26 closed NO-GO: CLUS-09 satisfied via documented NO-GO branch; gate test quarantined via xfail(strict=True); Phase 28 producer-step prerequisite recorded
- [Phase ?]: 31-03: DOCS-04 satisfied via facet-semantics note (F-61 NO-GO on clustering), news.astro stale header comment drift-fixed
- [Phase 33-02, 2026-08-05]: dependabot.yml ships github-actions grouped, pip/npm ungrouped (F-115); zizmor wired into ci.yml behind a pipx-availability guard, never added to pipeline/requirements.txt (SEC-04); of the 8 baseline artipacked findings, 6 fixed via persist-credentials:false (ci.yml x3, deploy-on-code.yml, heartbeat.yml, r2-archive.yml), 2 accepted via inline suppression on news-pipeline.yml/cead-scraper.yml because both push via push-with-rebase.sh (F-105); zizmor provides zero coverage of SHA-pin regression (F-119) — check-sha-pins.sh remains the sole gate on that axis; FM-10's workflow_dispatch proof deferred to Plan 33-03 as a BLOCKING phase-close item.

## Phase 29 readiness (checked 2026-07-30, at Phase 28 close)

Moved verbatim to `archive/STATE-history-to-2026-11.md` on 2026-12-01.

## Operator Next Steps

**Phases 26 and 27 are CLOSED. Remaining v2.1 work: Phases 28 -> 29 -> 30 -> 31 -> 32 -> 33.**

- **NEXT: `/gsd:plan-phase 28`** (News Visualizer UI). Depends on Phase 27, which is complete — `computeNewsFacets()` ships and both news pages already consume it. Read § Phase 27 Outcome below before planning; it carries the module's published contract and four things Phase 28 must handle.
- **Phase 28** (News Visualizer UI): NEWSUI-05 **degrades to faceting-only** — Phase 26 returned NO-GO, so there is no clustering layer to visualize. Do not re-litigate; see the Phase 26 Outcome section above. Facets stay **query-param only** (`?family=&region=&window=`) over the existing `/news/` + `/es/noticias/` — never new indexable URLs.
- **Phase 29** (Map UX Design Loop) is independent of 27/28 and can be planned any time. Must run INLINE in the orchestrator session — `gsd-executor` has no BrowserOS tools. Constraints: `npx astro preview --port 4321 --host`, no viewport-resize (emulate mobile via a 375px iframe), screenshot paths without spaces, chain build+validate in one command. If BrowserOS MCP (`http://127.0.0.1:9200/mcp`) is unreachable: retry once, then mark 29 BLOCKED, skip 30 (hard-gated), and continue with 31/32/33.
- **Phase 30** starts only after 29's Fable-proxy acceptance gate.
- **Phases 31/32/33** close the milestone (docs, cron consistency, security posture).
- Phase 22-03 (GSC sitemap submission) remains a deferred human/manual task, carried forward but not part of v2.1.
