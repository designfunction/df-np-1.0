# NP prototyping repo

Throwaway HTML prototypes for a live design case study. Speed and reliability beat code quality. Each prototype answers a design question; none of it is production code.

**This repo is public.** Call the company "NP". Never commit confidential material. UK English everywhere.

## Stack (pinned, same in every file)
- Basecoat 1.4.5 (shadcn/ui as HTML classes, Vega style): `basecoat.cdn.min.css` + `js/all.min.js` (+ `js/chart.min.js` for charts)
- Tailwind CSS 4.3.5 browser build, for utilities
- Alpine.js 3.17.6 for page state (filters, selection, steps, views). No other frameworks.
- PapaParse 5.7.1 for CSV, Chart.js 4.6.3 under Basecoat's chart helper
- Icons: inline Lucide SVG
- Theme: tweakcn export in `theme/tweakcn.css`, copied into every page between `<!-- THEME:START -->` and `<!-- THEME:END -->`
- Offline copies of every library in `vendor/` (see docs/publishing.md)

## Files
- `template.html` tested starting shell: sidebar layout, KPIs, chart, table with search/filter/sort, row sheet, dark mode, component gallery
- `index.html` gallery; the list is the JSON in `<script id="prototypes">`
- `prototypes/<name>/index.html` one self-contained file per prototype
- `briefs/<name>/brief.md` plus wireframe images
- `data/` CSVs; `scripts/proto.py` does the mechanical jobs (new, apply-theme, add-data, libs, strip-gallery)
- Docs: `docs/components.md` (which component for what), `docs/brand.md`, `docs/brief-template.md`, `docs/publishing.md`

## Commands
`/new-prototype <name>`, `/add-data <csv> <prototype>`, `/apply-theme`, `/publish`. Prefer them, or `python3 scripts/proto.py …`, over hand edits for those jobs.

## File rules
- One HTML file per prototype. It must work when double-clicked (file://) and on GitHub Pages.
- Never `fetch()` local files (blocked on file://). CSV goes verbatim inside `<script type="text/csv" id="data">`.
- Change the CSV-to-UI mapping in the `CONFIG` object only. Every number on screen comes from the data via `CONFIG.kpis` or Alpine getters. Never hard-code figures.
- Handle empty data, one row and blank cells (show "—", sort blanks last, average only real numbers).
- Don't edit inside the THEME markers; change `theme/tweakcn.css` and run `/apply-theme`.
- Keep `<meta name="robots" content="noindex, nofollow">` in every page.
- Remove the component gallery from finished prototypes (`python3 scripts/proto.py strip-gallery <name>`).

## Working rules
1. Start from the wireframe and brief (`briefs/<name>/`). First pass: layout and real content, no interactions. Then iterate one change at a time.
2. Use Basecoat components and theme tokens only. No hard-coded colours. No arbitrary values outside Tailwind's scale. Check `docs/components.md`, then https://basecoatui.com/llms.txt.
3. Insert CSV data verbatim. Never retype or summarise it.
4. Make small, targeted edits. Don't rewrite whole files.
5. Every prototype must keep working when double-clicked.
6. Accessibility basics: semantic HTML, labelled inputs, visible focus states, `aria-label` on icon buttons.
7. Plain, concrete UK English UI copy. No lorem ipsum.
8. After each change, say what changed in one line so it reads well on a shared screen.

## Git workflow
- Never commit straight to `main`. `/publish` uses a branch, a pull request and a merge.
- Before the first publish on a new machine, check `git --version`, `gh auth status` and that `origin` is `designfunction/df-np-1.0`.

## Live URLs
Gallery https://designfunction.github.io/df-np-1.0/ · prototype `https://designfunction.github.io/df-np-1.0/prototypes/<name>/`
