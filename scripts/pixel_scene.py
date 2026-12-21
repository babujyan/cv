"""Pixel-art header scene: sky, clouds, a big snowy peak with lit and shaded faces,
pine forest, a boulder with a climber, a snowboarder and a drifting paraglider.
Everything is drawn on a small grid and styled with CSS classes (light and dark palettes)."""
import math, random

W, H = 240, 60
rnd = random.Random(7)

def blank():
    return [[None] * W for _ in range(H)]

def put(g, x, y, c):
    if 0 <= x < W and 0 <= y < H:
        g[y][x] = c

def sky(g):
    for y in range(H):
        for x in range(W):
            # three bands with a checker dither on each boundary
            if y < 14 or (y == 14 and (x + y) % 2):
                c = "sky1"
            elif y < 30 or (y == 30 and (x + y) % 2):
                c = "sky2"
            else:
                c = "sky3"
            g[y][x] = c

def cloud(g, blobs, shade_from):
    for cx, cy, r in blobs:
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - 2 * r, cx + 2 * r + 1):
                if ((x - cx) / 2) ** 2 + (y - cy) ** 2 <= r * r + 0.5:
                    put(g, x, y, "cloudshade" if y >= shade_from else "cloud")

def peak(g, apex_x, apex_y, left_base, right_base, snowline, lit_right=True, jag=1.0):
    """A peak with a wobbly spine; the face right of the spine is lit."""
    ls = (H - apex_y) / max(1, apex_x - left_base)
    rs = (H - apex_y) / max(1, right_base - apex_x)
    for x in range(left_base, right_base + 1):
        if x <= apex_x:
            top = apex_y + (apex_x - x) * ls
        else:
            top = apex_y + (x - apex_x) * rs
        top += jag * (math.sin(x * 0.9) + 0.6 * math.sin(x * 2.3 + 1))
        top = int(round(top))
        for y in range(max(0, top), H):
            spine = apex_x + int(round((y - apex_y) * 0.35 + 2 * math.sin(y * 0.5)))
            lit = (x > spine) == lit_right
            sl = snowline + int(round(2.5 * math.sin(x * 0.7) + 1.5 * math.sin(x * 1.9)))
            if y < sl:
                c = "snowlit" if lit else "snowshade"
            else:
                c = "rocklit" if lit else "rockshade"
            put(g, x, y, c)

def pine(g, x0, base, h, cls):
    """Tiered pine: three or four tiers, each wider than the one above."""
    top = base - h
    for k in range(h):
        y = top + k
        tier = k * 3 // max(1, h)          # 0..2
        within = k - tier * h // 3
        half = tier + within // 2
        for x in range(x0 - half, x0 + half + 1):
            put(g, x, y, cls)

def sparkles(g):
    for x, y in [(96, 3), (112, 14), (131, 12), (208, 6), (229, 15), (150, 2), (88, 18)]:
        if g[y][x] is None:
            for dx, dy in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
                put(g, x + dx, y + dy, "spark" if (dx, dy) == (0, 0) else "sparkdim")

def build():
    g = blank()
    sparkles(g)
    cloud(g, [(176, 16, 6), (190, 12, 7), (205, 17, 5), (162, 21, 4), (218, 21, 4)], 20)
    cloud(g, [(70, 26, 3), (78, 24, 4), (86, 27, 3)], 27)
    # far range
    peak(g, 120, 30, 70, 160, 37, jag=0.8)
    peak(g, 234, 24, 200, 270, 33, jag=0.8)
    # main peak and its shoulder
    peak(g, 186, 6, 132, 236, 30, jag=1.2)
    peak(g, 150, 26, 118, 182, 38, jag=0.9)
    # pine forest: back row then front row
    for x in range(-2, W + 3, 4):
        if x < 108:
            continue
        pine(g, x + rnd.randint(-1, 1), 56, rnd.randint(7, 11), "pineback")
    for x in range(118, W + 3, 5):
        pine(g, x + rnd.randint(-1, 1), 58, rnd.randint(9, 14), "pinefront")
    # snowy ground
    for x in range(100, W):
        depth = min(3, 1 + (x - 100) // 5)
        for y in range(H - depth, H):
            g[y][x] = "ground"
    # boulder with a climber
    bx, by = 140, 57
    for y, row in enumerate(["...##...", "..####..", "...##...", ".rrrrrr.", "rrrrrrrr"]):
        for i, ch in enumerate(row):
            if ch == "#":
                put(g, bx + i, by - 5 + y, "climber")
            elif ch == "r":
                put(g, bx + i, by - 5 + y, "rock")
    return g

def rle(g):
    out = []
    for y in range(H):
        x = 0
        while x < W:
            c = g[y][x]; x0 = x
            while x < W and g[y][x] == c:
                x += 1
            if c:
                out.append(f'<rect class="{c}" x="{x0}" y="{y}" width="{x - x0}" height="1"/>')
    return out

GLIDER = ["....########....",
          "..############..",
          ".##..........##.",
          ".#.l........l.#.",
          "....l......l....",
          ".....l....l.....",
          "......l..l......",
          ".......pp.......",
          ".......pp.......",
          "......p..p......"]

def sprite(rows, cls_map):
    out = []
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in cls_map:
                out.append(f'<rect class="{cls_map[ch]}" x="{i}" y="{j}" width="1" height="1"/>')
    return out

def scene_svg():
    parts = rle(build())
    path = "M-8 57L60 57L120 57L180 57L248 57"
    boarder = ('<g class="boarder" transform="translate(-20 0)">'
               '<rect class="board" x="-3" y="-1" width="6" height="1"/>'
               '<rect class="rider" x="-1" y="-4" width="2" height="3"/>'
               '<rect class="rider" x="-1" y="-6" width="2" height="2"/>'
               '<rect class="rider" x="-2" y="-3" width="1" height="1"/>'
               '<rect class="rider" x="1" y="-4" width="1" height="1"/>'
               f'<animateMotion id="ride" dur="5s" begin="indefinite" fill="remove" path="{path}"/></g>')
    mountains = (f'<svg class="mountains" viewBox="0 0 {W} {H}" preserveAspectRatio="xMaxYMax meet" '
                 f'shape-rendering="crispEdges">{"".join(parts)}{boarder}</svg>')
    g = sprite(GLIDER, {"#": "canopy", "l": "lines", "p": "pilot"})
    glider = ('<button class="glider" type="button" tabindex="-1" title="Paraglider">'
              f'<svg viewBox="0 0 16 10" width="56" height="35" shape-rendering="crispEdges">{"".join(g)}</svg></button>')
    return f'<div class="scene" aria-hidden="true">\n  {mountains}\n  {glider}\n</div>\n'

if __name__ == "__main__":
    s = scene_svg(); print(len(s), s.count("<rect"))
