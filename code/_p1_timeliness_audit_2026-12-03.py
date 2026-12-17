# -*- coding: utf-8 -*-
"""核验 39/21 时效字段并复制到 P1/_work（只读源表，不修改源目录）。"""
from __future__ import annotations

import csv
import json
import shutil
from collections import Counter
from datetime import datetime
from pathlib import Path

P1 = Path(__file__).resolve().parent.parent
SRC = Path(
    r"D:/D/我的论文/全球卫生新博士课题/"
    r"WHO协作注册程序与中低收入国家药品注册时滞：2013–2026事件史分析/"
    r"data/src_PQ_CRP_2026H1.csv"
)
DST = P1 / "_work" / "timeliness_39_records_2026-12-03.csv"
OUT = P1 / "_work" / "timeliness_audit_2026-12-03.json"
COLUMN = "≤ or > 90 working days"

with SRC.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
values = [r[COLUMN].strip() for r in rows if r.get(COLUMN, "").strip()]
counts = Counter(values)
assert len(rows) == 39
assert len(values) == 39
assert counts == {"≤90": 21, ">90": 18}

shutil.copy2(SRC, DST)
meta = {
    "source_file": str(SRC),
    "source_mtime_local": datetime.fromtimestamp(SRC.stat().st_mtime).isoformat(timespec="seconds"),
    "audit_date": "2026-12-03",
    "field": COLUMN,
    "field_definition": "CRP list-batch administrative indicator comparing registration decision time with 90 working days; not an event-history duration",
    "total_rows": len(rows),
    "non_empty": len(values),
    "le90": counts["≤90"],
    "gt90": counts[">90"],
    "copied_to": str(DST),
    "existing_result_file": str(SRC.parent.parent / "02_框架与数据准备_2026-11-06" / "res_90wd.csv"),
}
OUT.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
print("WROTE", DST, OUT)
