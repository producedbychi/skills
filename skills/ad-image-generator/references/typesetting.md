# Typesetting and compositing

How to set the words in HTML over a text-free image and export each placement. The words follow the headline scale in [art direction](art-direction.md).

## Fonts

- **Supplied font files:** load them with `@font-face` from a local path.
- **Public web fonts:** link the Google Fonts CSS, or the foundry's web CSS (Fontshare serves Clash Grotesk, for example).
- **No file and no public source:** match the brand's own lettering (logo, website, packaging photos) with the closest Google Font, and name it as a substitute in the delivery. With no real lettering to match, pick a face that suits the brand's category and price, and name it as a proposal.

Use `display=block` in font URLs so the capture waits for the font, and write each `font-family` exactly as the font's CSS or `@font-face` rule names it, so the browser finds the face instead of drawing a fallback.

Faces with character, when the brand has none to match:

| Type plan or voice | Google Fonts | Fontshare |
| --- | --- | --- |
| Massive, behind, stacked | Anton, League Gothic, Big Shoulders Display, Archivo Black | Clash Display, Tanker, Cabinet Grotesk |
| Modern grotesk for text | Bricolage Grotesque, Inter Tight, Archivo | Satoshi, General Sans |
| Label maker, receipt | Rubik Mono One, Space Mono, IBM Plex Mono | |
| Handwriting, annotation | Caveat, Permanent Marker, Reenie Beanie | |
| Lettered in a hand-made picture's medium | Bangers (comic), Knewave (brush), Big Shoulders Stencil Display (stencil) | |

## Legibility floor

A feed image shows at about phone width, roughly 360 to 393 points, so a 1080-wide canvas renders at about 3 canvas pixels per point. Apple's smallest recommended text is 11 points. Set every line at or above these sizes, as font size in the layout's own pixels:

| Role | Share of canvas width | 1080 wide | 1440 wide |
| --- | --- | --- | --- |
| Headline | 6.7% | 72 px | 96 px |
| Supporting line | 4.4% | 48 px | 64 px |
| Smallest text: attribution, terms, name line | 3.3% | 36 px | 48 px |

These are minimums for every line; the headline's scale comes from art direction. The same sizes hold in 4:5 and 9:16. On uploaded display sizes, which show at about one screen pixel per canvas pixel, use at least 20 px for a headline, 14 px for supporting text, and 12 px for terms; a 320x50 banner carries a headline of 14 px or more and no terms line. Thin and light weights need more than the floor.

**Contrast:** set each line on ground opposite to it in value, such as dark type on a pale wall or white type on a dark coat, so it holds at least 4.5:1 against the nearest-toned patch of picture behind it, at any size. Where the type plan puts a line over a busy or mid-tone area, give it a scrim, or a panel or surface the scene provides. A mark that carries the message, such as a circle, arrow, or underline, holds at least 3:1.

## Layout file

One HTML file per placement, sized in pixels to that placement. Keep every word and exact asset inside the placement's safe zone from [platform guidance](platform-guidance.md). Set quotation marks and apostrophes as typographer's marks (“ ” ’), and hang an opening quote into the margin with a small negative `text-indent` so the letters, not the mark, line up with the type below.

```html
<!doctype html>
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter:wght@400;600&display=block">
<style>
  html, body { margin: 0; width: 1440px; height: 1800px; overflow: hidden; }
  .ad { position: relative; width: 1440px; height: 1800px;
        background: #E9E2D6 url("final.png") center / cover no-repeat; }
  .column { position: absolute; left: 96px; right: 96px; top: 190px; bottom: 190px;
            display: flex; flex-direction: column; align-items: flex-start; }
  .headline { margin: 0; font: 400 210px/0.9 "Archivo Black", "Arial Black", sans-serif;
              letter-spacing: -0.03em; color: #1E1A16; }
  .headline em { font-style: normal; color: #A8321E; }
  .support { margin: 0; font: 400 64px/1.25 "Inter", Arial, sans-serif; color: #1E1A16; }
  .signoff { margin-top: auto; }
  .action { margin: 0; font: 600 64px/1.1 "Inter", Arial, sans-serif; color: #A8321E; }
  .logo { display: block; width: 220px; }
</style></head>
<body><div class="ad">
  <div class="column">
    <h1 class="headline">Baked at<br><em>4 a.m.</em></h1>
    <p class="support" data-gap="40">Sourdough from the corner of Elm and 5th.</p>
    <div class="signoff">
      <p class="action">Order by 8 for the morning batch.</p>
      <img class="logo" src="logo.png" alt="" data-gap="24">
    </div>
  </div>
</div></body></html>
```

The words over the picture form one **column**: a single block on one axis, such as a left edge as here, a center line, or a right edge, placed where the concept card puts it.

