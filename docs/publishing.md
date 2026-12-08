# Publishing

**Everything committed to this repo is public**, including briefs, CSVs and images. Never commit confidential data, client names or anything from the interview that you haven't been told you can share. Use "NP" for the company name.

## How it works
- GitHub Pages serves the `main` branch from the repo root. `.nojekyll` makes Pages serve the files exactly as they are.
- Pages rebuilds a minute or two after anything merges into `main`.
- Search engines are asked to stay away: `robots.txt` disallows everything and every page has `<meta name="robots" content="noindex, nofollow">`. This hides pages from search. It doesn't make them private: anyone with the link can open them.

## URLs
- Gallery: https://designfunction.github.io/df-np-1.0/
- A prototype: `https://designfunction.github.io/df-np-1.0/prototypes/<name>/`
- Template: https://designfunction.github.io/df-np-1.0/template.html

## The workflow (`/publish`)
Claude does this for you:
1. Creates a branch `proto/<name>-<date>` if you're on `main`.
2. Commits the changes with a short message and pushes the branch.
3. Opens a pull request into `main`, then merges it (squash) once you say so.
4. Waits for the Pages build and reports the live URL.

If `gh` isn't signed in, Claude pushes the branch and gives you the "Compare & pull request" link to click on github.com.

## Offline fallback (no CDN)
Every library is also in `vendor/` at the same pinned version. If the CDN is blocked or slow (for example on interview Wi-Fi), ask Claude to "switch <name> to vendor", which runs:

```
python3 scripts/proto.py libs vendor prototypes/<name>/index.html
```

`libs cdn` switches back. Vendor paths are relative, so they work on file:// and on Pages. Google Fonts still need a connection; without it the page falls back to system fonts.
