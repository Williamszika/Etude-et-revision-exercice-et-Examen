from PIL import Image, ImageDraw, ImageFont
import random
W, H = 2480, 3508
CAV = "/tmp/fnt/caveat400.ttf"; CAVB = "/tmp/fnt/caveat700.ttf"
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
DJ = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
INK = (25, 25, 30); GREY = (120, 120, 120)
YEL = (255, 232, 120); BLU = (170, 210, 245); GRN = (180, 230, 170); ORA = (250, 205, 150); PNK = (245, 190, 215); LIL = (215, 195, 240)
BLUE_T = (30, 80, 170); RED_T = (200, 50, 40); ORA_T = (205, 110, 20); GRN_T = (40, 130, 60); LIL_T = (120, 70, 170)
_fc = {}
def F(path, size):
    k = (path, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]

class Page:
    def __init__(s):
        s.im = Image.new("RGB", (W, H), (253, 252, 248)); s.d = ImageDraw.Draw(s.im)
        random.seed(3)
    def tw(s, t, size, bold=False):
        w = 0
        for i, part in enumerate(t.split("→")):
            if i: w += F(DJ, int(size * 0.8)).getlength("→ ")
            w += F(CAVB if bold else CAV, size).getlength(part)
        return w
    def text(s, x, y, t, size=54, col=INK, bold=False):
        for i, part in enumerate(t.split("→")):
            if i:
                f = F(DJ, int(size * 0.8)); s.d.text((x, y + size * 0.18), "→ ", font=f, fill=col); x += f.getlength("→ ")
            f = F(CAVB if bold else CAV, size); s.d.text((x, y), part, font=f, fill=col); x += f.getlength(part)
        return x
    def wrap(s, t, size, width, bold=False):
        out, cur = [], ""
        for w in t.split(" "):
            c = (cur + " " + w).strip()
            if s.tw(c, size, bold) <= width: cur = c
            else: out.append(cur); cur = w
        return out + [cur]
    def para(s, x, y, t, width, size=54, col=INK, bold=False, lh=1.18, arrow=False):
        if arrow:
            s.text(x, y, "→", size, col); x2 = x + 70; width -= 70
        else: x2 = x
        for ln in s.wrap(t, size, width, bold):
            s.text(x2, y, ln, size, col, bold); y += int(size * lh)
        return y
    def pill(s, x, y, t, fill, size=64, num=None, col=INK):
        w = s.tw(t, size, True) + 60 + (80 if num else 0)
        s.d.rounded_rectangle([x, y, x + w, y + size + 34], radius=40, fill=fill)
        xx = x + 30
        if num:
            s.d.ellipse([xx, y + 14, xx + size, y + 14 + size], outline=INK, width=4)
            s.d.text((xx + size / 2, y + 14 + size / 2), str(num), font=F(CAVB, int(size * 0.8)), fill=INK, anchor="mm"); xx += size + 20
        s.text(xx, y + 4, t, size, col, True)
        return x + w
    def title(s, t, sub, sub_fill=BLU):
        f = F(ANTON, 150); s.d.text((W / 2, 150), t, font=f, fill=INK, anchor="mt")
        sw = s.tw(sub, 54, True) + 70
        s.d.rounded_rectangle([W / 2 - sw / 2, 350, W / 2 + sw / 2, 425], radius=36, fill=sub_fill)
        s.text(W / 2 - sw / 2 + 35, 355, sub, 54, BLUE_T, True)
    def hl(s, x, y, t, fill, size=54, bold=False, col=INK):
        w = s.tw(t, size, bold); s.d.rounded_rectangle([x - 8, y + 6, x + w + 8, y + size + 8], radius=12, fill=fill)
        s.text(x, y, t, size, col, bold); return x + w
    def box(s, x, y, w, h, outline, fill=None, dashed=False, width=5):
        if dashed:
            for xx in range(int(x), int(x + w), 34):
                s.d.line([xx, y, min(xx + 18, x + w), y], fill=outline, width=width); s.d.line([xx, y + h, min(xx + 18, x + w), y + h], fill=outline, width=width)
            for yy in range(int(y), int(y + h), 34):
                s.d.line([x, yy, x, min(yy + 18, y + h)], fill=outline, width=width); s.d.line([x + w, yy, x + w, min(yy + 18, y + h)], fill=outline, width=width)
            if fill: s.d.rectangle([x + 4, y + 4, x + w - 4, y + h - 4], fill=fill)
        else:
            s.d.rectangle([x, y, x + w, y + h], outline=outline, width=width, fill=fill)
    def dotted(s, x1, x2, y):
        for xx in range(int(x1), int(x2), 22): s.d.line([xx, y, xx + 10, y], fill=(170, 170, 170), width=3)
    def table(s, x, y, cols, rows, size=48, head_fills=None):
        # cols: list of widths; rows[0] = headers
        hy = y
        cx = x
        for i, (cw, h) in enumerate(zip(cols, rows[0])):
            if h:
                if head_fills and head_fills[i]:
                    tw = s.tw(h, size + 4, True); s.d.rounded_rectangle([cx, hy, cx + tw + 40, hy + size + 22], radius=30, fill=head_fills[i]); s.text(cx + 20, hy + 2, h, size + 4, INK, True)
                else: s.text(cx, hy, h, size + 4, INK, True)
            cx += cw
        y += size + 40
        s.d.line([x, y - 10, x + sum(cols), y - 10], fill=INK, width=5)
        for r in rows[1:]:
            cx = x; maxy = y
            for i, (cw, cell) in enumerate(zip(cols, r)):
                col = INK; bold = i == 0
                if isinstance(cell, tuple): cell, col = cell
                yy = s.para(cx, y, cell, cw - 30, size, col, bold)
                maxy = max(maxy, yy); cx += cw
            y = maxy + 10; s.dotted(x, x + sum(cols), y); y += 22
        return y
    def foot(s, t, n):
        s.d.text((W / 2, H - 90), t, font=F(CAV, 46), fill=GREY, anchor="mm")
        s.d.text((W - 160, H - 90), n, font=F(CAV, 46), fill=GREY, anchor="mm")
