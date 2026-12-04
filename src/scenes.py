"""Text-free vector scenes, one per story. Each returns an <svg> drawn on a 320x120 canvas."""

import random


def _svg(body, defs=""):
    return ('<svg viewBox="0 0 320 120" preserveAspectRatio="xMidYMid slice" '
            'xmlns="http://www.w3.org/2000/svg"><defs>' + defs + '</defs>' + body + '</svg>')


def _sky(id_, top, bottom):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>')


def _windows(x, y, w, h, lit="#ffd98a", dark="#3b4660", seed=1):
    rnd = random.Random(seed)
    out = []
    for yy in range(y + 5, y + h - 6, 9):
        for xx in range(x + 4, x + w - 5, 8):
            out.append(f'<rect x="{xx}" y="{yy}" width="4" height="5" fill="{lit if rnd.random() < .45 else dark}"/>')
    return "".join(out)


def _smoke(x, y, n=5, seed=3):
    rnd = random.Random(seed)
    return "".join(
        f'<circle cx="{x + rnd.uniform(-4, 10) + i * 4:.1f}" cy="{y - i * 11}" r="{6 + i * 2.2:.1f}" '
        f'fill="#4a4a52" opacity="{0.85 - i * 0.12:.2f}"/>' for i in range(n))


def _fire(x, y, s=1.0):
    return (f'<path d="M{x} {y} q{-8*s} {-10*s} {-2*s} {-22*s} q{3*s} {9*s} {8*s} {6*s} q{-1*s} {-9*s} {6*s} {-14*s} '
            f'q{4*s} {14*s} {-1*s} {30*s} z" fill="#f2672a"/>'
            f'<path d="M{x+2*s} {y} q{-4*s} {-6*s} {0} {-12*s} q{4*s} {5*s} {4*s} {12*s} z" fill="#ffd34d"/>')


def _waves(y, color, step=28):
    return "".join(f'<path d="M{x} {y} q7 -5 14 0 t14 0" fill="none" stroke="{color}" stroke-width="1.5"/>'
                   for x in range(-10, 330, step))


