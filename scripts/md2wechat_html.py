#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""将简单 Markdown 转为微信公众号可用的内联样式 HTML。"""
import html, re, sys
from pathlib import Path
THEMES = {
 "clean": {"p":"margin:0 0 18px;font-size:16px;line-height:1.9;color:#333;","h2":"margin:34px 0 16px;font-size:20px;line-height:1.5;color:#17365d;border-left:4px solid #4776a8;padding-left:12px;","quote":"margin:18px 0;padding:14px 18px;background:#f3f6fa;color:#40536a;line-height:1.8;","hr":"border:0;border-top:1px solid #ddd;margin:28px 0;"},
 "editorial":{"p":"margin:0 0 20px;font-size:16px;line-height:1.95;color:#292929;","h2":"margin:38px 0 18px;font-size:20px;line-height:1.5;color:#222;","quote":"margin:20px 0;padding:16px 18px;background:#f7f5ef;color:#514a3d;line-height:1.9;","hr":"border:0;border-top:1px solid #e8e3d8;margin:30px 0;"},
 "minimal":{"p":"margin:0 0 16px;font-size:16px;line-height:1.85;color:#222;","h2":"margin:30px 0 14px;font-size:19px;line-height:1.5;color:#111;","quote":"margin:16px 0;padding:12px 16px;border-left:3px solid #333;color:#444;line-height:1.8;","hr":"border:0;border-top:1px solid #eee;margin:26px 0;"}
}
def inline(s):
    s=html.escape(s.strip())
    s=re.sub(r"\\*\\*(.+?)\\*\\*",r"<strong>\\1</strong>",s)
    s=re.sub(r"(?<!\\*)\\*(?!\\*)(.+?)(?<!\\*)\\*(?!\\*)",r"<em>\\1</em>",s)
    return s
def render(md, theme):
    t=THEMES.get(theme,THEMES["clean"]); out=[]
    lines=md.splitlines(); i=0
    while i<len(lines):
        line=lines[i].strip(); i+=1
        if not line: continue
        if line.startswith("# "): continue
        if line.startswith("## "): out.append(f'<h2 style="{t["h2"]}">{inline(line[3:])}</h2>'); continue
        if line.startswith("### "): out.append(f'<h3 style="margin:24px 0 12px;font-size:17px;">{inline(line[4:])}</h3>'); continue
        if line.startswith("> "):
            buf=[line[2:]]
            while i<len(lines) and lines[i].strip().startswith("> "):
                buf.append(lines[i].strip()[2:]); i+=1
            out.append(f'<blockquote style="{t["quote"]}">{"<br/>".join(inline(x) for x in buf)}</blockquote>'); continue
        if line=="---": out.append(f'<hr style="{t["hr"]}"/>'); continue
        if line.startswith("- "):
            items=[line[2:]]
            while i<len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:]); i+=1
            lis="".join(f'<li style="margin:0 0 9px;line-height:1.8;">{inline(x)}</li>' for x in items)
            out.append(f'<ul style="padding-left:1.3em;margin:0 0 20px;">{lis}</ul>'); continue
        out.append(f'<p style="{t["p"]}">{inline(line)}</p>')
    return '<section style="font-family:-apple-system,BlinkMacSystemFont,Arial,sans-serif;">\\n'+"\\n".join(out)+"\\n</section>"
if __name__=="__main__":
    if len(sys.argv)<3: sys.exit("用法: python md2wechat_html.py article.md preview.html [clean|editorial|minimal]")
    src=Path(sys.argv[1]); dst=Path(sys.argv[2]); theme=sys.argv[3] if len(sys.argv)>3 else "clean"
    dst.write_text(render(src.read_text(encoding="utf-8"),theme),encoding="utf-8")
    print(f"HTML已生成：{dst}")
