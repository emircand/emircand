"""Draws the town. Run `python3 pixel/build.py` to rebuild every file in assets/.

One SVG user unit is one game pixel. No scripts, no fonts, no external requests:
GitHub serves README images behind a strict CSP, so everything is paths and CSS.
"""
from pathlib import Path

import icons
import town
from px import Canvas, P, title_canvas, width

OUT = Path(__file__).resolve().parent.parent / "assets"
W, WORLD, BOX = 282, 142, 46
H, G = WORLD + BOX, 118          # full height, ground line
STEP = 190                       # distance between two stops
RM = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"

STOPS = [  # title, badge, two lines of dialogue, seconds
    ("Emircan", "", "Hi, I'm Emircan, a full stack developer.", "Every building here is an app I built.", 6.5),
    ("Araç Takip", "public", "Keeps a waste collection fleet in order:", "trips, fuel, paperwork and breakdowns.", 6.5),
    ("Maliyet Analizi", "public", "Reads the ministry's unit price PDFs and", "writes today's building cost to Excel.", 6.5),
    ("Sümen", "private", "A lawyer's whole case file on one desk,", "whatever format each document came in.", 6.5),
    ("Budgy", "private", "Income, spending, budgets, investments.", "The data never leaves your computer.", 6.5),
    ("Bağlama Öğrenici", "private", "Shows the score, holds a 9/8 aksak beat", "and helps you tune your bağlama.", 7.5),
]
WALK, OUTRO = 2.6, 2.0
BUILDINGS = [town.garage, town.site, town.law, town.bank, town.saz_house]
OFFSET = [118, 112, 120, 116, 112]   # left edge on screen when the camera stops

# --- timeline ------------------------------------------------------------------
t, arrive, leave = 0.0, [], []
for i, s in enumerate(STOPS):
    arrive.append(t)
    t += s[4]
    leave.append(t)
    if i < len(STOPS) - 1:
        t += WALK
T = t + OUTRO
SHUT, OPEN = T - 1.2, T - .6      # curtain closed between these two


def pc(sec):
    return f"{max(0, min(100, sec / T * 100)):.3f}%"


def frames(name, stops):
    body = "".join(f"{pc(a)}{{{b}}}" for a, b in stops)
    return f"@keyframes {name}{{{body}}}"


def tx(n):
    return f"transform:translateX({n}px)"


def run(name, extra=""):
    return f"animation:{name} {T:.1f}s linear infinite{extra}"


def camera(name, step):
    f = [(0, tx(0))]
    for i in range(1, len(STOPS)):
        f.append((leave[i - 1], f"{tx(-step * (i - 1))};animation-timing-function:steps({step})"))
        f.append((arrive[i], tx(-step * i)))
    f += [(SHUT, f"{tx(-step * (len(STOPS) - 1))};animation-timing-function:step-end"), (SHUT + .1, tx(0)), (T, tx(0))]
    return frames(name, f)


def opacity_track(name, values, n=4):
    """values[i] holds during stop i and moves in n steps while walking."""
    f = []
    for i, v in enumerate(values):
        f.append((arrive[i], f"opacity:{v};animation-timing-function:step-end"))
        f.append((leave[i], f"opacity:{v};animation-timing-function:steps({n})"))
    f += [(leave[-1] + .1, f"opacity:{values[-1]};animation-timing-function:step-end"),
          (SHUT + .1, f"opacity:{values[0]}"), (T, f"opacity:{values[0]}")]
    return frames(name, f)


def shown(name, spans):
    """Visible only inside the given (start, end) spans."""
    f, first = [], any(a == 0 for a, _ in spans)
    f.append((0, f"opacity:{int(first)};animation-timing-function:step-end"))
    for a, b in spans:
        if a > 0:
            f.append((a, "opacity:1;animation-timing-function:step-end"))
        f.append((b, "opacity:0;animation-timing-function:step-end"))
    f.append((T, "opacity:0"))
    return frames(name, sorted(f))


