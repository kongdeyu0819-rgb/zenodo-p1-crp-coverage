# -*- coding: utf-8 -*-
"""C-2 重跑主表（2026-12-04）：从重建后的 timescale_riskset.csv 重跑。

复刻 rerun_timescale_analysis.py 的拟合设定（严格同源）：
  - Cox 分层 reg+cohort, penalizer 0, reference OT, 指示 HA/MA/RH/TB
  - 全期四系数 + 分段（全期/0-12m/12-36m/>36m）RH，model_based + cluster_pq
  - 三件套 CIF(τ1)/RMST(τ1)/converter-conditional quantiles：三层 A_full/B_pq_tau1/C_pq_all
  - Schoenfeld km/rank/log 诊断（Table 3 用）
写入上游结果目录 res_timescale_main.csv / res_segmented_cox.csv /
res_segmented_by_line.csv / res_integrals.csv，并输出 P1/_work/main_rerun_2026-12-04.json。
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from lifelines import CoxPHFitter, KaplanMeierFitter
from lifelines.statistics import proportional_hazard_test
from lifelines.utils import restricted_mean_survival_time

P1 = Path(__file__).resolve().parent.parent
RISK = (
    Path(r"D:/D/我的论文/全球卫生新博士课题")
    / "WHO协作注册程序与中低收入国家药品注册时滞：2013–2026事件史分析"
    / "02_框架与数据准备_2026-11-06/timescale_riskset.csv"
)
OUTDIR = RISK.parent

W = pd.Timestamp("2013-01-10")
SNAP = pd.Timestamp("2025-12-25")
TAU1_DAYS = 3 * 365.25
MONTH_DAYS = 365.25 / 12.0
SEGMENTS = [("全期", 0.0, float("inf")),
            ("0-12m", 0.0, 12 * MONTH_DAYS),
            ("12-36m", 12 * MONTH_DAYS, 36 * MONTH_DAYS),
            (">36m", 36 * MONTH_DAYS, float("inf"))]
PENALIZER = 0.0
STRATA = ["reg", "cohort"]
LINES = ["HA", "MA", "RH", "TB"]
ALL_LINES = ["HA", "MA", "OT", "RH", "TB"]

rs = pd.read_csv(RISK, encoding="utf-8-sig")
# 解析日期列（重建后 exit 已是 ISO 字符串）
for c in ["origin", "entry", "exit", "pq_date_raw", "entry0"]:
    rs[c] = pd.to_datetime(rs[c], errors="coerce")
assert len(rs) == 18095 and int(rs["event"].sum()) == 1000


def make_segment(d, lo, hi):
    s = d[d["dur"] > lo].copy()
    s["stop"] = np.minimum(s["dur"].astype(float), hi) - lo if np.isfinite(hi) \
        else s["dur"].astype(float) - lo
    s["seg_event"] = ((s["event"] == 1) &
                      (s["dur"].astype(float) <= hi)).astype(int) if np.isfinite(hi) \
        else s["event"].astype(int)
    return s[s["stop"] > 0].copy()


def fit_cox(d, label, cluster=None):
    cols = ["stop", "seg_event", "reg", "cohort"] + ["ln_" + x for x in LINES]
    if cluster:
        cols.append(cluster)
    cph = CoxPHFitter(penalizer=PENALIZER, l1_ratio=0.0)
    kw = dict(duration_col="stop", event_col="seg_event", strata=STRATA)
    if cluster:
        kw["cluster_col"] = cluster
    cph.fit(d[cols], **kw)
    r = cph.summary.loc["ln_RH"]
    return {"segment": label, "aHR": float(r["exp(coef)"]),
            "ci_lo": float(r["exp(coef) lower 95%"]),
            "ci_hi": float(r["exp(coef) upper 95%"]),
            "p": float(r["p"]), "ln_RH": float(r["coef"]),
            "n": int(len(d)), "ev": int(d["seg_event"].sum()),
            "concordance": float(cph.concordance_index_),
            "se_type": "cluster_pq" if cluster else "model_based"}


pq = rs[rs["bind"] == "PQ"].copy()
# ---- 全期四系数（model_based）----
full = make_segment(pq, 0.0, float("inf"))
cph = CoxPHFitter(penalizer=PENALIZER, l1_ratio=0.0)
cph.fit(full[["stop", "seg_event", "reg", "cohort"] + ["ln_" + x for x in LINES]],
        duration_col="stop", event_col="seg_event", strata=STRATA)
main = []
for v in ["ln_HA", "ln_MA", "ln_RH", "ln_TB"]:
    r = cph.summary.loc[v]
    main.append({"term": v, "coef": float(r["coef"]), "HR": float(r["exp(coef)"]),
                 "ci_lo": float(r["exp(coef) lower 95%"]),
                 "ci_hi": float(r["exp(coef) upper 95%"]), "p": float(r["p"])})
mdf = pd.DataFrame(main)
mdf["n"] = len(full); mdf["ev"] = int(full["seg_event"].sum())
mdf["penalizer"] = PENALIZER; mdf["strata"] = "+".join(STRATA)
mdf["concordance"] = float(cph.concordance_index_)
mdf.to_csv(OUTDIR / "res_timescale_main.csv", index=False, encoding="utf-8-sig")

# ---- 分段 RH（model_based + cluster_pq）----
seg_rows = []
by_line_rows = []
for label, lo, hi in SEGMENTS:
    s = make_segment(pq, lo, hi)
    for cluster in [None, "pq"]:
        seg_rows.append(fit_cox(s, label, cluster))
    # by_line 全四线（model_based）
    cph_s = CoxPHFitter(penalizer=PENALIZER, l1_ratio=0.0)
    cols = ["stop", "seg_event", "reg", "cohort"] + ["ln_" + x for x in LINES]
    cph_s.fit(s[cols], duration_col="stop", event_col="seg_event", strata=STRATA)
    for v in ["ln_HA", "ln_MA", "ln_RH", "ln_TB"]:
        r = cph_s.summary.loc[v]
        seg_en = {"全期": "full", "0-12m": "0-12m",
                  "12-36m": "12-36m", ">36m": ">36m"}[label]
        by_line_rows.append({"segment": seg_en, "term": v,
                             "aHR": float(r["exp(coef)"]),
                             "ci_lo": float(r["exp(coef) lower 95%"]),
                             "ci_hi": float(r["exp(coef) upper 95%"]),
                             "p": float(r["p"]), "n": len(s),
                             "ev": int(s["seg_event"].sum()),
                             "penalizer": PENALIZER, "strata": "+".join(STRATA),
                             "se_type": "model_based",
                             "risk_set_id": "C_PQ/10324/tau1/773"})
seg = pd.DataFrame(seg_rows)
seg["penalizer"] = PENALIZER; seg["strata"] = "+".join(STRATA)
seg["threshold"] = 1.10; seg["threshold_inv"] = 1.0 / 1.10
seg.to_csv(OUTDIR / "res_segmented_cox.csv", index=False, encoding="utf-8-sig")
pd.DataFrame(by_line_rows).to_csv(OUTDIR / "res_segmented_by_line.csv", index=False, encoding="utf-8-sig")

# ---- 三件套 ----
layers = {"A_full": rs,
          "B_pq_tau1": pq[pq["tau1_in"] == 1].copy(),
          "C_pq_all": pq}
integ = []
for layer, dd in layers.items():
    for ln in ALL_LINES:
        g = dd[dd["line"] == ln]
        if len(g) == 0:
            continue
        kmf = KaplanMeierFitter()
        kmf.fit(g["dur"].astype(float), event_observed=g["event"])
        s_tau = float(np.asarray(kmf.predict(TAU1_DAYS)).ravel()[0])
        cif = 1.0 - s_tau
        rmst = float(restricted_mean_survival_time(kmf, t=TAU1_DAYS))
        ev = g[g["event"] == 1]["dur"].astype(float)
        q = ev.quantile([0.25, 0.5, 0.75]) if len(ev) else pd.Series([np.nan] * 3, index=[0.25, 0.5, 0.75])
        integ.append({"layer": layer, "line": ln, "n": len(g),
                      "events": int(g["event"].sum()),
                      "at_risk_tau1": int((g["dur"].astype(float) >= TAU1_DAYS).sum()),
                      "CIF_tau1_pct": round(cif * 100, 4),
                      "RMST_tau1_days": round(rmst, 2),
                      "RMST_tau1_years": round(rmst / 365.25, 4),
                      "q25_events_days": round(float(q.loc[0.25]), 1) if len(ev) else np.nan,
                      "q50_events_days": round(float(q.loc[0.5]), 1) if len(ev) else np.nan,
                      "q75_events_days": round(float(q.loc[0.75]), 1) if len(ev) else np.nan,
                      "tau1_days": TAU1_DAYS})
pd.DataFrame(integ).to_csv(OUTDIR / "res_integrals.csv", index=False, encoding="utf-8-sig")

# ---- Schoenfeld（Table 3 km/rank/log）----
def schoenfeld(d):
    cols = ["stop", "seg_event", "reg", "cohort"] + ["ln_" + x for x in LINES]
    c = CoxPHFitter(penalizer=PENALIZER)
    c.fit(d[cols], duration_col="stop", event_col="seg_event", strata=STRATA)
    out = {}
    for tf in ["km", "rank", "log"]:
        try:
            r = proportional_hazard_test(c, d[cols], time_transform=tf)
            for v in ["ln_HA", "ln_MA", "ln_RH", "ln_TB"]:
                out.setdefault(v, {})[tf] = float(r.summary.loc[v, "p"])
        except Exception as e:
            print("schoenfeld", tf, "ERR", str(e)[:80])
    return out

scho = schoenfeld(full)

# ---- 输出摘要 JSON ----
summary = {
    "rebuild_date": "2026-12-04",
    "rows": len(rs), "events": int(rs["event"].sum()),
    "max_exit": str(rs["exit"].max().date()),
    "main": mdf.set_index("term").to_dict("index"),
    "segmented": seg.to_dict("records"),
    "integrals": integ,
    "schoenfeld": scho,
}
(P1 / "_work" / "main_rerun_2026-12-04.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2, default=str), encoding="utf-8")

print("=== 全期四系数 ===")
for _, r in mdf.iterrows():
    print(f"  {r['term']}: HR={r['HR']:.4f} ({r['ci_lo']:.4f}-{r['ci_hi']:.4f}) p={r['p']:.6g}")
print("=== 分段 RH ===")
for r in seg_rows:
    print(f"  {r['segment']:6s} {r['se_type']:12s}: aHR={r['aHR']:.4f} "
          f"({r['ci_lo']:.4f}-{r['ci_hi']:.4f}) p={r['p']:.6g} n={r['n']} ev={r['ev']}")
print("=== Schoenfeld (Table 3) ===")
for v, dct in scho.items():
    print(" ", v, {k: round(x, 4) for k, x in dct.items()})
print("=== CIF/RMST C_pq_all ===")
for x in integ:
    if x["layer"] == "C_pq_all":
        print(f"  {x['line']}: CIF={x['CIF_tau1_pct']}% RMST={x['RMST_tau1_years']}y P50={x['q50_events_days']}d")
print("WROTE results ->", OUTDIR)
