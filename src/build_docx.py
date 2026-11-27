# -*- coding: utf-8 -*-
"""生成《华为英语测评·题库与听力特训》Word 文档"""
import os, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content_listening as L
import content_reading as R
import content_speaking_part1 as P1
import content_speaking_part2 as P2
import content_speaking_final as SF
import content_keywords_simple as KS
import content_speaking_all as SA
import content_speaking_outline as O

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "huawei-english-assessment.docx")

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0xB0, 0x1C, 0x2E)     # 华为红
MUTED = RGBColor(0x60, 0x60, 0x60)
GREEN = RGBColor(0x1B, 0x6B, 0x3A)

BODY_CN, BODY_EN = "宋体", "Calibri"
HEAD_CN, HEAD_EN = "微软雅黑", "Segoe UI"


def _rf(run, cn, en):
    run.font.name = en
    rPr = run._element.get_or_add_rPr()
    rf = rPr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rPr.append(rf)
    rf.set(qn("w:ascii"), en)
    rf.set(qn("w:hAnsi"), en)
    rf.set(qn("w:eastAsia"), cn)


def para(doc, text="", cn=BODY_CN, en=BODY_EN, size=10.5, bold=False,
         color=INK, align=None, before=0, after=4, line=1.5, indent=0,
         italic=False, style=None):
    p = doc.add_paragraph(style=style)
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if indent:
        pf.first_line_indent = Pt(indent)
    if align is not None:
        p.alignment = align
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.font.size = Pt(size)
        r.font.color.rgb = color
        _rf(r, cn, en)
    return p


def rich(doc, parts, size=10.5, before=0, after=4, line=1.5, align=None,
         indent=0, cn=BODY_CN, en=BODY_EN):
    """parts: [(text, dict(bold=,color=,italic=,en=,cn=,size=))]"""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if indent:
        pf.first_line_indent = Pt(indent)
    if align is not None:
        p.alignment = align
    for text, opt in parts:
        r = p.add_run(text)
        r.bold = opt.get("bold", False)
        r.italic = opt.get("italic", False)
        r.font.size = Pt(opt.get("size", size))
        r.font.color.rgb = opt.get("color", INK)
        _rf(r, opt.get("cn", cn), opt.get("en", en))
    return p


def h1(doc, num, text, page_break=True):
    if page_break:
        doc.add_page_break()
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after = Pt(2)
    r = p.add_run(num)
    r.bold = True
    r.font.size = Pt(24)
    r.font.color.rgb = ACCENT
    _rf(r, HEAD_CN, HEAD_EN)
    para(doc, text, cn=HEAD_CN, en=HEAD_EN, size=19, bold=True, after=2)
    # 下划线
    pb = doc.add_paragraph()
    pPr = pb._p.get_or_add_pPr()
    bd = OxmlElement("w:pBdr")
    bt = OxmlElement("w:bottom")
    bt.set(qn("w:val"), "single")
    bt.set(qn("w:sz"), "18")
    bt.set(qn("w:color"), "B01C2E")
    bd.append(bt)
    pPr.append(bd)
    pb.paragraph_format.space_after = Pt(10)
    return p


def h2(doc, text):
    para(doc, text, cn=HEAD_CN, en=HEAD_EN, size=13.5, bold=True,
         color=ACCENT, before=14, after=6)


def h3(doc, text):
    para(doc, text, cn=HEAD_CN, en=HEAD_EN, size=11.5, bold=True,
         before=10, after=4)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)


def set_cols(table, widths):
    """真正生效的列宽：固定布局 + 改写 tblGrid + 每个单元格 tcW"""
    table.autofit = False
    tbl = table._tbl
    tblPr = tbl.tblPr
    for old in tblPr.findall(qn("w:tblLayout")):
        tblPr.remove(old)
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    grid = tbl.find(qn("w:tblGrid"))
    if grid is not None:
        cols = grid.findall(qn("w:gridCol"))
        for gc, w in zip(cols, widths):
            gc.set(qn("w:w"), str(int(round(w * 566.93))))
    for row in table.rows:
        for cell, w in zip(row.cells, widths):
            cell.width = Cm(w)


