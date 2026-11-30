# Motion

How the object moves: keys, the three screen transitions, the first-visit cascade, and phosphor
afterglow. Read when adding any animation, and before touching reduced motion.

Contents: 1 Personality · 2 Keys and controls · 3 The three screen transitions · 4 Afterglow
· 5 The first-visit cascade · 6 Traps · 7 Reduced motion · 8 Testing it

## 1. Personality

A well-made instrument. Mechanical parts are quick and exact: a key travels 3px and stops. The
tube is slower and softer: it warms up, it changes channel, and its light lingers. Nothing
bounces, nothing slides in from off screen, nothing fades on routine use.

| | Value |
|---|---|
| Fast (keys, hovers) | `--motion-fast` 140ms |
| Normal (state changes) | `--motion-normal` 240ms |
| Entrances | 400ms at most, each |
| Decay (afterglow) | `--motion-decay` 720ms |
| Easing for arrivals | `--ease-out` cubic-bezier(0.22, 1, 0.36, 1) |
| Easing for decay | `--ease-decay` cubic-bezier(0.3, 0.55, 0.45, 1) |

Entrances and overlays animate transform and opacity only.

## 2. Keys and controls

- Press: `translateY(var(--key-travel))` (3px), the wall disappears, the face darkens. 140ms.
- Hover: text darkens to `--ink`, border to `--ink-3`. No lift, no glow.
- A held choice (`aria-pressed`) stays down.
- Marks on the glass change colour and fill over 200ms.
- Items that reorder slide to their new place (a FLIP spring, stiffness 520, damping 34 in the
  source app). Movement shows what happened; a cross-fade would hide it.

## 3. The three screen transitions

What triggered the change decides what plays. The stage component takes a `mode`:

| Mode | When | What plays | Length |
|---|---|---|---|
| `intro` | first visit in this tab | the chassis cascade (5), then `.crt-boot` (a "warming up" readout with a stepped bar), then `.crt-on` (the picture opens from a horizontal line), then marks rise | about 1.5s in all |
| `channel` | a different subject (another lesson, page, track) | `.crt-channel`: the glass blanks to a faint bloom showing the new name (`CH 03.3 · DIJKSTRA`), then the picture fills in | 380ms |
| `retune` | same subject, new data (shuffle, new input) | `.crt-static`: a burst of amber noise, then marks rise | 260ms |
| none | stepping, scrubbing, playing | only state changes and afterglow | |

- Decide the mode when the identity of what is on the glass changes: build a `stageKey` from the
  subject and its inputs; a different subject is `channel`, the same subject with a new key is
  `retune` (see `assets/example/VisualizerView.tsx`).
- The cascade plays **once per tab**. A module-level flag is enough.
- When everything completes, `.crt-sweep`: one soft green band travels down the glass (900ms).
- Overlays are `aria-hidden`, `pointer-events: none`, and end hidden, so they never block what
  they cover.

## 4. Afterglow

A CRT's coating keeps glowing after the beam moves on. Two kinds of trace, both a pure function
of two adjacent frames (`assets/example/afterglow.ts`):

- **Cooling.** An element that stays where it is but is no longer lit. Its glow lives in a child
  layer, `.halo`, whose opacity goes to 1 in 140ms when lit and back to 0 over 720ms when not.
  While it cools it keeps the colour it was lit in, so the memory hook
  (`assets/example/useAfterglow.ts`) remembers the last tone per element.
- **Ghost.** Something moved away and leaves its old picture behind: the bar that stood in this
  slot, the line that was just examined. A `.ghost` element drawn at the old position, starting
  at 0.8 opacity and fading over 720ms, keyed by step so each move starts its own decay.

Rules that keep it useful:

- Only a **single step** leaves a trace, forwards or back. A jump (a scrub, a seek) leaves none:
  the beam was never on the frames between.
