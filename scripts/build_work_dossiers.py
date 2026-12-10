#!/usr/bin/env python3
"""Assemble a research dossier per work from the Phase I record plus the Phase V data.

This is a migration, not an authoring tool: every prose section is carried over
verbatim from the hand-written Phase I catalogue file, and the new sections
(identity, scholarship, digital resources, legacy assets) are generated from JSON.
The output says so at the top, so a reader always knows which parts are original
scholarship and which are assembled.

Usage:
    python3 scripts/build_work_dossiers.py [--force]
"""
from __future__ import annotations
import json, pathlib, re, sys

REPO = pathlib.Path(__file__).resolve().parents[1]
WORKS = REPO / "catalog" / "works" / "works.json"
CORE = REPO / "catalog" / "core-20" / "individual"
OUT = REPO / "catalog" / "works"
PUB = REPO / "scholarship" / "publications.json"
DRES = REPO / "digital-resources" / "digitized-objects" / "digital-resources.json"

SECTIONS = {
    "一": ("历史背景", "## 2. 历史背景"),
    "二": ("作者与断代", "## 3. 作者与断代"),
    "三": ("版本与见证", "## 5. 文本见证与版本"),
    "四": ("数字化资源", "## 6. 数字资源"),
    "五": ("权利审核摘要", "## 7. 权利与访问条件"),
    "六": ("当前允许的项目操作", "## 8. 当前允许的操作"),
    "七": ("待解决问题", "## 9. 争议与未决"),
}

def split_sections(text: str) -> dict[str, str]:
    parts = re.split(r"\n## (?:[一二三四五六七八九十]+、)", text)
    heads = re.findall(r"\n## ([一二三四五六七八九十]+)、", text)
    out = {}
    for head, body in zip(heads, parts[1:]):
        out[head] = body.strip()
    return out

def main() -> int:
    force = "--force" in sys.argv
    works = json.loads(WORKS.read_text(encoding="utf-8"))
    pubs = json.loads(PUB.read_text(encoding="utf-8"))["publications"] if PUB.exists() else []
    dres = json.loads(DRES.read_text(encoding="utf-8"))["resources"] if DRES.exists() else []
    by_work_pub = {}
    for p in pubs:
        for wid in p.get("related_work_ids", []):
            by_work_pub.setdefault(wid, []).append(p)
    repos = json.loads((REPO / "digital-resources" / "repositories" / "repositories.json").read_text(encoding="utf-8"))["institutions"]
    inst_name = {i["institution_id"]: i["official_name"] for i in repos}
    by_work_dres = {}
    for r in dres:
        r["institution_name"] = inst_name.get(r.get("institution_id"), r.get("institution_id", ""))
        by_work_dres.setdefault(r["work_id"], []).append(r)

    written, skipped = 0, 0
    for i, w in enumerate(works["works"], start=1):
        target = OUT / w["work_id"] / "README.md"
        if target.exists() and not force:
            skipped += 1
            continue
        src = sorted(CORE.glob(f"{i:02d}-*.md"))
        sec = split_sections(src[0].read_text(encoding="utf-8")) if src else {}
        t = w["titles"]; a = w["authorship"]; d = w["estimated_composition"]
        lines = [
            f"# {w['work_id']} · {t['chinese']} / *{t['standardized']}*",
            "",
            "> 本档案由 `scripts/build_work_dossiers.py` 组装：散文部分逐字来自第二批目录条目"
            f"（`catalog/core-20/individual/{src[0].name if src else '—'}`），其余段落由 Phase V 数据层生成。"
            "生成内容与手写内容在标题上可区分，但两者同为本文档作者所写。",
            "",
            "## 1. 身份与书目",
            "",
            "| | |",
            "|---|---|",
            f"| 标准名 | *{t['standardized']}* |",
            f"| 原文/历史题名 | {t['original']} |",
            f"| 英文 | {t['english']} |",
            f"| 中文 | {t['chinese']} |",
            f"| 学科分类 | {', '.join('`'+c+'`' for c in w['subject_categories'])} |",
            f"| 历史定性 | {w['historical_classification']} |",
            f"| 文本性质 | `{w['textual_nature']}` |",
            f"| 语言 | {', '.join(w['original_language'])} |",
            f"| 类型 | {', '.join(w['document_type'])} |",
            "",
            "**提要.** " + w["abstract_zh"],
            "",
            "**历史影响.** " + w["historical_influence"],
            "",
            "### 作者与年代",
            "",
            f"- 历史作者：{'无' if not a['historical_author'] else a['historical_author']}；"
            f"归属状态 `{a['attribution_status']}`。",
            f"- 传统归属：{a['traditional_attribution'] or '—'}。"
            + ("　**传统归属不是作者身份。**" if a["attribution_status"] in {"pseudepigraphic", "attributed"} else ""),
            f"- 年代：{d['description']}（`{d['certainty']}`）。依据：{d['basis']}。",
            "",
            "> 提醒：现存抄本的年代不等于作品成书年代；本档案不把二者混同。",
            "",
        ]
        for key, (_, heading) in SECTIONS.items():
            if key in sec and sec[key].strip():
                body = re.sub(r"\n{3,}", "\n\n", sec[key])
                lines += [heading, "", body, ""]
        # scholarship
        lines += ["## 10. 学术研究现状", ""]
        ps = by_work_pub.get(w["work_id"], [])
        if ps:
            lines += ["| 出版 | 类型 | 关系 | 核实状态 |", "|---|---|---|---|"]
            for p in ps:
                note = f" · [读书笔记]({ '/' + p['reading_note'] if p.get('reading_note') else '' })" if p.get("reading_note") else ""
                lines.append(f"| {p['title']}{('; ' + p['authors'][0]) if p.get('authors') else ''} | "
                             f"`{p['publication_type']}` | {p.get('research_contribution') or '—'} | `{p['citation_status']}`{note} |")
        else:
            lines += ["**本阶段未取得针对本作品的、可核实的专题研究条目。**",
                      "这不是「没有研究」，而是「本次检索未取得可登记条目」——两者必须区分。",
                      "登记空白比登记一个未读过的标题更诚实。"]
        lines += ["", "## 11. 数字资源（汇总）", ""]
        ds = by_work_dres.get(w["work_id"], [])
        if ds:
            lines += ["| Resource ID | 机构 | 馆藏号 | 访问状态 | 核实 |", "|---|---|---|---|---|"]
            for r in ds:
                lines.append(f"| `{r['resource_id']}` | {r['institution_name']} | {r['shelfmark']} | "
                             f"`{r['access_type']}` | `{r['verification_status']}` |")
        else:
            lines += ["本阶段未登记到可核实的数字对象。"]
        rs = w.get("resource_search")
        if rs:
            lines += ["", f"**资源检索记录（{rs['last_searched']}）**：`{rs['outcome']}` — {rs['note']}",
                      f"检索式：{' / '.join(rs.get('queries') or [])} ｜ 日志：`{rs['log']}`"]
        lines += ["", "## 12. 关联与旧的成果", "",
                  f"- 旧目录条目：`catalog/core-20/individual/{src[0].name if src else '—'}`",
                  "- 见证登记：`editorial/collation/witnesses.json`",
                  "- 权利判断：`rights/register/rights-register.json`",
                  "- 知识图谱：`editorial/knowledge-graph/entities.json`",
                  f"- 研究时间：`last_researched` {w['last_researched']}；下次复核 {w['next_review_date']}", ""]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
        written += 1
    print(f"dossiers written {written}, kept {skipped}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
