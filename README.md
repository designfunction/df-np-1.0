# NP prototypes

Single-file HTML prototypes built with shadcn/ui (via [Basecoat](https://basecoatui.com)), Tailwind, Alpine.js and a tweakcn theme. Each one opens with a double-click and publishes to GitHub Pages.

**Gallery:** https://designfunction.github.io/df-np-1.0/

> Everything here is public. Use "NP" for the company and sample data only.

## Start a prototype in the interview: five steps

1. **Open Claude Code in this folder** and say what you're making, e.g.
   `/new-prototype portfolio-screener`
   Claude copies the template, starts a brief in `briefs/portfolio-screener/` and adds it to the gallery.

2. **Give it the wireframe and brief.** Paste or drop the screenshot into the chat with a few lines on the problem, the user and the key screen. Claude saves them to the brief and does a first pass: layout and real content, no interactions.

3. **Add the data** (if there is any):
   `/add-data data/companies.csv portfolio-screener`
   Claude pastes the CSV into the page unchanged, lists the columns and suggests which ones drive the KPIs, table, filter and chart. Say "go" to apply the mapping.

4. **Iterate one change at a time.** Open `prototypes/portfolio-screener/index.html` in the browser (double-click) and refresh after each change. Ask for states too: empty, loading, error, success.

5. **Publish:** `/publish`
   Claude commits on a branch, opens a pull request, merges it and gives you the live link:
   `https://designfunction.github.io/df-np-1.0/prototypes/portfolio-screener/`

## Good to know
- **Theme:** paste a new tweakcn export (Tailwind v4) into `theme/tweakcn.css` and run `/apply-theme`. See `docs/brand.md`.
- **Components:** `docs/components.md`, plus the component gallery at the bottom of `template.html`.
- **No internet for the CDN?** Ask Claude to switch the prototype to `vendor`. See `docs/publishing.md`.
- **Finished?** Ask Claude to remove the component gallery from the prototype.
