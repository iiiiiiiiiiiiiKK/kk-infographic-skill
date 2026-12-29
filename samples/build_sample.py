#!/usr/bin/env python3
"""示例：图解别让生图写字。生成 sample.svg，渲染命令见 references/components.md。"""
import os

W, H = 1600, 2000
NAVY, CREAM, ORANGE, TEAL, INK, SAND = "#16324F", "#FAF6EE", "#E8762D", "#1F8A7A", "#3A3A3A", "#E8E1D3"
FONT = "Noto Sans CJK SC, sans-serif"

parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
parts.append(f'<rect width="{W}" height="{H}" fill="{CREAM}"/>')
parts.append(f'<rect width="{W}" height="330" fill="{NAVY}"/>')
parts.append(f'<text x="110" y="150" font-family="{FONT}" font-size="92" font-weight="bold" fill="#FFFFFF">图解别让生图写字</text>')
parts.append(f'<text x="110" y="245" font-family="{FONT}" font-size="42" fill="#F2C894">图形讲关系，文字管准确，两件事分开做</text>')

rows = [
    ("1", ORANGE, "数字先钉死", "每个数写清单位、时间点和出处", "没有出处的数字不上图"),
    ("2", TEAL, "文字用 SVG 排", "标签和数字一个一个排上去", "生图只画无字装饰，不碰文字"),
    ("3", NAVY, "手机上验收", "全尺寸和 390px 宽各看一遍", "读不清就放大或拆图，不硬塞"),
]
y = 405
for n, color, title, line1, line2 in rows:
    parts.append(f'<rect x="110" y="{y}" width="1380" height="330" rx="36" fill="#FFFFFF"/>')
    parts.append(f'<circle cx="250" cy="{y+165}" r="86" fill="{color}"/>')
    parts.append(f'<text x="250" y="{y+197}" font-family="{FONT}" font-size="92" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{n}</text>')
    parts.append(f'<text x="420" y="{y+140}" font-family="{FONT}" font-size="68" font-weight="bold" fill="{INK}">{title}</text>')
    parts.append(f'<text x="420" y="{y+228}" font-family="{FONT}" font-size="42" fill="{INK}">{line1}</text>')
    parts.append(f'<text x="420" y="{y+300}" font-family="{FONT}" font-size="42" fill="#7A7264">{line2}</text>')
    y += 375

# 底部对比条：遮住文字也能看懂谁大谁小
parts.append(f'<text x="110" y="{y+30}" font-family="{FONT}" font-size="40" font-weight="bold" fill="{INK}">条长必须和数值成比例</text>')
for i, (label, val, color) in enumerate([("甲", 100, ORANGE), ("乙", 62, TEAL), ("丙", 35, NAVY)]):
    by = y + 80 + i * 86
    parts.append(f'<text x="110" y="{by+44}" font-family="{FONT}" font-size="40" fill="{INK}">{label}</text>')
    parts.append(f'<rect x="200" y="{by}" width="1050" height="52" rx="26" fill="{SAND}"/>')
    parts.append(f'<rect x="200" y="{by}" width="{1050*val//100}" height="52" rx="26" fill="{color}"/>')
    parts.append(f'<text x="1290" y="{by+44}" font-family="{FONT}" font-size="40" font-weight="bold" fill="{INK}">{val}</text>')

parts.append(f'<text x="110" y="{H-70}" font-family="{FONT}" font-size="34" fill="#7A7264">图解工坊 KK Infographic Skill · 示例图，数字为示意</text>')
parts.append("</svg>")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample.svg")
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(parts))
print("wrote", out)
