---
name: creamy-crt
description: >-
  Builds or restyles a web UI as a piece of precision hardware in the "creamy CRT" look: a warm
  cream moulded chassis, machined keys in recessed trays, and dark CRT glass lit by amber, gold,
  coral and green phosphor, with serif headings and small mono spec labels, made to look
  expensive instead of retro-kitsch. Carries the tokens, component CSS, phosphor motion
  (boot, channel change, static, afterglow), a colour tool, and the numbers and mistakes from a
  shipped app. Use whenever the user asks for creamy CRT, cream or beige hardware, a retro
  computer / vintage Macintosh / Braun / Teenage Engineering feel, a CRT monitor, oscilloscope or
  phosphor screen, an instrument panel or "device" look, premium skeuomorphic hardware, or "same
  style as the algorithm visualizer"; and for any dashboard, visualizer, player, simulator or
  tool that should feel like a physical instrument with a screen. Not for green-on-black
  terminal or hacker themes, pixel-art or 8-bit UIs, flat or glass design, or landing pages.
compatibility: Plain CSS with custom properties, color-mix() and relative colour syntax (Chrome 119+, Safari 16.4+, Firefox 128+). Framework-free; the worked example is Next.js + Tailwind v4. scripts/palette.py needs Python 3 only.
metadata:
  version: "0.1.0"
---

# Creamy CRT

One look, for any product: the interface is a piece of precision hardware. A warm cream moulded
chassis carries machined keys, recessed trays and stamped labels; the thing the user came to
watch lives behind dark CRT glass, drawn in phosphor. It should read as an object someone
designed and built, and as an expensive one.

Everything here comes from one shipped app (an algorithm visualizer, "Model AV-1") and what its
owner accepted and rejected along the way. The numbers are starting points that held up; the
brief always wins over them.

The brief has two halves, and both must hold:

- **Hardware with a screen.** Two materials only: cream plastic you could touch, and glass with
  light behind it. Every element belongs to one of them.
- **Expensive.** It should look made, not filtered: every effect is something the physical
  object would do (a key has a wall, plastic has grain, glass reflects the room), and nothing is
  there only to say "retro". One accent, real type, a lot of quiet cream.
- **Vivid where it counts.** The owner's eye goes to bright phosphor: big glowing numerals and
  text in several colours on the glass. Quiet chrome, loud picture.

`assets/gallery/` shows the quality bar (and two "before" frames that show what failed).
`assets/tokens.css` and `assets/crt.css` are the style itself: copy them in and use them as they
are. `assets/example/` is the visualizer's own components: read them to see how a recipe becomes
code, but design your product's screen yourself.

## 1. The laws

Each line says why. Details and more numbers are in the references.

1. **Two surfaces, and nothing in between.** Cream chassis (`--chassis`, raised, sunk) holds the
   controls and the reading matter; glass (`--glass`) holds the live picture. No third panel
   colour, no white cards, no grey. A UI with one material reads as a themed web page.
2. **The glass is the subject; cream is the room.** One main glass well per screen, the largest
   thing on it, seated in a moulded `.bezel`. Put the product's live data **on the glass**: the
   headline number as a big `.readout`, statuses as coloured phosphor text, the chart. In testing
   the owner preferred a version with every figure glowing on the screen over one that moved the
   numbers onto cream counters. Cream gets controls, settings, history and anything you read
   once. Small secondary glass (`.glass-sm`) is for a listing or a counter window.
3. **Depth is physical and has only three levels.** Sunk (trays, bays, counter windows: things
   are set into them), flush (the chassis), raised (keys, modules: they stand on it). Each has
   its own shadow token. A drop shadow with no story is the fastest route back to "web card".
4. **Every colour meaning exists twice.** A state colour glows on glass (`--swap`) and has a
   darker ink twin for cream (`--swap-ink`). The glass version fails contrast on cream and the
   ink version is dead on glass, so never reuse one for the other.
5. **Fills are shades, never see-through colour.** Amber at 26% over the glass composites to
   brown at a third of its chroma, and the fills are the biggest coloured area on screen. A fill
   is the same hue at a lower lightness holding as much chroma as sRGB allows
   (`oklch(from var(--x) L calc(c * k) h)`). Dark yellows also shift toward orange or they turn
   olive. Measure with `scripts/palette.py`, do not guess.