def svg(w, h, title, desc, css, defs, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * 3}" height="{h * 3}" '
            f'shape-rendering="crispEdges" role="img" aria-labelledby="t d"><title id="t">{title}</title>'
            f'<desc id="d">{desc}</desc><style>{css}{RM}</style><defs>{defs}</defs>{body}</svg>\n')


# Small loops shared by the hero and the cards
LOOPS = """
.idle{animation:idle .5s step-end infinite}@keyframes idle{50%{transform:translateY(1px)}}
.bob{animation:bob 1.2s step-end infinite}@keyframes bob{25%{transform:translateY(-1px)}50%{transform:translateY(-2px)}75%{transform:translateY(-1px)}}
.blink{animation:blink 1s step-end infinite}@keyframes blink{50%{opacity:0}}
.puff{animation:puff 1.6s steps(6) infinite}@keyframes puff{from{opacity:.9}to{transform:translate(-14px,-7px);opacity:0}}
.trolley{animation:trolley 14s steps(34) infinite alternate}@keyframes trolley{0%,15%{transform:translateX(0)}85%,100%{transform:translateX(-34px)}}
.hoist{transform:translateY(6px);animation:hoist 7s steps(20) infinite alternate}@keyframes hoist{0%{transform:translateY(0)}100%{transform:translateY(20px)}}
.tilt{transform-origin:6px 0;animation:tilt 2.4s step-end infinite}@keyframes tilt{0%,50%{transform:rotate(0)}25%{transform:rotate(7deg)}75%{transform:rotate(-7deg)}}
.fly{opacity:0;animation:fly 4.2s steps(28) infinite}@keyframes fly{0%{opacity:0;transform:translate(0,8px)}12%{opacity:1}45%{opacity:1;transform:translate(-14px,-14px)}80%{opacity:1;transform:translate(-32px,-18px)}88%,100%{opacity:0;transform:translate(-38px,-16px)}}
.f4{opacity:0;animation:f4 .72s step-end infinite}@keyframes f4{0%{opacity:1}25%,100%{opacity:0}}
.f40{opacity:1}.f41{animation-delay:-.54s}.f42{animation-delay:-.36s}.f43{animation-delay:-.18s}
.note{opacity:0;animation:note 3.3s steps(16) infinite}@keyframes note{0%{opacity:0;transform:translate(0,4px)}15%{opacity:1}50%{transform:translate(4px,-8px)}80%{opacity:1}100%{opacity:0;transform:translate(-1px,-20px)}}
""".replace("\n", "")


# --- skies -----------------------------------------------------------------------
SKIES = [
    ["#8fc7d6", "#a9d3d3", "#cde0cb", "#efe3b9", "#f7d58b"],     # morning
    ["#6fb3d2", "#86c1d8", "#a3d0dc", "#c3dfdf", "#e2ebdc"],     # noon
    ["#86aebf", "#b5bfae", "#dcc794", "#efbf78", "#f0a45d"],     # afternoon
    ["#6b4c78", "#94587a", "#c46a6b", "#e88b5f", "#f7c06e"],     # golden hour
    ["#3b3470", "#6b437c", "#b45a72", "#e58563", "#f7b06a"],     # dusk
    ["#1b1938", "#221f48", "#2d2960", "#413a80", "#64508c"],     # night
]
DARK = [0, 0, .05, .15, .30, .44]    # how much the world dims at each stop


def sky_pattern(i, bands, h=G, split=None):
    """Horizontal bands with a dithered seam, stored as one 4px wide tile."""
    c = Canvas()
    split = split or [0, 38, 56, 72, 86]
    for k, (y, b) in enumerate(zip(split, bands)):
        c.rect(0, y, 4, (split[k + 1] if k + 1 < len(split) else h) - y, b)
        if k:
            for x in range(4):
                if x % 2 == 0:
                    c.px(x, y - 1, b), c.px(x + 1, y - 3, b)
                if x % 4 == 0:
                    c.px(x, y - 5, b), c.px(x + 2, y - 7, b)
                if x % 4 != 0:
                    c.px(x, y, b)
                else:
                    c.px(x, y, bands[k - 1])
    return f'<pattern id="s{i}" width="4" height="{h}" patternUnits="userSpaceOnUse">{c.svg()}</pattern>'


