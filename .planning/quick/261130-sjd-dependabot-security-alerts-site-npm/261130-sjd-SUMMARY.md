---
quick_id: 261130-sjd
status: complete
commit: d7879ab (PR #62, squash)
---

# Quick 261130-sjd: clear the 41 Dependabot alerts — SUMMARY

## Outcome
- Open Dependabot alerts: 41 → **0** (1 critical, 17 high, 17 moderate, 6 low; all were in site/package-lock.json).
- Live: Cloudflare Pages reported "Deploy successful" for d7879ab. Production serves it: the /map/ bundles changed
  (MapIsland.BuhS_Uvb → Dl6ZKDnS, client.B2QVrJOL → BY5D5UNY), and /, /es/, /map/, /news/ and /is-santiago-safe/ all return 200.

## What changed
- astro 7.1.6 → 7.4.13, vitest/@vitest/mocker 4.1.12, @astrojs/react 6.0.6, @types/react + @types/react-dom 19.3 (a peer pair),
  plus transitive bumps: devalue 5.9.4/6.0.4, fast-uri 3.1.9, js-yaml 4.3.2, nanoid 3.3.20, sharp 0.35.6, smol-toml 1.9.1,
  source-map-js 1.3.0, svgo 4.1.0, vite 8.4.0, zod 4.6.7.
- Overrides: sharp ^0.35.5, fast-uri ^3.1.9, and devalue ^5.9.3 scoped to @astrojs/react.
- `.nvmrc` and `site/.nvmrc` moved 22.12.0 → 22.23.5, because astro ≥ 7.4.7 requires Node ≥ 22.23.4.
- CLAUDE.md stack/version facts updated.

## Deviations
- The first executor attempt was blocked by Node 22.23.2 on the local machine. The orchestrator finished the task with a
  checksum-verified portable Node 22.23.5 kept in the session scratchpad.
- npm 10.9.x crashes with "reading 'edgesOut'" when resolving the vitest ≥ 4.1.11 peers, so the lockfile was generated
  with `npx npm@11.21.2 install`. npm 10 `npm ci` accepts it, both locally and in CI.
  The executor's `--legacy-peer-deps` lockfile was discarded.
- esbuild/rollup are absent from the lockfile by design: vite 8 uses rolldown.

## Verify (real output)
- Local, Node 22.23.5:
  - `npm audit`: 0 vulnerabilities.
  - `npm ci` + build + validate/all.mjs: 19/19.
  - vitest: 212/212.
  - astro check: 0 errors, 0 warnings, 48 hints (baseline 0/0/48).
  - dist sitemap: 833 URLs, the same as production.
- PR #62 CI:
  - Frontend job: resolved .nvmrc as 22.23.5; 834 pages built; 19/19 validators.
  - Pipeline pytest: pass.
  - Lint workflows: pass.

## Related (same session)
- Merged Dependabot PRs #52 (setup-python/setup-node 7.1.0), #36 lxml 6.1.3, #26 python-dotenv 1.2.3 and #31 scipy floor.
  #35 pydantic 2.13.5 is waiting on a Dependabot rebase.
- Closed as superseded by #62: #56 #55 #54 #51 #50 #48 #42 #38 #33 #30 #28 #27. #41 and #40 had already closed.
- Held, not merged: #37 openai 2.53 → 3.7 (major version; it runs the production news classifier) and #18 typescript 7 (major version).
