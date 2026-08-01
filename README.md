# 💗 Puslapis mano Marijai

A little handmade web page for Marija — two cozy games in Lithuanian, wrapped
in a soft pink interface, installable to a phone's home screen and fully working
offline.

**🔗 Live:** https://jaroslavsiroic.github.io/marija-website/

---

## What's inside

- **🔍 Paieška** — a hidden-object hunt through hand-drawn scenes (the wood, the
  coast, the village, the parlour). Find things and uncover little notes
  (*rašteliai*).
- **🫙 Stiklainis** — a merge game. Combine pieces up a ladder; each thing you
  reach unlocks a small hidden message (*smulkmenos*).
- The number of notes and trinkets is kept secret — the total is a surprise she
  discovers only by finding them all.

## Install it as an app

On a phone, open the live link and choose **Add to Home Screen** (Share menu on
iOS, browser menu on Android). It launches full-screen with a heart icon named
**Marijos puslapis** and keeps working with no connection.

---

## Run it locally

It's a static site — no build, no dependencies. A service worker is used, so it
needs `http://localhost` (opening the file directly won't register it):

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000/ in a browser.

## Deploy

Deployment is automatic. Every push to `main` triggers the
[GitHub Pages workflow](.github/workflows/deploy.yml), which publishes the repo
root as-is.

**One-time setup** (only needed once, in the GitHub repository):

> **Settings → Pages → Build and deployment → Source → GitHub Actions**

After that, just:

```bash
git add -A
git commit -m "Update site"
git push
```

The workflow deploys within a minute or two.

---

## Project structure

```
index.html            The entire app — markup, styles, games, artwork (one file)
manifest.webmanifest  PWA metadata (name, icons, theme, standalone display)
sw.js                 Service worker — offline caching of the app shell
assets/               Photos (sea_side_web.jpg is the one shown in the heart)
icons/                Heart app icons (PNG + SVG, incl. maskable & apple-touch)
scripts/make_icons.py Regenerates the heart icons (pure Python, no deps)
.github/workflows/    GitHub Pages deployment
```

## Notes

- **Changing the photo:** drop a new image in `assets/`, point `#heart-img`'s
  `src` at it in `index.html`, and add it to the precache list in `sw.js`.
- **After editing `index.html` or the icons:** bump `CACHE_VERSION` in
  [`sw.js`](sw.js) (e.g. `marija-v7` → `marija-v8`) so installed devices pick up
  the new version instead of the cached one.
- **Regenerating icons:** `python3 scripts/make_icons.py`.

## Credits

Artwork: [game-icons.net](https://game-icons.net) (Lorc, Delapouite and others,
CC BY 3.0) and [OpenMoji](https://openmoji.org) (CC BY-SA 4.0).

Made with love. 💗
