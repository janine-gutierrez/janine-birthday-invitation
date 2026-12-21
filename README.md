# Janine XVIII — A Debut Invitation

A single-page, high-fashion editorial invitation for **Janine Gutierrez's 18th birthday debut** — Tuesday, 29 December 2026, 7 Corehouse, Baler, Aurora.

The art direction is warm alabaster, champagne silk, muted blush, deep espresso, and burnished gold: old-money editorial typography, hairline grids, kinetic type, and quiet, deliberate motion.

---

## Run it

No build step is required to view the site — everything it needs is local (fonts are the only optional network request).

```bash
cd /Users/juancho/Downloads/Sidelines/Invitations/Janine
python3 -m http.server 8080
# open http://localhost:8080
```

Opening `index.html` directly (`file://`) also works, though a local server is recommended so `localStorage` and font loading behave consistently.

---

## Stack

| Layer | Detail |
| --- | --- |
| Markup | Semantic HTML5 (`index.html`) |
| Styling | Tailwind CSS 3.4 (compiled base + utilities) plus a bespoke design system in `styles.css` |
| Motion | GSAP 3.15 + ScrollTrigger |
| Scrolling | Lenis 1.3 (inertial smooth scroll) |
| Icons / marks | Inline SVG, no icon dependency |
| Sound | Generative WebAudio ambience (no audio files) |
| Imagery | Locally generated editorial plates (`assets/editorial/`) |

Libraries are **vendored locally** in `assets/vendor/` so the invitation works without a CDN. Google Fonts (`Cormorant Garamond`, `Plus Jakarta Sans`, `Space Mono`) load when online; elegant system fallbacks (Didot, Avenir Next, Menlo) keep the design intact offline.

---

## File map

```
index.html                 the entire invitation
styles.css                 editorial design system + responsive + print
script.js                  preloader, Lenis, GSAP, cursor, tabs, RSVP, audio, memory flight
tailwind.config.js         palette, font stacks, content scan
src/input.css              Tailwind entry point
assets/css/tailwind.css    compiled Tailwind output
assets/vendor/             gsap, ScrollTrigger, lenis (+ lenis.css)
assets/editorial/          generated invitation imagery + 12 memory portraits
assets/favicon.svg         JG monogram favicon
tools/generate_editorial.py  regenerates the editorial plates + OG cover
tools/generate_memories.py  regenerates the 12 memory portrait placeholders
_archive/starry/           previous starry-night version (kept for reference)
```

---

## Rebuilding Tailwind

The current `assets/css/tailwind.css` was compiled with Tailwind 3.4.19. After editing markup or `tailwind.config.js`:

```bash
# with Tailwind installed locally / via npx
npx tailwindcss@3.4.19 -c ./tailwind.config.js -i ./src/input.css -o ./assets/css/tailwind.css --minify
```

If you are offline, the same CLI shipped with another local project can be used:

```bash
node "/path/to/node_modules/tailwindcss/lib/cli.js" \
  -c ./tailwind.config.js -i ./src/input.css -o ./assets/css/tailwind.css --minify
```

---

## Photography & image swaps

The invitation ships with **custom, locally generated art plates**: a fine-line profile portrait, line-art roses and jewellery, champagne silk, candlelight and arched window light. The 12 cards in the “Memories Through Time” interlude are crops of those portrait plates. They are intentional placeholders, not stock photography, and they are designed to sit together.

Replace any file in `assets/editorial/` with real photography using the same filename and roughly the same aspect ratio:

