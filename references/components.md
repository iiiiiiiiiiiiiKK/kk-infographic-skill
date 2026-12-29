# SVG 部件库

生成脚本里直接抄的常用部件。坐标按 1600 宽画布调的，换画幅时整体缩放。
颜色先定一套再全图复用：深蓝 `#16324F`、米白 `#FAF6EE`、橙 `#E8762D`、青绿 `#1F8A7A`、墨灰 `#3A3A3A`。

## 条形（比大小）

```python
def bar(x, y, value, vmax, max_w, color, h=44):
    w = max_w * value / vmax
    return (f'<rect x="{x}" y="{y}" width="{max_w}" height="{h}" rx="{h//2}" fill="#E8E1D3"/>'
            f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h//2}" fill="{color}"/>')
```

底槽先画，数值条后画。最大值对应满格，其余按比例，不许手动微调长度。

## 编号圆（讲顺序）

```python
def step_dot(cx, cy, n, color="#E8762D", r=34):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'
            f'<text x="{cx}" y="{cy+13}" font-size="36" font-weight="bold" '
            f'fill="#FFFFFF" text-anchor="middle">{n}</text>')
```

## 标签胶囊

```python
def tag(x, y, text, color, size=30):
    w = 36 + len(text) * size
    return (f'<rect x="{x}" y="{y}" width="{w}" height="54" rx="27" fill="{color}"/>'
            f'<text x="{x+w/2}" y="{y+38}" font-size="{size}" font-weight="bold" '
            f'fill="#FFFFFF" text-anchor="middle">{text}</text>')
```

胶囊只做标注，不当正文用。一排胶囊加几行字，就是涂了颜色的要点列表。

## 对勾与叉（状态）

```python
def check(cx, cy, color="#1F8A7A", s=26):
    return (f'<path d="M {cx-s} {cy} l {s*0.7:.0f} {s*0.7:.0f} l {s*1.3:.0f} {-s*1.4:.0f}" '
            f'stroke="{color}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

def cross(cx, cy, color="#C0453A", s=22):
    return (f'<path d="M {cx-s} {cy-s} l {2*s} {2*s} M {cx+s} {cy-s} l {-2*s} {2*s}" '
            f'stroke="{color}" stroke-width="11" fill="none" stroke-linecap="round"/>')
```

## 箭头（流向）

```python
def arrow(x, y, length=90, color="#16324F"):
    return (f'<path d="M {x} {y} h {length} m -22 -16 l 22 16 l -22 16" '
            f'stroke="{color}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
```

## 百格图（占比）

10×10 小方块，亮起的格数等于百分比。比环形图更诚实，读者能自己数。

```python
def waffle(x, y, pct, color, cell=30, gap=8):
    out = []
    for i in range(100):
        cx = x + (i % 10) * (cell + gap)
        cy = y + (i // 10) * (cell + gap)
        fill = color if i < pct else "#E8E1D3"
        out.append(f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="7" fill="{fill}"/>')
    return "".join(out)
```

## 渲染命令

```sh
python3 -c "import cairosvg; cairosvg.svg2png(url='in.svg', write_to='out.png')"
python3 -c "import cairosvg; cairosvg.svg2png(url='in.svg', write_to='out-390.png', output_width=390)"
```

两张都打开看。390 那张读不清，回去放大字号或拆图，不要指望读者放大看。
