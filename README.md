# paulbebear.com

Static site. No build step. Vercel serves the folder as-is.

```
index.html              home: full-screen stage of dots (stars, money, markets, grids) with a birth-year box, bio, Work (six folders that pan sideways as you scroll), CV links
half-line/index.html    The Half Line
premium-ladder/index.html  The Premium Ladder (companion to The Half Line)
bottom-wage/index.html  The Bottom Wage (minimum wage vs real bottom wage, 8 US cities)
spacex-ipo/index.html   SpaceX IPO teardown
capex-opex-da/index.html  Capex, Opex and D&A
not-so-cosmic-cycles/index.html  Not-so-cosmic cycles (when beliefs and habits lock in; 9 tabs, plain-language glossary)
light-birthday/index.html  Your light-birthday stars (stars whose light left them when you were born; data build in light-birthday/build/)
run-the-grid/index.html  Run the grid (balance a real Spanish grid day, replay the 28 April 2025 Iberian blackout; research brief in RESEARCH.md, REE data build in build/)
france-2027/index.html  The 2027 fork (LFI, Nouvelle Énergie and RN against the Macron baseline; programme texts, costings and the 14-bracket tax calculator are embedded in the page)
face-layers/index.html  Your face in 10 layers (SVD of a photo, in the browser; the SVD runs in face-layers/svd-worker.js, sample paintings in face-layers/samples/; #step-N opens the filming step mode, beat sheet in face-layers/VIDEO.md)
videos/index.html       Off and on the grid (the video timeline and skill tree; standalone, not in the Work folders; to mark a video as out, add it to POSTED at the top of the script; R or ?rec opens the recording view)
assets/                 thumbnails (1200x750 webp); cv, indexable, perfil, landed and lorraine are screenshots of the live sites
vercel.json             redirects: /cv to cv.paulbebear.com, /archive to /#work
```

Atlas Through Time, Indexable and beBEARlifts link out to their own live sites. beBEARlifts lives at lifts.paulbebear.com, served by its own Vercel project (bebearlifts) from github.com/paul-bebear/beBEARlifts.

## How pieces stay current

Each piece has one source of truth. The site copy is the published version.

