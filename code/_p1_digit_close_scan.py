# -*- coding: utf-8 -*-
"""
P1 数字闭合 + 禁词扫描（只读，不改主稿）
用法：python scripts/_p1_digit_close_scan.py
输出：控制台报告；可用 > 重定向保存
"""
import re
from pathlib import Path

MD = Path(__file__).resolve().parent.parent / "Manuscript_P1_定稿_2026-12-01.md"
t = MD.read_text(encoding="utf-8")

abstract = re.search(r"## Abstract(.*?)## 1\. Introduction", t, re.S).group(1)
body_all = re.search(r"## 1\. Introduction(.*?)## Declarations", t, re.S).group(1)
refs     = re.search(r"## References(.*)$", t, re.S).group(1)

keep = []
for line in body_all.split("\n"):
    s = line.strip()
    if not s:
        continue
    if s.startswith("|") or s.startswith("#"):
        continue
    if s.startswith("**Table") or s.startswith("**Fig.") or s.startswith("*Note."):
        continue
    keep.append(s)
body_txt = "\n".join(keep)

print("=== 结构计数 ===")
print("摘要词数(空白切分):", len(abstract.split()), "| 上限 250")
print("正文散文词数(排除表行/标题/题注/表注):", len(body_txt.split()), "| 上限 3000")
print("参考文献条数:", len(re.findall(r"^\[\d+\]", refs, re.M)), "| 上限 50")
print("图题:", len(re.findall(r"\*\*Fig\.", t)), "| 表题:", len(re.findall(r"\*\*Table", t)))
print("待补声明 [TO BE COMPLETED]:", t.count("[TO BE COMPLETED"))

POS = {
    "18,095": r"18,095", "1,000": r"(?<![\d,])1,000(?![\d,])", "5.53%": r"5\.53%",
    "2.147": r"2\.147", "1.442": r"1\.442", "3.196": r"3\.196", "p<0.001": r"0\.001",
    "18,176": r"18,176", "10,324": r"10,324", "773": r"(?<![\d,])773(?![\d,])",
    "6,972": r"6,972", "798": r"(?<![\d,])798(?![\d,])",
    "2,550": r"2,550", "2,130": r"2,130", "101,481": r"101,481", "97.2%": r"97\.2%",
    "869": r"(?<![\d,])869(?![\d,])", "86.9%": r"86\.9%", "65.1%": r"65\.1%", "37.8%": r"37\.8%",
    "33 zero-event": r"33", "61": r"(?<![\d,])61(?![\d,])", "40": r"(?<![\d,])40(?![\d,])",
    "71": r"(?<![\d,])71(?![\d,])",
}
print("\n=== 关键数字出现次数（全文，含摘要/正文/图表注/声明）===")
for k, p in POS.items():
    print(f"  {k}: {len(re.findall(p, t))}")

NEG = ["18,098", "1,003", "17,095", "5.54%", "1.4292", "0.554", "0.724",
       "1.0033", "1.146", "0.5631", "18 098", "1003",
       "2.137", "1.436", "3.181", "0.000183", "tau1", "τ1", "95% interval", "2026-12-04"]
print("\n=== 审计链禁数命中（必须全 0）===")
hit = 0
for n in NEG:
    c = t.count(n)
    if c:
        hit += c
    print(f"  {n}: {c}" + ("   <-- 命中!" if c else ""))
print("  合计命中:", hit)

BANNED = ["Phase", "工作包", "go-no-go", "背书", "延伸许铭框架", "门禁", "淘汰", "救活",
          "递刀子", "first-ever", "first ever", "peculiar to this paper",
          "common to administrative", "cannot be answered", "we do not claim",
          "all six", "symbolic adoption", "substantive adoption"]
print("\n=== 禁词 / 自我消解 / 旧署名 命中 ===")
bh = 0
for b in BANNED:
    c = t.lower().count(b.lower())
    if c:
        bh += c
    print(f"  {b}: {c}" + ("   <-- 命中" if c else ""))
print("  合计命中:", bh)

print("\n=== 自我消解句式明细（供任务5逐条改写）===")
seen = set()
for pat in [r"[^.\n]*not identifiable[^.\n]*\.", r"[^.\n]*cannot be [a-z ]+[^.\n]*\.",
            r"[^.\n]*we do not [^.\n]*\.", r"[^.\n]*is not a [^.\n]*\."]:
    for m in re.finditer(pat, t):
        s = " ".join(m.group(0).split())
        if s not in seen:
            seen.add(s)
            print("  -", s[:260])

print("\n=== 守恒与算术核验 ===")
checks = [
    ("256*71", 256 * 71, 18176),
    ("18,176-18,095", 18176 - 18095, 81),
    ("6+5+70", 6 + 5 + 70, 81),
    ("10,324+6,972+798+1", 10324 + 6972 + 798 + 1, 18095),
    ("773+170+57", 773 + 170 + 57, 1000),
]
for name, val, exp in checks:
    print(f"  {name} = {val}  (预期 {exp})  {'OK' if val == exp else 'MISMATCH'}")
print(f"  1000/18095 = {1000/18095*100:.4f}%  (预期 5.53%)")
print(f"  869/1000 = {869/1000*100:.1f}%  (预期 86.9%)")
print(f"  100/773 = {100/773*100:.2f}%  (95/100 RH 在 SSA 的自我限定基准)")
