from math import cos, pi, sin

from src.Fragments.Vine_Svg import image_data_uri

_APPLE = "M100 45C70 15 10 25 10 95C10 150 55 190 100 180C145 190 190 150 190 95C190 25 130 15 100 45Z"
_STEM = '<path d="M100 48Q98 25 114 8" fill="none" stroke="#5c2323" stroke-width="10" stroke-linecap="round"/>'
_LEAF = '<path d="M96 34Q62 40 46 12Q80 -4 96 34Z" fill="#93b83a"/>'
_STAR = "M20 5L24.5 14L34 15.5L27 22.5L28.5 32.5L20 28L11.5 32.5L13 22.5L6 15.5L15.5 14Z"
_BURST = (
    "M50 0L58 32L82 10L70 39L100 38L74 53L96 76L65 67L66 100L50 71"
    "L32 97L34 66L4 74L27 53L0 36L31 38L20 9L43 31Z"
)
_FLOWER = "".join(
    f'<circle cx="20" cy="9" r="8" transform="rotate({angle} 20 20)"/>'
    for angle in range(0, 360, 60)
)


def _svg(name: str, view_box: str, content: str) -> str:
    return f'<svg class="an-deco {name}" viewBox="{view_box}" fill="none">{content}</svg>'


def _star(name: str, color: str) -> str:
    return _svg(
        name,
        "0 0 40 40",
        f'<path d="{_STAR}" fill="{color}" stroke="{color}" stroke-width="4" stroke-linejoin="round"/>',
    )


def _poupas() -> str:
    tail = _svg(
        "poupas-tail",
        "0 0 60 60",
        '<path d="M4 58Q18 40 12 26Q4 8 11 4Q18 3 26 18Q34 30 58 32L58 60Z" fill="#fff8e4"/>'
        '<path d="M4 58Q18 40 12 26Q4 8 11 4Q18 3 26 18Q34 30 58 32" stroke="#efc152" stroke-width="4" '
        'stroke-linecap="round" stroke-linejoin="round"/>',
    )
    half = _svg(
        "poupas-half",
        "0 0 200 200",
        f'<path d="{_APPLE}" fill="#d44544"/>'
        f'<path d="{_APPLE}" fill="#ffe9bd" transform="translate(21 23) scale(.79)"/>'
        f"{_STEM}{_LEAF}",
    )
    apple = _svg("poupas-apple", "0 0 200 200", f'<path d="{_APPLE}" fill="#d44544"/>{_STEM}{_LEAF}')
    mascot = f'<img class="an-deco poupas-mascot" src="{image_data_uri("poup_circle.png")}" alt="">'
    squiggle = _svg(
        "poupas-squiggle",
        "0 0 90 60",
        '<path d="M8 5Q2 46 34 46Q54 44 48 30Q38 18 30 32Q28 54 82 56" stroke="#6b2a2a" stroke-width="6" stroke-linecap="round"/>',
    )
    poup = _svg(
        "poupas-poup",
        "0 0 215 82",
        '<g stroke="#7a2e2e" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M6 45Q0 22 30 16Q64 11 68 27Q70 44 35 55M36 24Q40 50 52 76"/>'
        '<path d="M71 44Q62 46 65 55Q69 63 76 57Q80 46 71 44"/>'
        '<path d="M88 42Q87 62 97 60Q106 56 104 41Q105 52 111 59"/>'
        '<path d="M119 39L131 69M121 43Q136 31 142 43Q143 55 127 58"/>'
        '<path d="M132 9L147 39M156 49V50"/>'
        '<path d="M158 67Q175 82 192 70Q202 62 204 50M187 52L205 48L210 66"/></g>',
    )
    return (
        tail
        + half
        + apple
        + mascot
        + squiggle
        + poup
        + _star("poupas-star b", "#f09a37")
        + _star("poupas-star c", "#93b83a")
        + _star("poupas-star d", "#93b83a")
        + _star("poupas-star e", "#93b83a")
        + _star("poupas-star f", "#f09a37")
        + _star("poupas-star g", "#f09a37")
    )


