# creamy-crt

A Claude Code skill for building or restyling a web UI as a piece of precision hardware:
a warm cream moulded chassis, machined keys in recessed trays, and dark CRT glass lit by
phosphor, made to look expensive instead of retro-kitsch.

It is distilled from one shipped app, the
[Algorithm Visualizer](https://github.com/viviannnl/3d-algo-simulator) ("Model AV-1"), and
carries its tokens, CSS, motion, numbers and the mistakes made on the way.

## What it gives the agent

1. **Fifteen laws** of the look, each with its reason, and a spec to fill in before any code.
2. **The style itself**: `tokens.css` + `crt.css`, framework-free, and a one-page test card.
3. **A colour tool** that measures shades and audits contrast, so colour is never guessed.
4. **Phosphor motion**: boot, channel change, static, and afterglow, with the traps.
5. **A record of decisions**: what the owner asked for, what was tried and rejected.

## Layout

```
skills/creamy-crt/
├── SKILL.md                 laws, spec, build path, tells, checklist, gotchas
├── references/
│   ├── tokens.md            the contract; shades not opacity; text on colour; adding a state
│   ├── glass.md             the CRT well and how marks, labels, nodes and lines are lit
│   ├── hardware.md          materials, the three depths, every part, type, layout
│   ├── motion.md            keys, the three screen transitions, afterglow, traps
│   └── decisions.md         history, references and their roles, standing decisions, gallery key
├── assets/
│   ├── tokens.css           the token contract
│   ├── crt.css              the component layer
│   ├── kit.html             test card: every part on one page
│   ├── example/             the visualizer's own components (read, don't reuse)
│   └── gallery/             the quality bar, plus two "before" frames
├── scripts/palette.py       info / shade / contrast / blend / audit (Python 3, no dependencies)
└── evals/                   three test prompts
```

## Install

```bash
ln -s "$(pwd)/skills/creamy-crt" ~/.claude/skills/creamy-crt
```

Then ask for something in the style: "a focus timer that looks like cream hardware with a CRT
screen", "restyle this dashboard as an instrument panel with a phosphor display".

## Try it without an agent

Open `skills/creamy-crt/assets/kit.html` in a browser, and run:

```bash
python skills/creamy-crt/scripts/palette.py audit skills/creamy-crt/assets/tokens.css
```