| Piece | Source of truth | URL on the site |
|---|---|---|
| The Half Line | `~/Downloads/The Half Line.html` (move to its own folder) | /half-line/ |
| SpaceX teardown | `~/Downloads/spacex-ipo-teardown.html` | /spacex-ipo/ |
| Capex, Opex and D&A | `capex-opex-da/index.html` itself, since it gained step mode and the recording view (beat sheet in `capex-opex-da/VIDEO.md`). The Claude artifact RU9kPwZPtANiyG2pynjb5G is the older original; do not re-export from it | /capex-opex-da/ |
| The Premium Ladder | built from scripts in a Claude session (data, tax model, page template); the page embeds all data | /premium-ladder/ |
| The Bottom Wage | built from scripts in a Claude session (model.py, template.html); the page embeds all data | /bottom-wage/ |
| Atlas Through Time | github.com/paul-bebear/atlas-through-time | external, already live |
| Not-so-cosmic cycles | built from scripts in a Claude session (template, Gallup/NBER/Damodaran data, logo geometry); the page embeds all data. Glossary terms live in the GLOSS object in the script | /not-so-cosmic-cycles/ |
| Your light-birthday stars | `light-birthday/index.html` itself. Star data is one embedded line, rebuilt by `light-birthday/build/` (see its README) | /light-birthday/ |
| Run the grid | `run-the-grid/index.html` itself. REE data is one embedded line, rebuilt by `run-the-grid/build/build.py`; facts trace to `run-the-grid/RESEARCH.md` | /run-the-grid/ |
| The 2027 fork | `france-2027/index.html` itself. Dated "Updated 26 November 2026" (LFI 2027 edition, Lisnard added); refresh after the RN pension plan, Lisnard's pension detail, LFI's full costing and the Cassation ruling on Le Pen | /france-2027/ |
| Off and on the grid | `videos/index.html` itself. POSTED, UP_NEXT and PAGE at the top of the script drive the timeline and the tree; skills are in RAW. The private planning copy is the Claude artifact 3ZzjcxwRYRmUN9LyrWe8At | /videos/ |
| Your face in 10 layers | `face-layers/index.html` itself, plus `svd-worker.js` (a port of JAMA's public-domain SVD). No data build: everything is computed from the image in the browser | /face-layers/ |

When a piece changes: replace its `index.html` here, refresh the thumbnail if the top of the page changed, commit, push. Vercel redeploys in about a minute. URLs never change.

Local fix carried in the site copy: `capex-opex-da` has `align-content:start` on `.branch` (the "No" tag stretched into a tall pill). Re-apply it if the page is replaced, or fix it in the artifact.

## The home page stage
The page opens on a full-screen night scene that stays pinned while four steps scroll past. One canvas of dots re-forms at each step, and the motto's four suits name the steps:

| Step | The dots are | Comes from |
|---|---|---|
| Stars | every star within 104 light-years whose distance is known to within 5 ly | `light-birthday` (`S`, and `NAMED` for the bright, well-measured ones) |
| Money | 2,500 adults, to guess a country's half line | `half-line` (`HL`: `wealth.base[0].half`) |
| Markets | the S&P 500's real return over ages 18 to 25, one column per birth year | `not-so-cosmic-cycles` (`RET`: `windowInfo(year).real`, 1937 to 2007) |
| Grids | Spain's demand on 28 April 2025, against 22 April | `run-the-grid/build/data.json` (`D28`, `D22`, in hundreds of MW) |

Those constants sit at the top of the last script block in `index.html`. If a piece's data changes, refresh them there.

The birth-year box draws a ring of that many light-years around the Sun, names the star whose light from that year is arriving now, sets the Markets step, rewrites the light-birthday and Not-so-cosmic cycles blurbs in Work, and links to `not-so-cosmic-cycles/#born=YYYY` (that page reads the hash, then drops it). The year is kept in the browser's localStorage as `pb-born` and never sent anywhere.

The stage is dark in both themes. Phones draw the 1,500 brightest stars. With reduced motion the steps swap without the morph and the sky does not turn.

How it adapts:

- **Short laptop screens (800 px tall or less):** the opening type and spacing tighten so nothing runs under the nav or into the suit buttons.
- **Upright phones:** text sits above the chart, and each chart starts below its own scene's text, measured live.
- **Screens under 600 px tall (a phone on its side):** the opening scene only; the other three steps are not shown.
- **A machine that cannot hold the frame rate:** the canvas drops from double to normal resolution.

The link-preview image for the home page is `assets/og/home.jpg`, a 1200x750 screenshot of the opening with a birth year entered. Retake it if the opening changes.

In Work, hovering a piece hosted here loads the real page into its thumbnail (fetched, analytics script removed, so previews are not counted as visits), a click grows the thumbnail before the page opens, and "Deal me one" shows a random piece. All of it is skipped when the visitor asks for reduced motion.

## Adding a piece
Everything lives on the home page now, in one of five folders inside the Work section: Explore (discovery tools), Learn (explainers), Just for fun, Apps, For work. There is no archive page any more (/archive redirects to /#work).

To add a piece, copy a `file row` block into the right folder's `.rows` list and bump the number in that folder's tab. A folder with 4 or more items uses the `files feature` layout (one big card plus rows); a folder with 2 uses `files cols-2`. Pieces with no screenshot get a `thumb tile` with a Phosphor icon.

The sideways pan only runs on screens at least 900px wide and 620px tall, with motion allowed. Everywhere else the folders stack and slide in from the right. Check both after a change.

Every page also carries a `<!-- seo, previews, analytics -->` block just before `</head>`. When you add or replace a piece:

1. Copy that block from another piece into the new page and change the description, canonical, og:title, og:description, og:url and og:image.
2. Make the preview image: a JPG copy of the thumbnail in `assets/og/<slug>.jpg`. LinkedIn and some chat apps ignore webp.
3. Add the URL to `sitemap.xml`.
4. Add an `<item>` to the top of `feed.xml`.

If you replace a page's `index.html` with a fresh export, its block is gone, so re-add it.

Analytics is Vercel Web Analytics (`/_vercel/insights/script.js`). It must be switched on in the Vercel dashboard (Project, Analytics, Enable). Until then the script 404s harmlessly.