6. **Brighter means hotter.** State is carried by lightness first, then hue: resting amber,
   live gold (lightest), coral for change, green for done. A state that differs only in hue is
   lost on anyone who cannot see that hue, and it also just looks flat.
7. **One accent on cream.** A single signal orange: the primary key, focus, the progress fill,
   and a pale wash of it for "you are here". Everything else on cream is cream and ink. Three
   coloured buttons and it is a toy.
8. **Physical, not filtered.** The glass does what a tube does: a soft reflection of the room, a
   picture that falls off toward the corners, a shadow mask you can see in lit areas up close, a
   hairline of light inside the rim, and a sloped seat in the bezel. All of it in `crt.css`, in
   one overlay that never takes input. What stays out is anything that is only a filter:
   flicker, curvature warp, colour fringing, rolling bars, wide neon haze. The owner asked for
   more realism after the first round, so this is fuller than a whisper, but each part has to be
   something the object would really do.
9. **Type does the luxury work.** An editorial serif for names and big numerals, a neutral sans
   for interface text, and small all-caps mono with +0.08em tracking for labels, like markings
   printed on a device. Warm charcoal on cream, never pure black on pure white.
10. **Cream is moulded plastic.** Three scales of grain on the chassis (sparse dark flecks, a
    fine tooth, slow mottling), and warm-tinted shadows (`--shade`, a brown, never grey or
    black). A key is a cap with a visible wall, a slightly dished face and its own texture, and
    it travels when pressed. Flat colour reads as a web page; this reads as an object.
11. **Small hardware details, a few.** A model number, a status LED, vent slots, a knurled grip
    on a knob, a meter with one lamp per unit. Two or three per screen; they anchor the object.
12. **Light behaves like phosphor.** A lit thing comes up at once and dies away slowly, and what
    just moved leaves its old picture behind for a moment (`.halo`, `.ghost`). It is the one
    effect that is both the most CRT and useful: it shows what happened a step ago.
13. **The screen has three transitions and no others.** First visit: the tube warms up and the
    chassis settles in one loose cascade. A new subject: the channel changes. New data: a burst
    of static. Routine interaction never replays an entrance.
14. **The product decides the form.** Two compositions, and you choose: a **console** (the
    page is the instrument panel, for tools with navigation and several panels) or a **unit**
    (one device sitting on a desk, `.unit` on a `--desk` page, for single-purpose things: a
    timer, a drum machine, a monitor). Then lay it out for this product. A drum machine wants a
    grid of pads and knobs; a timer wants one huge readout. The source app's three-column
    arrangement is its own, not the style's; in testing, runs that copied it were the least
    liked.
15. **A colour is written once.** In `tokens.css`. Everything else names a token, and tints and
    shades are derived from their base, so the phosphor can be re-hued in one place. Ship the
    guard test (`assets/example/tokens.test.ts`) with the project.

## 2. Before code: write the spec

Write this block into your plan (or a comment at the top of the main stylesheet) and fill every
line. Then ask of it: **would I write this exact spec for any product?** If yes, the screen and
the hardware are not yet about this one. A synth has patch cables and a level meter; a weather
station has a barograph trace and a wind dial; a trainer has a lap counter.

```text
OBJECT     what device this is: its name, model number, and what it would be if it sat on a desk
SCREEN     what the glass shows, and why it deserves to be the largest thing on the screen
STATES     each thing the picture can be doing, in order of heat: resting / live / changing /
           done (and any the product adds). One token pair each: glow on glass + ink on cream
FORM       console or unit (law 14), and the arrangement THIS product wants. Sketch it in a
           line. If it is "list at left, screen in the middle, readings at right", say why
ON GLASS   the headline readout (what, how big), the coloured status text, the chart
CONTROLS   the keys, and which ONE is the signal key; which sit together in a tray
READINGS   what is left for cream: settings and history as counter windows, spec plates,
           a printed ledger or a meter
PANELS     what is a bay (sunk, holds a list), what is a module (raised, an instrument)
DETAILS    the 2-3 hardware details this object has (LED, vents, grip, model plate, meter)
PHOSPHOR   the base hue if not amber, and the reason; state hues at least 30 degrees apart
MOTION     what plays on first visit, on a new subject, on new data; what leaves an afterglow
TYPE       display serif / UI sans / mono, and the two or three sizes of each
BANNED     the tells (section 5) + anything this product must not become
CHECK      the frames you will capture and what each must show
```