def stars(w, h, n=46):
    import random
    r, c = random.Random(4), Canvas()
    for _ in range(n):
        c.px(r.randrange(w), r.randrange(h), r.choice(("white", "sky", "wheat")))
    for x, y in ((20, 14), (252, 22)):
        c.rect(x - 1, y, 3, 1, "white"), c.rect(x, y - 1, 1, 3, "white")
    return c


def cloud(rows):
    c = Canvas()
    c.art(0, 0, rows, dict(w="white", s="#dfe3dc"))
    return c


CLOUDS = [
    cloud(["......wwwwww..........", "....wwwwwwwwww..www...", "..wwwwwwwwwwwwwwwwwww.", "wwwwwwwwwwwwwwwwwwwwww", ".ssssssssssssssssssss."]),
    cloud(["....wwww......", "..wwwwwwwww...", "wwwwwwwwwwwwww", ".ssssssssssss."]),
]


def corners(w, h, c="ink"):
    """Stepped frame with see-through corners, so it sits on light and dark pages."""
    k = P[c]
    return (f'<path fill="{k}" d="M3 0h{w - 6}v2h-{w - 6}zM3 {h - 2}h{w - 6}v2h-{w - 6}zM0 3h2v{h - 6}h-2zM{w - 2} 3h2v{h - 6}h-2z'
            f'M1 1h3v3h-3zM{w - 4} 1h3v3h-3zM1 {h - 4}h3v3h-3zM{w - 4} {h - 4}h3v3h-3z"/>')


def frame_clip(w, h):
    return f'<clipPath id="f"><path d="M3 0h{w - 6}v1h2v2h1v{h - 6}h-1v2h-2v1h-{w - 6}v-1h-2v-2h-1v-{h - 6}h1v-2h2z"/></clipPath>'


