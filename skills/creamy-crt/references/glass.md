# The glass

How the CRT well is built and how anything drawn on it should be lit. Read when you design the
picture: a chart, a graph, a waveform, a readout, a listing.

Contents: 1 Construction · 2 What the overlay does · 3 Layout on the glass · 4 Readouts and
coloured text · 5 Marks · 6 Labels and chips · 7 Nodes and lines · 8 Small glass · 9 Checks

## 1. Construction

```html
<div class="bezel">                         <!-- moulded cream lip, 16px padding, radius 26 -->
  <div class="glass glass-grid">            <!-- the tube: radius 18, 2px ring, sloped seat, deep inner shadow -->
    <div class="…your picture, position:absolute; inset:0; z-index:10…"></div>
  </div>
</div>
```

- `.bezel` is cream, lighter at the bottom than the top, with a soft long shadow under it. The
  glass sits **in** it; never put glass directly on the chassis.
- `.glass` is a radial gradient: `--glass-lit` at the centre (slightly above middle),
  `--glass` at 62%, `--glass-deep` at the edge. Not a flat dark rectangle, and never `#000`.
- `--shadow-well` gives the depth. Inside: a strong shadow falling from the top lip and a 1px
  dark ring. Outside: a 5px band of `--bezel-slope` (the chamfer running down from the lip to the
  glass, darker along its top), then a 1px lit rim. The slope is what makes the tube sit *behind*
  the bezel; without it the glass looks printed on. It needs the bezel's 16px padding.
- `isolation: isolate; overflow: hidden` on `.glass`, so glows are clipped by the tube.

## 2. What the overlay does

`.glass::after` is one layer, `z-index: 40`, `pointer-events: none`, at 80% opacity. Each part is
something the front of a real tube does:

1. **Room reflection.** A soft ellipse of light high on the left (13%) and a fainter one low on
   the right (5%), because the glass is convex. Plus a top sheen fading out by a third of the way
   down.
2. **Fall-off.** The picture darkens toward the corners (to 46%).
3. **Shadow mask.** Scanlines (1px every 3px, 20%) crossed with a fine vertical grille (13%).
   At normal size you do not see it; up close, lit areas have a woven texture, which is what
   makes big numerals look like light on a screen.
4. **Glass thickness.** A hairline of light just inside the rim and a soft inner shadow.

The first version was scanlines and a sheen only, at "about 4%". The owner then asked for the
screen to look more real, and this is the result. What still stays out: curvature warp, flicker,
colour fringing, rolling bars, animated noise. Those are filters laid over a page; the list above
is the object.

The grid is separate, `.glass-grid::before`, 32px cells at 9% phosphor. It is on its own layer
because a `background-image` on `.glass` itself replaces the glass gradient.

## 3. Layout on the glass

- A header line across the top: left, a pulsing LED and what this is (`ARRAY[7] · SORT TRACE`);
  right, a quiet fact about it (`MAX 8 · IDX 0-6`). Mono, 10 to 11px, caps, tracking 0.12em,
  left in `--phosphor` with `.phosphor-text`, right in `--phosphor-dim`.
- The picture gets the middle. Leave about 10% headroom so nothing touches the top.
- An optional strip along the bottom for a queue, a buffer or an output: a hairline above it,
  label then items, the first item highlighted.
- Padding 20 to 32px. The glass is dense with data but never crowded to its edge, or the
  vignette eats the outer marks.
- Everything on the glass is mono. Serif and sans belong to the cream.

## 4. Readouts and coloured text

The thing the owner has liked in every round is bright phosphor text: big gold numerals, and
status words in green, gold and coral. Use it.

- **The headline number** is a `.readout`: mono, weight 500, 56 to 110px, in `--compare` (gold,
  the lightest colour on the glass) with `--glow-bloom`. A timer's time, a monitor's main figure,
  a tempo. One per screen, or a short row of them at one size.
- **Its label** sits above in 10px caps mono, `--phosphor-dim`, tracking 0.12em.
- **Coloured text** takes a state token as `color` and the `.phosphor` class, which glows in that
  colour: green for good, gold for attention, coral for bad or changing, amber for neutral. A
  status dot in the same colour in front of the word.
- Body data on the glass (table rows, lists) is 12 to 14px mono in `--phosphor`, secondary columns
  in `--phosphor-dim`, rows divided by `--phosphor-grid` hairlines.
- Keep numerals mono on the glass. The display serif is for cream.

Which numbers go where: live data the user came to watch goes on the glass. Settings, totals
and history go on cream, as counter windows or plates.

