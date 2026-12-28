# Wireless Engineering

[Read the book](https://matanbroner.github.io/wireless-engineering/) · [List of figures](https://matanbroner.github.io/wireless-engineering/figures.html) · [Lab index](https://matanbroner.github.io/wireless-engineering/labs.html) · [Field reference](https://matanbroner.github.io/wireless-engineering/reference.html) · [Capstone](https://matanbroner.github.io/wireless-engineering/day-40.html)

An interactive introduction to radio engineering for systems programmers. The 40 chapters include 120 experiments and a power-limited uplink simulator. No external service is needed to read the book or use the controls. The examples use Python's standard library. The radio models are teaching examples, not implementations of a standards-compliant PHY.

## Read

Use the numbered contents to jump to a chapter. Press S or / to search, Escape to close and left or right to move between chapters. When a slider has focus, arrow keys adjust it. The brush selects Auto, Light, Rust, Coal, Navy or Ayu. Progress is stored in the current browser. The layout draws inspiration from the Rust Book. The bundled Open Sans subsets have an [Apache 2.0 license](assets/fonts/LICENSE.txt).

## Rebuild

Use Python 3.10+, Pandoc 3 and Node.js 20+. Review changes first. Both building and checking execute lesson Python locally, so use only trusted sources. No CI workflow runs contributed code.

```sh
python3 build.py
python3 check.py
python3 -m http.server --directory docs 8000
```

Open [localhost](http://localhost:8000/). GitHub Pages serves `main` → `/docs`. Commit the sources and rebuilt site together. Keep `docs/.nojekyll`. [Deployment history](https://github.com/matanbroner/wireless-engineering/deployments).

## Edit

- `course.json` holds part, title, description and optional original delivery date. Keep chapter numbers stable for saved progress and deep links.
- Edit `preface.md` for the landing page, `reference.md` for the appendix and `references.json` for cited editions. `build.py` renders navigation, HTML and search data.
- Chapters 1–5 use `@lab N` with hand-written `labs/NN-N.html` figures. Chapter 1 lives at `day-01.html`. Its original section and experiment fragments on the landing page redirect automatically.
- Chapters 6–40 use `@sweep` in Markdown. See `lessons/06.md`. Each directive specifies two axis labels, their min/max/step/reset settings, and a result label. Follow it with a Python block defining `measure(x, y)` and the reset values, then `@result` and the interpretation. `sweeps.py` evaluates the grid and embeds the data. `assets/sweeps.js` plots the selected slice and synchronizes the displayed Python. The final experiment also stores a byte ledger.
- `@quiz` and `@end` wrap one question and worked answer per line separated by a vertical bar. `@check` creates a personal checklist item. `@refs` lists zero-based source indices.
- Use `@figure key Caption text` on a separate line in Markdown. Define a drawing in `figures.py` with a title, SVG primitives, height and alternative text. The generator numbers the drawing, adds a stable fragment and includes the same SVG in the list of figures. Colors follow the selected reading theme.
- The optional `geometry` drawings in `assets/sweeps.js` take the lab’s current x and y in the original Python order, plus its computed result. The grid remains the source of all numerical readouts.
- Shared presentation and navigation are in `assets/book.css` and `assets/book.js`. Regenerate after every change.
