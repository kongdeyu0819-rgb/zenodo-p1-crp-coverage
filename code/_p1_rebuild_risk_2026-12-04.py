# -*- coding: utf-8 -*-
"""C-2 重建风险集（2026-12-04）。

原则（对齐指导 §1 + 红线）：
  * 只修正 8 条 2026H1 记录的 exit：用原始 crp_registrations_all.csv 的 date 列
    （正确 MM/DD）替换派生风险集里被 parse_caliber(mode=C) 按 DD/MM 误解析的值。
    不碰其余 364 条历史歧义日期（它们仍按既有 mode C 口径，保 1000/18095 锁定数字）。
  * exit 修正后重算 dur / dur0_pq / dur0_crp / exit_beyond_snap。
  * T = (SNAP - origin).days；HA809 的 origin=PQ日2026-03-31 晚于快照 -> T=-96，
    这是"窗口内无风险时间"的结构事实，clip 到 0（与 e0 的 clip(lower=0) 同手法），
    不改 origin / PQ日 / event 等任何数据事实。
  * 事件数仍 1000、行数仍 18095、max(exit) <= 2026-10-08、T>=0 全表成立。

输入：原始 crp_registrations_all.csv（MM/DD 真值）、备份 timescale_riskset.csv
输出：覆盖上游 timescale_riskset.csv（备份在 P1/_work/backup_round2_2026-12-04/）
"""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

P1 = Path(__file__).resolve().parent.parent
BASE = Path(r"D:/D/我的论文/全球卫生新博士课题")
ARCH = BASE / "WHO协作注册程序与中低收入国家药品注册时滞：2013–2026事件史分析/data"
RISK = (
    BASE / "WHO协作注册程序与中低收入国家药品注册时滞：2013–2026事件史分析/"
    "02_框架与数据准备_2026-11-06/timescale_riskset.csv"
)
SNAP = date(2025, 12, 25)
W = date(2013, 1, 10)

# 8 条目标记录：风险集 (pq, iso3) -> 原始表 (pq, country)（原始表 iso3 列为空）
TARGETS = {
    ("HA792", "ZWE"): ("HA792", "Zimbabwe"),
    ("HA809", "TZA"): ("HA809", "United Republic of Tanzania"),
    ("MA146", "TZA"): ("MA146", "United Republic of Tanzania"),
    ("MA147", "TZA"): ("MA147", "United Republic of Tanzania"),
    ("TB411", "TZA"): ("TB411", "United Republic of Tanzania"),
    ("RH065", "ZMB"): ("RH065", "Zambia"),
    ("TB388", "ZMB"): ("TB388", "Zambia"),
    ("RH106", "ZMB"): ("RH106", "Zambia"),
}
SRC2KEY = {v: k for k, v in TARGETS.items()}


def d(s: str) -> date:
    return date.fromisoformat(s)


# 1. 从原始表读 8 条真值 date（MM/DD 已解析为 ISO）
truth: dict[tuple[str, str], date] = {}
with (ARCH / "crp_registrations_all.csv").open(encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        sk = (r["pq"], r["country"])
        if sk in SRC2KEY and r.get("date", "").strip():
            truth[SRC2KEY[sk]] = d(r["date"].strip()[:10])
assert len(truth) == 8, f"expected 8 truth dates, got {len(truth)}: {truth}"

# 2. 读风险集
with RISK.open(encoding="utf-8-sig", newline="") as f:
    rd = csv.DictReader(f)
    cols = rd.fieldnames
    rows = list(rd)
assert len(rows) == 18_095 and len(cols) == 29

n_exit = n_dur = n_T = 0
csv_rows = []
touched = []
for r in rows:
    k = (r["pq"], r["iso3"])
    if k in TARGETS and r["event"] == "1":
        old_exit = r["exit"]
        new_exit = truth[k].isoformat()
        assert new_exit != old_exit, (k, old_exit, new_exit)
        # 事件必须仍在 origin 之后（否则破坏 1000 事件）
        assert d(new_exit) > d(r["origin"]), (k, new_exit, r["origin"])
        r["exit"] = new_exit
        r["dur"] = str((d(new_exit) - d(r["origin"])).days)
        r["dur0_pq"] = str((d(new_exit) - d(r["pq_date_raw"])).days) if r["pq_date_raw"] else ""
        r["dur0_crp"] = str((d(new_exit) - d(r["entry0"])).days) if r["entry0"] else ""
        r["exit_beyond_snap"] = "1" if d(new_exit) > SNAP else "0"
        n_exit += 1
        n_dur += 1
        touched.append((k[0], k[1], old_exit, new_exit, r["dur"]))
    # T<0 clip 到 0（窗口内无风险时间；不改任何数据事实）
    if r.get("T", "").strip():
        tv = float(r["T"])
        if tv < 0:
            r["T"] = "0"
            n_T += 1
    csv_rows.append(r)

assert n_exit == 8, n_exit
assert n_T == 1, f"expected 1 T<0 clip (HA809), got {n_T}"

# 3. 断言
events = sum(1 for r in csv_rows if r["event"] == "1")
mx = max(r["exit"] for r in csv_rows)
negT = sum(1 for r in csv_rows if r.get("T", "").strip() and float(r["T"]) < 0)
print("=== 重建后断言 ===")
print("rows", len(csv_rows), "cols", len(cols))
print("events", events, "(expect 1000)")
print("max(exit)", mx, "<= 2026-10-08:", mx <= "2026-10-08")
print("T<0 rows", negT, "(expect 0)")
print("T-clipped rows", n_T)
print("2026-12-04 in exit", sum(1 for r in csv_rows if r["exit"] == "2026-12-04"))
print("=== 8 条修正 (pq,iso,old->new,dur) ===")
for t in touched:
    print("  ", t)
assert events == 1000
assert mx <= "2026-10-08"
assert negT == 0

# 4. 写回
with RISK.open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(csv_rows)
print("WROTE", RISK)