def _meet_tea() -> str:
    heart = "M10 18C-4 8 2 0 10 5C18 0 24 8 10 18Z"
    hearts = _svg(
        "meet-hearts",
        "-2 0 76 22",
        '<g stroke="#6a5bc7" stroke-width="2">'
        f'<path d="{heart}" fill="#6a5bc7"/>'
        f'<path d="{heart}" fill="#bfe0f2" transform="translate(26)"/>'
        f'<path d="{heart}" fill="#fffef6" transform="translate(52)"/></g>',
    )
    search = _svg(
        "meet-search",
        "0 0 200 20",
        '<rect x="1" y="1" width="198" height="18" fill="#fffef6" stroke="#6a5bc7"/>'
        '<circle cx="184" cy="9" r="4" stroke="#6a5bc7" stroke-width="1.5"/><path d="M187 12L191 16" stroke="#6a5bc7" stroke-width="1.5"/>',
    )
    status = _svg(
        "meet-status",
        "0 0 110 24",
        '<g stroke="#fffef6" stroke-width="2.4" stroke-linecap="round">'
        '<path d="M4 9Q14 0 24 9M8 13Q14 8 20 13"/><circle cx="14" cy="18" r="1.4"/>'
        '<circle cx="46" cy="12" r="8"/><path d="M46 7V12L50 14"/>'
        '<rect x="72" y="6" width="28" height="12"/><path d="M103 10V14M77 10V14M82 10V14M87 10V14M92 10V14"/></g>',
    )
    folder = (
        '<path d="M8 12H22L26 17H48V42H8Z" fill="#6a5bc7" transform="translate(4 4)"/>'
        '<path d="M6 10H20L24 15H46V40H6Z" fill="#b5daee" stroke="#6a5bc7" stroke-width="2"/>'
        '<path d="M6 20H46" stroke="#6a5bc7" stroke-width="2"/>'
    )
    page = (
        '<path d="M14 8H32L42 18V46H14Z" fill="#6a5bc7" transform="translate(4 4)"/>'
        '<path d="M12 6H30L40 16V44H12Z" fill="#fffef6" stroke="#6a5bc7" stroke-width="2"/>'
        '<path d="M30 6V16H40" stroke="#6a5bc7" stroke-width="2"/>'
    )
    globe = (
        '<circle cx="28" cy="28" r="20" fill="#fffef6" stroke="#6a5bc7" stroke-width="2.5"/>'
        '<path d="M8 28H48M28 8V48M12 17H44M12 39H44M28 8Q10 28 28 48Q46 28 28 8" stroke="#6a5bc7" stroke-width="2"/>'
    )
    trash = (
        '<path d="M16 16H40L37 48H19Z" fill="#fffef6" stroke="#6a5bc7" stroke-width="2.5"/>'
        '<path d="M12 14H44M22 14V9H34V14M23 22V42M28 22V42M33 22V42" stroke="#6a5bc7" stroke-width="2.5"/>'
    )
    icons = "".join(
        _svg(f"meet-icon {name}", "0 0 56 56", content)
        for name, content in (("a", globe), ("b", folder), ("c", page), ("d", trash))
    )
    return hearts + search + status + icons


def _pindorama() -> str:
    rays = "".join(
        f'<path d="M0 0L-130 -1400L130 -1400Z" transform="translate(500 330) rotate({angle})"/>'
        for angle in range(-96, 97, 24)
    )
    sunburst = (
        '<svg class="an-deco pindorama-sun" viewBox="0 0 1000 330" preserveAspectRatio="xMidYMax slice">'
        f'<rect width="1000" height="330" fill="#f9ecd4"/><g fill="#ea492b">{rays}</g>'
        '<path d="M0 270Q30 285 50 262Q90 266 100 240Q130 244 140 220Q190 160 260 190Q300 250 380 235'
        "Q450 225 520 245Q600 262 660 250Q700 190 760 190Q830 190 860 250Q900 262 930 240Q950 215 1000 225"
        'V331H0Z" fill="#f5c548"/></svg>'
    )
    leaf = (
        '<path d="M4 4Q60 -8 92 30Q104 62 84 94Q70 98 58 96L62 74L46 94Q32 92 24 84L46 64L16 74Q8 62 6 50L38 44L4 36Q0 20 4 4Z" fill="#07924a"/>'
        '<path d="M10 10Q50 34 78 84" stroke="#f9ecd4" stroke-width="3"/>'
        '<path d="M58 14Q60 26 54 34M82 36Q78 46 70 50" stroke="#f9ecd4" stroke-width="5" stroke-linecap="round"/>'
    )
    pineapple = (
        '<path d="M50 48L22 36L38 34L28 14L44 26L50 2L56 26L74 12L64 34L82 36Z" fill="#07924a"/>'
        '<ellipse cx="50" cy="84" rx="28" ry="38" fill="#f5c548"/>'
        '<path d="M28 64L70 112M24 84L56 120M40 48L76 92M72 64L30 112M76 84L44 120M60 48L24 92" stroke="#f9ecd4" stroke-width="3"/>'
    )
    return (
        sunburst
        + _svg("pindorama-leaf", "0 0 100 100", leaf)
        + _svg("pindorama-pineapple", "0 0 100 124", pineapple)
        + _svg("pindorama-burst a", "0 0 100 100", f'<path d="{_BURST}" fill="#6238fa"/>')
        + _svg("pindorama-burst b", "0 0 100 100", f'<path d="{_BURST}" fill="#f59bcb"/>')
    )


