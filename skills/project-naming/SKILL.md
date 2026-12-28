---
name: project-naming
description: Name a new coding project and add the NaikLabs signature (README footer, topic tag, easter egg). Use when starting, scaffolding or renaming any coding project.
---

# Project naming and the NaikLabs signature

Ash's rules for naming coding projects and marking them as his, so every repo, folder, package, subdomain and Claude Project follows one pattern and is recognisably a NaikLabs project. Use this before creating a repo, a project folder, a package.json or pyproject, or a Claude Project for something new, whenever a project is renamed, and when scaffolding a web app.

The naming rules apply to **every** project. The NaikLabs signature applies only to Ash's own NaikLabs projects: charity projects stay completely separate, and work and client projects get no NaikLabs credit unless Ash asks for it. For colours, fonts, icons and copy, use the `naiklabs-brand` skill.

## Naming rules

1. **Every project gets a coined name**, never a plain description. `Gridword`, not `crossword-generator`. The plain description goes in the GitHub repo description and the first line of the README.
2. **PascalCase** for the name itself: `Trodden`, `Greengrocer`, `PufferProperties`.
3. **Platform prefix** when the project is tied to an outside platform or organisation: prefix, hyphen, coined name. `HA-Harbour`, `Parkrun-Pioneer`. Standalone projects get no prefix.
4. **One name everywhere.** The same name is used for:
   - the GitHub repo under ADAS-Ash: `HA-Harbour`
   - the local project folder: `HA-Harbour`
   - the Claude Project: `HA-Harbour`
   - the package name and npm scope: lowercase form
   - the naiklabs.dev subdomain: lowercase form
5. **Lowercase form**, wherever a platform only allows lowercase (npm, PyPI, subdomains, Docker images, Cloudflare Worker names): lowercase the name, join the PascalCase words with nothing, and keep the prefix hyphen.
   - `PufferProperties` → `pufferproperties`
   - `HA-Harbour` → `ha-harbour`
   - `Parkrun-Pioneer` → `parkrun-pioneer.naiklabs.dev`
   - Python import names can't contain hyphens, so the import name swaps the hyphen for an underscore (`ha_harbour`).

## Prefixes

Use a prefix when the project only makes sense inside that platform or organisation: a Home Assistant config, a tool built on Strava data. Don't use one when the platform is just a data source for a product that stands on its own. Trodden uses Google Maps data but is its own app, so it has no prefix. Yorke started on Strava data and dropped its prefix on Ash's say-so in December 2026.

Format: abbreviations of three letters or fewer are written in capitals (`HA`). Anything longer is the brand word, capitalised (`Strava`, `Parkrun`, `Garmin`).

| Prefix | Platform or organisation | Use for |
|---|---|---|
| HA | Home Assistant | configs, integrations, dashboards, automations |
| Strava | Strava | tools built on Strava data or the Strava connector |
| Parkrun | parkrun | tools built on parkrun data; add "Not affiliated with or endorsed by parkrun Global Limited" to the README |

If a project needs a prefix that isn't in this table, propose one in the format above, confirm it with Ash, and suggest adding it to this skill.

## Choosing the coined name

### Theme (optional)

A nod to one of Ash's interests is one good source of names, not a requirement. A name that simply suits what the project does or how it feels is just as good, and often better. When proposing candidates, offer a mix of themed and unthemed names, and don't force a hobby nod where it doesn't fit naturally.

Ash's interests, for when a themed name suits:
- football, especially Aston Villa
- cycling
- running
- scuba diving and fish
- tech
- physics
- motorsport
- vegetarian food

