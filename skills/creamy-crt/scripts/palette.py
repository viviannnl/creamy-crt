#!/usr/bin/env python3
"""palette.py - colour arithmetic for the creamy-crt token contract. Standard library only.

Use it whenever you add or change a colour, so a shade is measured instead of guessed.

  python palette.py info "#E89B3C"
      OKLCH lightness / chroma / hue of a colour, and its contrast on the three cream
      surfaces and on the glass.

  python palette.py shade "#E89B3C" 0.42 [--hue -12]
      The most chroma a shade of this colour can hold at lightness 0.42 inside sRGB, as the
      multiplier `k` to write in  oklch(from var(--x) 0.42 calc(c * k) h).  --hue shifts
      the shade's hue (dark yellows need about -12 to stay gold instead of olive).

  python palette.py contrast "#FEDA77" "#593C08"
      WCAG contrast ratio of a pair (text, background).

  python palette.py blend "#E89B3C" "#181A17" 0.26
      What a colour at 26% opacity over a background actually becomes, and how much chroma
      it lost. This is the measurement behind "fills are shades, not see-through colour".

  python palette.py audit path/to/tokens.css
      Resolves every token (hex, color-mix, oklch(from ...)), flags shades that fall outside
      sRGB, and prints the contrast of every text/background pair the style relies on.
"""
import math
import re
import sys

CREAM = {"chassis": "#F2EDE2", "raised": "#FAF7F0", "sunk": "#E9E2D4"}
GLASS = "#181A17"


def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _gam(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def to_hex(c):
    return "#%02X%02X%02X" % tuple(round(max(0.0, min(1.0, x)) * 255) for x in c)


def to_oklch(h):
    r, g, b = [_lin(x) for x in rgb(h)]
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, bb), (math.degrees(math.atan2(bb, a)) + 360) % 360


def from_oklch(L, C, H):
    """-> (hex, inside_srgb)"""
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    lin = [4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
           -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
           -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s]
    inside = all(-0.0005 <= x <= 1.0005 for x in lin)
    return to_hex([_gam(max(0.0, x)) for x in lin]), inside


def max_chroma(L, H):
    lo, hi = 0.0, 0.4
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if from_oklch(L, mid, H)[1] else (lo, mid)
    return lo


def luminance(h):
    r, g, b = [_lin(x) for x in rgb(h)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    x, y = sorted([luminance(a), luminance(b)], reverse=True)
    return (x + 0.05) / (y + 0.05)


def blend(fg, bg, alpha):
    return to_hex([f * alpha + b * (1 - alpha) for f, b in zip(rgb(fg), rgb(bg))])


def describe(h):
    L, C, H = to_oklch(h)
    return f"{h.upper()}  L {L:.2f}  C {C:.3f}  H {H:5.1f}"


# ---------------------------------------------------------------- token resolver

def _split(args):
    out, depth, cur = [], 0, ""
    for ch in args:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur.strip()); cur = ""
        else:
            cur += ch
    return out + [cur.strip()]


def resolve(value, tokens, bg=None, seen=()):
    """Resolve a token value to (hex, alpha, inside_srgb). Returns None for non-colours."""
    v = value.strip()
    m = re.fullmatch(r"var\((--[\w-]+)\)", v)
    if m:
        name = m.group(1)
        if name in seen or name not in tokens:
            return None
        return resolve(tokens[name], tokens, bg, seen + (name,))
    if re.fullmatch(r"#[0-9a-fA-F]{3,6}", v):
        return to_hex(rgb(v)), 1.0, True
    if v == "transparent":
        return "#000000", 0.0, True
    m = re.fullmatch(r"color-mix\(in srgb,(.*)\)", v, re.S)
    if m:
        parts = _split(m.group(1))
        if len(parts) != 2:
            return None
        pm = re.fullmatch(r"(.*?)\s+([\d.]+)%", parts[0], re.S)
        if not pm:
            return None
        a, b = resolve(pm.group(1), tokens, bg, seen), resolve(parts[1], tokens, bg, seen)
        if not a or not b:
            return None
        p = float(pm.group(2)) / 100
        if b[1] == 0.0:  # mixed with transparent: the colour at p opacity
            return a[0], a[1] * p, a[2]
        return to_hex([x * p + y * (1 - p) for x, y in zip(rgb(a[0]), rgb(b[0]))]), 1.0, a[2] and b[2]
    m = re.fullmatch(r"oklch\(from (.+?) ([\d.]+) (calc\(c \* ([\d.]+)\)|[\d.]+|c) (calc\(h ([-+]) ([\d.]+)\)|h)\)", v)
    if m:
        base = resolve(m.group(1), tokens, bg, seen)
        if not base:
            return None
        _, C, H = to_oklch(base[0])
        L = float(m.group(2))
        cs = m.group(3)
        C = C * float(m.group(4)) if m.group(4) else (C if cs == "c" else float(cs))
        if m.group(6):
            H += float(m.group(7)) * (1 if m.group(6) == "+" else -1)
        hx, inside = from_oklch(L, C, H)
        return hx, 1.0, inside
    return None


def load_tokens(path):
    src = re.sub(r"/\*.*?\*/", "", open(path, encoding="utf-8").read(), flags=re.S)
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;]+);", src)}


