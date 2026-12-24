"""A tiny pixel canvas that exports to SVG, plus the font used across the town.

Everything is plain Python: no fonts, no images, no dependencies.
"""

INK = "#1d1a2b"

P = dict(
    ink=INK, night="#17152e", navy="#2a2850", plum="#4b3560", mauve="#7d4f73",
    rose="#c46a6b", apricot="#f0a45d", wheat="#f7d58b", cream="#fbf1d5",
    steppe="#c9a35b", ochre="#a8743a", wood="#6d4530", woodD="#4a2d26",
    brick="#a5482f", rust="#7c3128", teal="#2e6f73", tealD="#1f4f57",
    mint="#7fb8a4", sky="#8fc7d6", blue="#3f7fb3", blueD="#2a5686",
    grass="#7a9350", leaf="#4f7345", leafD="#355239", stone="#cdbfa8",
    stoneM="#a99b8d", stoneD="#7b7078", asphalt="#4b4a5a", asphD="#3a394a",
    white="#fffaf0", yellow="#ffd24a", gold="#d99a2b", red="#d4483b",
    skin="#e3ab7d", skinD="#b97a55", hair="#2b1d22", hairL="#4c3437",
    jeans="#45679a", jacket="#2c2f45", lit="#ffd98a", glass="#5d8fa3",
)


def col(c):
    return P.get(c, c)


class Canvas:
    def __init__(self):
        self.d = {}

    def px(self, x, y, c):
        if c is None:
            self.d.pop((x, y), None)
        else:
            self.d[(x, y)] = col(c)

    def rect(self, x, y, w, h, c):
        for j in range(y, y + h):
            for i in range(x, x + w):
                self.px(i, j, c)

    def frame(self, x, y, w, h, c):
        self.rect(x, y, w, 1, c)
        self.rect(x, y + h - 1, w, 1, c)
        self.rect(x, y, 1, h, c)
        self.rect(x + w - 1, y, 1, h, c)

    def box(self, x, y, w, h, fill, line="ink"):
        self.rect(x, y, w, h, fill)
        self.frame(x, y, w, h, line)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        e = dx + dy
        while True:
            self.px(x0, y0, c)
            if (x0, y0) == (x1, y1):
                return
            e2 = 2 * e
            if e2 >= dy:
                e += dy
                x0 += sx
            if e2 <= dx:
                e += dx
                y0 += sy

    def disc(self, cx, cy, r, c, ry=None):
        ry = r if ry is None else ry
        for j in range(-int(ry) - 1, int(ry) + 2):
            for i in range(-int(r) - 1, int(r) + 2):
                if (i / (r + .35)) ** 2 + (j / (ry + .35)) ** 2 <= 1:
                    self.px(cx + i, cy + j, c)

    def art(self, x, y, rows, key):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch not in ". ":
                    self.px(x + i, y + j, key[ch])

    def outline(self, c="ink"):
        edge = set()
        for (x, y) in self.d:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if (x + dx, y + dy) not in self.d:
                    edge.add((x + dx, y + dy))
        for (x, y) in edge:
            self.px(x, y, c)
        return self

    def paste(self, o, dx=0, dy=0):
        for (x, y), c in o.d.items():
            self.d[(x + dx, y + dy)] = c
        return self

    def text(self, x, y, s, c):
        """y is the cap line. Returns the x after the last glyph."""
        for ch in s:
            adv, pix = glyph(ch)
            for (i, j) in pix:
                self.px(x + i, y + j, c)
            x += adv
        return x

    def svg(self):
        """One path per colour, built from merged rectangles."""
        by = {}
        for (x, y), c in self.d.items():
            by.setdefault(c, {}).setdefault(y, []).append(x)
        out = []
        for c, rows in by.items():
            open_, done = {}, []
            for y in range(min(rows), max(rows) + 2):
                runs, xs = set(), sorted(rows.get(y, []))
                i = 0
                while i < len(xs):
                    k = i
                    while k + 1 < len(xs) and xs[k + 1] == xs[k] + 1:
                        k += 1
                    runs.add((xs[i], xs[k] - xs[i] + 1))
                    i = k + 1
                for r in [r for r in open_ if r not in runs]:
                    done.append((r[0], open_.pop(r), r[1], y))
                for r in runs:
                    open_.setdefault(r, y)
            d = "".join(f"M{x} {y0}h{w}v{y1 - y0}h-{w}z" for x, y0, w, y1 in sorted(done))
            out.append(f'<path fill="{c}" d="{d}"/>')
        return "".join(out)


