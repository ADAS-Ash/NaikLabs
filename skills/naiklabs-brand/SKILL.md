---
name: naiklabs-brand
description: Apply the NaikLabs look to a NaikLabs app, website, README or email - colours, fonts, icon, copy, day and night modes - or restyle one that already exists. Not for charity, work or client projects.
---

# NaikLabs brand

Use this to build a new NaikLabs project in the house style, or restyle an existing one. It carries everything needed: starter styles, fonts, finished marks and an icon maker. For choosing a name and adding the footer, topic and easter egg, use the `project-naming` skill.

**Check first that it's a NaikLabs project.** Charity projects never carry this look or a NaikLabs credit. Work and client projects don't either, unless Ash asks. Products with their own identity keep it.

## What's here

| File | Use |
|---|---|
| `assets/naiklabs.css` | Tokens and base styles, day and night. Copy it with `assets/fonts/` |
| `assets/starter.html` | A plain page using those styles |
| `assets/fonts/` | Familjen Grotesk and Spline Sans Mono, with their licences |
| `assets/marks/` | Finished marks, for claret or dark backgrounds |
| `scripts/make_icons.py` | Turns one silhouette into every icon file |
| `references/restyle.md` | Read this before restyling an existing app |

The illustrated guidelines and full icon files are in the NaikLabs repo, under `brand/`.

## The rules

**Colour.** Claret `#6B1232`, sky `#A9D8F0`, cloud `#F3FAFD`, and lamp yellow `#FFC83D`. Night is `#14161A`, with `#1F2228` cards and `#323842` lines. Every product uses the same colours; none gets its own accent.

- Yellow is only ever the lit lid or eye, on claret or night. Never text, buttons, focus rings or badges.
- Never sky text on cloud.
- Websites are claret edge to edge. Apps people work in have a claret bar with the work on cloud.
- At night the page and bar go near-black. Main buttons stay claret with a `#93385A` line, links turn sky, and the main button in the bar is sky.

**Type.** Familjen Grotesk, 700 for names and headings (tight, about -0.03em to -0.045em), 500 for text. Spline Sans Mono for code, dates and labels. Text is 16 px, never under 13 px.

**Shape and layout.** 8 px corners on buttons and fields, 12 px on cards. Space in steps of 8 px. Taps are at least 44 px tall on phones. One main button per screen.

**Motion.** One touch: the lid lights up, sky to yellow in 0.25 to 0.5 seconds, when something opens, finishes or is hovered over. Nothing else bounces, slides or lifts. With reduced motion it is simply lit.

**Voice.** Cheeky about the problem, kind to the person. Short words, British spelling.

| | Say | Not |
|---|---|---|
| Headline | Where's the receipt? We've got it. | An intelligent household asset register. |
| Button | Add receipt | Submit |
| Nothing yet | Nothing filed yet. The drawer is still winning. | No data available. |
| Error | That photo didn't upload. Check your signal and try again. | Oops! Something went wrong. |

One joke per screen at most. None in errors, money, privacy or bad news.

**Pictures.** Real screenshots with made-up data. Never drawn mock-ups, never real names, receipts, addresses or places from someone's life.

## The mark

- Every product is one solid sky shape with the ASH cube inside, its lid lit yellow. **The yellow lid means a product.**
- The ASH cube on its own is Ash's signature. It is always one colour and never has a yellow lid.
- Below 48 px use the plain cube with no letters. The favicon files already do.
- Keep it upright, keep the shape solid, and leave half a cube of clear space all round.
- On light backgrounds without a claret tile, use `mark-one-colour.svg`.

### Make a new icon

1. Suggest two or three silhouettes that show what the project does and aren't already in `assets/marks/`. Let Ash pick.
2. Draw the pick as one solid path in a 64 x 64 box, filling most of it.
3. Run the script. `--cx` and `--cy` set the middle of the cube; keep solid sky all round it.

   ```bash
   python3 scripts/make_icons.py --name Trodden --cx 32 --cy 26.5 --out public \
     --path "M32 62 L14.5 42 A23.5 23.5 0 1 1 49.5 42 Z"
   ```

4. Look at `icon-512.png`, `favicon-32.png` and `favicon-16.png` before showing Ash.

It writes `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png` (also right for round avatars), `mark-on-dark.svg` and `mark-one-colour.svg`. It needs `rsvg-convert` (`brew install librsvg`) or `cairosvg`.

## Start a new project

1. Copy `assets/naiklabs.css` and `assets/fonts/` in. Style with the tokens that say what a colour does (`--page`, `--card`, `--action`, `--link`), not the palette names. In React, Next.js or Tailwind, copy the token blocks into the global stylesheet and keep the framework's own components.
2. Make the icon and add the favicon links from `assets/starter.html`.
3. Put the tagline in `docs/JTBD.md` first, then use it in the bar, README, page description and app manifest.
4. README: the icon at 96 px above the title, the tagline in bold below it, and the NaikLabs footer last.

## Before you call it done

Open the real thing with made-up data at 1280 px and 390 px, by day and by night, including pop-ups, empty, loading and error states. Check that:

- nothing scrolls sideways or spills out of its box, and button labels stay on one line
- every button is readable at night, including any with `white` written straight into the code
- old accent colours are gone: search for hex codes, not just variable names
- keyboard focus is visible, and the tests, build and lint give the same results as before, or better
- the icon loads when signed out

Send the work as a pull request. Merging, deploying and changing naiklabs.dev are Ash's call.
