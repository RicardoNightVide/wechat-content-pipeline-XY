#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查HTML中的图片路径、base64图片和外部脚本。"""
import re, sys
from pathlib import Path
if len(sys.argv)<2: sys.exit("用法: python verify_html.py preview.html")
p=Path(sys.argv[1]); s=p.read_text(encoding="utf-8"); errors=[]; warnings=[]
if "data:image/" in s and "base64" in s: errors.append("发现base64内嵌图片，建议替换为可访问图片URL")
if re.search(r"<script\\b",s,re.I): errors.append("发现script标签，公众号正文不应依赖脚本")
for src in re.findall(r'<img[^>]+src=["\\']([^"\\']+)',s,re.I):
    if not src.startswith(("https://","http://")):
        if not (p.parent/src).exists(): errors.append(f"本地图片不存在：{src}")
if "<img" not in s: warnings.append("正文没有图片，请确认是否符合预期")
for x in errors: print("ERROR:",x)
for x in warnings: print("WARNING:",x)
print(f"检查完成：{len(errors)}项错误，{len(warnings)}项提醒")
sys.exit(1 if errors else 0)
