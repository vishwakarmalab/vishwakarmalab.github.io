# TEAM Lab – Tissue Engineering and Mechanics Lab

#### This is a repo for the lab website.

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

## Images

Keep photos under about 1600 px on the long side (team photos about 900 px) and as JPEG. Large originals slow the site down a lot.
