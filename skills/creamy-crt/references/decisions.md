# Decisions

What was tried, what the owner said, and what was settled. Read when you are unsure whether
something fits, when a build looks cheap or dull, or before proposing a change of direction.
Treat these as defaults until the current user says otherwise.

Contents: 1 Where the style came from · 2 What the references were for · 3 Standing decisions
· 4 What the owner said, and what it changed · 5 Tried and rejected · 6 Not built · 7 The gallery
· 8 The skill's own test rounds

## 1. Where the style came from

The app started as a dark cyan "blueprint" (`assets/gallery/before-a-blueprint.png`). It worked,
and the owner said: "something about it just doesn't seem that pretty". The diagnosis:

1. Huge, flat, hollow bars with nothing in them: a placeholder chart, not an instrument.
2. Almost everything one colour, so nothing stood out and the finished state looked like the
   start.
3. A dense panel on one side and a nearly empty stage on the other.
4. No light and no depth.
5. Default-looking buttons and small visual noise.

Those five are the first things to check in any new build, because they are how a first draft
of this style fails too.

The owner then asked for "a creamy CRT kinda vibe" and that it "looks expensive". The redesign
kept every feature and every test, and changed only the look.

A second round came later. The owner looked at the result next to another site and said: "the
color is not eye catching enough". The accent was already as saturated as that site's; the
picture was dull because its fills were see-through (`before-b-muted-colour.png`, and
`tokens.md` 3). So the order of lessons is: restraint in the chrome first, then vivid colour in
the picture. They are not in tension.

## 2. What the references were for

The owner supplied four kinds of reference, and each did one job:

| Reference | Gave | Did not give |
|---|---|---|
| Photos of a 1984 Macintosh | the construction: dark glass seated in a cream moulded bezel, vents, label plates, the cream itself | layout, type |
| Soft cream neumorphic control panels | the tactile feel of keys and trays, and a single orange accent | the puffy all-over shadows, which were not copied |
| A pasted style note | starting hexes for chassis, ink, glass and amber; the bezel and key shadow recipes; the glow | state colours, contrast, shades (all added later) |
| A course-style learning site | layout only: no hero page, a course list at the left, open on lesson one | its flat illustration look |

When a new user brings references, sort them the same way before building: which one is the
material, which the layout, which the colour. Rebuild what they show in this style's parts; do
not paste a reference in, and do not copy third-party imagery.

## 3. Standing decisions

| Decision | In practice |
|---|---|
| One theme | cream only. The chassis is the identity; a dark mode was deliberately not built |
| Physical, not filtered | keys with walls, flecked grain, a sloped glass seat, reflection and shadow mask; no warp, flicker or fringing |
| Data on the glass | the headline number is a big glowing readout; statuses are coloured phosphor text |
| The product decides the form | unit or console, then its own arrangement; never the source app's three columns by default |
| One accent on cream | signal orange for the primary key, focus, progress, and its pale wash |
| Vivid picture | fills are shades at held chroma; done is as alive as live |
| Honest data | size is a pure function of value; counters are exact |
| No hero page | the app opens on the first real screen |
| Full product name | "Algorithm Visualizer", not a contraction |
| Entrances once | the cascade plays on first visit only; stepping never replays one |
| Loose cascade | regions overlap; "not strictly one by one" |
| Accessibility is part of the look | every text pair at least 4.5:1, visible focus, reduced motion honoured |

## 4. What the owner said, and what it changed

| They said | Change |
|---|---|
| "how come 81 and 86 look the same height?" | bar height became a pure function of value with 10% headroom; no clamping |
| "something about it just doesn't seem that pretty" | the redesign from blueprint to creamy CRT |
| "i want a creamy CRT kinda vibe, but i wanna make sure that the design looks expensive" | the two-part brief; restraint became a rule |
| "can we make it similar to this where there's not really a hero page" | the landing page was removed |
| "can we call it algorithm visualizer? like spell out the full name" | naming |
| "can we make it so that the elements on the screen appears one by one in a way? maybe not strictly one by one" | the loose overlapping cascade |
| "it's good, but the color is not eye catching enough" | shades instead of opacity; a greener done state; a true yellow |
| "like the color of the time text, very eye catching" (a big gold readout) | `.readout`; live data belongs on the glass |
| "the colors: green yellow and red and orange colors of the text are great. especially the bright yellow" | coloured phosphor text (`.phosphor`) as a first-class part |
| "is there a way to make the whole screen more real? the texture of the button and the whole screen?" | moulded keys, three-scale grain, sloped glass seat, reflection, shadow mask |

## 5. Tried and rejected

