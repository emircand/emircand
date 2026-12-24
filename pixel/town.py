"""Everything that stands, walks or sits in the town.

Each building returns (static canvas, lights canvas, animated svg).
`x` is the left edge, `g` the ground line.
"""
from px import Canvas, width

SKIN = dict(h="hair", H="hairL", s="skin", d="skinD", e="ink", w="white", k="jacket", j="jeans",
            b="wood", m="rust", t="white", B="hair")

_HEAD = [
    "....hhhhhh....", "...hhhhhhhh...", "..hhhhHHhhhh..", "..hhhhhhhhhh..", "..hhhssshsss..",
    "..hhssssssss..", "..hhssesses...", "..hsssesses...", "...ssssssss...", "...dssssmm....", "....dssss.....",
]
_BODY = [
    "...kkwwwkk....", "..kkkwwwkkk...", "..kkkwwwkkk...", "..kkkwwwkkk...", "..kkkwwwkkk...", "..kkkwwwkkk...",
    "..kk.wwwkkk...", "..ss.kkk.ss...",
]
_LEGS = {
    "idle": ["....jjjjjj....", "....jjjjjj....", "....jj..jj....", "....jj..jj....", "....bbb.bbb..."],
    "a": ["....jjjjjj....", "...jjj.jjjj...", "..jjj....jjj..", "..jj......jjb.", ".bbb......bb.."],
    "b": ["....jjjjjj....", ".....jjjj.....", ".....jjj......", "....bbjj......", "......bbb....."],
}


def player(pose):
    c = Canvas()
    lift = 0 if pose == "idle" else 1
    c.art(0, 1 - lift if pose == "b" else 1, _HEAD + _BODY, SKIN)
    c.art(0, 20, _LEGS[pose], SKIN)
    return c.outline()


def portrait():
    k = SKIN
    c = Canvas()
    c.art(0, 0, [
        ".......hhhhhhhhhh.......", ".....hhhhhhhhhhhhhh.....", "....hhhhhhHHHhhhhhhh....", "....hhhhhHHhhhhhhhhhh...",
        "....hhhhhhhhhhhhhhhhh...", "....hhhhsssshhsssshhh...", "....hhsssssssssssssh....", "....hhsssssssssssssh....",
        "....hssBBBssssBBBssh....", "...dssssssssssssssssd...", "...dssseessssseesssd....", "...dssseessssseesssd....",
        "....ssssssssdsssssss....", "....ssssssssddssssss....", "....sssmssssssssmsss....", "....sssmwwwwwwwwmsss....",
        ".....sssmmmmmmmmsss.....", "......ssssssssssss......", ".......dssssssssd.......", ".........dddddd.........",
        "....kkkkk.ssss.kkkkk....", "..kkkkkkkwwwwwwkkkkkkk..", ".kkkkkkkkwwwwwwkkkkkkkk.", ".kkkkkkkkwwwwwwkkkkkkkk.",
        ".kkkkkkkkwwwwwwkkkkkkkk.", ".kkkkkkkkwwwwwwkkkkkkkk."], k)
    return c


_CAT = dict(w="white", g="stone", p="rose", a="blue", o="gold", e="ink")


def cat(pose):
    """Ankara kedisi: white coat, one blue eye, one amber."""
    c = Canvas()
    if pose == "sit":
        rows = ["......w..w", "......wwww", ".....wwawo", ".....wwwpw", "......www.", ".....wwww.", "....wwwww.",
                "w..wwwwww.", "w..wwwgww.", "wwwwwwgww."]
    elif pose == "a":
        rows = ["w.........w..w", "w.........wwww", "ww.......wwawo", ".wwwwwwwwwwwpw", "..wwwwwwwwwww.", "..wwwwwwwww...",
                ".ww.ww..ww.w..", ".w...w.ww...w."]
    elif pose == "b":
        rows = [".w........w..w", "ww........wwww", "w........wwawo", "wwwwwwwwwwwwpw", "..wwwwwwwwwww.", "..wwwwwwwww...",
                "...www..www...", "...w.w...ww..."]
    else:  # sleep
        rows = [".w...w............", ".ww.ww...wwwww....", ".wwwwwwwwwwwwwww..", "wwwwwwwwwwwwwwwww.", "weewweewwwwwwwwwww", "wwwpwwwwwwwwwwwwww",
                ".wwwwwggggggggwwww", "..wwwwwwwwwwwwwww."]
    c.art(0, 0, rows, _CAT)
    return c.outline()