def _column_building(x, base, w, h, wall, roof, col):
    n = max(4, w // 16)
    return (f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{wall}"/>'
            f'<polygon points="{x-8},{base-h} {x+w/2},{base-h-24} {x+w+8},{base-h}" fill="{roof}"/>'
            + "".join(f'<rect x="{x + 8 + i * (w - 20) / (n - 1):.1f}" y="{base-h+6}" width="6" height="{h-12}" fill="{col}"/>'
                      for i in range(n))
            + f'<rect x="{x-8}" y="{base-6}" width="{w+16}" height="6" fill="{roof}"/>')


def jobs():
    """Monthly payroll bars, the last one below zero, beside a worker's hard hat."""
    b = '<rect width="320" height="120" fill="#13213d"/>'
    b += "".join(f'<line x1="14" y1="{y}" x2="250" y2="{y}" stroke="#24365c"/>' for y in (20, 40, 60, 80, 100))
    b += '<line x1="14" y1="78" x2="250" y2="78" stroke="#c9d3e6" stroke-width="1.5"/>'
    vals = [62, 48, 55, 40, 30, 34, 22, 26, 18, 12, -8]
    for i, v in enumerate(vals):
        x = 22 + i * 21
        if v >= 0:
            b += f'<rect x="{x}" y="{78 - v}" width="14" height="{v}" fill="#4f8fe0"/>'
        else:
            b += f'<rect x="{x}" y="78" width="14" height="{-v}" fill="#e5483b"/>'
    b += '<path d="M245 92 l8 10 l8 -10" stroke="#e5483b" stroke-width="3" fill="none"/>'
    b += '<path d="M268 70 q22 -30 44 0 z" fill="#f2c14e"/><rect x="262" y="68" width="56" height="6" rx="3" fill="#d9a92f"/>'
    b += '<rect x="270" y="86" width="40" height="24" rx="3" fill="#7d8aa3"/><rect x="282" y="80" width="16" height="7" rx="2" fill="none" stroke="#7d8aa3" stroke-width="3"/>'
    return _svg(b)


def rbi():
    """A central bank facade with a rising arrow and a rupee coin."""
    d = _sky("isky", "#f6d7a7", "#fbeeda")
    b = '<rect width="320" height="120" fill="url(#isky)"/><rect y="106" width="320" height="14" fill="#c9a46a"/>'
    b += _column_building(30, 108, 150, 62, "#f4ece0", "#c56b2c", "#e2d5c0")
    b += '<line x1="105" y1="4" x2="105" y2="24" stroke="#555" stroke-width="2"/>'
    b += '<rect x="106" y="4" width="22" height="5" fill="#ff9933"/><rect x="106" y="9" width="22" height="5" fill="#fff"/>'
    b += '<rect x="106" y="14" width="22" height="5" fill="#138808"/><circle cx="117" cy="11.5" r="1.8" fill="#000080"/>'
    b += '<path d="M200 96 L232 70 L250 80 L292 30" stroke="#b3261e" stroke-width="6" fill="none" stroke-linejoin="round"/>'
    b += '<path d="M276 26 L298 24 L294 46 z" fill="#b3261e"/>'
    b += '<circle cx="222" cy="40" r="16" fill="#e6b93c" stroke="#a5801f" stroke-width="2"/>'
    b += '<path d="M215 33 h14 M215 38 h14 M219 33 q8 0 8 5 q0 5 -8 5 l9 9" stroke="#7a5a12" stroke-width="2.2" fill="none"/>'
    return _svg(b, d)


def mourn():
    """Half-mast Ukrainian flag over a row of thirteen candles at dusk."""
    d = _sky("msky", "#1f2740", "#5a5470")
    b = '<rect width="320" height="120" fill="url(#msky)"/>'
    for i, (x, w, h) in enumerate([(150, 30, 70), (184, 24, 54), (212, 40, 82), (256, 28, 60), (288, 32, 74)]):
        b += f'<rect x="{x}" y="{120-h}" width="{w}" height="{h}" fill="#2c3350"/>' + _windows(x, 120 - h, w, h, lit="#c9a86a", dark="#333b58", seed=20 + i)
    b += '<rect x="226" y="30" width="12" height="10" fill="#2c3350"/><path d="M224 32 q8 -16 16 0 z" fill="#d8b04a"/>'
    b += '<line x1="40" y1="6" x2="40" y2="110" stroke="#c9cdd6" stroke-width="3"/>'
    b += '<rect x="42" y="44" width="52" height="17" fill="#2a6fdb"/><rect x="42" y="61" width="52" height="17" fill="#f6d02f"/>'
    b += '<path d="M42 44 l10 0 l-6 10 z" fill="#111"/>'
    for i in range(13):
        x = 64 + i * 18
        b += f'<rect x="{x}" y="96" width="8" height="18" rx="1" fill="#efe6d2"/>'
        b += f'<ellipse cx="{x+4}" cy="91" rx="3" ry="6" fill="#ffcf5c"/><ellipse cx="{x+4}" cy="92" rx="1.4" ry="3" fill="#fff6d0"/>'
    b += '<rect y="114" width="320" height="6" fill="#1a1f33"/>'
    return _svg(b, d)


def market():
    """A trading screen: a run of green candles, then a red plunge."""
    b = '<rect width="320" height="120" fill="#101826"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="320" y2="{y}" stroke="#223049"/>' for y in range(15, 120, 20))
    rnd = random.Random(4)
    y = 88
    for i in range(14):
        x = 14 + i * 21
        if i < 10:
            o, c = y, y - rnd.uniform(4, 9)
        else:
            o, c = y, y + rnd.uniform(9, 14)
        top, bot = min(o, c), max(o, c)
        col = "#22c55e" if c < o else "#ef4444"
        b += f'<line x1="{x+6}" y1="{top-5:.1f}" x2="{x+6}" y2="{bot+5:.1f}" stroke="{col}" stroke-width="1.5"/>'
        b += f'<rect x="{x}" y="{top:.1f}" width="12" height="{bot-top:.1f}" fill="{col}"/>'
        y = c
    return _svg(b)