# --- hero ------------------------------------------------------------------------
def hero():
    css, defs, b = [LOOPS], [frame_clip(W, H)], []
    n = len(STOPS)

    for i, bands in enumerate(SKIES):
        defs.append(sky_pattern(i, bands))
        if i:
            css.append(f".s{i}{{opacity:0;{run(f's{i}')}}}")
            css.append(opacity_track(f"s{i}", [0] * i + [1] * (n - i), 5))
        b.append(f'<rect class="s{i}" width="{W}" height="{G}" fill="url(#s{i})"/>')

    # sun falls behind the castle, moon follows
    sun, moon = Canvas(), Canvas()
    sun.disc(9, 9, 9, "wheat"), sun.disc(9, 9, 7, "white")
    moon.disc(8, 8, 8, "cream"), moon.disc(5, 6, 2, "stone"), moon.disc(10, 11, 1, "stone"), moon.disc(11, 5, 1, "stone")
    path_ = [(16, 44), (36, 40), (62, 42), (176, 54), (226, 104), (226, 120)]
    f = []
    for i, (x, y) in enumerate(path_):
        f.append((arrive[i], f"transform:translate({x}px,{y}px)"))
        f.append((leave[i], f"transform:translate({x}px,{y}px);animation-timing-function:steps(24)"))
    f += [(SHUT + .1, f"transform:translate({path_[-1][0]}px,{path_[-1][1]}px);animation-timing-function:step-end"),
          (SHUT + .2, "transform:translate(16px,44px)"), (T, "transform:translate(16px,44px)")]
    css.append(f".sun{{transform:translate(16px,44px);{run('sun')}}}" + frames("sun", f))
    b.append(f'<g class="sun">{sun.svg()}</g>')

    css.append(".c{animation:c 90s steps(330) infinite}@keyframes c{from{transform:translateX(0)}to{transform:translateX(-330px)}}")
    css.append(f".cl{{{run('cl')}}}" + opacity_track("cl", [.95, .95, .8, .45, .25, .1]))
    cl = "".join(f'<g transform="translate({x} {y})">{CLOUDS[k].svg()}</g>' for x, y, k in ((40, 46, 1), (226, 42, 0), (150, 58, 1)))
    b.append(f'<g class="cl"><g class="c">{cl}<g transform="translate(330 0)">{cl}</g></g></g>')

    # parallax layers
    css.append(f".far{{{run('far')}}}.mid{{{run('mid')}}}.cam{{{run('cam')}}}")
    css.append(camera("far", 26) + camera("mid", 76) + camera("cam", STEP))
    b.append(f'<g class="far">{town.far_hills(W + 26 * (n - 1) + 2, G - 8).svg()}</g>')
    blocks, block_lights = town.mid_blocks(W + 76 * (n - 1) + 4, G)
    css.append(f".lt{{opacity:0;{run('lt')}}}" + opacity_track("lt", [0, 0, 0, .55, 1, 1], 3))
    b.append(f'<g class="mid">{blocks.svg()}<g class="lt">{block_lights.svg()}</g></g>')

    # the street, split per lot so the paths stay short
    end = STEP * (n - 1) + W
    lots, lights, glow, above = [town.street(-2, end + 2, G).svg()], [], [], []
    green = Canvas()
    for i in range(n):
        x0 = STEP * i
        for px_, h in (((92, 38),) if i == 0 else ()) + ((272, 46), (286, 36)):
            town.tree(green, x0 + px_ - 12, G, h)
        lc, ll = Canvas(), Canvas()
        town.lamp(lc, ll, x0 + 108 if i else x0 + 14, G)
        lots.append(lc.svg()), lights.append(ll.svg()), glow.append(town.lamp_glow(x0 + 108 if i else x0 + 14, G))
    lots.insert(1, green.svg())
    for i, (fn, x) in enumerate([(town.entrance, 124)] + [(f_, STEP * (k + 1) + OFFSET[k]) for k, f_ in enumerate(BUILDINGS)]):
        c, l, a = fn(x, G)
        lots.append(c.svg() + (a if i < 4 else ""))
        above.append(a if i >= 4 else "")
        lights.append(l.svg())
    b.append(f'<g class="cam">{"".join(lots)}</g>')

    # night falls on everything drawn so far, then the windows come on
    css.append(f".dk{{opacity:0;{run('dk')}}}" + opacity_track("dk", DARK))
    b.append(f'<rect class="dk" y="0" width="{W}" height="{WORLD}" fill="{P["night"]}"/>')
    b.append(f'<g class="s5">{stars(W, 40).svg()}<g transform="translate(246 40)">{moon.svg()}</g></g>')
    b.append(f'<g class="cam"><g class="lt">{"".join(glow)}{"".join(lights)}</g>{"".join(above)}</g>')

    # player and cat
    css.append(".w{animation:w .44s step-end infinite}@keyframes w{0%{opacity:1}25%,100%{opacity:0}}"
               ".w1{animation-delay:-.33s}.w2{animation-delay:-.22s}.w3{animation-delay:-.11s}")
    css.append(f".go{{opacity:0;{run('go')}}}.st{{{run('st')}}}")
    css.append(shown("go", [(leave[i], arrive[i + 1]) for i in range(n - 1)]))
    css.append(shown("st", [(arrive[i], leave[i]) for i in range(n - 1)] + [(arrive[-1], T)]))
    a_, i_, b_ = town.player("a").svg(), town.player("idle").svg(), town.player("b").svg()
    b.append(f'<rect x="72" y="{G + 3}" width="14" height="2" fill="{P["ink"]}" opacity=".3"/>'
             f'<g transform="translate(72 {G - 21})"><g class="st">{i_}</g><g class="go"><g class="w">{a_}</g>'
             f'<g class="w w1">{i_}</g><g class="w w2">{b_}</g><g class="w w3">{i_}</g></g></g>')
    b.append(f'<g transform="translate(50 {G - 5})"><g class="st">{town.cat("sit").svg()}</g></g>'
             f'<g transform="translate(48 {G - 3})"><g class="go"><g class="w">{town.cat("a").svg()}</g><g class="w w1">{town.cat("a").svg()}</g>'
             f'<g class="w w2">{town.cat("b").svg()}</g><g class="w w3">{town.cat("b").svg()}</g></g></g>')

    # name
    name, nw = title_canvas("EMİRCAN DEMİREL")
    b.append(f'<g transform="translate({(W - nw) // 2} 12)">{name.svg()}</g>')

    # curtain covers the rewind
    css.append(f".u{{transform:translateY(-{WORLD // 2 + 1}px);{run('u')}}}.v{{transform:translateY({WORLD // 2 + 1}px);{run('v')}}}")
    for k, d in (("u", -1), ("v", 1)):
        away, shut = f"transform:translateY({d * (WORLD // 2 + 1)}px)", "transform:translateY(0)"
        css.append(frames(k, [(0, away), (SHUT - .7, away + ";animation-timing-function:steps(14)"), (SHUT, shut),
                              (OPEN, shut + ";animation-timing-function:steps(14)"), (T, away)]))
    b.append(f'<rect class="u" width="{W}" height="{WORLD // 2}" fill="{P["ink"]}"/>'
             f'<rect class="v" y="{WORLD // 2}" width="{W}" height="{WORLD // 2}" fill="{P["ink"]}"/>')

    # dialogue
    y = WORLD
    box = Canvas()
    box.rect(0, y, W, BOX, "ink")
    box.rect(4, y + 3, W - 8, BOX - 7, "cream")
    box.frame(5, y + 4, W - 10, BOX - 9, "steppe")
    for cx, cy in ((4, y + 3), (W - 5, y + 3), (4, H - 5), (W - 5, H - 5)):
        box.px(cx, cy, "ink")
    box.rect(9, y + 8, 30, 30, "ink"), box.rect(10, y + 9, 28, 28, "mint"), box.rect(10, y + 27, 28, 10, "teal")
    face = town.portrait()
    face.outline()
    box.paste(Canvas_clip(face, 0, -1, 24, 26), 12, y + 11)
    b.append(box.svg())
    more = Canvas()
    more.art(0, 0, ["xxxxx", ".xxx.", "..x.."], dict(x="brick"))
    b.append(f'<g transform="translate({W - 16} {H - 12})">{town.anim("bob", more)}</g>')
    defs.append(f'<clipPath id="q"><rect x="44" y="{y + 6}" width="{W - 62}" height="{BOX - 12}"/></clipPath>')
    b.append('<g clip-path="url(#q)">')
    for i, (head, badge, l1, l2, _) in enumerate(STOPS):
        assert max(width(l1), width(l2)) <= W - 64, (l1, width(l1), l2, width(l2))
        c = Canvas()
        e = c.text(46, y + 9, head, "brick")
        if badge:
            bw = width(badge) + 6
            c.rect(e + 5, y + 7, bw, 11, "teal" if badge == "public" else "stoneD")
            c.text(e + 8, y + 8, badge, "white")
        body = [Canvas(), Canvas()]
        body[0].text(46, y + 20, l1, "ink"), body[1].text(46, y + 30, l2, "ink")
        a0 = arrive[i] + (.35 if i else .5)
        d1, d2 = width(l1) / 170, width(l2) / 170
        base = "" if i == 0 else "opacity:0;"
        end_ = leave[i] + (.25 if i < n - 1 else SHUT - leave[i])
        css.append(f".d{i}{{{base}{run(f'd{i}')}}}" + shown(f"d{i}", [(arrive[i], end_)]))
        out = [c.svg()]
        for k, (st, dur, s) in enumerate(((a0, d1, l1), (a0 + d1 + .1, d2, l2))):
            w = width(s) + 4
            css.append(f".k{i}{k}{{{tx(w)};{run(f'k{i}{k}')}}}" + frames(f"k{i}{k}", [
                (0, tx(0)), (st, f"{tx(0)};animation-timing-function:steps({max(8, len(s))})"), (st + dur, tx(w)), (T, tx(w))]))
            out.append(f'{body[k].svg()}<rect class="k{i}{k}" x="45" y="{y + 19 + 10 * k}" width="{w}" height="10" fill="{P["cream"]}"/>')
        b.append(f'<g class="d{i}">{"".join(out)}</g>')
    b.append("</g>")

    desc = ("A pixel art street in Ankara. A character and a white Angora cat walk past five buildings, one per app: "
            + ", ".join(s[0] for s in STOPS[1:]) + ". The day turns from morning to night on the way.")
    return svg(W, H, "Emircan Demirel, full stack developer in Ankara", desc, "".join(css), "".join(defs),
               f'<g clip-path="url(#f)">{"".join(b)}</g>{corners(W, H)}')