def sign(c, x, y, s, fill="cream", ink="ink", pad=4, light=None):
    """Board with a word on it; leaves room for Turkish marks."""
    if light is not None:
        sign(light, x, y, s, fill, ink, pad)
    w = width(s) + pad * 2 + 2
    c.box(x, y, w, 15, fill)
    c.rect(x + 1, y + 13, w - 2, 1, "stone" if fill == "cream" else "ink")
    c.text(x + pad + 1, y + 4, s, ink)
    return w


def anim(cls, canvas, style=""):
    st = f' style="{style}"' if style else ""
    return f'<g class="{cls}"{st}>{canvas.svg()}</g>'


def tree(c, x, g, h=44):
    """Kavak: the poplar that lines every road on the steppe."""
    c.rect(x + 5, g - 10, 2, 10, "wood")
    for j in range(h):
        t = j / h
        w = 2 if t < .06 else 4 if t < .16 else 6 if t < .32 else 8 if t < .5 else 10 if t < .86 else 8 if t < .95 else 6
        y = g - 8 - h + j
        x0 = x + 6 - w // 2
        c.rect(x0, y, w, 1, "leaf")
        c.px(x0 + w - 1, y, "leafD")
        if w > 4:
            c.px(x0 + w - 2, y, "leafD")
        if (j * 7) % 5 == 0 and w > 4:
            c.rect(x0 + 1 + j % 3, y, 2, 1, "grass")
        if (j * 5) % 7 == 0 and w > 6:
            c.rect(x0 + 4, y, 2, 1, "leafD")


def lamp(c, l, x, g):
    c.rect(x, g - 40, 2, 40, "ink")
    c.rect(x - 1, g - 3, 4, 3, "ink")
    c.rect(x - 7, g - 41, 9, 2, "ink")
    c.rect(x - 8, g - 39, 5, 2, "stoneD")
    l.rect(x - 8, g - 39, 5, 2, "lit")


def lamp_glow(x, g):
    """Cone of light, stepped so it stays pixel art."""
    out = []
    for i, (w, h0) in enumerate(((7, 0), (11, 6), (15, 12), (19, 18), (23, 24), (27, 30))):
        out.append(f'<rect x="{x - 5 - w // 2}" y="{g - 37 + h0}" width="{w}" height="{6 if i < 5 else 9}" '
                   f'fill="#ffd98a" opacity="{.24 - i * .034:.3f}"/>')
    return "".join(out)