def riyadh():
    """Night skyline with an interceptor meeting a cruise missile high above the city."""
    d = _sky("rsky", "#0d1530", "#33406b")
    b = '<rect width="320" height="120" fill="url(#rsky)"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="1" fill="#fff" opacity=".7"/>' for x, y in [(20, 12), (60, 30), (240, 14), (300, 34), (150, 8)])
    for i, (x, w, h) in enumerate([(0, 40, 44), (44, 26, 58), (200, 34, 52), (238, 30, 40), (272, 48, 62)]):
        b += f'<rect x="{x}" y="{120-h}" width="{w}" height="{h}" fill="#222b45"/>' + _windows(x, 120 - h, w, h, seed=10 + i)
    b += '<path d="M122 120 L138 40 Q150 26 162 40 L178 120 z" fill="#3c4a72"/>'
    b += '<path d="M140 48 Q150 34 160 48 L157 62 Q150 54 143 62 z" fill="#0d1530"/>'
    b += '<path d="M318 30 L236 22" stroke="#ff9a5a" stroke-width="1.5" stroke-dasharray="4 3"/>'
    b += '<path d="M60 116 Q120 50 222 22" fill="none" stroke="#ffe08a" stroke-width="1.5" stroke-dasharray="4 3"/>'
    b += '<circle cx="228" cy="22" r="9" fill="#ffd166" opacity=".9"/><circle cx="228" cy="22" r="4" fill="#fff"/>'
    b += "".join(f'<line x1="228" y1="22" x2="{228 + dx}" y2="{22 + dy}" stroke="#ffcf6b" stroke-width="1.5"/>'
                 for dx, dy in [(16, -8), (18, 6), (-4, 16), (8, 15), (-14, -10), (-16, 4)])
    return _svg(b, d)


def heat():
    """A blazing sun over a harbour arch bridge, heat haze and a thermometer in the red."""
    d = _sky("htsky", "#f08a3c", "#fbd38d")
    b = '<rect width="320" height="120" fill="url(#htsky)"/><circle cx="64" cy="34" r="22" fill="#fff1b8"/>'
    b += "".join(f'<line x1="64" y1="34" x2="{64 + dx}" y2="{34 + dy}" stroke="#fff1b8" stroke-width="2.5"/>'
                 for dx, dy in [(36, 0), (-36, 0), (0, 32), (26, 22), (-26, 22), (26, -20), (-26, -20)])
    b += '<rect y="88" width="320" height="32" fill="#2f7fa0"/>' + _waves(106, "#9fd3e6", 30)
    b += '<path d="M40 88 Q150 18 260 88" fill="none" stroke="#5a5f66" stroke-width="7"/>'
    b += '<path d="M56 88 Q150 34 244 88" fill="none" stroke="#5a5f66" stroke-width="3"/>'
    b += "".join(f'<line x1="{x}" y1="{88 - (1 - ((x - 150) / 110) ** 2) * 70 + 6:.1f}" x2="{x}" y2="80" stroke="#5a5f66" stroke-width="1.5"/>' for x in range(70, 240, 16))
    b += '<rect x="20" y="78" width="270" height="5" fill="#4a4f56"/><rect x="30" y="60" width="12" height="28" fill="#c9b48a"/><rect x="258" y="60" width="12" height="28" fill="#c9b48a"/>'
    b += '<rect x="286" y="14" width="16" height="70" rx="8" fill="#fff"/><rect x="291" y="22" width="6" height="62" fill="#d62828"/><circle cx="294" cy="90" r="12" fill="#d62828"/>'
    return _svg(b, d)


def gaza():
    """Flooded tents beside a hospital, rain, and a fuel gauge near empty."""
    d = _sky("gzsky", "#7f8ea3", "#c8cfd8")
    b = '<rect width="320" height="120" fill="url(#gzsky)"/>'
    b += "".join(f'<line x1="{x}" y1="{y}" x2="{x-4}" y2="{y+10}" stroke="#e8eef5" stroke-width="1" opacity=".7"/>'
                 for x, y in [(30, 8), (70, 20), (110, 6), (150, 18), (190, 4), (230, 16), (270, 8), (300, 24), (50, 40), (130, 36)])
    b += '<rect x="196" y="36" width="96" height="64" fill="#e9e4da"/><rect x="230" y="50" width="28" height="28" fill="#fff"/>'
    b += '<rect x="240" y="54" width="8" height="20" fill="#d23b2f"/><rect x="234" y="60" width="20" height="8" fill="#d23b2f"/>'
    b += _windows(196, 36, 30, 64, lit="#f3dca0", dark="#6d7280", seed=5)
    b += '<path d="M262 30 a18 18 0 0 1 36 0" fill="none" stroke="#333" stroke-width="4"/>'
    b += '<line x1="280" y1="30" x2="266" y2="22" stroke="#d23b2f" stroke-width="3"/>'
    for x in (14, 70, 126):
        b += f'<polygon points="{x},96 {x+24},66 {x+48},96" fill="#dcd2bc" stroke="#9c927a"/>'
        b += f'<polygon points="{x+18},96 {x+24},80 {x+30},96" fill="#5b5444"/>'
    b += '<rect y="92" width="320" height="28" fill="#6f8796" opacity=".9"/>' + _waves(104, "#c6d6df", 26)
    return _svg(b, d)