- **Colour at low opacity as a fill.** Brown and grey on the glass. Replaced by shades.
- **Sage green for done** (chroma 0.07). Half as vivid as the other states, so a finished run
  looked less alive than an unfinished one.
- **A pale cream for the live state** (chroma 0.09). It read as "lighter amber", not as its own
  state. Now a true yellow.
- **Yellow darkened at its own hue.** Olive. Its shades now lean toward orange.
- **State-coloured text on a same-colour fill.** Under 3:1.
- **`--ease-out` for decay.** The trace vanished in 160ms.
- **A white, lighter-than-panel unlit meter segment.** It read as lit. Unlit is darker.
- **Pill chips for facts.** They read as web badges and as pressable. Square sunk plates.
- **A raised white card for the readings panel.** A web card. Now a module with a moulded lip
  and counter windows.
- **A column with a border for navigation.** Now a bay cut into the chassis.
- **`animation: none` for overlays under reduced motion.** Left a static band.
- **Entrance classes on drawer content.** Replayed on every open.
- **Scanlines and a sheen as the whole glass treatment** ("at a whisper"). The owner asked for
  more realism. Restraint had been read as "as little as possible"; what it means here is "only
  what the object would do".
- **Flat keys with a 2px skirt.** Not physical enough; now a cap with a wall, a dish and texture.
- **Numbers on cream by default.** A dashboard with its figures in serif counter windows was
  quieter than the same figures glowing on the screen, and the owner preferred the screen.
- **Teaching the source app's layout as the layout.** See 8.
- **Visual test tolerance as a ratio.** 0.2% of a tall phone screenshot is about 5,000 pixels,
  which let a changed word in the logo pass. Use an absolute allowance (60 pixels).

## 6. Not built

Worth knowing so nobody assumes they exist:

- A dark theme, and a second phosphor colour as a user setting.
- Sound.
- Curvature, flicker or any heavier CRT treatment.
- A landing or marketing page in this style.

## 7. The gallery

`assets/gallery/`, all from the source app. Look for the quality bar and how the parts sit
together; the content is an algorithm visualizer and is not yours to reuse.

| File | Shows |
|---|---|
| `00-kit.png` | `assets/kit.html` rendered: every part and all four states on one page, from `tokens.css` + `crt.css` alone |
| `01-resting.png` | the whole instrument at rest: bay, glass, transport, module; resting amber |
| `02-compare.png` | the live state: gold bars with halo, the chip in its own lane, the signal wash on the current row and lesson |
| `03-swap.png` | the changing state: coral, chip on its darkest shade |
| `04-done.png` | everything done: green as vivid as the rest; the next key becomes the signal key |
| `05-graph.png` | nodes and lines on the glass: label colours, dashed untravelled lines, the bottom strip |
| `06-tree.png` | a tree on the same stage |
| `07-buffer.png` | bars with out-of-play ones dimmed, and a strip |
| `08-bay.png` | the bay: chapters, lesson keys, the meter |
| `09-module.png` | the module: counters, spec lines, small glass, the ledger |
| `10-phone.png` | the phone layout |
| `before-a-blueprint.png` | the first style, with all five faults of section 1 |
| `before-b-muted-colour.png` | the first creamy CRT: the right materials, but a brown and grey picture, and the navigation and readings are still web cards and pills |

## 8. The skill's own test rounds

**Round 1.** Three prompts (a focus timer, a step sequencer, a dashboard restyle), each built
with and without the skill. On eleven measurable checks the skill scored 11, 11, 11 and the
baselines 7, 8, 8; the differences were text contrast, three type roles, solid fills, and one
accent. But the owner's review went the other way on form: they praised two of the three
baselines ("this looks very good", "looks great too") and one skill result (the timer, for its
big gold digits).

What that showed:

- The skill carried materials, colour and type reliably.
- It also made every product a three-column console with a crumb and a serif title, because the
  layout section described the source app as if it were the style.
- The baselines put more on the glass, in more colours, and made the product one object.
- Nobody had asked for it, but the owner wanted more physical realism than "a whisper" allowed.

Round 2 changed the laws accordingly: data on the glass, physical materials, and the product
choosing its own form.

**Round 2.** The same three prompts with the revised skill. All three chose the unit form, put
the headline numbers on the glass as big coloured readouts, and used the physical keys and
grain. The owner marked all three "looks great", and of the sequencer said they "like the
texture and shades of the buttons". They also marked the three baselines "looks great" or
"good": the skill's edge in their eyes is consistency, materials and legibility, not a different
league of result. Still open from this round: the timer drew its minutes as bars again, a habit
carried over from the source app.