- Lines that are read together, such as a headline and its support line or a price and its proof, form one group. Groups stack in reading order, and the gap between two groups is about twice the gaps inside them, so the eye sees the groups before it reads a word.
- Give each line or group below the first a `data-gap` in pixels, at least 20 on a 1440-wide canvas: `render_layout.py` sets its margin so that many pixels separate its letters from the letters above, wherever the line boxes fall.
- Send the sign-off to the foot with `margin-top: auto`.
- Words set on an object in the scene, and a behind or massive word, are layers of the picture and stay outside the column.

Keep the image, logo, and product files beside the layout so relative paths resolve.

## Fit the final to each placement

When the brief includes 9:16, render the final at 9:16 with picture running edge to edge, the subject and words in the open middle, and crop the 4:5 from it (1440x1800 out of 1440x2560). Lay out the 9:16 for its own shape, with the type stacked, larger, and above or through the subject, instead of the 4:5 layout with space added around it.

Every placement shows the subject at **full size**: at least as large as in the final, with the headline at the width [art direction](art-direction.md) sets. Scaling the final down to make room leaves a small subject in bands of flat ground, so fit the words to the picture:

- When the subject came out larger than the card asked and still shows the protected choice inside the safe zone, keep it, and move the column, shorten a line, or set the headline behind or through the subject.
- When the subject and the column's groups cannot all fit at full size, merge groups or cut one, such as folding a proof line into the headline or dropping a chart the picture already shows, and keep the rest large.

Scaling the final up from one edge, or extending its plain background, is layout, as long as the crop keeps the protected choice. When the subject lands slightly off, nudge it with the plate script, which does both. Keep each extension under about a tenth of the frame:

```bash
python <skill folder>/scripts/build_plate.py final.png plate-9x16.png 1440 2560 --scale 1.06 --x -43 --y -150
```

`--x` and `--y` place the scaled final's top-left corner (negative moves it up or left); `--fade` darkens the extension toward the edge; `--texture X0,Y0,X1,Y1` tiles the grain of a plain patch (paper, plaster, concrete) over it; `--mirror K` continues a surface that runs off the side, such as a tabletop. For a larger shift or a wrong size, use the image tool's expand or outpaint so the added area holds more of the scene, or make a [paste-up](paste-ups.md) and render again: a band of flat extended ground reads as empty.

## Type plans in HTML

Build each layout as stacked layers in one fixed-size box (`position: relative; overflow: hidden`): the final, any cutouts, and the column, each layer `position: absolute`.

- **Behind:** three layers with the same box: the final, the headline, then a cutout of the subject from `python <skill folder>/scripts/cutout.py final.png subject.png`. Set the word huge (Anton or Clash Display, `line-height: 0.82`) and place it so the subject covers 20 to 30% of the letters. Choose this plan for a subject with a solid edge, which cuts cleanly, such as a filled bottle; hair, smoke, steam, and clear or empty glass cut poorly. A quote stays whole and readable: set the giant word behind the subject as a separate element, and the quote beside it.
- **Prices and numbers:** set them in lining figures (`font-variant-numeric: lining-nums`); some slab and serif faces default to old-style figures that drop below the line.
- **Massive:** a font size past the canvas width with `white-space: nowrap`, `letter-spacing: -0.04em`, and a negative margin so the word crops at the edge. Crop through stems, not through the counters that identify letters.
- **Stacked:** a word or short phrase per line at `line-height: 0.85`, each line sized to the same width, so the shortest line comes out the largest. Break the headline so that line holds the word that carries the point, such as "LATE" in "The dentist who is never LATE".
- **On the scene:** for type printed on a surface, `transform: perspective(900px) rotateY(-14deg)` matched to the surface, with `mix-blend-mode: multiply` on light grounds or `screen` on dark ones. A tape band is `repeating-linear-gradient(45deg, #111 0 28px, #FFD400 0 56px)`; a sticker is a rotated block with a thick white `-webkit-text-stroke` and `paint-order: stroke fill`; a label-maker strip is white Rubik Mono One on black with wide tracking.
- **Annotated:** an SVG layer of hand-drawn ellipses and arrows (`stroke-linecap: round`), with notes in Caveat or Permanent Marker.
- **Picture inside the letters:** `background: url(final.png) center / cover; -webkit-background-clip: text; color: transparent`.
- **Following the picture:** measure the angle of the line the headline follows on the final and match it with `transform: rotate(-7deg)` and a `transform-origin` at the line's start. Set its color to a hex sampled from the final's light or accent, in a shade that holds the contrast floor.

## Export

```bash
python <skill folder>/scripts/render_layout.py feed-4x5.html Brand_C1-Idea_4x5_v1.png 1440 1800
```

The script finds Chrome or Edge, waits for fonts and images, sets each `data-gap`, and writes a PNG at the exact size. Preview layouts with it too, since a browser opened on the file leaves the gaps unset. Set the `CHROME` environment variable when the browser is installed somewhere unusual.
