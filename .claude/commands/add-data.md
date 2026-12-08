---
description: Paste a CSV verbatim into a prototype and suggest how columns map to the UI
argument-hint: <csv-path> <prototype-name>
---
Arguments: `$ARGUMENTS` (CSV path, then prototype name).

1. If the CSV isn't in `data/` yet, copy it there unchanged (keep the file name). Make sure it holds nothing confidential, as the repo is public.
2. Run: `python3 scripts/proto.py add-data <csv-path> <prototype-name>`
   It inserts the CSV verbatim into `<script type="text/csv" id="data">` and prints each column's type, blanks and sample values.
3. Report the columns in a short table, then suggest a mapping to the UI: `idKey`, `titleKey`, table `columns`, `filterBy`, `badgeColumns`, the chart grouping, and three or four KPIs with how each is worked out.
4. Don't change `CONFIG` until I agree, unless I've asked you to go ahead. Then edit only the `CONFIG` object, keeping every number derived from the rows.
