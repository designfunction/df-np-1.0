#!/usr/bin/env python3
"""Helper for the prototyping repo. Standard library only (macOS python3 is enough).

  python3 scripts/proto.py new <name> "<Title>" "<One-line description>"
  python3 scripts/proto.py apply-theme [theme/tweakcn.css]
  python3 scripts/proto.py add-data <csv-path> <prototype-name | path/to/file.html>
  python3 scripts/proto.py libs cdn|vendor <file.html> [...]
  python3 scripts/proto.py strip-gallery <prototype-name>
"""
import csv, datetime, html, io, json, os, re, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDN = "https://cdn.jsdelivr.net/npm/"
GENERIC_FONTS = {"ui-sans-serif", "ui-serif", "ui-monospace", "system-ui", "sans-serif", "serif", "monospace",
                 "sfmono-regular", "menlo", "monaco", "consolas", "liberation mono", "courier new", "arial",
                 "helvetica", "helvetica neue", "georgia", "times new roman", "times", "-apple-system",
                 "blinkmacsystemfont", "segoe ui", "apple color emoji", "segoe ui emoji", "segoe ui symbol",
                 "noto color emoji", "cursive", "fantasy", "inherit"}


def p(*parts):
    return os.path.join(ROOT, *parts)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def html_files():
    files = [p("template.html"), p("index.html")]
    pdir = p("prototypes")
    if os.path.isdir(pdir):
        for name in sorted(os.listdir(pdir)):
            f = os.path.join(pdir, name, "index.html")
            if os.path.isfile(f):
                files.append(f)
    return [f for f in files if os.path.isfile(f)]


def resolve_proto(arg):
    if arg.endswith(".html"):
        return os.path.abspath(arg)
    return p("prototypes", arg, "index.html")


# ---------------------------------------------------------------- theme
def font_families(css):
    fams = []
    for var in ("font-sans", "font-serif", "font-mono"):
        m = re.search(r"--%s:\s*([^;]+);" % var, css)
        if not m:
            continue
        first = m.group(1).split(",")[0].strip().strip("'\"")
        if first and first.lower() not in GENERIC_FONTS and first not in fams:
            fams.append(first)
    return fams


