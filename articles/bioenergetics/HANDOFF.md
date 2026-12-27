# Handoff: Bioenergetics for Trainers

This folder holds everything needed to build the article "Bioenergetics for Trainers: Energy Systems, Lactate, and Coaching" as a page on garrettsmith.co. The article was written and reviewed in a Claude Doc, which stays the source of truth for its text. This branch carries the source art, the reference renders, the label-placement scripts, and a markdown snapshot of the text.

## What to Build

Build `articles/bioenergetics/index.html` in the same structure as the existing article pages (`articles/androgen-overclocking/index.html`). Use the site's `styles.css`, `figure` and `figcaption`, `term-popover.js`, and `image-lightbox.js`. Add the article to `articles/index.html`.

Follow the repo's CLAUDE.md and the Web XP standards for code. Do not reword article prose. Convert it to markup as written. If a sentence looks wrong, list it for Garrett instead of changing it.

## Source Text

`source/article.md` is an export of the Claude Doc at revision 338. Eight suggested edits in the doc were still pending at export, so they are absent from this file. They add a new subsection, "The Lactate Shuttle," and change a few sentences in the introduction, the oxidative phosphorylation steps, and the Figure 2 caption. Garrett will export again after deciding on them. Treat this snapshot as provisional.

The export replaced each picture with an italic line that starts with the word Image and holds the picture's alt text. Use that text as the `alt` attribute. The caption follows it.

## Figures

Every figure title and caption goes in HTML, never inside the image. Labels that need exact positions go in an SVG or HTML layer over the raster art, so they stay sharp, searchable, and editable. Use color alongside labels and arrows, never as the only signal.

### Figure 1, the Three Energy Systems

The art is `media/fiber-base.webp` (1304 × 668, the same units as the overlay), a text-free cutaway of a muscle fiber. `media/fig1-labeled.png` shows the finished labels, and `tools/fig1_overlay.py` holds their exact coordinates. The script draws on a 1344 × 806 canvas with the art in the top 756 px. Convert its coordinates to percentages of 1344 × 756 for the overlay.

The title, subtitle, and footer strip drawn in the reference move into the `figcaption`, together with the doc's caption from `source/article.md`.

Figures 1 and 2 share one color code.

- Teal is the outer mitochondrial membrane.
- Gold is the inner membrane and cristae, where the electron transport chain sits.
- Cream is the matrix.
- Orange marks the phosphagen system, blue the glycolytic system, and teal the oxidative system.

### Figure 2, Oxidative Phosphorylation

The art is `media/etc-base.png`, a text-free close-up of the two mitochondrial membranes. `media/fig2-oxphos-labeled.png` shows the finished figure, and `tools/fig2_overlay.py` builds it. The script does four things.

1. It crops the close-up to y 40–748, which trims the empty cytosol above and the matrix below.
2. It places the whole mitochondrion from the earlier `fiber-base.png` (in git history), crop box (880, 370, 1200, 630), at half size in the upper-left corner, with its pink background removed and a thin white edge.
3. It draws two tapered arrows. The teal arrow runs from the mitochondrion's outer membrane, at its right tip, to the enlarged outer membrane. The gold arrow runs from its inner membrane, just inside the lower edge, to the enlarged inner membrane. Both start narrow and widen to the arrowhead. Garrett noted that the gold arrow should start a few pixels deeper, on the gold of the cristae.
4. It places every label and the numbered markers 1 to 4.

The markers match the ordered list in "How Mitochondria Make ATP." A later enhancement can link each list item to its marker and highlight that step's labels and pathway, with Back, Next, and Show all buttons. Build the static version first. The figure must make sense without JavaScript.

The art has one known flaw. Creatine enters the intermembrane space from the side. In a cell it enters from the cytosol through the same outer-membrane channel that phosphocreatine leaves by. The caption does not describe where creatine comes from.

### Figures 3, 4, and 5

Use `media/fig3-lactate-production-transport-reuse.webp`, `media/fig4-driver-recipient.png`, and `media/fig5-signaling.png` as they are, each inside a `figure` with the caption from the doc.

- Figure 4's center label was corrected to say that blood carries lactate between tissues and that MCT1 and MCT4 move it into and out of cells. Use this file, not any older copy.
- Figure 3's title reads "Affector of Redox Change." "Effector" is the usual word. That is unconfirmed against Brooks et al. (2023), so leave it and list it for Garrett.
- Figure 3 belongs after the lactate shuttle paragraph. A reviewer noted that it uses terms the text defines later. Garrett has not decided yet, so follow the order in `source/article.md` and flag it.
- A reviewer noted that Figure 5 presents histone lactylation as established, while the text calls it unproven in human muscle. Flag it, do not change it.

### Figure 6, Merged With the Table

In the doc, Figure 6 and the table above it repeat each other. On the site, merge them into one summary, with one row per experience. The rows run in this order — muscle burn, pump, breathlessness, local muscular fatigue (ending at task failure), and DOMS.

Each row has three parts.

1. The icon and name, from the Gemini art. `media/reference/fig6-sensations-gemini.png` is the source.
2. The progression curve, as an inline SVG on a shared timeline. Its four columns are during the set, minutes after, 1 hour after, and 24 to 72 hours after. Shapes follow the doc's table. The burn falls soon after the set ends. The pump fades over about an hour and is gone before the 24–72 hour column. Breathlessness eases over minutes. Fatigue peaks at task failure and returns fully to baseline. DOMS stays flat until 12 to 24 hours and peaks within 24 to 72 hours.
3. A `details` element whose `summary` names the experience and whose body holds its meaning and timing from the table, plus a link to its subsection.

On wide screens, place the explanation beside the curve. On narrow screens, stack it under the row. Use CSS grid and media queries. Native `details` needs no JavaScript.

Do not use the explanation text from the original Gemini infographic. It contained errors that the doc corrects. One example is "decreased central motor drive" listed as a cause of local fatigue.

`media/reference/fig6-sensations-doc.png` is the static version now in the doc, for comparison.

### Figure 7, Phosphocreatine Resynthesis

Rebuild it as an inline SVG chart from these measured means (Bogdanis et al., 1995). PCr was 19.7% of resting at the end of a 30-second all-out sprint, 65.0 ± 2.8% at 1.5 minutes, and 85.5 ± 3.5% at 6 minutes. Draw a dashed line at 100% for the resting level. `media/reference/fig7-pcr-doc.png` shows the current version. A 3-minute value exists in the paper, but its number is unverified, so leave it out.

## Readability

The prose column on the site is narrow, so the large figures need more room.

- Let Figures 1, 2, and 6 extend past the prose column on wide screens, while the prose keeps its width.
- Hook every raster figure to the existing `image-lightbox.js`, so any reader can open it at full resolution.
- Keep labels at a readable size at each breakpoint. Scaling a whole diagram down shrinks its labels too, so give narrow screens a compact layout where needed.
- Keep normal page scrolling and browser zoom working.
- Respect `prefers-reduced-motion` in any later step-through animation.

## Review Loop

Commit to the `bioenergetics-figures` branch and push it. Garrett is reviewing the work in a separate Claude chat, which can read this public repo but cannot push to it. After each push, he will relay that chat's notes.
