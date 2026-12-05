#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""基于通用CSV字段生成基础运营复盘，不替代平台后台口径。"""
import csv, sys
from pathlib import Path
NUMERIC=("impressions","reads","likes","comments","shares","favorites","new_followers","leads","conversions")
def main():
    if len(sys.argv)<3: sys.exit("用法: python analytics_report.py metrics.csv report.md")
    src,dst=map(Path,sys.argv[1:3])
    with src.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
    if not rows: sys.exit("CSV没有数据行")
    required={"date","account","platform","topic"}
    missing=required-set(rows[0])
    if missing: sys.exit("缺少字段："+", ".join(sorted(missing)))
    lines=["# 内容运营基础复盘","",f"- 数据行数：{len(rows)}","- 注意：不同平台统计口径可能不同，不宜直接比较绝对值","","## 汇总"]
    for col in NUMERIC:
        vals=[]
        for r in rows:
            try:
                if r.get(col,"").strip()!="": vals.append(float(r[col]))
            except ValueError: pass
        if vals: lines.append(f"- {col}：合计 {sum(vals):g}；有效记录 {len(vals)}/{len(rows)}")
    lines += ["","## 逐条记录"]
    for r in rows:
        lines.append(f"- {r.get('date','')} | {r.get('account','')} | {r.get('platform','')} | {r.get('topic','')} | 阅读 {r.get('reads','')} | 互动 {r.get('likes','')}/{r.get('comments','')}/{r.get('shares','')}")
    lines += ["","## 建议复盘问题","- 哪些主题的阅读完成度、互动和关注转化更好？","- 是否存在投流、发布时间、账号体量或节假日等外部因素？","- 下一轮只改变一个关键变量，并提前设定成功指标与停止条件。"]
    dst.write_text("\\n".join(lines)+"\\n",encoding="utf-8")
    print(f"报告已生成：{dst}")
if __name__=="__main__": main()
