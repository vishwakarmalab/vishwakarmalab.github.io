#!/usr/bin/env python3
"""Keep the header and footer identical on every page.

The shared pieces live in:
    _includes/header.html   (the top bar and menu)
    _includes/footer.html   (the footer)

After editing either one, run from the site root:
    python3 _tools/sync_layout.py            # rewrite the pages
    python3 _tools/sync_layout.py --check    # only report pages that are out of date

It also stamps the stylesheet link with a fingerprint of style.css (style.css?v=abc123), so browsers
and CDNs always fetch the newest CSS after you change it.

The pages stay plain, complete HTML files, so GitHub Pages serves them as before
(no build step is needed there). Folders starting with "_" are not published.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Pages that get the shared header and footer.
PAGES = [
    "index.html", "team.html", "memories.html", "Publications.html", "Timeline.html",
    "alumni.html", "PositionsAvailable.html", "404.html", "research.html",
    "memberspage/akte-isha-s.html", "memberspage/avani.html", "memberspage/christopher-dennis-j.html", "memberspage/jijo-jose.html", "memberspage/mahema-cm.html", "memberspage/nischal.html", "memberspage/p-harshini.html", "memberspage/rashmi-ira.html", "memberspage/sreelakshmi.html", "memberspage/sreenjoy-saha.html", "memberspage/suthavarshini-s.html", "memberspage/varnit.html",
    "ad.html", "bs.html", "cs.html", "gb.html", "hk.html", "ln.html", "mv.html", "sm.html", "tt.html",
]

# Which menu item is highlighted on which page (see the {{...}} tokens in header.html).
ACTIVE = {
    "index.html": "home",
    "team.html": "team", "alumni.html": "team",
    "memberspage/akte-isha-s.html": "team", "memberspage/avani.html": "team", "memberspage/christopher-dennis-j.html": "team", "memberspage/jijo-jose.html": "team", "memberspage/mahema-cm.html": "team", "memberspage/nischal.html": "team", "memberspage/p-harshini.html": "team", "memberspage/rashmi-ira.html": "team", "memberspage/sreelakshmi.html": "team", "memberspage/sreenjoy-saha.html": "team", "memberspage/suthavarshini-s.html": "team", "memberspage/varnit.html": "team", 
    "ad.html": "team", "bs.html": "team", "cs.html": "team", "gb.html": "team",
    "hk.html": "team", "ln.html": "team", "mv.html": "team", "sm.html": "team", "tt.html": "team",
    "memories.html": "join", "PositionsAvailable.html": "join",
    "Publications.html": "pubs",
    "research.html": "research",
}
TOKENS = ["home", "about", "research", "team", "join", "pubs", "contact"]

HEADER_RE = re.compile(r'[ \t]*<!-- ======= Header[^\n]*-->\n[ \t]*<header id="header".*?</header><!-- End Header -->', re.S)
FOOTER_RE = re.compile(r'[ \t]*<!-- ======= Footer[^\n]*-->\n[ \t]*<footer id="footer">.*?</footer><!-- End Footer -->', re.S)


CSS_LINK_RE = re.compile(r'(assets/css/style\.css)(\?v=[0-9a-f]+)?(")')


def css_fingerprint():
    return hashlib.md5((ROOT / "assets" / "css" / "style.css").read_bytes()).hexdigest()[:8]


def read_include(name):
    return (ROOT / "_includes" / name).read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n")


def render_header(template, page):
    active = ACTIVE.get(page)
    out = template
    for tok in TOKENS:
        out = out.replace("{{%s}}" % tok, " active" if tok == active else "")
    return out


def sync(check_only):
    header_t, footer = read_include("header.html"), read_include("footer.html")
    fp = css_fingerprint()
    stale = []
    for page in PAGES:
        path = ROOT / page
        raw = path.read_bytes().decode("utf-8")
        crlf = "\r\n" in raw
        text = raw.replace("\r\n", "\n")
        header = render_header(header_t, page)
        new, n_h = HEADER_RE.subn(lambda m: header, text, count=1)
        new, n_f = FOOTER_RE.subn(lambda m: footer, new, count=1)
        new = CSS_LINK_RE.sub(lambda m: m.group(1) + "?v=" + fp + m.group(3), new, count=1)
        if n_h != 1 or n_f != 1:
            print("!! %s: header/footer block not found (header=%d, footer=%d)" % (page, n_h, n_f))
            stale.append(page)
            continue
        if new != text:
            stale.append(page)
            if not check_only:
                out = new.replace("\n", "\r\n") if crlf else new
                path.write_bytes(out.encode("utf-8"))
                print("updated  " + page)
    if check_only:
        print("out of date: " + (", ".join(stale) if stale else "none"))
        return 1 if stale else 0
    print("all %d pages in sync" % len(PAGES) if not stale else "done")
    return 0


if __name__ == "__main__":
    sys.exit(sync("--check" in sys.argv))