# what sits on what. (text token, background token, minimum ratio, where it is used)
PAIRS = [
    ("--ink", "--chassis", 4.5, "body text on the chassis"),
    ("--ink-2", "--chassis-sunk", 4.5, "secondary text in bays, counters, plates"),
    ("--ink-3", "--chassis", 4.5, "small labels on the chassis"),
    ("--ink-3", "--chassis-raised", 4.5, "small labels on raised parts"),
    ("--ink-3", "--chassis-sunk", 4.5, "small labels on sunk parts (marginal by design: prefer --ink-2 there)"),
    ("--signal-ink", "--chassis-sunk", 4.5, "accent text on the darkest cream"),
    ("--compare-ink", "--chassis-sunk", 4.5, "state label on cream"),
    ("--swap-ink", "--chassis-sunk", 4.5, "state label on cream"),
    ("--sorted-ink", "--chassis-sunk", 4.5, "state label on cream"),
    ("--ink-2", "--signal-wash", 4.5, "text on the accent tint"),
    ("--ink-3", "--signal-wash", 4.5, "small text on the accent tint"),
    ("--compare-ink", "--signal-wash", 4.5, "state label on the accent tint"),
    ("--swap-ink", "--signal-wash", 4.5, "state label on the accent tint"),
    ("--sorted-ink", "--signal-wash", 4.5, "state label on the accent tint"),
    ("--ink", "--signal", 4.5, "label on the signal key"),
    ("--phosphor", "--glass", 4.5, "primary glass text"),
    ("--phosphor-dim", "--glass", 4.5, "secondary glass text"),
    ("--compare", "--glass", 4.5, "state colour on bare glass"),
    ("--swap", "--glass", 4.5, "state colour on bare glass"),
    ("--sorted", "--glass", 4.5, "state colour on bare glass"),
    ("--compare", "--compare-low", 4.5, "chip text on its darkest shade"),
    ("--swap", "--swap-low", 4.5, "chip text on its darkest shade"),
    ("--phosphor", "--idle-low", 4.5, "chip text on its darkest shade"),
    ("--sorted", "--sorted-low", 4.5, "chip text on its darkest shade"),
    ("--glass-deep", "--compare-dim", 4.5, "dark label on the bright gold disc"),
    ("--swap-hot", "--swap-dim", 4.5, "light label on the coral disc"),
    ("--sorted-hot", "--sorted-dim", 4.5, "light label on the green disc"),
    ("--idle-dim", "--glass", 1.5, "a resting fill must still separate from the glass"),
]


def audit(path):
    tokens = load_tokens(path)
    bad = 0
    print("shades (oklch(from ...)) and whether they fit inside sRGB")
    for name, value in tokens.items():
        if "oklch(from" not in value:
            continue
        r = resolve(value, tokens)
        if not r:
            print(f"  ?  {name}: could not resolve  {value}"); bad += 1; continue
        flag = "ok " if r[2] else "OUT"
        bad += 0 if r[2] else 1
        print(f"  {flag} {name:16} {describe(r[0])}" + ("" if r[2] else "   <- lower the chroma multiplier (palette.py shade)"))
    print("\ncontrast of the pairs the style relies on")
    for fg, bg, need, why in PAIRS:
        a, b = (resolve(f"var({fg})", tokens), resolve(f"var({bg})", tokens))
        if not a or not b:
            print(f"  --   {fg} on {bg}: token missing (skipped)"); continue
        ratio = contrast(a[0], b[0])
        ok = ratio >= need
        bad += 0 if ok else 1
        print(f"  {'ok ' if ok else 'LOW'} {ratio:5.2f}:1  (needs {need})  {fg} on {bg} - {why}")
    print("\n" + ("all good" if not bad else f"{bad} problem(s)"))
    return 1 if bad else 0


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__); return 0
    cmd, args = argv[1], argv[2:]
    if cmd == "info":
        h = args[0]
        print(describe(h))
        for name, bg in {**CREAM, "glass": GLASS}.items():
            print(f"  on {name:8} {contrast(h, bg):5.2f}:1")
    elif cmd == "shade":
        h, L = args[0], float(args[1])
        dh = float(args[args.index("--hue") + 1]) if "--hue" in args else 0.0
        _, C, H = to_oklch(h)
        m = max_chroma(L, H + dh)
        k = math.floor(m / C * 0.97 * 100) / 100  # 3% inside the edge, rounded down
        hx, _ = from_oklch(L, C * k, H + dh)
        hue = "h" if not dh else f"calc(h {'-' if dh < 0 else '+'} {abs(dh):g})"
        print(f"base      {describe(h)}")
        print(f"max chroma at L {L:g}, H {H + dh:.0f}: {m:.3f}  = {m / C:.2f} x base")
        print(f"use       oklch(from var(--x) {L:g} calc(c * {k:.2f}) {hue})   ->  {describe(hx)}")
        print(f"          on glass {contrast(hx, GLASS):.2f}:1   base colour as text on it {contrast(h, hx):.2f}:1")
    elif cmd == "contrast":
        print(f"{contrast(args[0], args[1]):.2f}:1")
    elif cmd == "blend":
        fg, bg, a = args[0], args[1], float(args[2])
        out = blend(fg, bg, a)
        c0, c1 = to_oklch(fg)[1], to_oklch(out)[1]
        print(f"{fg} at {a:.0%} over {bg}  ->  {describe(out)}")
        print(f"chroma {c0:.3f} -> {c1:.3f}  ({c1 / c0:.0%} of the colour it was meant to be)")
    elif cmd == "audit":
        return audit(args[0])
    else:
        print(__doc__); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
