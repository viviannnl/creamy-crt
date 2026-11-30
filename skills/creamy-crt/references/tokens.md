# Tokens and colour

The contract in `assets/tokens.css`, why it is shaped the way it is, and how to change it without
breaking it. Read 1-2 before any screen; 3-6 when you add or change a colour.

Contents: 1 The contract · 2 Roles · 3 Shades, not opacity · 4 Text on colour · 5 Adding a state
or re-hueing the phosphor · 6 The colour tool · 7 Measured values

## 1. The contract

- A colour is written **once**, in `tokens.css`. Stylesheets, components and data name a token.
- A tint (a wash, a line, a glow) is `color-mix(in srgb, var(--base) N%, transparent)`.
- A shade (a fill) is `oklch(from var(--base) L calc(c * k) h)`.
- So a base colour can change in one place and everything derived from it follows.
- `assets/example/tokens.test.ts` enforces this: it fails on a hex, `rgb()`, `hsl()` or literal
  `oklch()` anywhere outside `tokens.css`. Copy it into the project and adapt the paths.

Why bother: before this rule the project had the amber retyped as `rgba(232, 155, 60, …)` in a
dozen places and two unnamed hexes in the CSS. Changing the phosphor would have meant a search
and replace across files, and it made every tint a guess.

## 2. Roles

| Group | Tokens | Job |
|---|---|---|
| Chassis | `--chassis` `--chassis-raised` `--chassis-sunk` | flush / raised / sunk cream |
| Seams | `--seam` `--seam-strong` `--seam-light` | hairlines, key borders, the top highlight on raised parts |
| Depth | `--shade` `--light` `--void` | warm cast shadow, speculars, darkness inside the glass |
| Body | `--bezel-lip` `--bezel-slope` `--desk` | the lip round the glass, the chamfer down to it, the surface a unit sits on |
| Ink | `--ink` `--ink-2` `--ink-3` | text on cream: primary, secondary, small labels |
| Signal | `--signal` `-hi` `-edge` `-shadow` `-ink` `-wash` | the one accent: key face, its top, border, skirt, text, tint |
| Glass | `--glass` `--glass-lit` `--glass-deep` `--glass-edge` | the tube: body, lit centre, edge, bezel ring |
| Phosphor | `--phosphor` `-hot` `-dim` `-faint` `-line` `-wire` `-grid` `-wash`; `--glow-tight`, `--glow-bloom` | glass text and line work; glow for small text, bloom for big readouts |
| States on glass | `--idle` `--compare` `--swap` `--sorted` + `-dim` `-low` (+ `-hot`) | the picture |
| States on cream | `--compare-ink` `--swap-ink` `--sorted-ink` | the same meanings, printed |
| Shadows | `--shadow-key` `-key-pressed` `-key-signal` `-card` `-well` `-tray` `-bay` `-module`; `--key-travel` | one per kind of depth |
| Type | `--font-family-display` `-body` `-mono`, `--tracking-label` | |
| Shape | `--radius-key` 8 · `-card` 14 · `-glass` 18 · `-bezel` 26 | radius grows with the size of the part |
| Motion | `--motion-fast` 140ms · `-normal` 240ms · `-decay` 720ms; `--ease-out`, `--ease-decay` | |

The state names (`compare`, `swap`, `sorted`) come from the source app. Rename them for your
product's own states, but keep the four roles: **resting, live, changing, done**.

## 3. Shades, not opacity

The finding this file is built around. The first version filled bars with the state colour at
low opacity. On screen:

```
$ python scripts/palette.py blend "#E89B3C" "#181A17" 0.26
#E89B3C at 26% over #181A17  ->  #4E3C21  L 0.37  C 0.048  H  76.5
chroma 0.141 -> 0.048  (34% of the colour it was meant to be)
```

Amber became brown; the sorted fill landed on a near grey (chroma 0.026). The owner's verdict
was "the color is not eye catching enough", while the accent on cream (chroma 0.155) was already
as vivid as the reference they admired (0.147). The colours were fine; transparency was eating
them, and the fills are the largest coloured area on screen.

The fix: a fill is a **shade** of its state colour, with hue held and lightness lowered.

```css
--idle-dim: oklch(from var(--idle) 0.42 calc(c * 0.62) h);   /* top of a fill   */
--idle-low: oklch(from var(--idle) 0.29 calc(c * 0.44) h);   /* bottom of a fill, and the backing for text */
```

`k` is not free. A dark colour can only hold so much chroma inside sRGB, and the limit depends
on hue: dark reds and greens hold nearly all of it, dark yellows and ambers about half. Past the
limit the browser clips, which shifts the hue. Get `k` from the tool:

