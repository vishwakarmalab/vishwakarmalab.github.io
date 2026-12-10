# TEAM Lab – Tissue Engineering and Mechanics Lab

Website of the TEAM Lab (Department of Bioengineering, Indian Institute of Science), published with GitHub Pages at **vishwakarmalab.com**.

It is a plain HTML, CSS and JavaScript site built on the Bootstrap "Bethany" template. There is no build step: the files in this folder are exactly what gets published.

## Pages

| File | What it is |
|---|---|
| `index.html` | Home: hero, About, Collaborators and Funding, Contact |
| `team.html` | Members (the team grid) |
| `alumni.html` | Alumni: a map and one table, grouped Research Associate, M.S., M.Tech, Interns |
| `research.html` | Ongoing research: four projects, each with text and a figure |
| `memories.html` | Join Us: positions and the photo slideshow |
| `Publications.html` | Publications list |
| `Timeline.html` | Lab timeline |
| `PositionsAvailable.html` | Open positions |
| `404.html` | "Page not found" |
| `ad.html`, `bs.html`, `cs.html`, `gb.html`, `hk.html`, `ln.html`, `mv.html`, `sm.html`, `tt.html` | One page per member (initials in the name: Amrapali Datta, Bhargavi, Chandan Shringi, Gokul, Hrishikesh Kumbar, Lakshmi NG, Medhavi Vishwakarma, Sindhu M, Tanishq Tejaswi) |

Old or unused pages, kept for reference and not linked from the menu: `index_v1_live.html`, `inner-page - Copy.html`, `medhavi-portfolio.html`, `portfolio-details.html`, `collaborators.html`, `trash.html`.

Other folders: `assets/css/style.css` (all the site's own styling), `assets/js/main.js` (template script), `assets/img/` (pictures), `assets/vendor/` (Bootstrap and other libraries), `forms/` (template contact form, which does not run on GitHub Pages).

## Editing the shared header and footer

The top bar/menu and the footer are the same on every page. They live in one place:

- `_includes/header.html` – top bar and menu
- `_includes/footer.html` – footer (lab name, contact, links, "Update: ..." date)

After changing either file, run this from the site folder to copy it into every page:

```
python3 _tools/sync_layout.py            # update all pages
python3 _tools/sync_layout.py --check    # just list pages that are out of date
```

The pages stay plain HTML, so GitHub Pages needs no build step. Folders starting with `_` are not published.

To add a new page to the shared layout, add its file name to `PAGES` (and, if it should highlight a menu item, to `ACTIVE`) in `_tools/sync_layout.py`.

**Always run the sync after changing `assets/css/style.css` too.** The script stamps every page's stylesheet link with a fingerprint of the file (`style.css?v=abc123`). That makes browsers and CDNs fetch the new CSS instead of serving an old cached copy. Then commit the changed pages along with the stylesheet.

## Colours and fonts

Both are defined once, as named values at the top of `assets/css/style.css`, and used everywhere else. Change a value there to recolour or restyle the whole site.

- **Palette: deep navy and gold.** `--navy-900` to `--navy-50` (headings, header, footer, buttons), `--gold-500` / `--gold-400` / `--gold-300` / `--gold-700` (accents, active states, links), plus `--ink`, `--text`, `--text-2`, `--muted`, `--line`.
- **Fonts: Lora for headings, Nunito Sans for text.** `--font-heading` and `--font-body`. They load from Google Fonts through the `<link>` in each page's `<head>`, so if you change a font, update that link on every page too.

## Images

- Keep photos under about **1600 px** on the long side (team photos about **900 px**) and save them as JPEG. Large originals slow the site down a lot.
- Research figures show about **534 px wide** on a desktop screen, so export them about **1070 px wide** to stay sharp on high-resolution screens. The height can be anything.
- Keep file names the same when you replace a picture, so existing links keep working.

## Common tasks

- **Update the "Update: ..." date:** edit `_includes/footer.html`, then run the sync.
- **Add or change a menu item:** edit `_includes/header.html`, then run the sync.
- **Add a publication:** add an entry at the top of the list in `Publications.html` and renumber if needed.
- **Add a team member:** add a card to `team.html` (copy an existing one, including its `pic-text` hover block), add a page by copying a member page such as `cs.html`, and add the new file to `PAGES` and `ACTIVE` in `_tools/sync_layout.py`.
- **Add an alumnus:** add a row to the right group in the table in `alumni.html`.
- **Add a project:** copy one `<section id="project-N">` block in `research.html`; the layout alternates text and picture sides automatically.

## Publishing

Commit and push to the branch GitHub Pages publishes from (see **Settings → Pages**). Changes appear after a minute or two. If a visitor still sees old colours or text, do a hard refresh (Cmd+Shift+R); the stylesheet fingerprint described above prevents most cache problems.

## Known placeholders

These still need real content:

- The hover text on every team photo on `team.html` is lorem ipsum.
- Most social icons on `team.html`, and the contributor circles on `research.html`, link to `404.html`.
- The contributor circles on `research.html` are the same four people on every project, and every "Read the research paper" button goes to `Publications.html`.