| File | Ratio | Used for |
| --- | --- | --- |
| `hero-portrait.jpg` | 3:4 | Hero arch portrait |
| `statement-thumb.jpg` | 3:4 | Milestone inset |
| `court-roses.jpg` | 4:5 | Court panel — Roses |
| `court-candles.jpg` | 4:5 | Court panel — Candles |
| `court-treasures.jpg` | 4:5 | Court panel — Treasures |
| `look-01.jpg` | 4:5 | Lookbook plate 01 |
| `look-02.jpg` | 11:14 | Lookbook plate 02 |
| `look-03.jpg` | 1:1 | Lookbook plate 03 |
| `look-04.jpg` | 4:5 | Lookbook plate 04 |
| `look-05.jpg` | 11:14 | Lookbook plate 05 |
| `look-06.jpg` | 4:5 | Lookbook plate 06 |
| `memory-01.jpg` … `memory-12.jpg` | 3:4 | “Memories Through Time” cards — each has a `REPLACE WITH JANINE PHOTO` comment in `index.html` |
| `og-cover.jpg` | 1200×630 | Social share card |

To swap in real photos for the memory flight, replace `memory-01.jpg` … `memory-12.jpg` at 3:4, then update the matching `src`/`alt` and remove the placeholder comment. The cards keep their gold hairline frames and captions regardless of the image.

Also update the `alt` text in `index.html` (and the court `alt` strings in `script.js`) if the subject changes.

To regenerate the current plates:

```bash
python3 tools/generate_editorial.py
python3 tools/generate_memories.py
```

The scripts require Pillow. The editorial generator uses macOS system fonts (Didot, Menlo) for the typographic cover; the memory generator derives the 12 cards from the portrait plates.

---

## Personalising the invitation

- **Date & countdown** — `EVENT.date` in `script.js` (ISO 8601 with the Philippine offset, currently `2026-12-29T18:00:00+08:00`). Update the visible date strings in `index.html`, and the date shown inside the generated pass (`passHTML` in `script.js`).
- **Names / court** — the 54 roster rows live directly in `index.html`, grouped by `data-roster="roses|candles|treasures"`. Each row carries `data-name` and `data-role`; the sticky preview panel updates from those attributes.
- **Venue** — copy in the WHERE card and the Google Maps link, plus the pass footer.
- **Dress code** — swatch colours and notes are inline `style`/`data-` attributes on the five `.swatch` buttons.
- **Deadline** — the RSVP deadline appears in section labels, the seal, and the RSVP copy.
- **Hashtags** — the three badge links at the end of the milestone section.

---

## RSVP & digital pass

The form validates name, contact number, and attendance, then generates a digital guest pass with:

- a persisted guest name,
- a table (1–18) and seat (A–H),
- a unique seat code, e.g. `XVIII-07C-K4QP`,
- a deterministic barcode-like pattern,
- a keepsake variant for regrets,
- a 3D tilt interaction on desktop.

**This is a front-end demo.** Replies are saved in the guest's own browser (`localStorage`, key `janine-xviii-rsvp-v1`); nothing is transmitted. The seat code is illustrative, not an allocation system. To collect replies for real, add a `fetch()` call inside the form's submit handler in `script.js` (after `validate()` passes, before `showPass()`), or replace `saveRsvp`/`loadRsvp` with your API.

The **SAVE / PRINT PASS** button uses the browser print dialog with dedicated `@media print` styles that isolate the pass. Guests can also screenshot it.

---

## Motion & interaction notes

- Lenis drives the page scroll and feeds ScrollTrigger, so scrub animations stay in sync.
- The preloader counts to 100%, then a curtain lifts; the hero line, arch portrait, script signature, and corner metadata stage in.
- Headings split into masked words/characters and reveal on scroll. The hero and footer split per character.
- Marquees accelerate and skew with scroll velocity, then settle.
- A magnetic custom cursor expands with contextual labels (`VIEW`, `RSVP`, `EXPLORE`, `SOUND`…), inverts over dark sections, and is disabled on touch devices.
- The Court tabs support arrow-key navigation. Roster rows preview the person's relationship in the sticky panel.
- Gallery plates open a focus-trapped lightbox with arrow-key navigation.
- The footer ambience is synthesised in the browser (slow chords and sparse notes) and only starts after a guest presses the sound button.
- “Memories Through Time” is a pinned 3D photo flight: 12 portrait cards travel from `translateZ(-1650px)` to `+520px`, sharpening at the focal plane and dissolving as they pass the camera, through 34 gold dust motes.
- `prefers-reduced-motion` disables Lenis, the preloader animation, the sticky hero overlap, the 3D memory flight, parallax and reveals; the memories become a static editorial grid.

