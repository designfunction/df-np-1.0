---
description: Copy theme/tweakcn.css into the THEME block of every page
---
1. If I pasted theme CSS in the chat, write it to `theme/tweakcn.css` first, replacing the whole file, exactly as pasted.
2. Run: `python3 scripts/proto.py apply-theme`
   It rewrites everything between `<!-- THEME:START -->` and `<!-- THEME:END -->` in template.html, index.html and every prototype, and loads any Google Fonts the theme names (--font-sans, --font-serif, --font-mono).
3. Report which files changed, the fonts, and the new `--primary` and `--radius` values.