def _seren() -> str:
    return _svg(
        "seren-garland",
        "0 0 400 70",
        '<path d="M0 4Q60 70 140 38Q200 10 250 40Q320 70 400 4" stroke="#d98aa6" stroke-width="2"/>'
        + "".join(
            f'<g transform="translate({x} {y}) scale(.6)" fill="#f7dbe4" stroke="#d98aa6" stroke-width="2">{_FLOWER}'
            '<circle cx="20" cy="20" r="5" fill="#d98aa6"/></g>'
            for x, y in ((40, 26), (126, 28), (238, 24), (330, 34))
        ),
    )


def _leaf(x: float, y: float, angle: float, scale: float, light: str, dark: str) -> str:
    return (
        f'<g transform="translate({x:.0f} {y:.0f}) rotate({angle:.0f}) scale({scale:.2f})">'
        f'<path d="M0 0C10 -15 28 -14 42 0C28 13 10 13 0 0Z" fill="{light}"/>'
        f'<path d="M0 0C10 13 28 13 42 0Z" fill="{dark}"/>'
        '<path d="M0 0H36M10 0L17 -6M19 0L26 -5M12 0L19 6M21 0L28 5" stroke="#e6eccf" stroke-width=".8" opacity=".7"/></g>'
    )


def _vine(name: str) -> str:
    def height(x: float) -> float:
        return 30 + 9 * sin(x / 48)

    stem = " ".join(f"L{x} {height(x):.1f}" for x in range(10, 601, 10))
    leaves = "".join(
        _leaf(x, height(x), -50 if i % 2 else 45, 0.5 + 0.14 * (i % 3), "#8fae5f", "#6b8f45")
        for i, x in enumerate(range(20, 590, 38))
    )
    return _svg(
        name,
        "0 0 610 64",
        f'<path d="M0 30 {stem}" stroke="#7d9152" stroke-width="2.5" stroke-linecap="round"/>{leaves}',
    )


def _fern(name: str) -> str:
    leaves = ""
    for i in range(15):
        x, y = 14 + i * 12.5, 70 - 0.0022 * (i * 12.5) ** 2
        for side in (-1, 1):
            leaves += _leaf(x, y, side * 58 - i * 2, 1.15 - i * 0.062, "#7fa05a", "#5f8446")
    return _svg(
        name,
        "0 0 220 130",
        f'<path d="M0 70Q100 70 200 -8" stroke="#56763c" stroke-width="3" stroke-linecap="round"/>{leaves}',
    )


def _foliage(name: str) -> str:
    leaves = "".join(
        _leaf(90, 150, angle, scale, light, dark)
        for angle, scale, light, dark in (
            (-165, 2.1, "#7f9f5e", "#5c8045"),
            (-15, 2.1, "#7f9f5e", "#5c8045"),
            (-135, 2.6, "#93b06a", "#6e9350"),
            (-45, 2.6, "#93b06a", "#6e9350"),
            (-108, 3, "#6f9350", "#4b7038"),
            (-74, 3.2, "#86a65f", "#5c8045"),
        )
    )
    return _svg(name, "0 0 190 160", leaves)


def _blossoms(name: str) -> str:
    flowers = ""
    for x, y, scale, color in (
        (40, 44, 1.2, "#a87480"),
        (84, 24, 0.9, "#c9a0a0"),
        (92, 74, 1.05, "#8a5566"),
        (136, 52, 0.75, "#d9bd97"),
    ):
        petals = "".join(
            f'<ellipse cx="{11 * cos(a):.1f}" cy="{11 * sin(a):.1f}" rx="10" ry="7" '
            f'transform="rotate({a * 180 / pi:.0f} {11 * cos(a):.1f} {11 * sin(a):.1f})"/>'
            for a in (2 * pi * i / 5 for i in range(5))
        )
        flowers += (
            f'<g transform="translate({x} {y}) scale({scale})"><g fill="{color}" opacity=".92">{petals}</g>'
            '<circle r="4.5" fill="#5a3340"/><circle r="2" fill="#e6cf9c"/></g>'
        )
    return _svg(
        name,
        "0 0 170 110",
        '<path d="M4 104Q50 84 84 24M60 70Q80 74 92 74M60 70Q110 70 136 52" stroke="#7d9152" stroke-width="2"/>'
        + _leaf(40, 88, 20, 0.9, "#a3b98a", "#869f6b")
        + _leaf(60, 70, -150, 0.8, "#a3b98a", "#869f6b")
        + flowers,
    )


def _greenhouse() -> str:
    return (
        _vine("greenhouse-vine a")
        + _vine("greenhouse-vine b")
        + _fern("greenhouse-fern a")
        + _foliage("greenhouse-foliage b")
        + _blossoms("greenhouse-blossoms b")
    )


MODAL_DECORATIONS = {
    "poupas": _poupas,
    "meet-tea": _meet_tea,
    "pindorama": _pindorama,
    "seren": _seren,
    "greenhouse": _greenhouse,
}


def modal_decoration(theme: str) -> str:
    return MODAL_DECORATIONS[theme]()
