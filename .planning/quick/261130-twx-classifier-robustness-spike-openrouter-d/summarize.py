"""Summarise quick 261130-twx outputs into RESULTS.md (offline, no network).

LLM rows (ab/run-*.json) and decision rows (dec/decisions-*.json) are both scored
with eval_classifier.score_fidelity, so family/not_crime match the FID-02 baseline.
Gates are the ones declared in 261130-twx-PLAN.md before measuring.
"""
from __future__ import annotations

import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
REPO = HERE.parent.parent.parent
sys.path.insert(0, str(REPO))
from pipeline.experiments import eval_classifier as ev  # noqa: E402

GOLDEN = REPO / "pipeline" / "tests" / "fixtures" / "golden_set_v3.json"
TH = ev.DECISION_CONF_THRESHOLD
NOISE = 0.13  # R4: confidence drifts up to 0.13 between runs (OpenRouter docs)


def p95(xs):
    xs = sorted(x for x in xs if x is not None)
    return xs[min(len(xs) - 1, int(0.95 * len(xs)))] if xs else None


def calib(rows, correct_key, conf_key):
    hits = [r[conf_key] for r in rows if r.get(correct_key) and r.get(conf_key) is not None]
    errs = [r[conf_key] for r in rows if r.get(correct_key) is False and r.get(conf_key) is not None]
    hi = [r for r in rows if (r.get(conf_key) or 0) >= TH]
    hi_ok = sum(1 for r in hi if r.get(correct_key))
    return {
        "n": len(hits) + len(errs),
        "errors": len(errs),
        "errors_hi": sum(1 for c in errs if c >= TH),
        "errors_hi_robust": sum(1 for c in errs if c >= TH + NOISE),
        "mean_conf_hits": round(sum(hits) / len(hits), 3) if hits else None,
        "mean_conf_errors": round(sum(errs) / len(errs), 3) if errs else None,
        "coverage_hi": len(hi),
        "precision_hi": round(hi_ok / len(hi), 3) if hi else None,
    }


