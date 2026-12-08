---
description: Start a new prototype from template.html, with a brief and a gallery entry
argument-hint: <name> [title] [one-line description]
---
Create a new prototype called `$ARGUMENTS`.

1. Work out a kebab-case `name` (e.g. `portfolio-screener`), a short title and a one-line description from the arguments. If title or description are missing, write sensible ones from the name; don't ask.
2. Run: `python3 scripts/proto.py new <name> "<Title>" "<description>"`
   This copies template.html to `prototypes/<name>/index.html`, creates `briefs/<name>/brief.md` from `docs/brief-template.md`, and adds the prototype to the top of the list in `index.html`.
3. If I've given you a brief or wireframe in the chat, save the images into `briefs/<name>/` and fill in the brief from what I said. Leave unknown sections blank.
4. Tell me the file path to open, and suggest the next step (usually `/add-data`, or a first layout pass from the wireframe).