# --- font ------------------------------------------------------------------
# Rows are separated by "/", "X" is ink. Second value: first row, 0 = cap line.
_F = {
    "A": ".XXX./X...X/X...X/XXXXX/X...X/X...X/X...X", "B": "XXXX./X...X/X...X/XXXX./X...X/X...X/XXXX.",
    "C": ".XXX./X...X/X..../X..../X..../X...X/.XXX.", "D": "XXXX./X...X/X...X/X...X/X...X/X...X/XXXX.",
    "E": "XXXX/X.../X.../XXX./X.../X.../XXXX", "F": "XXXX/X.../X.../XXX./X.../X.../X...",
    "G": ".XXX./X...X/X..../X.XXX/X...X/X...X/.XXX.", "H": "X...X/X...X/X...X/XXXXX/X...X/X...X/X...X",
    "I": "XXX/.X./.X./.X./.X./.X./XXX", "J": "...X/...X/...X/...X/X..X/X..X/.XX.",
    "K": "X...X/X..X./X.X../XX.../X.X../X..X./X...X", "L": "X.../X.../X.../X.../X.../X.../XXXX",
    "M": "X...X/XX.XX/X.X.X/X.X.X/X...X/X...X/X...X", "N": "X...X/XX..X/X.X.X/X.X.X/X..XX/X...X/X...X",
    "O": ".XXX./X...X/X...X/X...X/X...X/X...X/.XXX.", "P": "XXXX./X...X/X...X/XXXX./X..../X..../X....",
    "Q": ".XXX./X...X/X...X/X...X/X.X.X/X..X./.XX.X", "R": "XXXX./X...X/X...X/XXXX./X.X../X..X./X...X",
    "S": ".XXXX/X..../X..../.XXX./....X/....X/XXXX.", "T": "XXXXX/..X../..X../..X../..X../..X../..X..",
    "U": "X...X/X...X/X...X/X...X/X...X/X...X/.XXX.", "V": "X...X/X...X/X...X/X...X/X...X/.X.X./..X..",
    "W": "X...X/X...X/X...X/X.X.X/X.X.X/XX.XX/X...X", "X": "X...X/X...X/.X.X./..X../.X.X./X...X/X...X",
    "Y": "X...X/X...X/.X.X./..X../..X../..X../..X..", "Z": "XXXXX/....X/...X./..X../.X.../X..../XXXXX",
    "a": (".XX./...X/.XXX/X..X/.XXX", 2), "b": "X.../X.../XXX./X..X/X..X/X..X/XXX.",
    "c": (".XX./X..X/X.../X..X/.XX.", 2), "d": "...X/...X/.XXX/X..X/X..X/X..X/.XXX",
    "e": (".XX./X..X/XXXX/X.../.XXX", 2), "f": "..X/.X./XXX/.X./.X./.X./.X.",
    "g": (".XXX/X..X/X..X/X..X/.XXX/...X/.XX.", 2), "h": "X.../X.../XXX./X..X/X..X/X..X/X..X",
    "i": "X/./X/X/X/X/X", "ı": ("X/X/X/X/X", 2), "j": ".X/../.X/.X/.X/.X/.X/X.",
    "k": "X.../X.../X..X/X.X./XX../X.X./X..X", "l": "X./X./X./X./X./X./.X",
    "m": ("XX.X./X.X.X/X.X.X/X.X.X/X.X.X", 2), "n": ("XXX./X..X/X..X/X..X/X..X", 2),
    "o": (".XX./X..X/X..X/X..X/.XX.", 2), "p": ("XXX./X..X/X..X/X..X/XXX./X.../X...", 2),
    "q": (".XXX/X..X/X..X/X..X/.XXX/...X/...X", 2), "r": ("X.X/XX./X../X../X..", 2),
    "s": (".XXX/X.../.XX./...X/XXX.", 2), "t": ".X./.X./XXX/.X./.X./.X./..X",
    "u": ("X..X/X..X/X..X/X..X/.XXX", 2), "v": ("X.X/X.X/X.X/X.X/.X.", 2),
    "w": ("X...X/X.X.X/X.X.X/X.X.X/.X.X.", 2), "x": ("X..X/X..X/.XX./X..X/X..X", 2),
    "y": ("X..X/X..X/X..X/X..X/.XXX/...X/.XX.", 2), "z": ("XXXX/...X/.XX./X.../XXXX", 2),
    "0": ".XX./X..X/X..X/X..X/X..X/X..X/.XX.", "1": ".X./XX./.X./.X./.X./.X./XXX",
    "2": ".XX./X..X/...X/..X./.X../X.../XXXX", "3": "XXX./...X/...X/.XX./...X/...X/XXX.",
    "4": "X..X/X..X/X..X/XXXX/...X/...X/...X", "5": "XXXX/X.../XXX./...X/...X/X..X/.XX.",
    "6": ".XX./X.../X.../XXX./X..X/X..X/.XX.", "7": "XXXX/...X/...X/..X./..X./.X../.X..",
    "8": ".XX./X..X/X..X/.XX./X..X/X..X/.XX.", "9": ".XX./X..X/X..X/.XXX/...X/...X/.XX.",
    ".": ("X", 6), ",": (".X/X.", 6), ":": ("X/././X", 3), "'": "X/X", "-": ("XXX", 3), "+": (".X./XXX/.X.", 2),
    "!": "X/X/X/X/X/./X", "/": "..X/..X/.X./.X./.X./X../X..", "·": ("X", 3),
    "₺": ".X.../.X.X./.XX../XX.X./.XX.X/.X..X/.XXX.", " ": "../..",
}
_DOTS, _BREVE, _CED = "X..X", "X..X/.XX.", "..X/.X."
_COMP = {  # base, mark, x, y of the mark
    "ç": ("c", _CED, 0, 7), "ş": ("s", _CED, 0, 7), "Ç": ("C", _CED, 1, 7), "Ş": ("S", _CED, 1, 7),
    "ğ": ("g", _BREVE, 0, -1), "Ğ": ("G", _BREVE, 0, -3), "ö": ("o", _DOTS, 0, 0), "ü": ("u", _DOTS, 0, 0),
    "Ö": ("O", "X.X", 1, -2), "Ü": ("U", "X.X", 1, -2), "İ": ("I", "X", 1, -2),
}


