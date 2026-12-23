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

## Hosting: Cloudflare

The site runs on Cloudflare Workers static assets, set up in `wrangler.jsonc`. Headers and redirects are in `public/_headers` and `public/_redirects`, written by the build.

```sh
npx wrangler@4 dev      # preview the way Cloudflare serves it
npx wrangler@4 deploy   # publish; ask Jacob first
```

GitHub is a backup only. Pushing does not publish anything on Cloudflare.

## Contact form

The form uses Web3Forms, which emails each message to the address the key was made for.

1. Ricky makes a free key at web3forms.com with the business Gmail address.
2. Put the key in `FORM_KEY` in `tools/build.py` and build.
3. After deploying, send a test message and check that it arrives.

Until there is a key, the contact page shows email and call buttons instead of the form.
