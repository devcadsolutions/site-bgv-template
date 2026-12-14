# Redgem Star Garden website

One-page website for Redgem Star Garden, a premium bougainvillea, bonsai and rootstock garden in Partida, San Miguel, Bulacan. Built by DevCad Solutions.

This repo is kept as a **reference and starting point** for other client websites. The page is plain HTML, CSS and JavaScript in a single `index.html`, with no build step and no framework.

> This repo is public and holds a real client's details (name, logo, photos, phone number, location). When you start a new site from it, replace all of them.

## What's in the repo

```
index.html                    the whole page: markup, styles (<style>) and scripts (<script>)
assets/img/                   the photos and logos the page uses
tools/build_single_file.py    rebuilds the page as one self-contained HTML file
```

## Running it

The page loads its photos from `assets/img/`, so open it through a small local web server rather than by double-clicking the file:

```
python -m http.server 8000
```

Then open http://localhost:8000. Opened straight from disk (`file://`), most of the page works, but the photos inside the 3D walk stay blank, because browsers block WebGL from reading local files.

### One-file version

The published preview on claude.ai is a single HTML file with every photo embedded. To rebuild that file:

```
python tools/build_single_file.py
```

It writes `dist/index.single.html` (about 2 MB). The output is byte-for-byte the same as the published page, so `index.html` plus `assets/` is the true source.

## Page sections

In page order:

| Section | id | What it does |
|---|---|---|
| Loader | `#loader` | Magenta intro screen with the logo mark. It always clears after 4 s, even if a script fails. |
| Logo tab and header | `.logo`, `#hdr` | Logo cut out top left. Top right has the inquiry pill (piece count), "Chapters" menu and a burger menu. The header gets a frosted backing once you scroll past the hero. |
| Hero | `#hero` | Full photo, giant title "Redgem Star" with a letter-by-letter animation, "Scroll to explore" hint, and an Explore bar that opens the gallery and the 3D walk. |
| Experience | `#experience` | Dark band with two cards that open the full-screen gallery and 3D walk. |
| 01 The garden | `#garden` | Intro text and a large photo, then an info block about the garden. |
| 02 Rootstock | `#rootstock` | Rootstock photo (cut out of its background) and the shop flyer. |
| 03 Collection | `#collection` | Side-scrolling product rail built from the `products` array in the script. Each card has an optional size picker and an "Add" button that adds it to the inquiry list. No prices, on purpose. |
| Testimonies | `#reviews` | Three cards, **all marked "Sample testimony"**. Replace them with real client reviews before launch. |
| 04 Inquire | `#order` | Inquiry list (what was added from the collection) plus a contact form. The form checks required fields but **does not send anything yet**: it needs a backend, an email service or a Messenger/SMS link. |
| 05 Visit | `#visit` | Map with directions buttons (Google Maps, Waze, Apple Maps). |
| Footer | `footer` | Links, phone, "Website by DevCad Solutions". |
| Menus | `#chOv`, `#navOv` | "Select your chapter" list and the grouped site menu, both as accessible dialogs. |

## How the main features are built

### Full-screen experiences (gallery and 3D walk)

Both live in `<div class="xp">` overlays at the end of `<body>`. Any element with `data-xp="gal"` or `data-xp="tour"` opens the matching overlay. Opening one sets the rest of the page `inert`, locks scrolling, moves focus to the Close button and fires an `xpopen` event; Escape or Close fires `xpclose`. To add another full-screen experience, add a new `.xp` block and a button with `data-xp="<its id>"`.

Images are reused instead of repeated: `<img data-from="#hero>img">` copies its picture from another image on the page, and the scripts use `pick(selector)` to do the same.

### Gallery (`#gal`)

- The slides come from the `G` array in the second `<script>` (title, caption, image, and `p:1` for full photos versus cut-outs).
- It's a horizontal scroll-snap track (`#gt`), so swiping works natively on phones. Arrow buttons, arrow keys and the thumbnail strip (`#gth`) scroll it too.
- Tapping a photo zooms into the spot you tapped. A blurred copy of the current photo fills the background (`#gbg`).

