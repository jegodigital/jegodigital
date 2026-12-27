# Public contact email on every page (2026-12-27)

Owner request: contact@jegodigital.com easy to find across the site, including all product pages.
Status: tested on copies of the live pages. NOT deployed.

## What changes
- "Want to work with us?" / "¿Quieres trabajar con nosotros?" band with the email above the footer, 129 pages.
- Email as the first item of the mobile menu on the 12 pages that use the shared menu.
- The old Gmail address (22 pages' structured data, 2 visible footers) becomes contact@.
- Legal text is unchanged: /privacy and /terms keep info@ (works today); /privacidad and /terminos keep contacto@
  (no message to it was found in the owner's inbox either, so check it too).
- /velamar (demo) and /kit/comprar (Stripe redirect) are untouched.

## Before deploying
1. contact@jegodigital.com must receive mail. No message to it was found in the owner's inbox on 2026-12-27.
   Mail runs on Namecheap Private Email; info@ forwards to the owner's Gmail. Set up contact@ the same way,
   then send a test from an outside address and confirm it arrives.
2. Run on the current live version of the pages: some local source files (for example `website/es.html`)
   were noted as older than live. Do not deploy those over live.

## Run
    python3 add_contact_email.py SITE_DIR          # report only
    python3 add_contact_email.py SITE_DIR --write  # apply; safe to run twice

Then deploy Hosting only, after the owner's approval, and check that each path in pages.txt contains `mailto:contact@jegodigital.com`.

## Tested
Each page at 390 px and 1366 px: the link is visible, inside the screen and clickable. On /social-media-demo the live page has an invisible layer that blocks taps near the bottom; the band sits above it.
Language toggle checked on /showcase and /en/showcase.