def no_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "none")
        e.set(qn("w:sz"), "0")
        borders.append(e)
    tblPr.append(borders)


def box(doc, fill="F5F1EA", keep=True):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_borders(t)
    if keep:
        trPr = t.rows[0]._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit")
        trPr.append(cs)
    c = t.cell(0, 0)
    shade(c, fill)
    c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)
    return t


def cell_write(cell, parts, size=9.5, before=3, after=3, line=1.4, hang=0):
    p = cell.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if hang:
        pf.left_indent = Cm(hang)
        pf.first_line_indent = Cm(-hang)
    for text, opt in parts:
        r = p.add_run(text)
        r.bold = opt.get("bold", False)
        r.italic = opt.get("italic", False)
        r.font.size = Pt(opt.get("size", size))
        r.font.color.rgb = opt.get("color", INK)
        _rf(r, opt.get("cn", BODY_CN), opt.get("en", BODY_EN))
    return p


def page_footer(doc, text):
    for s in doc.sections:
        f = s.footer
        p = f.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.text = ""
        r = p.add_run(text + "    ")
        r.font.size = Pt(8)
        r.font.color.rgb = MUTED
        _rf(r, BODY_CN, BODY_EN)
        fld = OxmlElement("w:fldSimple")
        fld.set(qn("w:instr"), "PAGE")
        run = OxmlElement("w:r")
        rPr = OxmlElement("w:rPr")
        sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "16"); rPr.append(sz)
        run.append(rPr)
        fld.append(run)
        p._p.append(fld)


# ======================================================================
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin = Cm(2.0); sec.bottom_margin = Cm(1.9)
sec.left_margin = Cm(2.2); sec.right_margin = Cm(2.2)

st = doc.styles["Normal"]
st.font.name = BODY_EN
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), BODY_CN)

# ---------------------------------------------------------------- 封面
for _ in range(4):
    para(doc, "", after=0)
para(doc, "华为校园招聘 · 语言测评（英语）", cn=HEAD_CN, en=HEAD_EN,
     size=13, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
para(doc, "英语测评题库与听力特训", cn=HEAD_CN, en=HEAD_EN, size=32,
     bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=6, color=ACCENT)
para(doc, "More Questions · Full Answers · Real Listening Audio",
     cn=HEAD_CN, en=HEAD_EN, size=11.5, color=MUTED,
     align=WD_ALIGN_PARAGRAPH.CENTER, after=28)

t = doc.add_table(rows=1, cols=1)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
shade(t.cell(0, 0), "F5F1EA")
c = t.cell(0, 0)
c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)
stats = [
    ("听力特训", f"{len(L.LISTENING)} 题", "短句同义转述 20 · 对话理解 10 · 语气判断 12 · 逻辑句 8"),
    ("模拟套卷", "3 套 × 15 题", "按真实考试配比组卷，含 15 秒作答间隔音频"),
    ("朗读特训", f"{len(R.READING)} 句", "三级难度梯度，逐句标注重音、连读与易错音"),
    ("口语题库", "109 题", "考生原题 49 + 新增 30 + 快速提纲 30，全部配完整示例"),
    ("完整示例", f"{len(SA.ALL)} 篇", "109 题每题一篇 · 160—225 词 · 中等语速 1 分 30 秒—2 分钟"),
    ("配套音频", "83 个", "真人神经语音合成，可单题精听，也可整卷模考"),
]
for i, (a, b, d) in enumerate(stats):
    cell_write(c, [(a, dict(bold=True, color=ACCENT, cn=HEAD_CN, en=HEAD_EN, size=10)),
                   ("    " + b, dict(bold=True, size=11))],
               before=6 if i else 8, after=1, hang=2.7)
    cell_write(c, [(d, dict(size=8.5, color=MUTED))],
               before=0, after=5, hang=2.7)