def Canvas_clip(c, x0, y0, x1, y1):
    k = Canvas()
    k.d = {(x, y): v for (x, y), v in c.d.items() if x0 <= x < x1 and y0 <= y < y1}
    return k


# --- cards: one lot each, with what it is built from --------------------------------
CARDS = [
    ("arac-takip", "Araç Takip", town.garage, 10, 1, ["React", "Spring", "Postgres"]),
    ("maliyet-analizi", "Maliyet Analizi", town.site, 6, 2, ["PDF in", "Python", "Excel out"]),
    ("sumen", "Sümen", town.law, 14, 3, ["Rust", "Tauri", "React"]),
    ("budgy", "Budgy", town.bank, 16, 4, ["Spring", "React", "SQLite"]),
    ("baglama", "Bağlama Öğrenici", town.saz_house, 12, 5, ["Rust", "Tauri", "SQLite"]),
]


def slot(c, x, y, icon):
    c.box(x, y, 23, 23, "navy")
    c.rect(x + 1, y + 1, 21, 1, "plum"), c.rect(x + 1, y + 1, 1, 21, "plum")
    k = icons.BY[icon]()
    xs, ys = [p[0] for p in k.d], [p[1] for p in k.d]
    c.paste(k, x + 11 - (min(xs) + max(xs)) // 2, y + 11 - (min(ys) + max(ys)) // 2)


def card(name, fn, x, phase, items):
    h, g, sw = 104, 86, 170
    defs = frame_clip(W, h) + sky_pattern(0, SKIES[phase], g, [0, 20, 36, 52, 66]) + f'<clipPath id="v"><rect width="{sw}" height="{h}"/></clipPath>'
    c, l, a = fn(x, g)
    dark = DARK[phase]
    b = f'<rect width="{sw}" height="{g}" fill="url(#s0)"/>'
    back = Canvas()
    back.paste(town.mid_blocks(sw, g)[0])
    b += back.svg() + town.street(0, sw, g).svg() + c.svg() + (a if phase < 4 else "")
    b += f'<rect y="0" width="{sw}" height="{h}" fill="{P["night"]}" opacity="{dark}"/>'
    if phase == 5:
        b += stars(sw, 22, 22).svg()
    if phase >= 3:
        b += l.svg()
    b += a if phase >= 4 else ""
    p = Canvas()
    p.rect(sw, 0, W - sw, h, "ink")
    p.rect(sw + 4, 4, W - sw - 8, h - 8, "cream"), p.frame(sw + 5, 5, W - sw - 10, h - 10, "steppe")
    n = len(items)
    y0 = (h - n * 27 + 4) // 2
    for i, it in enumerate(items):
        slot(p, sw + 13, y0 + i * 27, it)
        p.text(sw + 43, y0 + i * 27 + 8, {"Spring": "Spring Boot"}.get(it, it), "ink")
    return svg(W, h, name, f"The {name} building. Beside it: {', '.join(items)}.", LOOPS, defs,
               f'<g clip-path="url(#f)"><g clip-path="url(#v)">{b}</g>{p.svg()}</g>{corners(W, h)}')


def inventory():
    h, c = 92, Canvas()
    c.rect(0, 0, W, h, "ink"), c.rect(4, 4, W - 8, h - 8, "cream"), c.frame(5, 5, W - 10, h - 10, "steppe")
    for i, (label, _) in enumerate(icons.ALL):
        x, y = 8 + (i % 5) * 53, 10 + (i // 5) * 38
        slot(c, x + 15, y, label)
        c.text(x + 27 - width(label) // 2, y + 26, label, "ink")
    return svg(W, h, "Inventory", "Tools in use: " + ", ".join(k for k, _ in icons.ALL) + ".", "", frame_clip(W, h),
               f'<g clip-path="url(#f)">{c.svg()}</g>{corners(W, h)}')


def button(label, kind):
    w, h = 138, 34
    c = Canvas()
    fill, low = ("blueD", "navy") if kind == "in" else ("brick", "rust")
    c.rect(0, 0, w, h, "ink"), c.rect(2, 2, w - 4, h - 4, fill), c.rect(2, h - 6, w - 4, 4, low)
    c.rect(2, 2, w - 4, 1, "sky" if kind == "in" else "apricot")
    if kind == "in":
        c.rect(12, 8, 17, 17, "white"), c.text(16, 13, "in", "blueD")
    else:
        c.box(11, 10, 20, 14, "white")
        c.line(12, 11, 20, 18, "stoneD"), c.line(29, 11, 21, 18, "stoneD")
    c.text(40, 13, label, "white")
    go = Canvas()
    go.art(0, 0, ["x....", "xxx..", "xxxxx", "xxx..", "x...."], dict(x="yellow"))
    css = ".n{animation:n 1s step-end infinite}@keyframes n{50%{transform:translateX(2px)}}"
    return svg(w, h, label, label, css, frame_clip(w, h),
               f'<g clip-path="url(#f)">{c.svg()}<g transform="translate({w - 16} 14)">{town.anim("n", go)}</g></g>')


def bench():
    """Closing strip: the cat has had enough."""
    h, g = 40, 30
    c = town.street(0, W, g)
    b = f'<rect width="{W}" height="{g}" fill="url(#s0)"/>' + stars(W, 26, 34).svg() + c.svg()
    k = Canvas()
    k.rect(110, g - 9, 62, 2, "ochre"), k.rect(110, g - 13, 62, 2, "ochre"), k.rect(110, g - 17, 62, 2, "ochre")
    k.rect(114, g - 18, 2, 18, "ink"), k.rect(166, g - 18, 2, 18, "ink")
    k.paste(town.cat("sleep"), 132, g - 18)
    z = Canvas()
    z.text(0, 0, "z", "wheat")
    l1, l2 = Canvas(), Canvas()
    town.lamp(l1, l2, 210, g + 4)
    b += k.svg()
    for i in range(3):
        b += f'<g transform="translate(136 {g - 25})">{town.anim("z", z, f"animation-delay:-{i}s")}</g>'
    css = ".z{opacity:0;animation:z 3s steps(12) infinite}@keyframes z{0%{opacity:0}20%{opacity:1}80%{opacity:1}100%{opacity:0;transform:translate(14px,-12px)}}"
    return svg(W, h, "Good night", "A white Angora cat asleep on a bench under the stars.", css,
               frame_clip(W, h) + sky_pattern(0, SKIES[5], g, [0, 8, 14, 20, 26]), f'<g clip-path="url(#f)">{b}</g>{corners(W, h)}')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    files = {"town.svg": hero(), "inventory.svg": inventory(), "linkedin.svg": button("LinkedIn", "in"),
             "mail.svg": button("Send a letter", "mail"), "bench.svg": bench()}
    for slug, name, fn, x, phase, items in CARDS:
        files[f"{slug}.svg"] = card(name, fn, x, phase, items)
    for k, v in files.items():
        (OUT / k).write_text(v, encoding="utf-8")
        print(f"{k:22}{len(v) / 1024:7.1f} KB")
    print("loop", round(T, 1), "s; stops at", [round(a, 1) for a in arrive])