# --- 0. town entrance --------------------------------------------------------
def entrance(x, g):
    c, l = Canvas(), Canvas()
    c.rect(x + 8, g - 30, 3, 30, "stoneD")
    c.rect(x + 45, g - 30, 3, 30, "stoneD")
    c.box(x, g - 52, 57, 30, "blueD", "ink")
    c.frame(x + 1, g - 51, 55, 28, "white")
    c.text(x + 28 - width("ANKARA") // 2, g - 47, "ANKARA", "white")
    c.text(x + 28 - width("Rakım 938") // 2, g - 35, "Rakım 938", "white")
    # simit cart
    sx = x + 74
    for i in range(6):
        c.rect(sx - 2 + i * 8, g - 42, 8, 6, "red" if i % 2 == 0 else "white")
    c.frame(sx - 3, g - 43, 50, 8, "ink")
    c.rect(sx, g - 35, 2, 14, "stoneD")
    c.rect(sx + 42, g - 35, 2, 14, "stoneD")
    c.box(sx - 1, g - 22, 46, 15, "red")
    c.rect(sx + 2, g - 33, 40, 11, "cream")
    for i in range(5):
        for j in range(2):
            a, b = sx + 4 + i * 8, g - 32 + j * 5
            c.rect(a, b, 5, 4, "ochre")
            c.rect(a + 2, b + 1, 1, 2, "cream")
            c.px(a, b, "cream"), c.px(a + 4, b, "cream"), c.px(a, b + 3, "cream"), c.px(a + 4, b + 3, "cream")
    c.text(sx + 22 - width("SİMİT") // 2, g - 17, "SİMİT", "yellow")
    for wx in (sx + 8, sx + 34):
        c.disc(wx, g - 4, 4, "ink")
        c.disc(wx, g - 4, 2, "stone")
    l.rect(sx + 2, g - 35, 40, 1, "lit")
    return c, l, ""


# --- 1. Araç Takip -----------------------------------------------------------
def truck():
    c = Canvas()
    # compactor body
    c.rect(2, 4, 34, 17, "grass")
    c.rect(2, 4, 34, 2, "mint")
    c.rect(2, 18, 34, 3, "leaf")
    for i in (9, 17, 25, 33):
        c.rect(i, 6, 1, 12, "leaf")
    c.rect(0, 7, 3, 14, "stoneD")
    c.rect(0, 10, 2, 4, "ink")
    # cab
    c.rect(38, 7, 14, 14, "apricot")
    c.rect(40, 5, 9, 2, "apricot")
    c.rect(43, 8, 8, 6, "glass")
    c.rect(44, 9, 2, 3, "sky")
    c.rect(38, 17, 15, 2, "white")
    c.rect(51, 15, 2, 2, "yellow")
    c.rect(2, 21, 51, 2, "asphD")
    # recycling mark
    c.rect(17, 8, 9, 2, "white"), c.rect(20, 7, 3, 1, "white"), c.rect(18, 11, 7, 6, "white")
    c.rect(20, 12, 1, 4, "leaf"), c.rect(22, 12, 1, 4, "leaf")
    c.outline()
    for wx in (10, 21, 45):
        c.disc(wx, 23, 4, "ink")
        c.disc(wx, 23, 2, "stoneM")
    return c


def garage(x, g):
    c, l = Canvas(), Canvas()
    c.box(x, g - 42, 124, 42, "teal")
    for i in range(6, 120, 6):
        c.rect(x + i, g - 41, 1, 41, "tealD")
    c.box(x - 3, g - 47, 130, 7, "stoneD")
    for i in range(0, 128, 4):
        c.rect(x - 2 + i, g - 46, 2, 5, "stoneM")
    # open bay
    c.box(x + 7, g - 33, 46, 33, "navy")
    c.rect(x + 8, g - 32, 44, 3, "stoneM")
    c.rect(x + 11, g - 22, 16, 1, "steppe")
    for i, k in enumerate(("red", "yellow", "mint", "apricot")):
        c.rect(x + 12 + i * 4, g - 25, 3, 3, k)
    c.rect(x + 11, g - 13, 16, 1, "steppe")
    for i in range(3):
        c.disc(x + 14 + i * 6, g - 16, 2, "asphalt")
    c.rect(x + 41, g - 32, 1, 8, "stoneM")
    l.rect(x + 38, g - 24, 7, 2, "lit")
    # shutter bay
    c.box(x + 59, g - 33, 42, 33, "stone")
    for i in range(3, 32, 4):
        c.rect(x + 60, g - 33 + i, 40, 1, "stoneM")
    c.rect(x + 78, g - 4, 5, 2, "ink")
    # office door
    c.box(x + 106, g - 24, 13, 24, "cream")
    c.rect(x + 109, g - 21, 7, 8, "glass")
    l.rect(x + 109, g - 21, 7, 8, "lit")
    c.px(x + 116, g - 10, "ink")
    w = width("ARAÇ TAKİP") + 10
    c.rect(x + 40, g - 49, 2, 2, "ink"), c.rect(x + 82, g - 49, 2, 2, "ink")
    sign(c, x + 62 - w // 2, g - 63, "ARAÇ TAKİP", light=l)
    t = truck()
    pin = Canvas()
    pin.art(0, 0, [".rrrrr.", "rrrrrrr", "rrwwwrr", "rrwwwrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."],
            dict(r="red", w="white"))
    pin.outline()
    beacon = Canvas()
    beacon.rect(0, 0, 4, 2, "yellow")
    puff = Canvas()
    puff.rect(0, 0, 3, 3, "stone")
    tx, ty = x + 58, g - 12
    a = (f'<g transform="translate({tx} {ty})"><g class="idle">{t.svg()}'
         f'<g transform="translate(43 2)">{anim("blink", beacon)}</g></g>'
         f'<g transform="translate(-4 19)">{anim("puff", puff)}</g>'
         f'<g transform="translate(22 -11)">{anim("bob", pin)}</g></g>')
    return c, l, a


# --- 2. Maliyet Analizi --------------------------------------------------------
def site(x, g):
    c, l = Canvas(), Canvas()
    # tower crane behind the frame
    m = x + 100
    c.rect(m, g - 74, 7, 74, "gold")
    for j in range(2, 74, 6):
        c.rect(m + 1, g - 74 + j, 5, 5, None)
        c.line(m + 1, g - 74 + j, m + 5, g - 70 + j, "gold")
    c.rect(x + 8, g - 74, 122, 1, "gold")
    c.rect(x + 8, g - 70, 122, 1, "gold")
    for i in range(0, 120, 8):
        c.line(x + 8 + i, g - 70, x + 12 + i, g - 74, "gold")
        c.line(x + 12 + i, g - 74, x + 16 + i, g - 70, "gold")
    c.box(m - 2, g - 70, 11, 9, "yellow")
    c.rect(m, g - 68, 5, 4, "glass")
    l.rect(m, g - 68, 5, 4, "lit")
    c.box(x + 118, g - 70, 11, 9, "stoneD")
    # concrete frame, three storeys and the start of a fourth
    for f in range(3):
        y = g - 16 * (f + 1)
        c.rect(x + 14, y, 74, 3, "stone")
        c.rect(x + 14, y + 3, 74, 1, "stoneD")
        for k in range(4):
            c.rect(x + 16 + k * 22, y + 4, 4, 12, "stone")
            c.rect(x + 19 + k * 22, y + 4, 1, 12, "stoneM")
    for k in range(4):
        for r in range(3):
            c.rect(x + 16 + k * 22 + r * 2, g - 55 + r % 2, 1, 7 - r % 2, "rust")
    # brick infill
    for f, bays in ((0, (0, 1, 2)), (1, (0, 1)), (2, (0,))):
        for b in bays:
            bx, by = x + 20 + b * 22, g - 16 * (f + 1) + 4
            c.rect(bx, by, 18, 12, "brick")
            for r in range(0, 12, 3):
                c.rect(bx, by + r + 2, 18, 1, "rust")
                for s in range((r // 3 % 2) * 3 + 2, 18, 6):
                    c.rect(bx + s, by + r, 1, 2, "rust")
    c.box(x + 48, g - 27, 9, 9, "glass"), c.box(x + 26, g - 27, 9, 9, "glass"), c.box(x + 26, g - 43, 9, 9, "glass")
    l.rect(x + 27, g - 26, 7, 7, "lit")
    # scaffold
    for sx in (x + 4, x + 12):
        c.rect(sx, g - 52, 1, 52, "stoneD")
    for j in (12, 28, 44):
        c.rect(x + 2, g - j, 12, 2, "steppe")
    c.line(x + 4, g - 1, x + 12, g - 11, "stoneD"), c.line(x + 4, g - 17, x + 12, g - 27, "stoneD")
    # hoarding with the sign
    w = width("MALİYET ANALİZİ") + 10
    sign(c, x + 18, g - 15, "MALİYET ANALİZİ", "yellow", light=l)
    c.rect(x + 18 + w + 4, g - 5, 8, 5, "stoneM"), c.rect(x + 18 + w + 6, g - 8, 5, 3, "stoneM")
    # the load: a crate with a price on it
    load = Canvas()
    load.rect(9, -30, 1, 34, "ink")
    load.line(9, 4, 3, 9, "ink"), load.line(9, 4, 15, 9, "ink")
    load.box(0, 9, 19, 17, "cream")
    load.rect(1, 24, 17, 1, "stone")
    load.art(5, 12, ["..xx....", "..xx.xx.", "..xxxx..", "xxxx.xx.", "x.xxxx..", "xxxx...x", "x.xx..xx", "..xx..xx", "..xxxxx.",
                     "..xxxx.."], dict(x="brick"))
    trolley = Canvas()
    trolley.box(5, 0, 9, 4, "stoneD")
    a = (f'<g class="trolley"><g transform="translate({x + 62} {g - 71})">{trolley.svg()}'
         f'<svg x="-4" y="4" width="30" height="80" viewBox="-4 4 30 80">{anim("hoist", load)}</svg></g></g>')
    return c, l, a


# --- 3. Sümen ----------------------------------------------------------------
def law(x, g):
    c, l = Canvas(), Canvas()
    c.box(x + 4, g - 58, 96, 58, "stone")
    for j in range(5, 56, 5):
        for i in range((j // 5 % 2) * 6 + 3, 92, 12):
            c.rect(x + 5 + i, g - 57 + j, 5, 1, "stoneM")
    # wide eaves, first national style
    c.box(x - 2, g - 64, 108, 7, "brick")
    for i in range(0, 106, 4):
        c.rect(x - 1 + i, g - 63, 2, 5, "rust")
    for i in range(8, 100, 10):
        c.rect(x + i, g - 57, 3, 3, "wood")
    c.rect(x + 5, g - 32, 94, 2, "cream")
    c.rect(x + 5, g - 30, 94, 1, "stoneD")

    def arch(ax, ay, w, h, fill, light=True):
        c.rect(ax - 2, ay + 2, w + 4, h - 2, "cream"), c.rect(ax, ay - 1, w, 3, "cream")
        c.rect(ax, ay + 2, w, h - 2, fill), c.rect(ax + 1, ay + 1, w - 2, 1, fill), c.rect(ax + 3, ay, w - 6, 1, fill)
        if light:
            l.rect(ax, ay + 2, w, h - 2, "lit"), l.rect(ax + 1, ay + 1, w - 2, 1, "lit"), l.rect(ax + 3, ay, w - 6, 1, "lit")
            l.rect(ax + w // 2, ay, 1, h, "wood")
        c.rect(ax + w // 2, ay, 1, h, "wood")
    for k in range(4):
        arch(x + 13 + k * 22, g - 50, 12, 16, "glass")
    arch(x + 12, g - 24, 14, 24, "glass")
    arch(x + 78, g - 24, 14, 24, "glass")
    # shelves full of files behind the ground floor windows
    for bx in (x + 12, x + 78):
        for r, y in enumerate((g - 14, g - 6)):
            c.rect(bx, y, 14, 1, "wood")
            for i in range(6):
                c.rect(bx + 1 + i * 2, y - 5 + (i * 3 + r) % 2, 2, 5 - (i * 3 + r) % 2,
                       ("red", "cream", "blue", "yellow", "mint", "rose")[(i + r * 2) % 6])
        c.rect(bx + 7, g - 24, 1, 24, "wood")
        l.rect(bx, g - 13, 14, 13, None)
    # door and board
    c.box(x + 42, g - 16, 20, 16, "wood")
    c.rect(x + 51, g - 15, 1, 15, "ink"), c.px(x + 49, g - 7, "yellow"), c.px(x + 54, g - 7, "yellow")
    w = width("SÜMEN") + 14
    sign(c, x + 52 - w // 2, g - 31, "SÜMEN", "leafD", "yellow", 6, light=l)
    c.rect(x + 36, g - 2, 32, 2, "stoneM")
    # scales on a bracket
    c.rect(x + 100, g - 48, 14, 2, "ink")
    arm = Canvas()
    arm.rect(6, 0, 1, 14, "gold"), arm.rect(0, 3, 13, 1, "gold"), arm.rect(4, 14, 5, 1, "gold")
    arm.rect(0, 4, 1, 3, "gold"), arm.rect(12, 4, 1, 3, "gold")
    arm.rect(-2, 7, 5, 2, "yellow"), arm.rect(10, 7, 5, 2, "yellow")
    arm.outline()
    # files waiting outside
    for i, k in enumerate(("cream", "red", "cream", "blue", "cream", "yellow")):
        c.box(x + 104 + (i * 5) % 3, g - 4 - i * 3, 15, 4, k)
    paper = Canvas()
    paper.box(0, 0, 7, 9, "white")
    paper.rect(2, 2, 3, 1, "stoneM"), paper.rect(2, 4, 3, 1, "stoneM"), paper.rect(2, 6, 2, 1, "stoneM")
    a = f'<g transform="translate({x + 104} {g - 46})">{anim("tilt", arm)}</g>'
    for i in range(3):
        a += f'<g transform="translate({x + 108} {g - 28})">{anim("fly", paper, f"animation-delay:-{i * 1.4:.1f}s")}</g>'
    return c, l, a


# --- 4. Budgy ----------------------------------------------------------------
def bank(x, g):
    c, l = Canvas(), Canvas()
    c.box(x, g - 46, 84, 46, "rose")
    c.rect(x + 1, g - 45, 82, 2, "apricot")
    c.box(x - 2, g - 50, 88, 6, "cream")
    c.box(x + 24, g - 56, 36, 7, "cream")
    for i in (4, 32, 48, 76):
        c.rect(x + i, g - 43, 4, 43, "cream"), c.rect(x + i + 3, g - 43, 1, 43, "stoneM")
    # round vault door
    c.disc(x + 42, g - 11, 11, "ink"), c.disc(x + 42, g - 11, 10, "stoneM"), c.disc(x + 42, g - 11, 7, "stoneD")
    c.disc(x + 42, g - 11, 5, "stone")
    c.rect(x + 38, g - 11, 9, 1, "ink"), c.rect(x + 42, g - 15, 1, 9, "ink"), c.disc(x + 42, g - 11, 1, "yellow")
    # windows with ledger lines
    for wx in (x + 11, x + 55):
        c.box(wx, g - 26, 18, 17, "glass")
        l.rect(wx + 1, g - 25, 16, 15, "lit")
        for i in range(4):
            h = (4, 7, 5, 10)[i]
            for t in (c, l):
                t.rect(wx + 3 + i * 3, g - 11 - h, 2, h, "teal")
    # awning
    for i in range(8):
        k = "leaf" if i % 2 == 0 else "white"
        c.rect(x + 10 + i * 8, g - 31, 8, 5, k)
        c.rect(x + 11 + i * 8, g - 26, 6, 1, k)
    c.rect(x + 10, g - 32, 64, 1, "ink")
    w = width("BUDGY") + 10
    sign(c, x + 42 - w // 2, g - 47, "BUDGY", light=l)
    # hedges clipped into a rising chart
    for i, h in enumerate((8, 13, 18, 25)):
        hx = x + 88 + i * 9
        c.box(hx, g - 3 - h, 8, h, "leaf")
        c.rect(hx + 1, g - 2 - h, 2, h - 2, "grass")
        c.rect(hx + 1, g - 3, 6, 3, "brick")
    coin = ""
    for i, wd in enumerate((13, 9, 3, 9)):
        k = Canvas()
        k.disc(6, 6, wd // 2, "yellow", 6)
        if wd > 3:
            k.disc(6, 6, wd // 2 - 2, "gold", 4)
            k.rect(6, 3, 1, 7, "yellow")
        k.outline()
        coin += anim(f"f4 f4{i}", k)
    a = f'<g transform="translate({x + 36} {g - 75})"><g class="bob">{coin}</g></g>'
    return c, l, a


# --- 5. Bağlama Öğrenici -------------------------------------------------------
def saz():
    c = Canvas()
    c.rect(9, 0, 3, 34, "ochre"), c.rect(11, 0, 1, 34, "wood")
    for j in range(8, 32, 4):
        c.rect(9, j, 3, 1, "cream")
    for j in (1, 4, 7):
        c.rect(6, j, 3, 1, "cream"), c.rect(12, j + 1, 3, 1, "cream")
    for j, r in enumerate((3, 5, 6, 7, 8, 9, 9, 10, 10, 10, 10, 10, 9, 9, 8, 7, 5, 3)):
        c.rect(10 - r, 32 + j, 2 * r + 1, 1, "steppe")
        c.rect(10 - r, 32 + j, 2, 1, "ochre"), c.rect(9 + r, 32 + j, 2, 1, "ochre")
    c.disc(10, 39, 2, "woodD")
    c.rect(7, 46, 7, 1, "woodD")
    c.rect(10, 8, 1, 38, "white")
    return c.outline()


def saz_house(x, g):
    """A Hamamönü house: timber frame, jettied upper floor."""
    c, l = Canvas(), Canvas()
    c.box(x + 6, g - 30, 88, 30, "stone")
    for j in range(4, 28, 5):
        for i in range((j // 5 % 2) * 5 + 2, 82, 11):
            c.rect(x + 8 + i, g - 29 + j, 4, 1, "stoneM")
    c.box(x, g - 58, 100, 27, "white")
    for i in (0, 24, 49, 74, 97):
        c.rect(x + i, g - 58, 3, 27, "wood")
    c.rect(x, g - 58, 100, 2, "wood")
    for i in (3, 77):
        c.line(x + i, g - 34, x + i + 5, g - 39, "wood")
    for k in range(4):
        wx = x + 7 + k * 25
        c.box(wx, g - 53, 13, 16, "glass", "wood")
        c.rect(wx + 6, g - 53, 1, 16, "wood"), c.rect(wx, g - 46, 13, 1, "wood")
        l.rect(wx + 1, g - 52, 5, 6, "lit"), l.rect(wx + 7, g - 52, 5, 6, "lit")
        l.rect(wx + 1, g - 45, 5, 7, "lit"), l.rect(wx + 7, g - 45, 5, 7, "lit")
    # tiled roof
    for j in range(9):
        c.rect(x - 5 + j * 2, g - 59 - j, 110 - j * 4, 1, "brick" if j % 3 else "rust")
        for i in range(j % 2 * 2, 108 - j * 4, 5):
            c.px(x - 4 + j * 2 + i, g - 59 - j, "apricot" if j % 3 == 1 else "rust")
    c.rect(x - 5, g - 58, 110, 1, "ink")
    c.box(x + 72, g - 74, 9, 11, "stone"), c.rect(x + 71, g - 75, 11, 2, "ink")
    # brackets under the jetty
    for i in (6, 90):
        c.rect(x + i, g - 31, 4, 4, "wood")
    w = width("BAĞLAMA ÖĞRENİCİ") + 10
    sign(c, x + 50 - w // 2, g - 33, "BAĞLAMA ÖĞRENİCİ", "cream", "rust", light=l)
    c.box(x + 15, g - 18, 14, 18, "wood"), c.rect(x + 17, g - 16, 10, 6, "woodD"), c.px(x + 26, g - 7, "yellow")
    c.box(x + 38, g - 15, 18, 10, "glass", "wood"), c.box(x + 64, g - 15, 18, 10, "glass", "wood")
    l.rect(x + 39, g - 14, 16, 8, "lit"), l.rect(x + 65, g - 14, 16, 8, "lit")
    for t in (c, l):
        t.rect(x + 47, g - 15, 1, 10, "wood"), t.rect(x + 73, g - 15, 1, 10, "wood")
    c.paste(saz(), x + 100, g - 51)
    note1, note2 = Canvas(), Canvas()
    note1.art(0, 0, ["..yy", "..y.", "..y.", "yyy.", "yyy."], dict(y="yellow"))
    note2.art(0, 0, [".yyyyy", ".y...y", ".y...y", "yy..yy", "yy..yy"], dict(y="yellow"))
    a = ""
    for i, (n, nx) in enumerate(((note1, 62), (note2, 84), (note1, 104))):
        a += f'<g transform="translate({x + nx} {g - 62})">{anim("note", n.outline(), f"animation-delay:-{i * 1.1:.1f}s")}</g>'
    return c, l, a


# --- backdrop ----------------------------------------------------------------
def far_hills(w, g):
    """Ankara Kalesi on its rock, Atakule on the ridge behind."""
    import math
    c = Canvas()
    base, wall = "#a2888a", "#80676d"
    for i in range(w):
        h = 20 + 7 * math.sin(i / 37) + 4 * math.sin(i / 13 + 1)
        h = max(h, 47 - abs(i - 118) * .52, 30 - abs(i - 330) * .2)
        c.rect(i, g - int(h), 1, int(h), base)
    # castle walls follow the rock
    top = lambda i: g - int(47 - abs(i - 118) * .52)
    for i in range(84, 154):
        y = top(i)
        c.rect(i, y - 5, 1, 6, wall)
        if i % 4 < 2:
            c.px(i, y - 6, wall)
    for i, h in ((84, 11), (97, 12), (111, 15), (124, 14), (138, 12), (150, 11)):
        c.rect(i, top(i) - h, 8, h + 2, wall)
        for k in (0, 3, 6):
            c.rect(i + k, top(i) - h - 2, 2, 2, wall)
        c.rect(i + 3, top(i) - h + 4, 1, 3, "plum")
    c.rect(114, top(111) - 27, 1, 11, "ink")
    c.rect(115, top(111) - 27, 7, 4, "red")
    # houses on the slope
    for i in range(20, 230, 9):
        hh = 47 - abs(i - 118) * .52
        if 12 < hh < 38:
            y = g - int(hh) + 8 + (i * 7) % 5
            c.rect(i, y, 6, 5, "#c7aa98"), c.rect(i - 1, y - 1, 8, 1, "#9c5a4d")
            c.rect(i + 2, y + 2, 1, 2, "plum")
    # Atakule
    t, y = 326, g - 30
    c.rect(t + 6, y - 34, 4, 36, wall)
    c.rect(t + 2, y - 40, 12, 3, wall), c.rect(t, y - 44, 16, 4, "plum"), c.rect(t + 2, y - 47, 12, 3, wall)
    c.rect(t + 4, y - 49, 8, 2, wall), c.rect(t + 7, y - 58, 2, 9, wall)
    return c


def mid_blocks(w, g):
    import random
    r = random.Random(938)
    c, l, x = Canvas(), Canvas(), -4
    while x < w:
        bw, bh = r.choice((18, 22, 26, 30)), r.randint(18, 36)
        body = r.choice(("#8d6f78", "#7f6673", "#997a7b"))
        c.rect(x, g - bh, bw, bh, body)
        c.rect(x, g - bh, bw, 2, "#6a5265"), c.rect(x + bw - 1, g - bh, 1, bh, "#6a5265")
        for yy in range(g - bh + 5, g - 4, 6):
            for xx in range(x + 3, x + bw - 4, 5):
                c.rect(xx, yy, 2, 3, "#5d4a60")
                if r.random() < .36:
                    l.rect(xx, yy, 2, 3, "yellow")
        if r.random() < .5:  # rooftop water heater
            c.rect(x + 5, g - bh - 4, 7, 2, "#c7b5ad"), c.rect(x + 6, g - bh - 2, 1, 2, "#6a5265")
        else:
            c.rect(x + bw - 7, g - bh - 7, 1, 7, "#6a5265"), c.rect(x + bw - 9, g - bh - 7, 5, 1, "#6a5265")
        x += bw + r.choice((0, 0, 3))
    return c, l


def street(x0, x1, g):
    c = Canvas()
    c.rect(x0, g, x1 - x0, 2, "stoneD")
    c.rect(x0, g + 1, x1 - x0, 6, "stone")
    for i in range(x0, x1):
        if i % 12 == 0:
            c.rect(i, g + 1, 1, 3, "stoneM")
        if i % 12 == 6:
            c.rect(i, g + 4, 1, 3, "stoneM")
    c.rect(x0, g + 4, x1 - x0, 1, "stoneM")
    c.rect(x0, g + 7, x1 - x0, 1, "ink")
    c.rect(x0, g + 8, x1 - x0, 16, "asphalt")
    for i in range(x0, x1):
        if i % 28 < 14:
            c.rect(i, g + 15, 1, 1, "wheat")
        if (i * 37) % 23 == 0:
            c.px(i, g + 10 + (i * 13) % 11, "asphD")
    return c