Current names show the range: `Yorke` (Dwight Yorke, Villa's striker in the 1990s), `PufferProperties` (pufferfish), `Trodden` (running), `Gridword` (a crossword grid and a starting grid), `Greengrocer` (veg), `Spectre` (a ghost and the light spectrum), `Referee` (football), `Tracer` (physics), `Parkrun-Pioneer` (running).

If you go themed, pick the interest that best suits what the project does. A name can be a real word or two words joined, whichever suits the project.

### The letter R

The R marks a project as AI-made, after Asimov's robots, whose names carry an "R.". The R inside the name is the marker, so no suffix is added. Most candidates should contain an R. A name without one is allowed only when it's clearly better, and you should say so when you suggest it.

### Starting points

These are examples to spark ideas, not a list to pick from. Every candidate still goes through the check below.

| Interest | Examples |
|---|---|
| Football and Villa | Trinity, Claret, Striker, Corner, Crossbar |
| Cycling | Rouleur, Sprocket, Gravel, Breakaway |
| Running | Stride, Strider, Fartlek, Trail |
| Scuba and fish | Reef, Grouper, Wrasse, Coral, Marlin |
| Physics | Quark, Hadron, Fermion, Lorentz |
| Motorsport | Kerb, Slipstream, Torque, Grid |
| Tech | Relay, Circuit, Register |
| Vegetarian food | Radish, Saffron, Harissa, Orzo, Paneer |

Use nods rather than trademarks: no club names, crests or badges (`Claret`, not `AstonVilla`).

### Every candidate should

- be short: one or two words, ideally 12 letters or fewer
- be easy to say out loud and easy to spell after hearing it once
- hint at what the project does or how it feels, without describing it literally
- read well in both forms. Check the joined lowercase form for accidental words or awkward letter runs
- be distinctive enough to search for. Avoid generic words like Notes, Tracker or Hub

## Check before adopting a name

**No known product with the name.** Web search `<Name> app`, `<Name> software` and `<Name> github`, plus the name with a few words describing the project. Reject the name if a known product, company or popular open-source project in the same space already uses it, or a near-identical name. A clash in an unrelated industry is fine; mention it. Report what the search found, and don't present an unchecked name as clear.

There is no npm or PyPI availability check: Ash dropped it, because almost every real word is taken there and his projects don't publish packages.

## The NaikLabs signature

Sign every NaikLabs project as **NaikLabs**: one word, PascalCase. Skip this whole section for charity, work and client projects.

### Visible marks (every NaikLabs project)

1. **README footer**, as the last lines of the README:
   ```
   ---

   A NaikLabs project · [naiklabs.dev](https://naiklabs.dev)
   ```
2. **GitHub topic** `naiklabs` on the repo: `gh repo edit <owner>/<Name> --add-topic naiklabs`.
3. **Listing on naiklabs.dev** once the project ships. Offer to add it to the projects page (repo ADAS-Ash/NaikLabs), and don't change that repo until Ash says yes. The page is public, so the offer is also his chance to hold back anything confidential.

### Hidden easter eggs (web apps)

Copy `naiklabs-egg.js` from an existing NaikLabs repo (for example the root of ADAS-Ash/NaikLabs) rather than rewriting it. Configure it with data attributes on its script tag: `data-name`, `data-story` (one line on what the name nods to), `data-surprise` (`confetti` or `fish`) and `data-tap` (a CSS selector for the logo or title).

1. **Console message** on page load: a NaikLabs wordmark, `<Name> · <story>`, `naiklabs.dev`, and `Up the Villa.` as a hint.
2. **Secret sequence: typing `utv`** anywhere triggers the surprise. Keystrokes in inputs, textareas, selects and contenteditable elements are ignored. On touch devices, tapping the `data-tap` element 5 times within 2 seconds does the same.
3. **The surprise:** claret and light blue confetti (Villa colours), or a pufferfish swimming across the screen. Match the name's theme (football and running names get confetti; sea, fish and food names get the fish); otherwise alternate with the previous project.

How to load it:
- **Plain HTML or Vite:** put the file in the folder served as the site root and add `<script src="/naiklabs-egg.js" defer data-…></script>` before `</body>`.
- **Next.js:** put it in `public/` and use `<Script src="/naiklabs-egg.js" strategy="lazyOnload" data-… />` from `next/script` in the root layout's body. It passes `data-` attributes through.
- **A Worker that serves HTML as a string:** inline it in a `<script data-…>` tag, after replacing `</script` in the source with `<\/script` so its usage comment can't close the tag.
- **Sites with a Content-Security-Policy:** same-origin scripts need `script-src 'self'`.

The file has no dependencies, makes no network calls, uses no storage, respects `prefers-reduced-motion` (a still note instead of animation) and is wrapped so it can never break the app.

## Workflow

1. **Get the brief:** what the project does, who will use it, any platform or organisation it's tied to, the stack, whether it's a web app, and whether it will be deployed on a subdomain. Ask only for what's missing.
2. **Decide the prefix**, or no prefix, and say why in one line.
3. **Propose 3 to 5 candidates**, mostly containing an R: a mix of names that suit the project directly and, where one fits naturally, names that nod to Ash's interests. For each, give what it nods to and a one-line reason.
4. **Run the product-clash check** on the candidates. Drop the ones that fail, and show the results briefly.
5. **Recommend one, and let Ash pick.** Don't create a repo, folder, package or Claude Project until he has picked.
6. **Give the name kit** (below). Use it consistently in everything you scaffold, and add the signature as you go (NaikLabs projects only).
7. **Make the icon and apply the look** with the `naiklabs-brand` skill once the name is settled (NaikLabs projects only).

## Name kit

Include only the lines that apply to the project:

```
Name:            HA-Harbour
Name story:      <one line: what the name nods to and why it fits>
GitHub repo:     ADAS-Ash/HA-Harbour  (topic: naiklabs)
Local folder:    HA-Harbour/
Claude Project:  HA-Harbour
Package:         ha-harbour   (Python import: ha_harbour)
npm scope:       @ha-harbour/*
Subdomain:       ha-harbour.naiklabs.dev
Description:     <one plain line saying what it does>
README:          # HA-Harbour, the description, ... "A NaikLabs project" footer
Easter egg:      utv → confetti | fish   (web apps)
Icon:            <the shape that holds the lit cube>
```

Sub-packages inside a monorepo don't need coined names. Give them lowercase, hyphenated, descriptive names under the project scope, like `@trodden/google-saved`.

## Renaming an existing project safely

- **Data that's keyed by name stays put.** Pin a Docker Compose project with a top-level `name:` set to the old name, so its volumes and containers survive a folder rename. Without the pin, the app starts on an empty database. Keep browser storage keys, BroadcastChannel names and cache file names unchanged, so saved data carries over.
- **Cloudflare Workers:** changing the Worker `name` creates a new Worker. Secrets belong to each Worker, so re-add them, then delete the old Worker to drop its address.
- **Moving an address breaks old links**, including unsubscribe links in emails already sent. Say so, and offer to keep the old address on the new Worker for a while.
- Rename every place together: repo, folder and git remote, Claude Project, packages, subdomain, README and console message. Write the steps that need Ash's accounts (Cloudflare, tunnels, scheduled jobs, webhooks) into the pull request.

## Exceptions

- **Forks** keep the upstream project's name, and get no signature unless Ash's changes are substantial.
- **Established product brands** can keep their name when Ash chooses to.
