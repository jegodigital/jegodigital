# Public email on every page (2026-12-28)

Owner request: an email that is easy to find across the site, including all product pages.
Owner decision 2026-12-28: use info@jegodigital.com for now. Tests to contact@ did not reach the owner's inbox.
Status: tested on copies of the live pages. NOT deployed.

## What changes
- "Want to work with us?" / "¿Quieres trabajar con nosotros?" band with the email above the footer, 129 pages.
- Email as the first item of the mobile menu on the 12 pages that use the shared menu.
- The old Gmail address (structured data and 2 visible footers) becomes info@.
- Legal text is unchanged. /privacidad and /terminos show contacto@, which has not been seen delivering either.
- /velamar (demo) and /kit/comprar (Stripe redirect) are untouched.

## Deploy
Work on the current live version of each page: some local source files (for example `website/es.html`) were noted
as older than live. Never deploy an older local file over live.

    python3 add_contact_email.py SITE_DIR          # report only
    python3 add_contact_email.py SITE_DIR --write  # apply; safe to run twice

Hosting only, after the owner's approval. Then check that each path in pages.txt returns 200 and contains
`mailto:info@jegodigital.com?subject`.

## Switching to contact@ later
Only after a message sent to contact@ alone arrives in the owner's inbox. Pages that already have the band are
skipped by the script, so replace `info@jegodigital.com` with `contact@jegodigital.com` in the pages listed in pages.txt.

## Tested 2026-12-28
Each page at 390 px and 1366 px: the link is visible, inside the screen and clickable. All structured data parses.
Language toggle checked on /showcase and /en/showcase.
On /social-media-demo the live page has an invisible layer that blocks taps near the bottom; the band sits above it.