def summit():
    """A long summit table with five delegations' flags on stands."""
    b = '<rect width="320" height="120" fill="#e8e1d2"/><rect y="0" width="320" height="56" fill="#264a7a"/>'
    b += '<rect x="0" y="52" width="320" height="6" fill="#c9a640"/>'
    flags = [  # Argentina, Brazil, Uruguay, Paraguay, Bolivia
        '<rect width="22" height="5" fill="#74acdf"/><rect y="5" width="22" height="5" fill="#fff"/><rect y="10" width="22" height="5" fill="#74acdf"/><circle cx="11" cy="7.5" r="2" fill="#f6b40e"/>',
        '<rect width="22" height="15" fill="#009c3b"/><polygon points="11,2 20,7.5 11,13 2,7.5" fill="#ffdf00"/><circle cx="11" cy="7.5" r="3" fill="#002776"/>',
        '<rect width="22" height="15" fill="#fff"/>' + "".join(f'<rect y="{1.7 + i * 3.4:.1f}" width="22" height="1.7" fill="#0038a8"/>' for i in range(4)) + '<rect width="9" height="8" fill="#fff"/><circle cx="4.5" cy="4" r="2.4" fill="#fcd116"/>',
        '<rect width="22" height="5" fill="#d52b1e"/><rect y="5" width="22" height="5" fill="#fff"/><rect y="10" width="22" height="5" fill="#0038a8"/>',
        '<rect width="22" height="5" fill="#d52b1e"/><rect y="5" width="22" height="5" fill="#f9e300"/><rect y="10" width="22" height="5" fill="#007934"/>',
    ]
    for i, f in enumerate(flags):
        x = 30 + i * 58
        b += f'<line x1="{x}" y1="18" x2="{x}" y2="74" stroke="#777" stroke-width="2"/><g transform="translate({x + 1} 18)">{f}</g>'
    b += '<path d="M0 88 h320 v10 h-320 z" fill="#6b4226"/><rect x="0" y="74" width="320" height="16" fill="#8a5630"/>'
    for i in range(6):
        x = 22 + i * 56
        b += f'<circle cx="{x + 14}" cy="64" r="7" fill="#2b2b2b"/><rect x="{x + 4}" y="70" width="20" height="8" rx="3" fill="#2b2b2b"/>'
        b += f'<rect x="{x}" y="80" width="18" height="6" fill="#fff"/>'
    return _svg(b)


def _courthouse(flag):
    d = _sky("ctsky", "#a9c6e0", "#e6eef5")
    b = '<rect width="320" height="120" fill="url(#ctsky)"/><rect y="106" width="320" height="14" fill="#9aa48a"/>'
    b += _column_building(24, 108, 150, 60, "#eeeae2", "#cfc6b4", "#dcd5c6")
    b += '<line x1="99" y1="2" x2="99" y2="24" stroke="#555" stroke-width="2"/>' + flag
    b += '<rect x="214" y="92" width="80" height="12" rx="3" fill="#6b4226"/>'
    b += '<g transform="rotate(-28 250 60)"><rect x="226" y="46" width="48" height="20" rx="4" fill="#8a5630"/>'
    b += '<rect x="246" y="64" width="8" height="40" fill="#a0683c"/></g>'
    return b, d


def court_us():
    flag = ('<rect x="100" y="2" width="24" height="14" fill="#b22234"/>'
            + "".join(f'<rect x="100" y="{4 + i * 4}" width="24" height="2" fill="#fff"/>' for i in range(3))
            + '<rect x="100" y="2" width="10" height="8" fill="#3c3b6e"/>')
    b, d = _courthouse(flag)
    return _svg(b, d)


def court_ph():
    flag = ('<rect x="100" y="2" width="24" height="7" fill="#0038a8"/><rect x="100" y="9" width="24" height="7" fill="#ce1126"/>'
            '<polygon points="100,2 110,9 100,16" fill="#fff"/><circle cx="104" cy="9" r="1.6" fill="#fcd116"/>')
    b, d = _courthouse(flag)
    b += '<rect x="186" y="78" width="22" height="28" fill="#5a3b24"/><line x1="197" y1="78" x2="203" y2="62" stroke="#333" stroke-width="2"/>'
    b += '<ellipse cx="204" cy="60" rx="3" ry="4" fill="#222"/>'
    return _svg(b, d)