## 3. Build path

Read only what the task needs.

| Doing | Read | Use |
|---|---|---|
| Starting any screen | `references/hardware.md` 1-3, `references/tokens.md` 1-2 | `assets/tokens.css`, `assets/crt.css`, `assets/kit.html` |
| The picture on the glass (readouts, status text, charts, graphs) | `references/glass.md` | `.bezel` `.glass` `.glass-sm` `.glass-grid` `.readout` `.phosphor`; `assets/example/VisualizerStage.tsx`, `NetworkStage.tsx` |
| Choosing the form: console or unit, and the layout | `references/hardware.md` 5 | `.unit`, `--desk` |
| Controls, panels, counters, lists, navigation | `references/hardware.md` | `.key` `.tray` `.bay` `.module` `.counter` `.plate` `.meter` `.led` |
| Adding or changing any colour, a new state, another phosphor | `references/tokens.md` 3-6 | `scripts/palette.py` |
| Entrances, transitions, afterglow, reduced motion | `references/motion.md` | `.enter*` `.crt-*` `.halo` `.ghost`; `assets/example/motion.ts`, `afterglow.ts` |
| Unsure whether something fits, or it looks cheap | `references/decisions.md` | `assets/gallery/` |

**Write your own screen.** `tokens.css` and `crt.css` are the style: import them unchanged
(`tokens.css` first). What goes on the glass, which readings the product has and how its panels
are arranged are yours to design. `assets/example/` is an algorithm visualizer; a different
product assembled from those parts, or laid out in its three columns with a crumb line and a
serif title, looks like an algorithm visualizer with the labels changed. That happened in the
skill's own first test round.

**Other skills.** This one owns the look. If `vibe-ui` is available it still owns required
states (empty, loading, error) and hierarchy, but use this token contract in place of its
tokens. `ui-polish` owns general micro-interactions; laws 12-13 and `motion.md` override it
for anything on the glass. `ui-testing` owns proving it. `dataviz` owns chart method; this skill
owns how a mark is lit.

## 4. Workflow

1. **Spec.** Fill section 2. Look at `assets/gallery/01`-`04` and the two `before-*` frames.
2. **Prove the material first.** Open `assets/kit.html` in a browser next to your own page with
   only the chassis, one bezel with glass, one tray of keys and one readout on it. Check at 100%
   and at 3x: flecked grain on the cream, the glass seated behind its sloped rim with a
   reflection, keys with a wall you can see, the readout glowing. Fix here; everything later
   inherits it.
3. **Build the glass, then the hardware around it.** The picture first, in real states with
   real data. Then the controls, then the readings, then navigation.
4. **Colour.** Run `python scripts/palette.py audit <your tokens.css>` after any colour change.
   It resolves every token, flags shades outside sRGB and prints the contrast of every pair.
5. **Motion last.** The three transitions, then afterglow. Check reduced motion.
6. **Look at it.** Capture each state at desktop and phone width. Compare with the gallery, then
   run the checklist. Refine before adding: when it looks cheap the fix is usually to remove.
7. **Report honestly** what was checked in a browser and what was not.

## 5. Tells (what makes it read as fake or cheap)

