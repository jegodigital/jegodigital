# Silo link fixes for jegodigital.com

Status: prepared and tested on copies of the live pages. **Nothing is live.** Going live needs Alex's OK.

## What changes

| Group | Change |
|---|---|
| `/omnipresencia` | Counts as its own page again (canonical), says SEO in the title, description and headline, links to its guide and two posts, listed in the sitemap. It and `/seo-para-inmobiliarias` now link to each other |
| WhatsApp | 4 posts link up to `/agente-whatsapp`; 5 posts that were missing are added to `/blog` |
| Google Maps | 2 posts, plus `/es`, link up to `/optimizacion-google-mi-negocio` |
| Leads | 4 posts link up to `/real-estate-leads`, which links down to its guide |
| Motor de Citas | Links down to its guide and two posts |
| Real estate SEO | 6 posts, plus `/es`, `/precios` and `/seo-cancun`, link to `/seo-para-inmobiliarias`. Its FAQ said Omnipresencia is only for real estate, which contradicted `/omnipresencia`; it now says this version is for real estate |
| CRM and video | 1 post links to `/crm-inmobiliario-mexico`; `/video-inmobiliario-cancun` links to `/property-videos` |

No price, offer or guarantee changes. No page is added, removed or redirected.

## Files

- `edits.json`: every page edit as exact old text and new text. The sitemap is not in it: `apply.py` adds `/omnipresencia` there and sets the last-changed date on the edited pages it lists.
- `apply.py`: applies them. It checks everything first and writes nothing if any edit does not match exactly once. It copies the originals to a backup folder before writing, and puts them back if a write fails. It never deploys.

## How a Claude session on the Mac applies it

1. Read `DEPLOY.md`. Be on an up-to-date `main`, and look for unrelated changed files.
2. Confirm the site has not changed since these edits were built. They match the live site whose `Last-Modified` was `Thu, 24 Dec 2026 21:08:30 GMT`. If it is newer, the check in step 3 decides.
3. Run the check on the folder Firebase Hosting serves, the one that contains `sitemap.xml`:

   ```bash
   python3 proposals/silo-link-fixes-2026-12-25/apply.py SITE_FOLDER
   ```

   Expected: `40 edits ready, 0 already in place, 0 problems, 28 files to change`. If a page is generated from a template, make the same edit in the template.
4. Run it again with `--write`, then review the diff.
5. After Alex's OK, deploy Hosting only, as `DEPLOY.md` says, to project `jegodigital-e02fb`.
6. Prove it live: `/omnipresencia` returns 200 with its own canonical and the new title, `sitemap.xml` lists it, and each new link opens a page that returns 200.

To undo: copy the backup folder over the site folder and deploy Hosting again.