def main() -> int:
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    v2_ids = ev.load_v2_ids(ev.DEFAULT_GOLDEN)
    uncontested = v2_ids["labelled"] - ev.CONTESTED_V2

    # ---------------- LLM rows ----------------
    llm_rows = []
    baseline = None
    for f in sorted((HERE / "ab").glob("run-*.json")):
        c = json.loads(f.read_text(encoding="utf-8"))
        s = ev.score_fidelity(c, golden, v2_ids)
        lat = [r.get("latency_ms") for r in c["per_item"]]
        row = {
            "model": c["model"],
            "family": s["v2_uncontested"]["family_correct"],
            "commune": s["v2_uncontested"]["commune_correct"],
            "not_crime": s["not_crime"]["rejected"],
            "not_crime_total": s["not_crime"]["total"],
            "parse_errors": c["parse_errors"],
            "transient": c.get("transient", 0),
            "api_errors": c.get("api_errors", 0),
            "p95_ms": p95(lat),
            "spend": c["spend_usd"],
            "status": c["status"],
        }
        row["gate_p2"] = (
            row["family"] >= 40 and row["not_crime"] >= 19 and row["parse_errors"] == 0
            and row["transient"] == 0 and row["status"] == "COMPLETE"
            and (row["p95_ms"] or 1e9) < ev.classifier_mod.REQUEST_TIMEOUT_S * 1000
        )
        llm_rows.append(row)
        if c["model"] == "deepseek/deepseek-v4.1-flash":
            baseline = c

    base_map = {r["id"]: r for r in baseline["per_item"]} if baseline else {}

    # ---------------- decision rows ----------------
    dec_rows = []
    for f in sorted((HERE / "dec").glob("decisions-*.json")):
        c = json.loads(f.read_text(encoding="utf-8"))
        s = ev.score_fidelity(c, golden, v2_ids)
        items = c["per_item"]
        labelled = [r for r in items if "family_match" in r]
        unc = [r for r in labelled if r["id"] in uncontested]
        fam_cal = calib(labelled, "family_match", "family_conf")
        crime_cal = calib(items, "crime_correct", "crime_conf")

        # Verifier role vs the baseline LLM: confirm = crime & same family & conf >= TH.
        llm_ok_escalated = llm_err_caught = llm_err_total = llm_ok_total = 0
        nc_llm_accepted = nc_caught = 0
        dmap = {r["id"]: r for r in items}
        for gid, b in base_map.items():
            d = dmap.get(gid)
            if d is None or "crime_noul" not in d:
                continue
            gt = next(it["ground_truth"] for it in golden if it["id"] == gid)
            # labelled rows: status ok = accepted (low_conf = rejected); unlabelled rows
            # carry status "null_item" and use rejected_in_prod (run_full semantics).
            llm_accepted = b.get("status") in ("ok", "null_item") and not b.get("rejected_in_prod")
            if not llm_accepted:
                continue
            confirm = (
                (d["crime_noul"] or 0) >= 0.5 and d.get("predicted_family") == b.get("predicted_family")
                and (d.get("family_conf") or 0) >= TH
            )
            if gt.get("family") is None:  # LLM published a non-crime item
                nc_llm_accepted += 1
                nc_caught += 0 if confirm else 1
            elif b.get("family_match"):
                llm_ok_total += 1
                llm_ok_escalated += 0 if confirm else 1
            else:
                llm_err_total += 1
                llm_err_caught += 0 if confirm else 1

        row = {
            "model": c["model"],
            "served_model": next((r.get("served_model") for r in items if r.get("served_model")), None),
            "family": s["v2_uncontested"]["family_correct"],
            "not_crime": s["not_crime"]["rejected"],
            "not_crime_total": s["not_crime"]["total"],
            "region_unc": sum(1 for r in unc if r.get("region_match")),
            "region_all": f"{sum(1 for r in labelled if r.get('region_match'))}/{len(labelled)}",
            "crime_acc": f"{sum(1 for r in items if r.get('crime_correct'))}/{len(items)}",
            "fam_cal": fam_cal,
            "crime_cal": crime_cal,
            "verifier": {
                "llm_ok_escalated": f"{llm_ok_escalated}/{llm_ok_total}",
                "llm_err_caught": f"{llm_err_caught}/{llm_err_total}",
                "nc_published_caught": f"{nc_caught}/{nc_llm_accepted}",
                "_esc_rate": (llm_ok_escalated / llm_ok_total) if llm_ok_total else None,
            },
            "refusals": c.get("refusals", 0),
            "api_errors": c.get("api_errors", 0),
            "p95_ms": c.get("p95_latency_ms"),
            "spend": c["spend_usd"],
            "status": c["status"],
        }
        row["gate_p1b"] = row["family"] >= 36 and row["not_crime"] >= 19 and row["status"] == "COMPLETE"
        fam_prec = fam_cal["precision_hi"] or 0
        crime_prec = crime_cal["precision_hi"] or 0
        esc = row["verifier"]["_esc_rate"]
        row["gate_p1a"] = (
            fam_prec >= 0.95 and crime_prec >= 0.95 and esc is not None and esc <= 0.05
            and row["status"] == "COMPLETE"
        )
        dec_rows.append(row)

    out = {"llm": llm_rows, "decisions": dec_rows}
    (HERE / "results.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    L = ["## P2 + baseline — LLMs (chat completions, production prompt)", "",
         "| model | family /41 | commune /41 | not_crime /24 | parse_err | transient | p95 ms | spend USD | status | gate P2 |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for r in llm_rows:
        L.append(f"| {r['model']} | {r['family']} | {r['commune']} | {r['not_crime']} | {r['parse_errors']} | "
                 f"{r['transient']} | {r['p95_ms']} | {r['spend']} | {r['status']} | {'GO' if r['gate_p2'] else 'NO-GO'} |")
    L += ["", "## P1 — decision models (/api/alpha/decisions)", "",
          "| model | family /41 | not_crime /24 | region /41 | crime acc /79 | fam conf hit/err | fam err >=0.8 (>=0.93) | fam prec@0.8 (cov) | crime err >=0.8 | crime prec@0.8 | verifier: LLM-ok escalated | LLM-err caught | non-crime published caught | p95 ms | spend USD | P1(b) | P1(a) |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in dec_rows:
        fc, cc, v = r["fam_cal"], r["crime_cal"], r["verifier"]
        L.append(
            f"| {r['model']} | {r['family']} | {r['not_crime']} | {r['region_unc']} | {r['crime_acc']} | "
            f"{fc['mean_conf_hits']}/{fc['mean_conf_errors']} | {fc['errors_hi']} ({fc['errors_hi_robust']}) | "
            f"{fc['precision_hi']} ({fc['coverage_hi']}/{fc['n']}) | {cc['errors_hi']} | {cc['precision_hi']} | "
            f"{v['llm_ok_escalated']} | {v['llm_err_caught']} | {v['nc_published_caught']} | {r['p95_ms']} | {r['spend']} | "
            f"{'GO' if r['gate_p1b'] else 'NO-GO'} | {'GO' if r['gate_p1a'] else 'NO-GO'} |"
        )
    (HERE / "results-tables.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