| Tell | Do instead |
|---|---|
| Colour at low opacity as a fill; brown or grey-green bars | Shades at held chroma (law 5); `palette.py blend` shows the loss |
| Hollow outlined boxes on the glass with nothing in them | Filled beams with a bright lit top edge |
| Everything on the glass one hue, so "done" looks like "not started" | Four states by heat (law 6), done as vivid as the rest |
| A dense panel beside a nearly empty one | Size the picture to its data; balance the two halves |
| White or flat cards with a soft grey shadow on a cream page | `.bay` (sunk) or `.module` (raised, moulded lip); warm `--shade` shadows |
| Pill badges and glossy gradient buttons | `.plate` (square, sunk, mono) and `.key` (moves 2px when pressed) |
| Curvature warp, chromatic aberration, flicker, rolling bars, wide neon haze | Law 8: keep what the object does, drop what is only a filter |
| Flat keys with a soft drop shadow; a flat dark rectangle for a screen | `.key` (wall, dish, texture) and `.bezel` > `.glass` (slope, reflection, mask) as shipped |
| The product's main number in small type, or moved off the screen onto cream | A big `.readout` on the glass (law 2) |
| The source app's layout reused: list bay left, crumb and serif title, readings module right | Law 14: choose console or unit, then design this product's arrangement |
| Green-on-black terminal, pixel fonts, ASCII borders | This is the cream machine around the tube, not the terminal on it |
| Pure `#000`, pure `#FFF`, neutral greys, cold blue shadows | Warm off-black, cream, brown-tinted shadow |
| Two or three accent colours on the chassis | One signal colour (law 7) |
| Text in the state colour on a fill of the same colour | Text on the `-low` shade, or dark on the `-dim` shade (`glass.md` 6) |
| An unlit lamp or empty meter segment lighter than its panel | Unlit is darker than the surface; light means on |
| Entrance animation on every change; bouncing; fades on step or scrub | Law 13 |
| A dark theme "for consistency" | The cream body is the identity. Ask before adding one |

## 6. Check before reporting done

- [ ] Every element is cream hardware or glass; no third surface, no stray white.
- [ ] One main glass well, seated in a bezel, the largest thing on screen; cream around it calm.
- [ ] The headline number is a big readout on the glass, and statuses are coloured phosphor text.
- [ ] The form suits this product (console or unit) and is not the source app's three columns.
- [ ] Sunk, flush and raised are each used for a reason and never mixed on one element.
- [ ] `palette.py audit` passes: all shades inside sRGB, every text pair at or above 4.5:1.
- [ ] No literal colour outside `tokens.css` (the guard test passes).
- [ ] Fills on the glass are shades; nothing reads brown, olive or grey.
- [ ] States differ in lightness as well as hue; the done state is as alive as the live one.
- [ ] Exactly one signal-coloured control per view.
- [ ] Small print on sunk surfaces uses `--ink-2`.
- [ ] Keys show a wall and travel when pressed; the chassis has flecked grain; the glass has its
      slope, reflection and mask. No flicker, warp or colour fringing.
- [ ] Serif, sans and mono each have one job; labels are caps mono, tracked.
- [ ] Two or three hardware details, none repeated as decoration.
- [ ] First visit, new subject and new data each play their own transition; stepping plays none.
- [ ] Afterglow: lights at once, dies slowly, gone when settled; nothing on a jump.
- [ ] Reduced motion: no overlays, no ghosts, content simply there.
- [ ] Phone width: the glass is usable above the fold and nothing scrolls sideways.
- [ ] Keyboard focus is visible on every control, including custom-drawn ones.

## 7. Gotchas

- **`--ink-3` is marginal on sunk cream** (4.59:1). It is fine on the chassis; in a bay, counter
  or plate use `--ink-2`. `crt.css` already does this for `.label` inside them.
- **Hidden things replay their entrance when shown.** A drawer or tab that was `display:none`
  restarts its animations on every open, and sits half-transparent while it does. Give content
  that is not on screen at load `.enter-wide`, not `.enter` (`motion.md` 6).
- **Moved DOM nodes restart CSS animations in Chrome.** Take entrance classes off once the
  entrance has finished, or a reordered item grows in again (`motion.md` 6).
- **Use `animation-fill-mode: backwards`, not `both`,** for entrances. A held end transform keeps
  the element on its own layer and changes how its text is antialiased.
- **`animation: none` is not enough for overlays under reduced motion.** An overlay that only
  exists to animate must be `display: none`, or it sits on the glass as a static band.
- **A grid drawn with `background-image` on `.glass` erases the glass gradient.** It goes on a
  separate layer (`.glass-grid::before`).
- **A unit sits on a desk.** Give the page `background: var(--desk)` (plain, no grain) so the
  flecked cream device stands out from the surface under it.
- **Small glass uses `.glass-sm`.** The full `.glass` draws a 6px sloped seat round itself, which
  is too heavy on a counter window, and it needs 16px of bezel padding to sit in.
- **Taste belongs to the owner.** Three rounds so far: calm chrome, then vivid colour in the
  picture, then more physical realism in keys and glass. They have liked bright multi-colour
  phosphor text every time. When they say it looks dull, put more light on the glass; when they
  say it looks fake, make the materials more physical. Neither means adding filter effects.
