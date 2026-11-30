# The hardware

The cream half: materials, the parts and when to use each, type, and layout. Read 1-3 before any
screen; the rest when you build controls, panels, readings or navigation.

Contents: 1 Material · 2 The three depths · 3 Parts · 4 Type · 5 Form and layout · 6 Details
· 7 Phone · 8 What makes it look expensive · 9 Checks

## 1. Material

- **Cream ABS.** `--chassis` `#F2EDE2`, with three scales of grain layered over it (inline SVG
  `feTurbulence`, see `body` in `crt.css`): sparse dark flecks, a fine tooth at about 8%, and
  slow mottling across hundreds of pixels. Real moulded plastic has all three. Without them the
  page is a beige web page.
- **A key is a moulded cap.** Lit top edge, a face that is slightly dished (light pools along the
  top, it darkens toward its foot), a 3px wall you can see below it, a cast shadow into the
  tray, and its own finer texture. It travels 3px when pressed and the wall disappears.
- **Warm shadow.** Every shadow on cream is `--shade` (`#46371E`, a brown) at 5 to 35%. Grey or
  black shadow makes the cream look dirty.
- **Edges catch light.** Raised parts have a 1px `--seam-light` highlight inside their top edge
  and a `--seam` line under the bottom. That pair is most of what reads as moulded plastic.
- **Hairlines.** Structure is drawn with 1px `--seam` lines, not with boxes.
- **Off-black ink.** `--ink` `#24211D`. Never `#000` on `#FFF`.

## 2. The three depths

Decide the depth of an element before you style it. Each has one shadow token.

| Depth | Means | Parts | Token |
|---|---|---|---|
| Sunk | things are set into it, or you read through it | `.tray` `.bay` `.counter` `.plate`, the scrubber groove | `--shadow-tray`, `--shadow-bay` |
| Flush | the body of the device | page, header, lesson heading | none |
| Raised | you press it, or it is its own instrument | `.key`, the current item in a bay, `.module`, `.bezel` | `--shadow-key`, `--shadow-module` |

Raised things sit in sunk things: keys in a tray, the current lesson in the bay. A raised card
floating on the flush chassis with a soft shadow is the generic web card this style exists to
avoid.

## 3. Parts

| Part | Class | Use it for | Notes |
|---|---|---|---|
| Key | `.key`, `.key-sm` | any button | 36px (28 small) plus a 3px wall, radius 8; travels 3px and loses its wall when pressed; `aria-pressed="true"` holds it down. Leave 4px under a row of keys for the wall (the class adds it) |
| Unit | `.unit` | the whole device, when the product is one object | cream shell, radius 30, a thick lower edge and a long soft shadow onto a `--desk` page |
| Signal key | `.key-signal` | the one primary action in view | orange face, darker skirt; text stays `--ink` (5.15:1) |
| Tray | `.tray` | a group of related keys | sunk, radius 10, 4 to 6px padding; a selector is a tray whose chosen key stays pressed in |
| Bay | `.bay` | a whole panel set into the chassis: a list, navigation | sunk, radius 14; rows hover to `--chassis`; the current row is a raised key carrying `--signal-wash` |
| Module | `.module` > `.faceplate` | an instrument standing on the chassis: a readings panel | a 5px moulded lip, the same construction as the bezel, round a raised faceplate; sections divided by hairlines |
| Counter | `.counter` | a number the user watches | a sunk window, label above (LED + caps mono), the number in the display serif at about 32px |
| Plate | `.plate` | a fixed fact: complexity, version, a pass number | sunk, square (radius 5), mono 11px; it is a label, so it must not look pressable |
| Meter | `.meter` | progress in countable units | one lamp per unit; unlit is darker than the panel, lit is `--sorted-ink` |
| LED | `.led`, `.led-on`, `.led-pulse` | status, and the dot in front of a label | 6px; set the colour with `background` and `color` |
| Label | `.label` | every small caption | mono 10px, weight 500, caps, tracking 0.08em, `--ink-3` (`--ink-2` on sunk) |
| Vents, grip | `.vents`, `.grip` | detail | see 6 |
| Field | (see `assets/example/InputControls.tsx`) | text input | sunk, `--chassis-raised` fill, mono, focus ring `--focus-ring` |

A list of records is a **printed ledger**: rows divided by hairlines on the faceplate, mono
index and tag, sans description, no zebra striping. The current row carries `--signal-wash` and
a 3px `--signal` bar on its left edge.

A spec line is label, dotted leader, value: `TIME ········ O(n log n)`.

## 4. Type

| Role | Family | Where | Sizes in the source app |
|---|---|---|---|
| Display | Instrument Serif | product name, screen title, panel titles, counter numerals | 38, 32 to 34, 20 to 24 |
| Interface | Inter | body copy, key labels, list rows | 14 body, 13 keys and rows, 12 small |
| Label / data | IBM Plex Mono | labels, plates, everything on glass, tabular numbers | 10 to 11 labels, 11 to 13 data |