- New data or a new subject wipes the glass. Nothing persists across a `retune` or `channel`.
- A settled frame is identical with or without afterglow: every trace ends at opacity 0.
- Ghosts are drawn **under** the live marks, `aria-hidden`, `pointer-events: none`.
- 720ms breaks the 400ms ceiling on purpose. That ceiling is for things the user waits on; a
  trace blocks nothing.

Why a separate easing: with `--ease-out` a trace lost 70% of its brightness in the first fifth
of its life and was gone before it could be read. `--ease-decay` is closer to an exponential
fall-off. Film it frame by frame (8) to check; it is too quick to judge by eye.

## 5. The first-visit cascade

One loose movement, not a queue. Regions overlap (start times in ms, each 400ms long):

```
topbar 0 · sidebar 60 · header 140 · stage 220 · rail 320 · boot 380 · transport 440
trace rows 760 · picture opens 820 · marks rise 920 (+40 each, capped at 12)
```

- Each region carries `.enter` (rise 10px and fade) or `.enter-module` (rise 16px, scale from
  0.985) and its start time as a `--d` custom property (`at(ms)` in `assets/example/motion.ts`).
- Stagger long lists with a cap (`stagger(base, i, step, cap = 10)`), so item 40 does not arrive
  two seconds late.
- Bars grow from the baseline (`.bar-rise`, `transform-origin: bottom`); nodes pop from 0.6
  scale (`.node-pop`); lines fade in after their nodes.

## 6. Traps (each one cost time in the source app)

- **Fill mode.** Use `animation-fill-mode: backwards` for entrances, not `both`. A held end
  transform keeps the element on its own compositor layer and changes how its text is
  antialiased; it showed up as screenshot diffs on headings. Overlays that end hidden keep
  `both`.
- **Moved nodes restart animations.** Chrome restarts a CSS animation on a DOM node that is
  moved, so a bar that swaps places grows in again. Take the entrance class off once the
  entrance has finished: track the key that has "risen" and drop the class from then on
  (`risenKey` in `assets/example/VisualizerStage.tsx`).
- **Hidden content replays when shown.** An element that was `display: none` restarts its
  animations each time it appears. Rows inside a phone drawer faded in on every open and sat
  half-transparent while they did, which an accessibility scan caught as low-contrast text. Use
  `.enter-wide` (animates only where the content is on screen at load) for anything in a
  drawer, tab or collapsed panel.
- **Do not re-mount on unrelated renders.** A trace has to stay mounted for its whole decay.
  Replace the afterglow memory only when the step or the subject changes.
- **Sliding items are not CSS animations.** A JS spring is not in `document.getAnimations()`, so
  a test that waits for "animations finished" must also wait for positions to settle.

## 7. Reduced motion

Under `prefers-reduced-motion: reduce` the content is simply there:

- entrance classes get `animation: none` (a leftover delay would otherwise hold them hidden);
- overlays that exist only to animate (`.crt-boot`, `.crt-channel`, `.crt-static`,
  `.crt-sweep`, `.ghost`) get `display: none`. `animation: none` is not enough: the completion
  sweep sat on the glass as a static green band until this was fixed;
- `.halo` keeps switching with the state but its transition is off, so the glow does not linger;
- the global rule shortens every other animation and transition to 0.01ms.

## 8. Testing it

- **Filmstrip.** Trigger the change, then screenshot the glass at about 60, 180, 340, 540 and
  760ms and lay the frames side by side. This is how the too-fast decay was found.
- **Settled state.** After animations finish, every entered element has `opacity: 1` and
  `transform: none`, and every ghost has opacity 0.
- **No replay.** After a few steps, no running animation is an entrance or a screen transition.
- **One step vs a jump.** A step leaves the expected ghosts; a seek leaves none.
- **Reduced motion.** Ghosts and overlays are `display: none`; the halo's transition is zero.
- Visual baselines should be taken with animations disabled, so traces never appear in them.