### Hero depth system

The hero is pinned inside `.hero-stack`; the marquee and statement form the next editorial card, sitting above it on `z-index: 2` and sliding over the hero with a soft top shadow. The hero itself is a five-layer ScrollTrigger composition (`scrub: 1.2`):

| Layer | Element | Motion |
| --- | --- | --- |
| 1 | Background grid + crosshairs | `y: 120` |
| 2 | Arched frame | `scale: 1.08`, `y: -80` |
| 2b | Inner portrait | `y: 60` (opposite the frame, masked window) |
| 3 | `JANINE / GUTIERREZ` | `y: -150`; characters part from the centre |
| 4 | Script + `18` seal | `y: -220`; seal rotates to `12deg` |
| 5 | Corner metadata | `y: 40`, `opacity: 0` |

On top of the scroll physics, `initHeroMotion()` uses `gsap.quickTo()` for pointer-driven depth: the arched frame, inner portrait, script and seal shift/tilt on separate planes (the seal and script move counter to the portrait). The portrait receives an overscan buffer only when depth is active, so the mask never exposes an edge.

The hero layer values live in `initHeroScrollDepth()` in `script.js` if you want to tune the intensity.

### Gallery column depth

The lookbook cards alternate `data-speed="0.8"` (left / centre-left) and `data-speed="1.2"` (right) columns. `initLookbookDepth()` turns those into differential vertical drift, while the existing reveal and hover zoom remain untouched. Add or change the attribute on any `.look` card to adjust its glide.

### Memories through time

`initMemories()` turns the interlude into a 300vh pinned stage (260vh on mobile). The section becomes sticky, the 12 portrait cards are scrubbed from `translateZ(-1650px…-520px)` to `+520px` (`scrub: 1`), and each card’s opacity, scale and blur are mapped to its Z position:

- far: `scale 0.3`, `opacity ~0.2`, `blur 3.2px`
- focal plane (`z ≈ 0`): `scale 1`, `opacity 1`, `blur 0`
- passing the camera (`z > 400`): fade to `0`

The scene also receives a gentle `quickTo` camera tilt (`rotationX`/`rotationY`) from the pointer, while 34 gold dust motes travel on their own depth tracks. Without JavaScript, ScrollTrigger, or with reduced motion, the same markup renders as a static editorial grid — no class, no pin, no hidden content.

Each of the 12 figures is preceded by a `REPLACE WITH JANINE PHOTO` comment in `index.html`. Swap the image source, alt text, and caption year when the real portraits are ready.

---

## Accessibility

Skip link, visible focus rings, semantic landmarks, labelled form fields with inline errors and live status, keyboard-operable tabs, focus management in the lightbox and pass, `aria-pressed` on the sound toggle, and text alternatives for all imagery. The countdown is hidden from assistive tech in favour of a static sentence. The memory cards are non-interactive figures, and the 3D interlude falls back to a readable static grid when motion is reduced or JavaScript is unavailable.

---

## Credits

Design & build: bespoke editorial design system for Janine XVIII.
Typefaces: Cormorant Garamond, Plus Jakarta Sans, Space Mono (Google Fonts, OFL) with Didot / Avenir Next / Menlo fallbacks.
Libraries: [GSAP](https://gsap.com/) & ScrollTrigger, [Lenis](https://github.com/darkroomengineering/lenis) (MIT), [Tailwind CSS](https://tailwindcss.com/) (MIT).
All invitation copy, seat codes, and guest names are fictional.

With love, Baler · MMXXVI.