- Serif is for **names and numbers you look at**. A serif numeral in a counter window is one of
  the signatures of the style.
- Mono labels are always caps with `--tracking-label` (0.08em); on the glass 0.12em.
- Numbers that change use `font-variant-numeric: tabular-nums` so nothing shifts.
- Other serifs that hold the look: Newsreader, Fraunces at low contrast. Other sans: Neue Haas
  Grotesk, Söhne. Other mono: JetBrains Mono. One of each, never two serifs.

## 5. Form and layout

Choose the form first. It is the biggest decision and the one the skill's first test round got
wrong by default.

| Form | It is | Use for | Page |
|---|---|---|---|
| **Unit** | one device sitting on a desk: a `.unit` shell holding the screen and its controls | single-purpose products: a timer, a drum machine, a status monitor, a player, a calculator | `background: var(--desk)`; the unit centred, with room around it |
| **Console** | the page itself is the instrument panel | tools with navigation and several panels: a course, an editor, a multi-view dashboard | the chassis fills the viewport; locked full height on desktop |

Then arrange it for **this** product. Ask what the physical version would look like:

- a drum machine: the pattern on the screen, a grid of pads below it, knobs for tempo and swing;
- a timer: one huge readout, three keys, perhaps a row of lamps for sessions done;
- a status monitor: every figure on the screen, a tray of keys above or below, a model plate;
- a tuner or meter: a dial or trace on the glass, one knob.

Things that hold in either form:

- No landing page and no hero. The app opens on the first real screen.
- Cream needs room: keep roughly a third of the device as plain chassis.
- Keys that belong together share a tray; the one signal key is the action the product is for.
- A nameplate: the product's name in the serif, a model number in a small mono plate, and one or
  two details (6) at the quiet end.

**The source app's own layout,** for reference only: a console with a slim header, a course bay
at the left (264px), a stage in the middle (a mono crumb, a serif title, one line of description,
then the bezel, then a scrubber and transport tray), and a readings module at the right (368px).
It suits a course with fourteen lessons. Reusing it for a product with no navigation produces an
algorithm visualizer with the labels changed: in the first test round the timer and the sequencer
both came out that way, down to an invented "Bank 01 / Pattern A of 4" crumb, while the versions
built without the skill each found a form of their own, and the owner called those great.

## 6. Details

Use two or three; each should be something the object would have.

- **Model plate.** `AV-1` in a tiny bordered label beside the product name. Name your device.
- **Status LED** with a one-word state (`READY`).
- **Vents.** Nine 2 by 12px slots at the quiet end of the header.
- **Grip.** Knurling on a knob: 1px lines every 3px.
- **Knobs and dials,** when the product has continuous values (tempo, level): a cream disc with a
  lit edge, a cast shadow, an indicator line in `--signal`, and tick marks round it.
- **Mark.** A 22 by 18px cream monitor with a dark screen and a lit bar, used as the logo and
  the favicon.
- **Figure captions and numbered chapters** in mono (`01`, `CH 03.3`).

Left out on purpose: screws, wood grain, stickers, fake wear, brand badges. They push it from
instrument to prop.

## 7. Phone

- One column: header, the bay collapsed to a single "Course" row that opens as a drawer, the
  heading, the glass, the transport, then the module.
- The glass needs a real minimum height (380px) or a flex layout collapses it to nothing.
- The primary key must be reachable without scrolling past the readings.
- Cut repeats: plates that duplicate the module are hidden on phones.
- A list that keeps its current row in view should scroll **itself**, not call
  `scrollIntoView`, which also scrolls the page and jumps the user down on load.

## 8. What makes it look expensive

From the research done for the source app, and what survived contact with the owner:

1. **Restraint over effects.** Space and calm read as premium. Extra shadows, gradients and
   glow read as cheap.
2. **Real materials.** Two or three layered warm shadows per raised part, a highlight on its top
   edge, grain on the body.
3. **Off-black on off-white.**
4. **Type does most of the work.** Three families with one job each, and real size contrast.
5. **One accent,** used on the thing that matters most.
6. **Details at the edges,** small and few.
7. **Honest data.** Numbers that are right, sizes that are proportional, states that are all
   designed. A wrong bar height undid more than any styling added.

The owner later added an eighth: **the picture itself must be vivid.** Quiet chrome is not the
same as dull content (`tokens.md` 3).

## 9. Checks

- [ ] The chassis has flecked grain; keys show a wall and travel when pressed.
- [ ] The form (unit or console) and the arrangement were chosen for this product.
- [ ] No grey or black shadow on cream; no pure white panel.
- [ ] Every button is a key and moves when pressed; one signal key per view.
- [ ] Grouped keys are in a tray; a list panel is a bay; a readings panel is a module.
- [ ] Facts are plates (square), actions are keys (rounded): you can tell them apart at a glance.
- [ ] Counters use the serif; labels are caps mono; small print on sunk cream is `--ink-2`.
- [ ] Two or three details, each plausible for this device.
- [ ] About a third of the screen is undisturbed cream.