```
$ python scripts/palette.py shade "#E89B3C" 0.42
max chroma at L 0.42, H 68: 0.093  = 0.66 x base
use       oklch(from var(--x) 0.42 calc(c * 0.63) h)
```

**Dark yellow turns olive.** A yellow darkened at its own hue reads green-brown. Shift the
shade's hue about 12 degrees toward orange and it stays gold:

```css
--compare-dim: oklch(from var(--compare) 0.60 calc(c * 0.95) calc(h - 12));
```

A fill is drawn as a two-stop gradient of its own shades, `linear-gradient(to top, <low>, <dim>)`.
The one place opacity is still right is de-emphasis of a whole element that is out of play (bars
outside a search window sit at 0.28).

## 4. Text on colour

| Text | Goes on | Ratio in the source app |
|---|---|---|
| The state colour itself (chips, index tags) | its `-low` shade | 5.2 to 7.5:1 |
| A dark label (`--glass-deep`) | a bright `-dim` shade (gold) | 4.7:1 |
| The state's `-hot` tint | a darker `-dim` shade (coral, green) | 5.2 to 6.2:1 |
| The state colour | bare `--glass` | 6.8 to 12.9:1 |
| A readout that hangs off a filled element but sits on bare glass | the state colour, not the on-fill label colour | |

The mistake this replaces: state-coloured text on a `-dim` fill of the same colour (yellow on
gold was 2.97:1). An automated accessibility checker does not catch it, because it cannot read
through a gradient background, so compute it.

On cream, small print steps up one ink on sunk surfaces: `--ink-3` is 5.07:1 on the chassis but
4.59:1 on `--chassis-sunk`, so labels inside a bay, counter or plate use `--ink-2`.

## 5. Adding a state, or re-hueing the phosphor

A new state needs, in this order:

1. A base colour for the glass. Lightness 0.73 to 0.90, chroma 0.12 to 0.17, hue at least 30
   degrees from its neighbours **and** a different lightness from them. `palette.py info`.
2. `-dim` and `-low` shades from `palette.py shade` (try the top near L 0.42 to 0.60, the bottom
   near 0.29 to 0.38).
3. A `-hot` tint if labels will sit on its fill (L about 0.92, chroma about two thirds of base).
4. An `-ink` twin for cream: same hue, L about 0.45 to 0.50, at least 4.5:1 on `--chassis-sunk`.
5. Add its pairs to `PAIRS` in `palette.py` and run `audit`.

Re-hueing the whole tube (green or blue-white phosphor in place of amber): change `--phosphor`,
and `--phosphor-hot` / `--phosphor-dim` to the same hue. Tints follow on their own. Re-run
`shade` for `--idle-dim` and `--idle-low`, because the gamut limit moves with hue, then `audit`.
Keep one phosphor per product; state colours stay as they are unless they now collide with it.

Stay at or under chroma 0.18 on the glass. Above about 0.20, saturated colour on a dark ground
starts to vibrate and tires the eye, and the look stops being quiet.

## 6. The colour tool

`scripts/palette.py`, Python standard library only:

| Command | Answers |
|---|---|
| `info <hex>` | lightness, chroma, hue; contrast on each cream surface and on glass |
| `shade <hex> <L> [--hue -12]` | the `k` to write, the resulting colour, text contrast on it |
| `contrast <fg> <bg>` | one WCAG ratio |
| `blend <fg> <bg> <alpha>` | what see-through colour really becomes, and the chroma lost |
| `audit <tokens.css>` | every derived shade checked against sRGB, every relied-on pair checked for contrast; exits 1 on a problem |

Run `audit` after any colour change and before reporting done.

## 7. Measured values (source app, all passing)

| Colour | Hex | L | Chroma | Hue |
|---|---|---|---|---|
| Chassis | `#F2EDE2` | 0.95 | 0.016 | 86 |
| Signal | `#E2733A` | 0.67 | 0.155 | 46 |
| Glass | `#181A17` | 0.21 | 0.007 | 135 |
| Phosphor / resting | `#E89B3C` | 0.75 | 0.141 | 68 |
| Live (compare) | `#FEDA77` | 0.90 | 0.125 | 90 |
| Changing (swap) | `#FF7A5C` | 0.73 | 0.169 | 34 |
| Done (sorted) | `#78CB7F` | 0.77 | 0.134 | 146 |

Shades: resting `#6C4209` / `#3F2402`, live `#A77616` / `#593C08`, changing `#9B331B` /
`#5F1302`, done `#1F5F28` / `#03390E`.

Neutrals carry a little of the chassis hue (chroma 0.007 to 0.016). A pure grey anywhere looks
dead next to them.
