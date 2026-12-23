# Lanier Stained Glass website

Static site for Lanier Stained Glass (Ricky Dorsey, Buford GA). Sources are in `src/` and `tools/`. The finished site is in `public/` and is committed, so the host needs no build step.

## Build

Needs Python 3 with Pillow, and Node.

```sh
pip install pillow
npm install
python tools/build.py
```

Preview:

```sh
python -m http.server 8093 --directory public
```

Never edit `public/` by hand. The next build overwrites it.

## Where things are

| To change | Edit |
| --- | --- |
| Phone, email, address, menu, footer | top of `tools/build.py` |
| Service pages | `tools/services.py` |
| Church page and guides (cost, covers, grants) | `tools/churches.py` |
| Town and state pages | `tools/locations.py` |
| Home, about, contact, gallery, Rock Springs | `src/pages/` |
| Colors | `tailwind.config.js` and the top of `src/css/input.css` |
| Photos | `src/assets/photos/` (JPG; the build makes the smaller sizes) |
| Files for the top of the site, such as search engine verification | `src/root/` |
| Web address | `SITE` in `tools/build.py` |

Phone and email also appear in the copy in `src/pages/` and the data files, so search for the old value when they change.

When you replace a photo, give it a new file name. Browsers keep the old one for up to 30 days.

## Copy rules

Facts only. No prices, turnaround times, warranties or past jobs that Ricky has not confirmed. The data files say where each fact came from. The grant dates in `tools/churches.py` go out of date every year.

## Hosting

`netlify.toml` publishes `public/`. The contact form uses Netlify Forms: turn on form detection in the Netlify dashboard, add an email notification, and send a test message after the first deploy. On any other host the form needs a different service.
