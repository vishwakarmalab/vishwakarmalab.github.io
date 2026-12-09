#!/usr/bin/env python3
"""Build a side-by-side colour-palette comparison from the real pages.

    python3 _tools/make_palette_preview.py

Then open  _preview/palettes.html  in a browser.

How it works: copies of the real pages are written to _preview/ (with asset paths adjusted), and a small
script (_preview/palettes.js) swaps the site's CSS colour variables for the chosen palette. Nothing in the
real site is touched, and the _preview folder is not published (folders starting with "_" are skipped).
To try another palette, add an entry to PALETTES below and run the script again.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_preview"

# Real pages to copy (name -> file).
PAGES = ["index.html", "team.html", "research.html", "memories.html", "Publications.html", "cs.html"]

# What the comparison page offers: (label, file + optional #anchor)
VIEWS = [
    ("Home: hero", "index.html"),
    ("Home: about and collaborators", "index.html|about"),
    ("Home: contact and footer", "index.html|contact"),
    ("Members", "team.html"),
    ("Research", "research.html"),
    ("Join Us", "memories.html"),
    ("Publications", "Publications.html"),
    ("Profile page", "cs.html"),
    ("Footer", "team.html|footer"),
]

# id -> (title, description, {css variable: value}).  An empty dict means "the site as it is now".
PALETTES = {
    "current": ("Navy and gold (current)", "What the site uses today.", {}),
    "ocean": ("Ocean blue and sand", "Friendly and trustworthy: a lighter, approachable blue with a warm sand accent.", {
        "navy-900": "#07263b", "navy-800": "#0b3c5d", "navy-700": "#1b5a86", "navy-600": "#2a74a6",
        "navy-300": "#9ab9d0", "navy-200": "#c9dbe8", "navy-100": "#e1ebf3", "navy-50": "#f4f8fb",
        "gold-500": "#f2a65a", "gold-400": "#f6bd82", "gold-300": "#fadcb8", "gold-700": "#a65d12",
        "ink": "#0b3c5d", "text": "#2f3e4c", "text-2": "#566677", "muted": "#7d8b99",
        "line": "#e1ebf3", "line-2": "#cfdde9"}),
    "teal": ("Deep teal and coral", "Fresh and scientific, with a warm coral accent. Echoes the cyan in the hero image.", {
        "navy-900": "#082a2b", "navy-800": "#0f3d3e", "navy-700": "#1b5b5c", "navy-600": "#2a7a7b",
        "navy-300": "#94b8b8", "navy-200": "#c4dcdb", "navy-100": "#e0eeed", "navy-50": "#eef6f5",
        "gold-500": "#e76f51", "gold-400": "#ee917a", "gold-300": "#f5c1b3", "gold-700": "#b3432a",
        "ink": "#0f3d3e", "text": "#2c3f40", "text-2": "#566a6a", "muted": "#7c8e8e",
        "line": "#e0eeed", "line-2": "#cfe2e1"}),
    "forest": ("Forest green and copper", "Calm, natural and grounded. Suits tissue biology and the green research photo.", {
        "navy-900": "#12261c", "navy-800": "#1f3a2e", "navy-700": "#2f5d46", "navy-600": "#417a5d",
        "navy-300": "#9fbbab", "navy-200": "#cbddd2", "navy-100": "#e3eee7", "navy-50": "#f1f5f0",
        "gold-500": "#b87333", "gold-400": "#cf955e", "gold-300": "#e5c4a1", "gold-700": "#8a5120",
        "ink": "#1f3a2e", "text": "#2f3d35", "text-2": "#5b6a61", "muted": "#809087",
        "line": "#e3eee7", "line-2": "#d2e1d8"}),
}
# The five colours shown as swatches in each panel header (current palette is read from the stylesheet).
SWATCH_KEYS = ["navy-900", "navy-800", "navy-700", "gold-500", "navy-50"]


def current_values():
    css = (ROOT / "assets" / "css" / "style.css").read_text(encoding="utf-8")
    root = re.search(r":root\s*\{(.*?)\n\}", css, re.S).group(1)
    return dict(re.findall(r"--([a-z0-9-]+):\s*(#[0-9a-fA-F]{6})", root))


PALETTES_JS = """/* Applies a palette to a preview page: reads ?p=<id> and overrides the site's colour variables. */
(function () {
  var PALETTES = %s;
  var id = new URLSearchParams(location.search).get('p');
  if (PALETTES[id]) {
    var css = ':root{' + Object.keys(PALETTES[id]).map(function (k) { return '--' + k + ':' + PALETTES[id][k]; }).join(';') + '}';
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  }
  /* ?show=about|contact|footer: hide what sits above that part so every panel shows exactly the same thing */
  var show = new URLSearchParams(location.search).get('show');
  var HIDE = {
    about: '#hero',
    contact: '#hero,#about,.collab-side',
    footer: '#main'
  };
  if (HIDE[show]) {
    var st2 = document.createElement('style');
    st2.textContent = HIDE[show] + '{display:none!important} body{padding-top:100px}' +
      /* the home menu is white for the dark hero; with the hero hidden, show it dark on a white bar */
      '#header{background:#fff!important}' +
      '#header .logo h1 a,#header .navbar>ul>li>a:not(.getstarted){color:var(--ink)!important}' +
      '#header .navbar>ul>li>a.active{color:var(--gold-700)!important}';
    document.head.appendChild(st2);
  }
  /* jump straight to a section instead of scrolling smoothly (cleaner in a small preview) */
  var nativeScrollTo = window.scrollTo.bind(window);
  window.scrollTo = function (a, b) {
    if (a && typeof a === 'object') { a = Object.assign({}, a, { behavior: 'auto' }); return nativeScrollTo(a); }
    return nativeScrollTo(a, b);
  };
  /* keep the preview in place: links and buttons do not navigate */
  document.addEventListener('click', function (e) { if (e.target.closest('a')) e.preventDefault(); }, true);
})();
"""


def make_copy(name):
    t = (ROOT / name).read_bytes().decode("utf-8").replace("\r\n", "\n")
    t = re.sub(r'\b(href|src)="assets', r'\1="../assets', t)          # assets now live one folder up
    t = re.sub(r' data-aos(-delay)?="[^"]*"', "", t)                   # no scroll-reveal in the preview
    t = t.replace("</head>", '  <script src="palettes.js"></script>\n</head>', 1)
    (OUT / name).write_text(t, encoding="utf-8", newline="\n")


def compare_page(cur):
    panels = []
    for pid, (title, desc, vals) in PALETTES.items():
        v = vals or cur
        sw = "".join('<i title="%s %s" style="background:%s"></i>' % (k, v[k], v[k]) for k in SWATCH_KEYS)
        panels.append(
            '<section class="panel" data-id="%s"><header><div><h2>%s</h2><p>%s</p></div>'
            '<div class="sw">%s</div></header>'
            '<div class="frame"><iframe loading="eager" title="%s"></iframe></div>'
            '<a class="open" target="_blank">Open this page full size</a></section>'
            % (pid, html.escape(title), html.escape(desc), sw, html.escape(title)))
    options = "".join('<option value="%s">%s</option>' % (html.escape(f), html.escape(l)) for l, f in VIEWS)
    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Palette comparison</title>
<style>
  *{box-sizing:border-box} body{margin:0;font-family:"Nunito Sans","Segoe UI",Arial,sans-serif;background:#eceff4;color:#1c2330}
  .bar{position:sticky;top:0;z-index:10;background:#14213d;color:#fff;padding:14px 22px;display:flex;flex-wrap:wrap;gap:14px 28px;align-items:center}
  .bar h1{margin:0;font-size:19px;font-family:Georgia,serif}
  .bar label{font-size:14px;display:flex;gap:8px;align-items:center}
  .bar select{font:inherit;padding:6px 10px;border-radius:6px;border:0;min-width:240px}
  .bar span{font-size:13px;color:#c6cfe4}
  .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(640px,1fr));gap:22px;padding:22px}
  .panel{background:#fff;border-radius:12px;box-shadow:0 2px 14px rgba(20,33,61,.15);overflow:hidden;display:flex;flex-direction:column}
  .panel header{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 16px;border-bottom:1px solid #e3e8f3}
  .panel h2{margin:0;font-size:17px} .panel p{margin:3px 0 0;font-size:13px;color:#5f687d}
  .sw{display:flex;flex:0 0 auto} .sw i{width:26px;height:26px;margin-left:-6px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px #d5dcec}
  .frame{position:relative;width:100%;overflow:hidden;background:#fff}
  .frame iframe{position:absolute;top:0;left:0;width:1400px;height:900px;border:0;transform-origin:0 0}
  .open{display:block;text-align:center;padding:9px;font-size:13px;color:#1c2d57;text-decoration:none;border-top:1px solid #e3e8f3}
  .open:hover{background:#f1f4fa}
</style></head><body>
<div class="bar"><h1>Palette comparison</h1>
  <label>Page to compare <select id="view">@@OPTIONS@@</select></label>
  <span>Each panel is your real page with only the colours swapped. Scroll inside a panel to see more.</span></div>
<main class="grid">@@PANELS@@</main>
<script>
  var VIEW = document.getElementById('view');
  var panels = [].slice.call(document.querySelectorAll('.panel'));
  function layout() {
    panels.forEach(function (p) {
      var f = p.querySelector('.frame'), w = f.clientWidth, s = w / 1400;
      f.style.height = Math.round(900 * s) + 'px';
      p.querySelector('iframe').style.transform = 'scale(' + s + ')';
    });
  }
  function load() {
    var parts = VIEW.value.split('|'), file = parts[0], show = parts[1] ? '&show=' + parts[1] : '';
    panels.forEach(function (p) {
      var url = file + '?p=' + p.dataset.id + show;
      p.querySelector('iframe').src = url;
      p.querySelector('.open').href = url;
    });
  }
  var pre = location.search.match(/[?&]v=(\\d+)/);   // optional: palettes.html?v=3 opens the 4th view
  VIEW.selectedIndex = pre ? +pre[1] : 3;
  VIEW.addEventListener('change', load);
  window.addEventListener('resize', layout);
  layout(); load();
</script></body></html>
""".replace("@@OPTIONS@@", options).replace("@@PANELS@@", "".join(panels))


def main():
    OUT.mkdir(exist_ok=True)
    cur = current_values()
    for name in PAGES:
        make_copy(name)
    js = PALETTES_JS % json.dumps({k: v[2] for k, v in PALETTES.items() if v[2]}, indent=2)
    (OUT / "palettes.js").write_text(js, encoding="utf-8", newline="\n")
    (OUT / "palettes.html").write_text(compare_page(cur), encoding="utf-8", newline="\n")
    print("wrote _preview/: %d page copies, palettes.js, palettes.html" % len(PAGES))
    print("open:", OUT / "palettes.html")


if __name__ == "__main__":
    main()