### 3D garden walk (`#tour`)

- Uses three.js r128, **loaded only when the walk is opened** (from cdnjs, with jsDelivr as a fallback), so it costs nothing on page load.
- `buildGarden(THREE, opt)` builds the scene without a renderer: sky dome, ground and paving made from canvas textures, walls and gate sign, nine bougainvillea trees (trunks as tube curves, bracts and leaves as one `InstancedMesh` each, for speed), urns, hedges, display stands with the product photos as cut-out billboards, a photo wall, a bench and falling petals. `opt.low` lowers detail on phones.
- `makeTour(THREE)` adds the renderer and controls:
  - an intro card with "Start the guided tour" or "Explore on my own";
  - a guided tour through the `STOPS` array (5 stops, play/pause, previous/next), gliding along the paths;
  - tap or click the ground to walk there; floating labels on the pieces;
  - a mini map canvas (`#tmap`), tap to go there;
  - keys: arrows or WASD to move and turn, 1 to 5 to jump to a stop, mouse wheel to step;
  - a joystick on touch screens, and a full-screen button;
  - simple circle and box collisions so you can't walk through trees or walls.
- It's labelled "Sample 3D tour" and "A 3D model, not the real garden" on purpose.

To reuse it for another client, change the colours and the `tree()` positions in `buildGarden`, the photos passed to `piece()`, the gate sign text, and the `STOPS` list.

### Map (`#visit`)

- The script checks where the page runs. On a real domain it loads a live Google Maps embed. Inside previews (claude.ai, `localhost`, `file://`) it draws its own map as SVG instead, with a draggable, zoomable view and a pin with an address card.
- The directions buttons are plain links built from the coordinates and the Google place id.
- **The pin location still needs confirming with the client** (the coordinates came from a Google Maps listing).

### Collection and inquiry list

- `products` in the first `<script>` drives the rail: `id`, `name`, `img`, `cut` (cut-out photo on a dark ground), `desc`, and `sizes` (or `null`).
- Adding a piece updates the inquiry list, the header pill count and a short toast with a "View list" link.

### Motion and accessibility

- Elements with class `rv` fade and rise into view on scroll (IntersectionObserver). Headings with `data-words` animate word by word.
- `prefers-reduced-motion` turns the animations off.
- Overlays use `role="dialog"`, `aria-modal`, `inert` and focus handling; buttons and links have 44 px touch targets; carousels have labels.

### Look

- Colours are CSS variables at the top of the `<style>` block: `--bg` off-white, `--ink` near black, `--acc` magenta `#d4006a`, `--deep` dark plum, `--soft` pink.
- Fonts: Six Caps (giant title) and Inter Tight (everything else), from Google Fonts.
- A faint 12-column grid sits in the page background.
- Layout and motion were inspired by a motorsport driver's site; no assets, text or code were copied from it.

## Starting a new client site from this one

1. Copy this repo (or use it as a template) and rename it for the client.
2. Swap the photos in `assets/img/`. Keeping the same file names saves edits; otherwise search `index.html` for `assets/img/`.
3. Change the colours and fonts in `:root` and the Google Fonts link.
4. Edit the text section by section, then the `products` array, the gallery `G` array and the 3D walk (`STOPS`, `piece()` calls, gate sign).
5. Set the map coordinates, place id and directions links in the Visit section and its script.
6. Replace the sample testimonies with real ones, or remove the `#reviews` section and its menu entries.
7. Connect the inquiry form to something that actually sends (for example a form service, email API or a Messenger link).
8. Run `python tools/build_single_file.py` if you need a one-file version for a preview.

## Still to do for Redgem

- Real client testimonies in place of the samples.
- Confirm the map pin with the owner.
- Connect the inquiry form.
- More garden photos and video from the on-site shoot.
