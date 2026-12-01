---
quick_id: 261130-sjd
slug: dependabot-security-alerts-site-npm
mode: quick
branch: deps/security-2026-11-30
---

# Quick 261130-sjd: clear the 41 open Dependabot alerts (all in site/package-lock.json)

## Targets (first patched versions from the alert API, 2026-11-30)

| Package | Rel | Now | Need >= |
|---|---|---|---|
| astro | direct (pinned exact) | 7.1.6 | 7.4.7 (use latest 7.x: 7.4.13, keep exact pin) |
| vitest / @vitest/mocker | direct dev | 4.1.10 | 4.1.12 (stay on v4 — v5 is a major, out of scope) |
| devalue | transitive | 5.9.0 | 5.9.3 |
| fast-uri | transitive | 3.1.5 | 3.1.9 |
| js-yaml | transitive | 4.3.1 | 4.3.2 |
| nanoid | transitive | <3.3.18 | 3.3.18 |
| sharp | transitive (override ^0.35.0) | 0.35.3 | 0.35.5 (raise override to ^0.35.5) |
| smol-toml | transitive | <=1.8.0 | 1.9.0 |
| source-map-js | transitive | 1.2.1 | 1.2.2 |
| svgo | transitive | 4.0.2 | 4.1.0 |
| vite | transitive | 8.2.x | 8.2.4 |
| zod | transitive | 4.4.3 | 4.6.6 |

Also in scope (safe, from open Dependabot PRs): `@astrojs/react` ^6.0.4 (#27, stay v6 — v7 is a
major), `@types/react-dom` ^19.2.5 (#30). OUT of scope: typescript 7 (#18), vitest 5, @astrojs/react 7.

CLAUDE.md stack constraint: Astro must stay >= 7.0.9 on the 7.x line; @astrojs/react 6.x with React 19.

## Task 1 — upgrade (work in site/)

1. `git switch -c deps/security-2026-11-30` from up-to-date master.
2. BASELINE before changing anything: `npx astro check 2>&1 | tail -5` (record error count; memory
   says ~8 pre-existing errors) and `npx vitest run 2>&1 | tail -5`.
3. Edit site/package.json: astro `7.4.13`; vitest `^4.1.12`; @astrojs/react `^6.0.4`;
   @types/react-dom `^19.2.5`; overrides.sharp `^0.35.5`.
4. `npm install` then `npm update` (refreshes transitive within existing ranges). Then confirm
   each table row with `npm ls <pkg> --all` (every resolved copy >= target). If a transitive copy
   is still below target because a parent pins it, add a scoped entry to `overrides` (only for
   that package, minimal range, e.g. `"devalue": "^5.9.3"`), reinstall, re-check.
5. `npm audit --omit=optional 2>&1 | tail -15` — report remaining findings, if any.

## Task 2 — verify (OneDrive: chain build+validate in ONE command, else dist/ vanishes)

- `npm ci && npm run build && node scripts/validate/all.mjs` → must pass (this is what CI runs).
- `npx vitest run` → same or better than baseline.
- `npx astro check` → error count must not exceed baseline.
- Spot check output: number of HTML pages in dist/ roughly equals what master produces (compare
  `find dist -name '*.html' | wc -l` with the build on master only if cheap; otherwise report count).

## Task 3 — commit

One commit on the branch, message:
`fix(deps): clear 41 Dependabot alerts — astro 7.4.13, vitest 4.1.12, transitive bumps`
Body: table of resolved versions. End with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
Do NOT push, do NOT open PRs, do NOT touch pipeline/ or .github/.
