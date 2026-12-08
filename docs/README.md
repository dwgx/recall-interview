# Recall Interview website

The `docs/` directory is a self-contained, bilingual static website for **Recall Interview · 回忆访谈**. Chinese is the initial language. The language switch updates visible content, control labels, accessible names, the page title, and the description.

## Run locally

From the repository root:

```sh
python -m http.server 8000 --directory docs
```

Open `http://localhost:8000`. There is no build step, package installation, external font, CDN asset, model API, or analytics script. Classic deferred scripts also allow the main experience to work from a local file; clipboard permissions depend on the browser and origin. If automatic copying is unavailable, the page selects the prompt for manual copying.

GitHub Pages can serve this directory directly. `.nojekyll` disables Jekyll processing. Publishing and Pages configuration are separate deployment actions; creating these files does not publish them.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | Chinese fallback content, semantic structure, source links, and inline decorative symbols |
| `assets/styles.css` | Responsive layout, keyboard focus styling, reduced-motion and print support |
| `assets/demo-data.js` | Both languages and all prewritten synthetic examples |
| `assets/app.js` | Mode, cue, persona and language controls; copying and JSON export |
| `assets/synthetic-session.json` | The initial Chinese demo, available without JavaScript |
| `assets/favicon.svg` | Local project icon |
| `tests/verify-site.mjs` | Dependency-free contract checks using a DOM test double |

## What the demo does

The workbench selects among four synthetic cues: a scene, another person, narration order, and directly reported knowing. Four modes and three personas produce **48 combinations per language**. Every response is prewritten. The site runs no actual interview and makes no claim to recover or verify a memory.

- **Recall:** at most one question grounded in the selected source. The chronology example deliberately asks none, because the source already marks experienced order as unknown.
- **Organize:** a source-constrained summary that retains uncertainty.
- **Create:** a deliberate switch to authored material. The original summary remains separate from a yellow `creative_addition` panel.
- **Pause:** no recall question, new source claim, or creative addition.

Personas affect wording only. Switching personas never changes the original records or source requirements. The JSON export includes the synthetic records, claims, narration-order relation, and currently selected example. Source times remain `null` because no real recorded session exists.

There is no free-text input, persistent interaction history, cookie storage, or automatic remote request from the application code. Following a GitHub or research link opens that external destination. The real Skill operates inside the host tool chosen by its user, whose privacy and storage behavior are separate from this demo.

## Checks

Run the local contract checks with Node.js 18 or later:

```sh
node docs/tests/verify-site.mjs
```

After deliberately changing the initial synthetic data, refresh its fallback download:

```sh
node docs/tests/verify-site.mjs --write-fixture
```

The checks cover all 96 bilingual combinations, exact source references, verbatim uncertainty qualifiers, question limits, mode boundaries, persona invariance, translation coverage, tab key events, reset behavior, clipboard success/fallback, JSON export, local asset references, and absence of API calls or persistent interaction storage. They use a **DOM test double** and do not validate visual layout, real browser clipboard behavior, screen-reader announcements, or real recall outcomes.

Before release, inspect the page in an actual browser at narrow and wide widths. Exercise the language switch, all four modes, each cue and persona, Arrow keys/Home/End in the mode tabs, keyboard focus, copy fallback, downloads, reduced motion, and zoom. Confirm that the page has no horizontal overflow and that text remains readable. Review references and repository links as part of release preparation.

## Narrow viewport review

Open [tests/responsive.html](tests/responsive.html) to inspect the same page in embedded viewports of 320, 390 and 768 CSS pixels. These are real browser frames with their own layout widths, not device emulation. They do not test touch input, operating-system text scaling or a screen reader. The review page contains only the existing synthetic demo.

## Public source links

The site independently summarizes a small number of methodological references and links to their original publications. It does not reproduce a third party’s protected interview protocol, images, or templates.

- NIJ (1999), *Eyewitness Evidence: A Guide for Law Enforcement*, Section III: <https://www.ojp.gov/pdffiles1/nij/178240.pdf>
- Memon, Meissner & Fraser (2010), *The Cognitive Interview*: <https://doi.org/10.1037/a0020518>
- Windt (2013), *Reporting dream experience*: <https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2013.00708/full>

Research on other interview methods is not validation of this Skill. A source match is provenance evidence, not a check of memory truth. The synthetic rule demo and evaluations of real recall outcomes must remain distinct.

Repository and archive links currently target `https://github.com/dwgx/recall-interview` and its `main` branch. Confirm the public repository and default branch before publishing the page.