## 5. Marks

A mark is a beam, not a box. For a bar:

- a slim column (about two thirds of its slot), top corners rounded 3px;
- filled with its state's shades, `linear-gradient(to top, var(--x-low), var(--x-dim))`;
- 1px side edges in the state colour at 50%;
- a 2px **lit top edge** in the full state colour with an 8px glow. This is what makes it read
  as light;
- its value above it in the state colour, sized with container units so narrow bars never
  overlap (`clamp(7px, 26cqw, 13px)`);
- when live, a `.halo` child carrying the outer glow (`0 0 26px -6px`, `0 -6px 30px -10px`), so
  the glow can come up fast and die slowly (`motion.md` 4).

Size is honest: height is a pure function of value, scaled to 90% of the plot. The first version
clamped near-maximum values to the ceiling and two different numbers looked the same height; the
owner noticed at once.

The four states, by heat:

| State | Colour | Fill | Extra |
|---|---|---|---|
| Resting | `--idle` (amber) | `--idle-low` to `--idle-dim` | none |
| Live | `--compare` (gold, lightest) | `--compare-low` to `--compare-dim` | halo; bracket and chip above |
| Changing | `--swap` (coral) | `--swap-low` to `--swap-dim` | halo; ghost of what moved |
| Done | `--sorted` (green) | `--sorted-low` to `--sorted-dim` | a single sweep down the glass when all are done |
| Out of play | as it was | whole element at 0.28 opacity | none |

Reference lines: gridlines dashed at `--phosphor-grid`, the baseline solid at `--phosphor-line`,
axis numbers 11px in `--phosphor-dim`. A target or threshold line is the one place `--signal`
appears on the glass.

## 6. Labels and chips

- A chip that names the live action (`CMP 5 ◇ 1`) sits in its own lane above the picture, so it
  never covers a value. Text and 1px border in the state colour, background the state's `-low`
  shade, `.phosphor-text` glow.
- An index or tick that is live gets a small tag: state colour on its `-low` shade.
- State-coloured text never sits on a `-dim` fill of the same state (`tokens.md` 4).
- Secondary text is `--phosphor-dim`; it is 6.9:1 on glass. Do not go dimmer for small print:
  the scanline overlay already takes a little off everything.

## 7. Nodes and lines

For graphs, trees and anything made of points and connections:

- A node is a 36 to 40px disc: a 1.5px ring in the state colour, filled with the state's `-dim`
  shade over solid glass (so lines never show through the label), plus a `.halo` when it glows.
- Label colours follow `tokens.md` 4: dark on the gold disc, the `-hot` tint on coral and green.
- An untouched node is a `--phosphor-dim` ring on bare glass.
- A small readout under a node (a distance, a count) sits on a glass-coloured chip and takes the
  node's **ring** colour, because it is on bare glass.
- Lines: not yet travelled, dashed `5 4`, 1.5px, `--phosphor-wire` (62% phosphor: quiet but
  always legible; at 38% and 1.25px these were too faint to follow). Live, solid 2.5px in the
  live colour with a 4px glow. Settled, solid 2px in the done colour.
- A number on a line sits at its midpoint on a glass-coloured chip, so the line breaks round it.
- Inset the plotting area so discs at the edge are not clipped by the tube.

## 8. Small glass

The same material can appear small where something is a readout. Add `.glass-sm`, which gives
it a shallower 2px seat (the full slope is too heavy at this size):

- a code or log listing inside a module (`.glass` with radius 12): lines in `--phosphor-dim`, the
  current one in `--phosphor-hot` on a `--phosphor-faint` band with a `▸` marker;
- a counter window in the transport (radius 7): the live number in `--phosphor`, the total in
  `--phosphor-dim`;
- the indicator for "current" in a list: a 14 by 12px dark screen with a 2px lit bar.

Keep it to readouts. Two large glass wells compete, and the screen loses its subject.

## 9. Checks

- [ ] The glass is seated behind a sloped rim and darker at its corners than its centre.
- [ ] At arm's length you cannot see the mask; at 3x lit areas look woven.
- [ ] The headline number is a big glowing readout; statuses are coloured text.
- [ ] Every fill is a shade pair; nothing is a colour at low opacity except "out of play".
- [ ] Each mark has a lit edge; resting marks are still clearly amber.
- [ ] The live state is the lightest thing on the glass.
- [ ] No state-coloured text on a same-colour fill.
- [ ] Not-yet-travelled lines can be followed without effort.
- [ ] Nothing on the glass is serif or sans.
