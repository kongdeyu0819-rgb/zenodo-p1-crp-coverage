# -*- coding: utf-8 -*-
"""
P1 终审校验（任务8）
1) 读回 docx：段落/表格/图片/字体/表格内容
2) md ↔ docx 同源一致性：主稿关键句逐条在 docx 命中
3) 降 AI 味终审：元话语/机器腔/破折号/重复句式扫描
4) 禁词与旧口径零命中复查
用法：python scripts/_p1_final_verify.py
"""
import re
from pathlib import Path
from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "Manuscript_P1_定稿_2026-12-01.md"
DOCX = ROOT / "Manuscript_P1_定稿_2026-12-01.docx"

md = MD.read_text(encoding="utf-8")
doc = Document(DOCX)

# ---------- 1) docx 结构 ----------
paras = [p.text for p in doc.paragraphs]
tables = doc.tables
# 图片：统计 inline shapes
n_shapes = len(doc.inline_shapes)
print("=== 1) DOCX 结构 ===")
print("段落数:", len(paras))
print("表格数:", len(tables), "| 各表行列:", [(len(t.rows), len(t.columns)) for t in tables])
print("嵌入图片数(inline_shapes):", n_shapes)

# 字体抽查
fonts = set()
for p in doc.paragraphs[:40]:
    for r in p.runs:
        rPr = r._element.find(qn("w:rPr"))
        if rPr is not None:
            rf = rPr.find(qn("w:rFonts"))
            if rf is not None:
                fonts.add((rf.get(qn("w:ascii")), rf.get(qn("w:eastAsia"))))
print("字体组合(ascii, eastAsia) 抽查:", sorted(f for f in fonts if f[0]))

# 表格内容首行
for ti, t in enumerate(tables, 1):
    head = " | ".join(c.text for c in t.rows[0].cells)
    print(f"  表{ti} 表头: {head[:90]}")

# ---------- 2) md ↔ docx 同源一致性 ----------
all_text = "\n".join(paras) + "\n" + "\n".join(
    " | ".join(c.text for c in row.cells) for t in tables for row in t.rows
)
KEY_SENTENCES = [
    "Inequality in recorded medicine-registration coverage",
    "What was already known is that regulatory reliance",
    "We add a reproducible measurement in this setting",
    "WHO CRP secretariat should publish one field dictionary",
    "National regulatory authorities should report institutional availability",
    "The list leaves three explanations observationally equivalent",
    "Not applicable. This study is a secondary analysis of publicly available administrative registration records",
    "is not human-subject research, so disaggregation by age and sex",
    "The authors declare no competing interests.",
    "Individual CRediT roles are also recorded in the online submission system.",
    "Hy4 (Tencent Hunyuan)",
    "not an adoption effect, and comparisons describe recorded timing",
    "institutional guidance sets a 90-working-day target",
    "unify pathway fields and definitions, publish snapshot dates",
    "18,095", "1,000", "5.53%", "2.147", "1.442", "3.196",
    "Recorded events are concentrated in a few countries and in sub-Saharan Africa.",
    "In the prequalification-bound layer (10,324 pairs / 773 events), cumulative incidence at τ₁ lay between 3.66% and 8.39%",
]
print("\n=== 2) md↔docx 同源一致性（关键句命中）===")
miss = 0
for k in KEY_SENTENCES:
    in_md = k in md
    in_dx = k in all_text
    flag = "OK" if (in_md and in_dx) else "MISS"
    if flag == "MISS":
        miss += 1
    print(f"  [{flag}] md={in_md} docx={in_dx}  {k[:62]}")
print("  未命中数:", miss)

# 图题表题在 docx 中
print("\n  图题/表题命中:")
for label in ["Fig. 1.", "Fig. 2.", "Fig. 3.", "Table 1.", "Table 2.", "Table 3."]:
    print(f"    {label}: {'OK' if label in all_text else 'MISS'}")

# ---------- 3) 降 AI 味终审 ----------
print("\n=== 3) 降 AI 味终审 ===")
BAD = [
    r"It is worth noting", r"It is important to note", r"delve into",
    r"本文旨在", r"值得注意的是", r"需要指出的是", r"综上所述",
    r"In conclusion, it can be seen", r"a testament to", r"underscores the importance",
    r"crucial role", r"pivotal", r"landscape of", r"navigate the",
    r"交稿前请", r"即使 AI", r"AI 审查", r"as an AI", r"语言模型",
]
hit_bad = 0
for pat in BAD:
    c = len(re.findall(pat, md, re.I))
    if c:
        hit_bad += c
        print(f"  [命中 {c}] {pat}")
print("  机器腔/元话语命中合计:", hit_bad)

# 正文 em dash（—，非数字区间的 en dash –）
body = re.search(r"## 1\. Introduction(.*?)## Declarations", md, re.S).group(1)
em = len(re.findall(r"—", body))
print("  正文 U+2014 em dash 数:", em, "（0 为佳；占位符中的破折号不计）")

# 重复句式密度：句首词重复
sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", body) if len(s.strip()) > 3]
first3 = {}
for s in sentences:
    key = " ".join(re.findall(r"[A-Za-z]+", s)[:3]).lower()
    if key:
        first3[key] = first3.get(key, 0) + 1
reps = {k: v for k, v in first3.items() if v >= 3}
print("  三词句首重复≥3次:", reps if reps else "无")
print("  正文句数:", len(sentences))

# 本轮新增/改写段落的自然度关键项
print("\n  本轮改写段落要点检查:")
edits = {
    "政策段责任主体": "WHO CRP secretariat" in md and "National regulatory authorities" in md,
    "政策段可执行动作": "field dictionary" in md and "version number" in md and "censoring rule" in md,
    "伦理结论明确": "No ethical approval or waiver was required" in md and "not subject to institutional review" in md,
    "引用修正": "regulator-perceived time savings" in md,
    "无 China 替代多边机制表述": not re.search(r"China.{0,40}(replace|substitut|alternativ).{0,30}(multilateral|mechanism)", md, re.I),
}
for k, v in edits.items():
    print(f"    {'OK' if v else 'CHECK'}: {k}")

# ---------- 4) 禁词/旧口径 ----------
print("\n=== 4) 禁词与旧口径零命中复查 ===")
NEG = ["18,098", "1,003", "17,095", "5.54%", "1.4292", "all six authors",
       "2.137", "1.436", "3.181", "0.000183", "tau1", "τ1", "95% interval",
       "Phase", "工作包", "go-no-go", "背书", "门禁", "递刀子",
       "cannot be answered", "we do not claim", "common to administrative"]
neg_hit = sum(md.count(n) for n in NEG)
for n in NEG:
    if md.count(n):
        print("  [命中]", n, md.count(n))
print("  合计:", neg_hit, "（0 为通过）")
print("  not identifiable 残留:", md.count("not identifiable"), "（=1，仅 Methods 技术句）")
