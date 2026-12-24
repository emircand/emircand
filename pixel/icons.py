"""Inventory: 15x15 icons, drawn for this page rather than traced from logos."""
from px import Canvas


def _art(rows, **k):
    c = Canvas()
    c.art(0, 0, rows, k)
    return c


def java():
    return _art([
        "......r..r.....", ".....r..r......", "......r..r.....", "...............", "..wwwwwwwwww...", "..wwwwwwwwwwww.",
        "..wwwwwwwwww.w.", "..wwwwwwwwww.w.", "..wwwwwwwwwww..", "...wwwwwwww....", "....wwwwww.....", ".bbbbbbbbbbbb..",
        "..bbbbbbbbbb..."], r="red", w="white", b="blue")


def spring():
    return _art([
        "............gg.", "..........gggg.", ".....ggggggdgg.", "...ggggggggdgg.", "..ggggggggdggg.", ".gggggggddgggg.",
        ".ggggggdgggggg.", ".gggggdggggggg.", ".ggggdggggggg..", "..ggdggggggg...", "..gdggggggg....", ".dd..gggg......",
        "dd............."], g="grass", d="leafD")


def react():
    return _art([
        "...bb.....bb...", "..b..b...b..b..", "..b...b.b...b..", "..b....b....b..", "...b..b.b..b...", "..bbbbbbbbbbb..",
        ".b..b..W..b..b.", "b...b.WWW.b...b", ".b..b..W..b..b.", "..bbbbbbbbbbb..", "...b..b.b..b...", "..b....b....b..",
        "..b...b.b...b..", "..b..b...b..b..", "...bb.....bb..."], b="sky", W="white")


def typescript():
    c = Canvas()
    c.rect(1, 1, 13, 13, "blue")
    c.text(2, 5, "T", "white"), c.text(8, 5, "S", "white")
    return c


def rust():
    c = Canvas()
    for i in (2, 6, 10):
        c.rect(i, 0, 3, 15, "apricot"), c.rect(0, i, 15, 3, "apricot")
    c.disc(7, 7, 6, "apricot")
    c.art(4, 3, ["xxxxx.", "xx..xx", "xx..xx", "xxxxx.", "xx.xx.", "xx..xx", "xx..xx"], dict(x="rust"))
    return c


def tauri():
    c = Canvas()
    c.disc(5, 9, 5, "yellow"), c.disc(5, 9, 3, None)
    c.disc(9, 5, 5, "mint"), c.disc(9, 5, 3, None)
    c.disc(5, 9, 1, "yellow"), c.disc(9, 5, 1, "mint")
    return c


def python():
    return _art([
        "....bbbbbb.....", "...bwbbbbbb....", "...bbbbbbbb....", ".......bbbb....", "..bbbbbbbbb.yy.", ".bbbbbbbbbb.yyy",
        ".bbbbbbbbb..yyy", ".bbb..yyyyyyyyy", ".bbb.yyyyyyyyyy", "..bb.yyyyyyyyy.", ".....yyyy......", ".....yyyyyyyy..",
        ".....yyyyyywy..", "......yyyyyy..."], b="blue", w="white", y="yellow")


def postgres():
    return _art([
        "..bb..bbbb..bb.", ".bbbbbbbbbbbbbb", ".bbbdbbbbbbdbbb", ".bbbdbbbbbbdbbb", ".bbbdbebbebdbbb", ".bbbdbbbbbbdbbb",
        "..bbdbbbbbbdbb.", "....bbbbbbbb...", "...w.bbbbb.w...", "...ww.bbbb.w...", "......bbbb.....", "......bbbb..bb.",
        ".......bbbbbb..", "........bbbb..."], b="sky", d="blue", e="ink", w="white")


def sqlite():
    c = Canvas()
    for j in range(3):
        c.disc(7, 11 - j * 4, 6, "stoneM", 2), c.rect(1, 9 - j * 4 + 1, 13, 2, "stoneM")
        c.disc(7, 9 - j * 4, 6, "stone", 1)
    c.disc(7, 1, 4, "white", 0)
    return c


def docker():
    c = Canvas()
    for x, y in ((2, 5), (6, 5), (10, 5), (6, 1)):
        c.rect(x, y, 3, 3, "white"), c.rect(x + 1, y, 1, 3, "sky")
    c.rect(0, 9, 15, 2, "sky"), c.rect(1, 11, 13, 1, "sky"), c.rect(2, 12, 10, 1, "sky"), c.rect(4, 13, 6, 1, "sky")
    c.px(3, 10, "ink")
    return c


def _sheet(tab, mark):
    c = Canvas()
    c.rect(2, 0, 11, 15, "white"), c.rect(10, 0, 3, 3, None), c.rect(10, 1, 1, 2, "stoneM"), c.rect(10, 2, 2, 1, "stoneM")
    c.rect(2, 9, 11, 5, tab)
    mark(c)
    return c


def pdf():
    return _sheet("red", lambda c: [c.rect(4, y, w, 1, "stoneM") for y, w in ((3, 4), (5, 7), (7, 6))])


def excel():
    return _sheet("leaf", lambda c: [c.rect(x, y, 2, 1, "leaf") for y in (4, 6, 8) for x in (3, 6, 9)])


ALL = [("Java", java), ("Spring", spring), ("React", react), ("TypeScript", typescript), ("Rust", rust),
       ("Tauri", tauri), ("Python", python), ("Postgres", postgres), ("SQLite", sqlite), ("Docker", docker)]
BY = dict(ALL) | {"PDF in": pdf, "Excel out": excel}
