# -*- coding: utf-8 -*-
"""口语全题库：109 题，每题一篇完整示例
顺序：按 A/B/C 三类分组，组内先考生原题（49），再新增（30），最后提纲题（30）
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import content_speaking_part1 as P1
import content_speaking_part2 as P2
import content_speaking_final as SF
import content_speaking_outline as O
import content_keywords_simple as KS
import content_full_o1 as O1
import content_full_o2 as O2
import content_full_o3 as O3
import content_full_o4 as O4
import content_full_g1 as G1
import content_full_g2 as G2
import content_full_patch as PATCH

ORIG_ANS = {}
for m in (O1, O2, O3, O4):
    ORIG_ANS.update(m.__dict__[[k for k in m.__dict__ if k.startswith("F")][0]])

DRILL_ANS = {}
for m in (G1, G2):
    DRILL_ANS.update(m.__dict__[[k for k in m.__dict__ if k.startswith("G")][0]])

# 新增题的元信息（题干/中文/思路）
NEW_META = {e["id"]: e for e in (P1.PART1 + P2.PART2)}
ORIG_META = {q["n"]: q for q in O.ORIGINAL}
DRILL_META = {q["id"]: q for q in O.DRILL}


def _anchors(ans):
    ps = [p.strip() for p in ans.split("\n") if p.strip()]
    return [" ".join(p.split()[:4]) + " …" for p in ps]


ALL = []
for tp in ("A", "B", "C"):
    # 1) 考生原题
    for q in sorted([x for x in O.ORIGINAL if x["type"] == tp], key=lambda x: x["n"]):
        ALL.append(dict(id=f"{q['n']:02d}", tag="原题", type=tp, q=q["q"], qzh=q["qzh"],
                        kw=KS.ORIG[q["n"]], ans=ORIG_ANS[q["n"]], src="orig"))
    # 2) 新增题
    for eid in [f"{tp}{i}" for i in range(1, 11)]:
        e = SF.ANS.get(eid) and NEW_META.get(eid)
        if not e:
            continue
        ALL.append(dict(id=eid, tag="新增", type=tp, q=e["q"], qzh=e["qzh"],
                        kw=SF.EASY_KW[eid], ans=SF.ANS[eid], src="new"))
    # 3) 提纲题
    for q in [x for x in O.DRILL if x["type"] == tp]:
        ALL.append(dict(id=q["id"], tag="提纲", type=tp, q=q["q"], qzh=q["qzh"],
                        kw=KS.DRILL[q["id"]], ans=DRILL_ANS[q["id"]], src="outline"))

for it in ALL:
    extra = PATCH.EXTRA.get(it["id"])
    if extra is None and it["id"].isdigit():
        extra = PATCH.EXTRA.get(int(it["id"]))
    if extra:
        it["ans"] = PATCH.apply_extra(it["ans"], extra)
    extra2 = PATCH.EXTRA2.get(it["id"])
    if extra2:
        it["ans"] = PATCH.apply_extra(it["ans"], extra2)
    it["anchors"] = _anchors(it["ans"])

TYPE_NAMES = O.TYPE_NAMES

if __name__ == "__main__":
    from collections import Counter
    print("total:", len(ALL), Counter(x["type"] for x in ALL))
    print("by src:", Counter(x["src"] for x in ALL))
    wc = [len(x["ans"].split()) for x in ALL]
    print("words min/max/avg:", min(wc), max(wc), round(sum(wc) / len(wc)))
    short = [(x["id"], len(x["ans"].split())) for x in ALL if len(x["ans"].split()) < 165]
    print("short (<165):", short)
    ids = [x["id"] for x in ALL]
    print("dup ids:", {i for i in ids if ids.count(i) > 1})