para(doc, "", after=0)
para(doc, "依据：华为官方测评指引 + 公开考生经验 + 考生整理口语题库",
     size=9, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
para(doc, "2026 年 11 月", size=9, color=MUTED,
     align=WD_ALIGN_PARAGRAPH.CENTER)

# ---------------------------------------------------------------- 使用说明
h1(doc, "序", "怎么用这套资料")
para(doc, "先说结论：华为英语测评只考三件事——朗读能不能读准、听力能不能抓住同义转述和语气、口语能不能在 2 分钟里讲满讲清。"
          "这套资料按这三件事组织，每一部分都配了直接可背的答案。", after=8)

tb = box(doc, "F5F1EA")
c = tb.cell(0, 0)
cell_write(c, [("口语部分按「中等水平」写的。", dict(bold=True, color=ACCENT, size=10)),
               ("全部范文只用约 2000 以内的常用词和短句，平均句长 10.5 词。这不是偷懒——华为口语是录音评分，"
                "看发音、流利度和内容完整度，没有「用词高级」这一项。说砸一个难词丢掉的流利度，"
                "远大于它挣到的那点印象分。目标定在：2 分钟不冷场、每段都有内容、发音清楚。",
                dict(size=9.5))], before=8, after=8)
para(doc, "", size=4, after=4)

h3(doc, "三种用法，按剩余时间选")
rows = [
    ("只剩 2 天", "听 3 套模拟卷（SET1—SET3）＋ 背 3 篇 A 类范文 ＋ 朗读 R21—R30 十句长句。",
     "把“听到反问句要选肯定项”和“口语 60 秒构思法”练成条件反射，其余放弃。"),
    ("有 1 周", "听力 50 题全过一遍 ＋ 口语 109 篇示例里挑 12 篇精背 ＋ 朗读 30 句全部跟读录音。",
     "重点是把每篇范文拆成 4—5 个关键词，考场只回忆关键词，不回忆句子。"),
    ("有 2 周以上", "听力全部精听 ＋ 口语 109 题逐题写关键词 ＋ 每类掐表各练 5 题。",
     "目标是任何一道题都能在 60 秒内出框架、2 分钟内讲完且不卡壳。"),
]
for a, b, d3 in rows:
    rich(doc, [("▸ " + a + "：", dict(bold=True, color=ACCENT)),
               (b, dict())], after=1)
    rich(doc, [("     " + d3, dict(size=9, color=MUTED))], after=8)

h3(doc, "音频使用方式")
para(doc, "全部音频在同目录下：", after=2)
for line in ["audio/listening/  ——  50 个单题音频（A01…D08）＋ 3 套模拟卷（SET1…SET3）",
             "audio/reading/  ——  30 句示范朗读（R01…R30），语速放慢 15%，适合跟读"]:
    rich(doc, [("   " + line, dict(size=9.5))], after=3)
para(doc, "单题音频适合“听不懂就反复听”；模拟卷音频每题之间留了 15 秒，完全按真实考试的 20 秒作答节奏走，"
          "建议一次做完 15 题再对答案。", before=4, after=10)

# ======================================================================
# 第一部分  听力
# ======================================================================
h1(doc, "01", "听力特训：50 题")
para(doc, "真实考试是 15 道听力选择题，每题 20 秒作答、不可返回。本节按考试的四种命题方式分四组，题量放宽到 50 题，够做三套完整的模拟卷。",
     after=6)

cnt = {}
for it in L.LISTENING:
    cnt[it["section"]] = cnt.get(it["section"], 0) + 1
t = doc.add_table(rows=5, cols=3)
t.style = "Table Grid"
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.autofit = False
heads = ["分组", "考什么", "题量"]
data = [("Section A  短句同义转述", "一句话换成另一个说法，选出意思最接近的", f"{cnt['A']} 题"),
        ("Section B  短对话理解", "2—3 轮对话 + 一个问题，多为概括态度或细节", f"{cnt['B']} 题"),
        ("Section C  语气与态度判断", "反问、反讽、附加问句，判断说话人真实意思", f"{cnt['C']} 题"),
        ("Section D  逻辑句与名言句", "转折、类比、谚语，找准句子的落点", f"{cnt['D']} 题")]
for j, h in enumerate(heads):
    cell = t.cell(0, j)
    shade(cell, "1A1A1A")
    cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
    cell_write(cell, [(h, dict(bold=True, color=RGBColor(0xFF, 0xFF, 0xFF), size=9.5))], before=3, after=3)
for i, row in enumerate(data, start=1):
    for j, v in enumerate(row):
        cell = t.cell(i, j)
        shade(cell, "F7F7F7" if i % 2 else "FFFFFF")
        cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
        cell_write(cell, [(v, dict(bold=(j == 2), size=9.5))], before=3, after=3)
set_cols(t, [5.4, 8.4, 2.8])

para(doc, "答题节奏建议：每听完一题就立刻选，不要留到后面回看——真实考试点“下一题”之后无法返回。",
     size=9, color=MUTED, before=6, after=4)

# —— 语气判断：本套听力的核心考点，放在题目前面强调一次 ——
tbb = box(doc, "FBEDEE")
cb = tbb.cell(0, 0)
cell_write(cb, [("先记住这一条：华为听力的标志性考法是“语气判断”。", dict(bold=True, color=ACCENT, size=10))],
           before=8, after=3)
cell_write(cb, [("听到 Don't you think…? / Isn't it a bit late…? / Do you really think…? / It's not as if… 这类否定疑问句时，"
                 "说话人不是在提问，而是在下判断——反问句表达的是肯定主张，反讽句按字面选必错。",
                 dict(size=9.5))], before=1, after=8, line=1.4)

cur = None
for idx, it in enumerate(L.LISTENING, start=1):
    if it["section"] != cur:
        cur = it["section"]
        h2(doc, L.SECTION_TITLES[cur])
        para(doc, L.SECTION_HINTS[cur], size=9.5, color=MUTED, after=8)

    # 题干
    rich(doc, [(f"{it['id']}", dict(bold=True, color=ACCENT, size=11)),
               ("   " + it["question"], dict(bold=True, size=10.5))],
         before=10, after=3)
    for k, opt in enumerate(it["options"]):
        para(doc, f"     {chr(65+k)}.  {opt}", size=10, after=1, line=1.25)

    # 答案框
    tb = box(doc, "F3F6F2")
    c = tb.cell(0, 0)
    cell_write(c, [(f"答案  {it['answer']}", dict(bold=True, color=GREEN, size=10)),
                   ("        考点：" + it["key"], dict(size=8.5, color=MUTED))], before=7, after=2)
    if it["kind"] == "dialogue":
        script = "  ".join(("M: " if s == "M" else "W: ") + t for s, t in it["lines"])
    else:
        script = it["lines"][0][1]
    cell_write(c, [("原文  ", dict(bold=True, size=8.5, color=MUTED)),
                   (script, dict(size=9, italic=True))], before=1, after=2, hang=1.15)
    cell_write(c, [("解析  ", dict(bold=True, size=8.5, color=MUTED)),
                   (it["cn"], dict(size=9))], before=1, after=7, hang=1.15)
    para(doc, "", size=4, after=0)

# 模拟卷
doc.add_page_break()
h2(doc, "三套模拟卷（配 SET1—SET3 音频）")
para(doc, "按真实考试配比组卷：Section A 7 题 ＋ B 3 题 ＋ C 4 题 ＋ D 1—2 题，共 15 题。音频里每题之后留 15 秒，"
          "建议整套做完再对照上面的答案与解析。", after=8)
for name, ids in L.MOCK_SETS.items():
    h3(doc, name + "（" + "　".join(ids) + "）")
    para(doc, "题目编号即上方题库编号，逐题对照即可。", size=9, color=MUTED, after=6)

# ======================================================================
# 第二部分  朗读
# ======================================================================
h1(doc, "02", "朗读特训：30 句")
para(doc, "真实考试是 5 道朗读题，每题 20 秒，句子偏短，录音时间充裕——所以“先看懂、再开口”永远比“抢速度”划算。"
          "本节 30 句分三级，每句都标了最容易读错的地方。", after=8)
para(doc, "练习方法：先听一遍示范音频，再自己录一遍，然后只对比“重音位置”和“词尾 -ed/-s 的读法”这两件事。"
          "这两项占朗读失分的大半。", size=9.5, color=MUTED, after=10)

lvname = {1: "Level 1  基础：句子短，考清晰度", 2: "Level 2  进阶：带从句、数字、缩写",
          3: "Level 3  冲刺：长句多重逻辑"}
cur = None
for r in R.READING:
    if r["level"] != cur:
        cur = r["level"]
        h2(doc, lvname[cur])
    rich(doc, [(r["id"], dict(bold=True, color=ACCENT, size=10.5)),
               ("   " + r["text"], dict(bold=True, size=10.5))], before=11, after=2, line=1.5)
    para(doc, "      " + r["zh"], size=9, color=MUTED, after=3)
    for w, note in r["notes"]:
        rich(doc, [("      · ", dict(size=9, color=ACCENT)),
                   (w, dict(size=9, bold=True)),
                   ("  " + note, dict(size=9))], after=1, line=1.3)
    rich(doc, [("      ▸ ", dict(size=9, color=MUTED)),
               (r["tip"], dict(size=9, color=MUTED, italic=True))], after=2, line=1.3)
    para(doc, "      示范音频：audio/reading/" + r["id"] + ".mp3", size=8, color=MUTED, after=2)

# ======================================================================
# 第三部分  口语
# ======================================================================
h1(doc, "03", "口语题库：109 题")
para(doc, "口语是三道题里最难的部分：60 秒准备 + 2 分钟作答。但正因为难，它也是最能用模板稳住的部分——"
          "所有题的考法只有三种，三种各有一套框架。", after=8)

t = doc.add_table(rows=4, cols=4)
t.style = "Table Grid"
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.autofit = False
hdr = ["题型", "识别信号", "答题骨架", "题量"]
d = [("A 观点论述", "agree or disagree / what do you think", "立场 → 理由×2 → 让步 → 重申", "38"),
     ("B 二选一", "A or B / would you rather", "选择 → 好处×2 → 承认对方 → 确认", "28"),
     ("C 经历描述", "describe / the best / a time when", "点题 → 背景 → 细节×3 → 感悟", "43")]
for j, hh in enumerate(hdr):
    cell = t.cell(0, j); shade(cell, "1A1A1A")
    cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
    cell_write(cell, [(hh, dict(bold=True, color=RGBColor(0xFF, 0xFF, 0xFF), size=9.5))], before=3, after=3)
for i, row in enumerate(d, start=1):
    for j, v in enumerate(row):
        cell = t.cell(i, j); shade(cell, "F7F7F7" if i % 2 else "FFFFFF")
        cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
        cell_write(cell, [(v, dict(size=9))], before=3, after=3)
set_cols(t, [2.9, 5.7, 6.2, 1.8])

para(doc, "60 秒准备时间的分配：前 20 秒判断题型并选定框架 → 中间 30 秒填 4—5 个关键词 → 最后 10 秒默念第一句。"
          "开口第一句必须流利，因为它决定了考官对整段录音的第一印象。", size=9.5, before=8, after=6)

# 3.1 题目总览
h2(doc, "3.1  题目总览：109 题")
para(doc, "下面三张表就是完整的题单，先看清一共有哪些题、各自属于哪一类。"
          "3.2—3.4 按同样的顺序给每题一篇完整示例，编号一一对应，可以直接对着表练。", after=4)
para(doc, "编号说明：两位数字（如 07）是考生回忆的原题库编号；A1 / B1 / C1 是本次补充的新题；"
          "Q1—Q30 是快速提纲题。三类合计 109 题，全部配了完整示例。",
     size=9, color=MUTED, after=8)

for tp in ("A", "B", "C"):
    sub = [x for x in SA.ALL if x["type"] == tp]
    h3(doc, SA.TYPE_NAMES[tp] + "（%d 题）" % len(sub))
    t = doc.add_table(rows=len(sub) + 1, cols=3)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for jj, hh in enumerate(["编号", "题目", "中文"]):
        cell = t.cell(0, jj)
        shade(cell, "EDE7DC")
        cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
        cell_write(cell, [(hh, dict(bold=True, size=9, cn=HEAD_CN, en=HEAD_EN))], before=2, after=2)
    for ii, q in enumerate(sub, start=1):
        for jj, v in enumerate([q["id"], q["q"], q["qzh"]]):
            cell = t.cell(ii, jj)
            cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
            cell_write(cell, [(v, dict(size=8.5, bold=(jj == 0)))], before=2, after=2, line=1.25)
    set_cols(t, [1.3, 9.6, 5.7])

# 3.2—3.4 完整示例
SEC = {"A": "3.2", "B": "3.3", "C": "3.4"}
INTRO = {
    "A": "观点题的模板最稳：开头亮立场，两个理由各配一个生活例子，承认对方一句，再收尾。"
         "下面 38 篇都用同一个骨架，换的只是内容。",
    "B": "二选一题的分数在“敢不敢明确选一边”。先选，再讲两个好处，然后承认另一个也不差，"
         "最后重申选择。28 篇全部这样写。",
    "C": "经历题是讲故事，不需要观点。时间、地点、一个具体细节、当时的感受、最后一句收获，"
         "五步走完就是 2 分钟。43 篇都是这个结构。",
}

for tp in ("A", "B", "C"):
    sub = [x for x in SA.ALL if x["type"] == tp]
    doc.add_page_break()
    h2(doc, "%s  %s　完整示例 %d 篇" % (SEC[tp], SA.TYPE_NAMES[tp], len(sub)))
    para(doc, INTRO[tp], size=9.5, color=MUTED, after=10)

    for k, it in enumerate(sub):
        if k:
            doc.add_page_break()
        rich(doc, [(it["id"], dict(bold=True, color=ACCENT, size=15, cn=HEAD_CN, en=HEAD_EN)),
                   ("   " + it["tag"], dict(size=8.5, color=MUTED))], after=3)
        para(doc, it["q"], cn=HEAD_CN, en=HEAD_EN, size=12, bold=True, after=2, line=1.35)
        para(doc, it["qzh"], size=9, color=MUTED, after=8)

        tb = box(doc, "F7F4EE")
        c = tb.cell(0, 0)
        cell_write(c, [("关键词  ", dict(bold=True, size=8.5, color=MUTED)),
                       (" · ".join(it["kw"]), dict(size=9, color=GREEN, bold=True))],
                   before=6, after=6)

        para(doc, "范文", cn=HEAD_CN, en=HEAD_EN, size=10, bold=True,
             color=ACCENT, before=10, after=3)
        for pg in it["ans"].split("\n"):
            if pg.strip():
                para(doc, pg.strip(), cn=BODY_CN, en="Cambria", size=11,
                     line=1.58, after=7, indent=21)

        para(doc, "背诵锚点（考场只回忆每段开头这四个词，后面顺着说）",
             cn=HEAD_CN, en=HEAD_EN, size=9, bold=True, color=MUTED,
             before=10, after=4)
        tb2 = box(doc, "F4F1EA")
        c2 = tb2.cell(0, 0)
        for n2, a in enumerate(it["anchors"], start=1):
            cell_write(c2, [("%d. %s" % (n2, a), dict(size=9, en="Cambria", italic=True))],
                       before=2, after=2, line=1.35)

# ======================================================================
# 附录
# ======================================================================
h1(doc, "04", "附录：临场速查")
para(doc, "这一页的目标是：考前一晚只看这里，也能开口。全部用简单词写成。", after=10)

h2(doc, "A  三套骨架（简单句版，60 秒内想得起）")
frames = [
    ("A 观点论述", "立场 → 理由×2 → 让步 → 结论",
     "Today I want to talk about 【话题】. Some people think 【对方观点】. I do not agree with this. There are two reasons.",
     "First, 【理由一】. For example, 【一个生活例子】. … Second, 【理由二】."),
    ("B 二选一", "选择 → 好处×2 → 承认对方 → 确认",
     "Today I want to talk about 【A】 or 【B】. If I have to choose, I choose 【A】. There are two reasons.",
     "First, 【A 的好处一】. For example, 【一次经历】. … Second, 【A 的好处二】."),
    ("C 经历描述", "点题 → 背景 → 细节 → 感受 → 收获",
     "Today I want to talk about 【对象】.",
     "It happened 【时间】. At that time, 【背景一句】. The most impressive part was 【细节一】. I still remember 【细节二】. At that moment I felt 【情绪】."),
]
for name, tag, op, body in frames:
    h3(doc, name + "    " + tag)
    para(doc, "开头：" + op, size=9.5, after=3)
    para(doc, "主体：" + body, size=9.5, after=3)
para(doc, "三套骨架的让步段与收尾（背下来，通用）：", size=9.5, bold=True, before=6, after=3)
for s in ["Of course, some people say 【对方观点】. I know that is true. But I still think 【重申】.",
          "So, to sum up, 【一句话结论】. Thank you for listening.",
          "So my answer is this: 【你的选择】. Thank you for listening.",
          "From this I learned that 【一句道理】. Thank you for listening."]:
    para(doc, "· " + s, cn=BODY_CN, en="Cambria", size=9.5, after=3, line=1.4)

h2(doc, "B  万用句：开口就能用，不用想语法")
for k, v in SF.PHRASES:
    rich(doc, [(k + "：", dict(bold=True, color=ACCENT, size=9.5)),
               ("    ".join(v), dict(size=9.5))], after=5, line=1.45)
para(doc, "建议：这 8 组里每组只选 1 句，一共记 8 句。8 句就够撑完整个 2 分钟。",
     size=9, color=MUTED, before=2, after=4)

h2(doc, "C  讲不满 2 分钟：加 1 句就够")
para(doc, "一篇 190 词讲完大约 1 分 45 秒。还差十几秒时，从下面按题型拿一句插在倒数第二段之后，"
          "每句能多讲 8—12 秒，而且完全不改变你原来的结构。", after=8)
for tp, name in (("A", "观点论述"), ("B", "二选一"), ("C", "经历描述")):
    h3(doc, "类型 " + tp + "　" + name)
    for s in SF.STRETCH[tp]:
        para(doc, "· " + s, cn=BODY_CN, en="Cambria", size=9.5, after=4, line=1.45)

doc.add_page_break()
h2(doc, "D  想再上一个档次：只换这几个词")
para(doc, "不需要整段重写。把同义替换做熟，听起来就自然很多，而且这些替换词都不难念。", after=6)
t = doc.add_table(rows=len(SF.UPGRADE) + 1, cols=2)
t.style = "Table Grid"
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.autofit = False
for j, hh in enumerate(["你原本会说", "换成这个"]):
    cell = t.cell(0, j); shade(cell, "EDE7DC")
    cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
    cell_write(cell, [(hh, dict(bold=True, size=9, cn=HEAD_CN, en=HEAD_EN))], before=2, after=2)
for i, (a, b) in enumerate(SF.UPGRADE, start=1):
    for j, v in enumerate((a, b)):
        cell = t.cell(i, j)
        cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
        cell_write(cell, [(v, dict(size=9, en="Cambria"))], before=2, after=2, line=1.3)
set_cols(t, [6.0, 10.6])

h2(doc, "E  考前 10 分钟检查清单")
for s in ["耳机 / 麦克风已测试，摄像头可用，用带麦的耳机比外放稳。",
          "副机位手机充满电、固定好角度，扫码连接后再开始。",
          "桌面清空，环境安静，门关好，通知全部静音。",
          "全程约 20—25 分钟，提前上洗手间，中途不要被打断。",
          "听力点“下一题”后不可返回——每题听完立刻选。",
          "口语开口第一句必须流利；讲不满就加一句 C 组加长句，不要沉默。",
          "提交后等“全部上传完成”再关浏览器。"]:
    para(doc, "□  " + s, size=9.5, after=3)

h2(doc, "F  一个提醒")
para(doc, "本资料中的听力题目为按真实考试题型与考法编写的训练材料，口语题库中的 49 道原题为考生公开回忆整理。"
          "华为不同年份、不同批次的题目会有差异，实际抽题以当次测评为准——所以请把重点放在“题型识别”和"
          "“开口第一句的反应速度”上，而不是死记某一道题。", size=9.5, after=6, color=MUTED)

page_footer(doc, "华为英语测评 · 题库与听力特训")
doc.save(OUT)
print("saved", OUT, os.path.getsize(OUT), "bytes")
print("paragraphs:", len(doc.paragraphs))
