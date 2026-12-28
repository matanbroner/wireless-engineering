# Wireless Engineering

[Read the textbook](https://matanbroner.github.io/wireless-engineering/) · [Latest lesson](https://matanbroner.github.io/wireless-engineering/latest.html) · [Browse the labs](https://matanbroner.github.io/wireless-engineering/labs.html)

A mobile-first introduction to RF for systems software engineers working on LTE and 5G. Each chapter combines a link or scheduling question with adjustable experiments, equivalent Python, worked answers and a short verbal challenge. Lab controls run in the browser. Reading progress is optional and stored on the current device.

## Publish a lesson

1. Add the description and ISO publication date to the appropriate row in `course.json`. Two-field rows are shown as upcoming topics.
2. Add `lessons/NN.md`, using an existing chapter as a template. Put each `@lab N` on its own line with a blank line on either side. Follow it with a fenced Python example that runs with the standard library. Use `@quiz` and `@end` around one `Question|Answer` pair per line and `@check` for each learning objective.
3. Add `labs/NN-N.html` for each lab. Scope the CSS and JavaScript to its unique section ID. Include a title in an h3, labeled inputs, live results, a chart, presets and reset.
4. Run the build and checks below. Commit the source and rebuilt `docs/` together on `main`. GitHub Pages automatically publishes from `main` → `/docs` when you push the updated book. Check [deployments](https://github.com/matanbroner/wireless-engineering/deployments) for status.

## Local preview

Use Python 3.10+, Pandoc 3 and Node.js 20+. No server-side application, external fonts or analytics are required. The checker runs the Python examples, so only use it on trusted changes.

```sh
python3 build.py
python3 check.py
python3 -m http.server --directory docs 8000
```

Visit [localhost](http://localhost:8000/). The build generates the HTML, navigation, lab index and search data in `docs/`. Edit `assets/book.css` and `assets/book.js` for shared styling and behavior. Regenerate the pages after each change.

## Reading and themes

The layout takes its cues from the Rust Book. The menu opens the numbered contents. Use the brush to select Auto, Light, Rust, Coal, Navy or Ayu. Press S or / to search, Escape to close, and the left and right arrow keys to change chapters. When a slider has focus the arrows adjust it.

The custom Python generator renders the chapters and keeps stable links for individual labs. Open Sans is bundled locally under the [Apache 2.0 license](assets/fonts/LICENSE.txt). Keep the font files in both the source assets and generated site.