def font_url_ok(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            return r.status == 200
    except Exception:
        return False


def fonts_link(fams):
    if not fams:
        return ""
    parts = []
    for fam in fams:
        name = urllib.parse.quote_plus(fam)
        weighted = "family=%s:wght@400;500;600;700" % name
        test = "https://fonts.googleapis.com/css2?%s&display=swap" % weighted
        # Some fonts lack a weight; Google then rejects the request, so fall back to the default weight.
        parts.append(weighted if font_url_ok(test) else "family=%s" % name)
    url = "https://fonts.googleapis.com/css2?%s&display=swap" % "&".join(parts)
    return (
        '  <link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '  <link rel="stylesheet" href="%s">\n' % html.escape(url, quote=True)
    )


THEME_RE = re.compile(r"(<!-- THEME:START[^>]*-->\n)(.*?)(\s*<!-- THEME:END -->)", re.S)


def apply_theme(theme_path=None):
    theme_path = theme_path or p("theme", "tweakcn.css")
    css = read(theme_path).strip()
    indented = "\n".join(("    " + l) if l.strip() else "" for l in css.splitlines())
    block = fonts_link(font_families(css)) + '  <style type="text/tailwindcss">\n' + indented + "\n  </style>"
    changed = []
    for f in html_files():
        text = read(f)
        if not THEME_RE.search(text):
            print("  skipped (no THEME markers): %s" % os.path.relpath(f, ROOT))
            continue
        new = THEME_RE.sub(lambda m: m.group(1) + block + m.group(3), text, count=1)
        if new != text:
            write(f, new)
        changed.append(os.path.relpath(f, ROOT))
    print("Theme applied to %d file(s):" % len(changed))
    for c in changed:
        print("  " + c)
    print("Fonts: %s" % (", ".join(font_families(css)) or "system fonts only"))


# ---------------------------------------------------------------- data
DATA_RE = re.compile(r'(<script type="text/csv" id="data">\n?)(.*?)(</script>)', re.S)


def add_data(csv_path, target):
    raw = read(csv_path)
    if "</script" in raw.lower():
        sys.exit("The CSV contains '</script', which would break the page. Remove it first.")
    f = resolve_proto(target)
    text = read(f)
    if not DATA_RE.search(text):
        sys.exit("No <script type=\"text/csv\" id=\"data\"> block in %s" % f)
    body = raw if raw.endswith("\n") else raw + "\n"
    write(f, DATA_RE.sub(lambda m: m.group(1) + body + m.group(3), text, count=1))
    # Report columns
    rows = list(csv.DictReader(io.StringIO(raw)))
    rows = [r for r in rows if any((v or "").strip() for v in r.values())]
    fields = next(csv.reader(io.StringIO(raw)), [])
    print("Inserted %s into %s (%d data rows)." % (csv_path, os.path.relpath(f, ROOT), len(rows)))
    print("\nColumns:")
    for col in fields:
        vals = [(r.get(col) or "").strip() for r in rows]
        filled = [v for v in vals if v]
        kind = guess_type(filled)
        uniq = sorted(set(filled))
        sample = ", ".join(uniq[:4]) if len(uniq) <= 8 else ", ".join(filled[:3])
        print("  - %s: %s, %d blank, %d distinct. e.g. %s" % (col, kind, len(vals) - len(filled), len(uniq), sample[:80]))
    print("\nFirst rows:")
    for r in rows[:3]:
        print("  " + json.dumps(r, ensure_ascii=False)[:200])


def guess_type(vals):
    if not vals:
        return "empty"
    def isnum(v):
        try:
            float(v.replace(",", ""))
            return True
        except ValueError:
            return False
    if all(isnum(v) for v in vals):
        return "number"
    if all(re.match(r"^\d{4}-\d{2}-\d{2}", v) or re.match(r"^\d{1,2}/\d{1,2}/\d{2,4}$", v) for v in vals):
        return "date"
    if len(set(vals)) <= max(8, len(vals) // 4):
        return "category"
    if max(len(v) for v in vals) > 60:
        return "long text"
    return "text"


# ---------------------------------------------------------------- new prototype
GALLERY_RE = re.compile(r'(<script type="application/json" id="prototypes">\n?)(.*?)(\n?</script>)', re.S)


def new(name, title, desc):
    if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
        sys.exit("Use a lowercase, hyphenated name, e.g. portfolio-screener")
    dest = p("prototypes", name, "index.html")
    if os.path.exists(dest):
        sys.exit("prototypes/%s already exists" % name)
    text = read(p("template.html"))
    text = re.sub(r"<title>.*?</title>", "<title>%s · NP</title>" % html.escape(title), text, count=1)
    write(dest, text)
    brief = p("briefs", name, "brief.md")
    if not os.path.exists(brief):
        b = read(p("docs", "brief-template.md"))
        b = re.sub(r"^# .*$", "# %s" % title, b, count=1, flags=re.M)
        write(brief, b)
    idx = p("index.html")
    itext = read(idx)
    m = GALLERY_RE.search(itext)
    items = json.loads(m.group(2) or "[]")
    items = [i for i in items if i.get("name") != name]
    items.insert(0, {"name": name, "title": title, "date": datetime.date.today().isoformat(), "description": desc})
    body = json.dumps(items, indent=2, ensure_ascii=False)
    write(idx, GALLERY_RE.sub(lambda m: m.group(1) + body + m.group(3), itext, count=1))
    print("Created prototypes/%s/index.html, briefs/%s/brief.md and added it to index.html" % (name, name))


# ---------------------------------------------------------------- libs switch
def libs(mode, files):
    for f in files:
        f = resolve_proto(f) if not os.path.isfile(f) else os.path.abspath(f)
        rel = os.path.relpath(p("vendor"), os.path.dirname(f)).replace(os.sep, "/") + "/"
        text = read(f)
        new = text.replace(CDN, rel) if mode == "vendor" else text.replace(rel, CDN)
        write(f, new)
        print("%s -> %s" % (os.path.relpath(f, ROOT), mode))


def strip_gallery(target):
    f = resolve_proto(target)
    text = read(f)
    new = re.sub(r"\s*<!-- GALLERY:START.*?<!-- GALLERY:END -->", "", text, flags=re.S)
    write(f, new)
    print("Removed component gallery from %s" % os.path.relpath(f, ROOT))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd = a[0]
    if cmd == "new" and len(a) >= 2:
        new(a[1], a[2] if len(a) > 2 else a[1].replace("-", " ").capitalize(), a[3] if len(a) > 3 else "")
    elif cmd == "apply-theme":
        apply_theme(a[1] if len(a) > 1 else None)
    elif cmd == "add-data" and len(a) == 3:
        add_data(a[1], a[2])
    elif cmd == "libs" and len(a) >= 3 and a[1] in ("cdn", "vendor"):
        libs(a[1], a[2:])
    elif cmd == "strip-gallery" and len(a) == 2:
        strip_gallery(a[1])
    else:
        sys.exit(__doc__)
