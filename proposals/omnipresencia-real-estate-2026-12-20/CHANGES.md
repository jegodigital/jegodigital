# /omnipresencia: real estate only (proposal, NOT deployed)

Date: 2026-12-20 · Status: **LIVE since 2026-12-21 04:34 GMT at https://jegodigital.com/seo-para-inmobiliarias** (deployed by another session, verified from the cloud 08:57 GMT: HTTP 200, H1 ok, 5 Calendly buttons carry UTMs, no page errors). The old /omnipresencia page is unchanged except its canonical, which now points to the new URL.

## Decision behind it
- Alex 2026-12-20: Omnipresencia is for **real estate only** (agencies, brokers, developers).
- Alex 2026-12-20: it is **not "just articles"**. It is full SEO (technical SEO, 30 articles/mo, 15 links/mo, weekly rank tracking), Google Maps every week, 30 posts + 30 reels/mo, ChatGPT/Gemini/Perplexity readiness and a website.
- Source of ideas: an agency-offers video (niche call-out, countable mechanism, risk reversal, one action = book a call).

## Files
- `omnipresencia.html`: the full edited page. It was built from the **live** HTML fetched 2026-12-20 (Last-Modified Sun, 20 Dec 2026 15:26:14 GMT, md5 prefix `cca00a77b3a3`).
- `changes.diff`: unified diff, live → edited.
- `preview-mobile.png`, `preview-desktop.png`: first screen of the edited page.

## What changed
1. **Hero.** Kicker «Omnipresencia · solo para inmobiliarias, brokers y desarrolladoras». H1 «Tu inmobiliaria en la primera página de Google para 20 búsquedas de tu zona en 90 días. O seguimos gratis.» Price line «$15,900 MXN/mes · instalación $0 · mínimo 3 meses · precio de lanzamiento hasta el 31 de enero» (switches to US$990 for visitors outside Mexico). One button: «Agenda 15 minutos con Alex» → Calendly. Bullets lead with full SEO, Maps, posts/reels, web + ChatGPT.
2. **Real estate wording everywhere.** All dentist, restaurant and «tu negocio» examples became real estate ones (rotating searches: inmobiliaria en Cancún, casas en Playa, departamentos en Tulum, inmobiliaria en Mérida, terrenos en Bacalar). Title, meta, OG and JSON-LD audience updated. The FAQ «¿Sirve aunque no sea inmobiliaria?» became «¿Sirve si soy broker independiente o desarrolladora?». New FAQ «¿Es solo escribir artículos?» answers no: full SEO.
3. **One action.** Every «Quiero Omnipresencia» WhatsApp button (hero, price box, final, floating) → Calendly. WhatsApp stays as a ghost button in the nav and inside the post-form success box. `setR()` no longer rewrites the price button to WhatsApp.
4. **Less repetition.** Removed «Google elige con 3 factores», the duplicate «Todo incluido» list and the 4-tile glance strip. The guarantee section moved up, right after the hero. Mobile went from 26.9 to about 22.7 screens.
5. **Honesty.** The share-image text no longer says «aparece primero». «#1 en tu zona» / «El primero en tu zona» → «Más visible en tu zona». Every animated card is tagged «Ejemplo», and the hero phone says «Ejemplo ilustrativo».
6. **Tracking.**
   - Calendly links carry the visitor's own UTMs (default `utm_source=jegodigital&utm_medium=web&utm_campaign=omnipresencia_inmobiliarias`). Visitors outside Mexico get `utm_content=intl`.
   - A Calendly click sends only `gtag calendly_click`, never a lead.
   - The form's `source` is no longer hard-coded `openai_ads_omnipresencia`. OpenAI-ad visitors (`utm_source=openai`, or a stored oppref with no other UTM) keep that label. Everyone else gets `omnipresencia_<utm_source>`, `omnipresencia_ref_<site>` (facebook, instagram, google, chatgpt… mapped by name, so `l.facebook.com` → `ref_facebook`) or `omnipresencia_direct`.

## Before deploying (deploy session on the Mac, per DEPLOY.md)
- [x] **Alex's word to deploy:** given 2026-12-21, for this page only (Firebase Hosting). It does not cover function changes, Calendly or ads.
- [ ] Diff the local source of `/omnipresencia` against the live HTML above. If the local file changed after 2026-12-20 15:26 GMT, re-apply these changes on top of it; don't overwrite it.
- [ ] Check that `submitAuditRequest` accepts the new `source` values (anything besides `openai_ads_omnipresencia`). Its code isn't in this repo.
- [ ] Check whether the ChatGPT-ads test (`omnipresencia_gpt_test`, OpenAI pixel on the page) targets non–real estate businesses. If it does, ship this as a new URL so the test isn't broken.
- [ ] Check in Search Console whether «paquetes de marketing digital» brings clicks to this page (it was dropped from the title and H1).
- [ ] After deploy: live HTTP 200, the 5 Calendly buttons carry UTMs, the form submits, no console errors.

## Alex's decisions still open (live accounts)
- Calendly shows the event as «Motor de Citas». Rename it (for example «Llamada de 15 min con Alex») or add an Omnipresencia event, and add 2 qualifying questions. Free-plan limits are unverified.
- Real proof section: an HTML comment `PROOF SLOT` marks the spot. Use real, re-verified client screenshots only, with the client's OK.

## Number this moves
Booked calls from `/omnipresencia` (Calendly `utm_campaign`), read 7 days after it goes live.

## Review trail
- A separate reviewer agent did 3 rounds: 6/10 → 8/10 → 9/10 ("ready for owner approval").
- I fixed its 4 round-3 items: mobile H1 rule order, «Ejemplo ilustrativo» back on the desktop first screen, the Maps chip no longer covering «Competidor B», and the guarantee line wording. They were checked in a render, not re-scored by the reviewer.
- Checks: all 6 inline scripts pass `node --check`, all 3 JSON-LD blocks parse, no page errors in Playwright (iPhone 13 + 1366px), and all 5 Calendly buttons carry the visitor's UTMs.
