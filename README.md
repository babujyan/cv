# Hrachya Babujyan · CV

My CV as a website and a one-page A4 PDF, all built from the same content.

- **Website:** https://babujyan.github.io/cv/
- **PDF:** [Hrachya-Babujyan-CV.pdf](docs/Hrachya-Babujyan-CV.pdf)
- **Material Design version:** https://babujyan.github.io/cv/material/

## Two designs

**Main page: Liquid Glass.** Follows Apple's Human Interface Guidelines: grouped lists, system colours, translucent blurred "glass" cards, a floating tab bar with a sliding lens, and light and dark themes. On phones the tab bar hides when you stop scrolling.

**Material version.** Built with [Material Web](https://github.com/material-components/material-web) and Material Design 3 tokens (an icy blue scheme from seed `#2F8FD6`), with a pixel-art mountain scene in the header. It has a hidden Easter egg.

## The PDF

The PDF is the main page printed with headless Chrome, using its own print styles:

- one A4 page, one column, in reading order, so applicant tracking systems parse it cleanly
- Inter, self-hosted, embedded as real text fonts
- clickable phone, email and LinkedIn links

## Layout

- `docs/` is the site, served by GitHub Pages from the `docs` folder
  - `index.html`: Liquid Glass page (styles in `assets/apple.css`)
  - `material/index.html`: Material version (styles in `assets/styles.css`)
  - `apple/index.html`: redirect from the old address to the main page
  - `Hrachya-Babujyan-CV.pdf`: the printable CV
- `scripts/build_html.py` holds all the CV content and writes the Material version
- `scripts/build_apple.py` reuses that content and writes the Liquid Glass page
- `scripts/pixel_scene.py` draws the Material version's header scene
- `scripts/render.mjs` prints the main page to PDF (and takes screenshots with `--shots`)
- `src/md.js` lists the Material Web components bundled into `docs/assets/md.js`

## Build

```sh
npm install
npm run build    # bundle components, write both pages, print the PDF
npm run shots    # screenshots in shots/
```

Fonts: Inter and Roboto, both under the SIL Open Font License.