def beirut():
    """A street of low buildings at dusk, tyre smoke and a crowd with yellow flags."""
    d = _sky("bsky", "#c46a3c", "#f2c38a")
    b = '<rect width="320" height="120" fill="url(#bsky)"/>'
    for i, (x, w, h) in enumerate([(0, 46, 58), (50, 34, 72), (88, 52, 50), (196, 40, 66), (240, 30, 54), (274, 46, 76)]):
        b += f'<rect x="{x}" y="{120-h}" width="{w}" height="{h}" fill="#5d4a42"/>' + _windows(x, 120 - h, w, h, lit="#e8b86a", dark="#4a3a34", seed=30 + i)
    b += _smoke(150, 62, 6, 12) + _fire(150, 104, 1.0) + _fire(164, 104, .7)
    rnd = random.Random(2)
    for i in range(16):
        x = 8 + i * 19 + rnd.uniform(-3, 3)
        b += f'<circle cx="{x:.1f}" cy="102" r="4" fill="#2a2220"/><rect x="{x-4:.1f}" y="105" width="8" height="15" fill="#2a2220"/>'
    for x in (40, 230, 290):
        b += f'<line x1="{x}" y1="104" x2="{x}" y2="80" stroke="#2a2220" stroke-width="2"/><rect x="{x}" y="80" width="16" height="10" fill="#f6d02f"/>'
    return _svg(b, d)


def ballot():
    """Gambia votes with marbles dropped into colour-coded drums, one per candidate."""
    d = _sky("glsky", "#8fc6e6", "#e9f3f8")
    b = '<rect width="320" height="120" fill="url(#glsky)"/><rect y="96" width="320" height="24" fill="#c99b62"/>'
    for i, c in enumerate(["#3a7d44", "#e2b33c", "#c0392b", "#2e6fb7", "#8e44ad"]):
        x = 26 + i * 58
        b += f'<rect x="{x}" y="50" width="40" height="52" rx="6" fill="{c}"/><ellipse cx="{x + 20}" cy="50" rx="20" ry="6" fill="#222"/>'
        b += f'<rect x="{x + 6}" y="62" width="28" height="16" fill="#fff" opacity=".85"/><circle cx="{x + 20}" cy="70" r="5" fill="{c}"/>'
        b += f'<rect x="{x + 17}" y="40" width="6" height="10" fill="#555"/>'
    b += '<circle cx="78" cy="28" r="6" fill="#d8dde3" stroke="#8a929c"/><path d="M70 16 q8 -10 16 0" stroke="#5a3b24" stroke-width="5" fill="none"/>'
    return _svg(b, d)


def chess():
    """A chessboard in perspective with a king and a queen, a match clock beside it."""
    b = '<rect width="320" height="120" fill="#20324f"/>'

    def xs(y, c):
        w = 180 + (y - 64) * 1.6
        return 150 - w / 2 + c * w / 8

    for r in range(4):
        for c in range(8):
            y0, y1 = 64 + r * 14, 64 + (r + 1) * 14
            pts = f"{xs(y0, c):.1f},{y0} {xs(y0, c + 1):.1f},{y0} {xs(y1, c + 1):.1f},{y1} {xs(y1, c):.1f},{y1}"
            b += f'<polygon points="{pts}" fill="{"#efe2c2" if (r + c) % 2 == 0 else "#7a5232"}"/>'
    b += '<path d="M110 92 h20 l-4 -8 h-12 z" fill="#f7f3ea"/><rect x="114" y="62" width="12" height="22" fill="#f7f3ea"/>'
    b += '<rect x="118" y="48" width="4" height="14" fill="#f7f3ea"/><rect x="113" y="53" width="14" height="4" fill="#f7f3ea"/>'
    b += '<path d="M172 98 h22 l-4 -8 h-14 z" fill="#1a1a1a"/><rect x="177" y="70" width="12" height="20" fill="#1a1a1a"/>'
    b += '<path d="M174 70 l3 -12 l3 8 l3 -10 l3 10 l3 -8 l3 12 z" fill="#1a1a1a"/>'
    b += '<rect x="246" y="30" width="62" height="34" rx="4" fill="#3c2a1c"/><circle cx="262" cy="47" r="11" fill="#fff"/>'
    b += '<circle cx="292" cy="47" r="11" fill="#fff"/><line x1="262" y1="47" x2="262" y2="39" stroke="#111" stroke-width="2"/>'
    b += '<line x1="292" y1="47" x2="298" y2="43" stroke="#111" stroke-width="2"/><rect x="256" y="24" width="12" height="6" fill="#b3261e"/>'
    return _svg(b)


SCENES = {f.__name__: f for f in (jobs, rbi, mourn, market, riyadh, heat, gaza, summit, court_us, court_ph,
                                  beirut, ballot, chess)}