def _pix(rows, top, dx=0):
    return [(i + dx, j + top) for j, r in enumerate(rows.split("/")) for i, ch in enumerate(r) if ch == "X"]


def glyph(ch):
    mark = []
    if ch in _COMP:
        ch, m, mx, my = _COMP[ch]
        mark = _pix(m, my, mx)
    g = _F[ch]
    rows, top = g if isinstance(g, tuple) else (g, 0)
    return len(rows.split("/")[0]) + 1, _pix(rows, top) + mark


def width(s):
    return sum(glyph(c)[0] for c in s) - 1


# --- title lettering ---------------------------------------------------------
_T = {
    "E": "XXXXXXXX/XXXXXXXX/XXX...../XXX...../XXXXXX../XXXXXX../XXX...../XXX...../XXX...../XXXXXXXX/XXXXXXXX",
    "M": "XXX....XXX/XXXX..XXXX/XXXXXXXXXX/XXXXXXXXXX/XXX.XX.XXX/XXX....XXX/XXX....XXX/XXX....XXX/XXX....XXX/XXX....XXX/XXX....XXX",
    "I": "XXX/XXX/XXX/XXX/XXX/XXX/XXX/XXX/XXX/XXX/XXX",
    "R": "XXXXXXX./XXXXXXXX/XXX..XXX/XXX..XXX/XXX..XXX/XXXXXXX./XXXXXX../XXX.XXX./XXX..XXX/XXX..XXX/XXX..XXX",
    "C": ".XXXXXX./XXXXXXXX/XXX..XXX/XXX...../XXX...../XXX...../XXX...../XXX...../XXX..XXX/XXXXXXXX/.XXXXXX.",
    "A": "..XXXX../.XXXXXX./XXX..XXX/XXX..XXX/XXX..XXX/XXXXXXXX/XXXXXXXX/XXX..XXX/XXX..XXX/XXX..XXX/XXX..XXX",
    "N": "XXX...XXX/XXXX..XXX/XXXX..XXX/XXXXX.XXX/XXXXX.XXX/XXX.XXXXX/XXX.XXXXX/XXX..XXXX/XXX..XXXX/XXX...XXX/XXX...XXX",
    "D": "XXXXXX../XXXXXXX./XXX.XXXX/XXX..XXX/XXX..XXX/XXX..XXX/XXX..XXX/XXX..XXX/XXX.XXXX/XXXXXXX./XXXXXX..",
    "L": "XXX..../XXX..../XXX..../XXX..../XXX..../XXX..../XXX..../XXX..../XXX..../XXXXXXX/XXXXXXX",
}


def title_canvas(s):
    c, x = Canvas(), 0
    for ch in s:
        if ch == " ":
            x += 6
            continue
        dot, ch = ch == "İ", "I" if ch == "İ" else ch
        rows = _T[ch].split("/")
        for j, r in enumerate(rows):
            for i, v in enumerate(r):
                if v == "X":
                    c.px(x + i, j, "white" if j < 4 else "wheat" if j < 8 else "apricot")
        if dot:
            c.rect(x, -4, 3, 2, "white")
        x += len(rows[0]) + 2
    face = dict(c.d)
    c.outline()
    shadow = Canvas()
    for (px, py) in face:
        shadow.px(px, py + 1, "ink")
        shadow.px(px, py + 2, "brick")
    shadow.outline()
    shadow.paste(c)
    for k, v in face.items():
        shadow.d[k] = v
    return shadow, x - 2
