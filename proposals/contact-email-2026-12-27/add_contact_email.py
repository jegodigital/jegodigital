#!/usr/bin/env python3
"""Add the public contact email to the JegoDigital site pages.

Usage: python3 add_contact_email.py SITE_DIR [--write]
Without --write nothing is changed; it only reports. Safe to run twice.

Per page: a contact band above the footer (EN or ES from <html lang>), an email
link in the mobile menu where the shared menu exists, and the old public Gmail
address replaced. info@ on /privacy and /terms is left alone.
"""
import pathlib
import re
import sys

EMAIL = "info@jegodigital.com"  # contact@ was not delivering on 2026-12-28; switch once a test arrives
OLD_GMAIL = "jegoalexdigital@gmail.com"
MARK = "jd-contact-email:v1"
TEXT = {
    "en": ("Want to work with us?", "Email us and tell us about your real estate business.",
           "Work%20with%20JegoDigital", "Email us"),
    "es": ("¿Quieres trabajar con nosotros?", "Escríbenos y cuéntanos de tu negocio inmobiliario.",
           "Quiero%20trabajar%20con%20JegoDigital", "Escríbenos"),
}


def both(i, suffix=""):
    """data-en/data-es pair read by the language toggle on /showcase."""
    return f'data-en="{TEXT["en"][i]}{suffix}" data-es="{TEXT["es"][i]}{suffix}"'


def band(lang):
    title, line, subject, _ = TEXT[lang]
    return f"""<!-- {MARK} -->
<section id="contact-email" lang="{lang}" aria-label="{title}" style="position:relative;z-index:2;clear:both;box-sizing:border-box;width:100%;margin:0;padding:44px 20px;background:#0b0d12;border-top:1px solid rgba(197,160,89,.35);text-align:center;font-family:Inter,system-ui,-apple-system,sans-serif">
  <p {both(0)} style="margin:0 0 6px;color:#fff;font-size:24px;line-height:1.25;font-weight:700">{title}</p>
  <p {both(1)} style="margin:0 0 18px;color:#cbd5e1;font-size:16px;line-height:1.5">{line}</p>
  <a href="mailto:{EMAIL}?subject={subject}" style="display:inline-block;box-sizing:border-box;max-width:100%;padding:14px 22px;border:1px solid #C5A059;border-radius:999px;color:#E3C27A;font-size:17px;line-height:1.3;font-weight:600;text-decoration:none">{EMAIL}</a>
</section>
<!-- /{MARK} -->
"""


def patch(html):
    if MARK in html:
        return html
    m = re.search(r'<html[^>]*\blang="([a-zA-Z]+)', html)
    lang = "en" if m and m[1].lower() == "en" else "es"
    html = html.replace(OLD_GMAIL, EMAIL)
    # Last real footer; pages without one get the band before </body>.
    spots = list(re.finditer(r"<footer\b", html)) or list(re.finditer(r"</body>", html))
    if not spots:
        raise ValueError("no <footer> or </body>")
    at = spots[-1].start()
    block = band(lang)
    if "scroll-world.js" in html:
        # That script leaves an invisible fixed layer (z-index 20) that swallows taps.
        block = block.replace("z-index:2;", "z-index:21;")
    html = html[:at] + block + html[at:]
    _, _, subject, label = TEXT[lang]
    link = (f'<a href="mailto:{EMAIL}?subject={subject}" class="jgo-drawer-link" '
            f'{both(3, ": " + EMAIL)}>'
            f"{label}: {EMAIL}</a>\n            ")
    # First link inside the menu panel, so a logo/close row stays on top.
    return re.sub(r'(<div class="jgo-drawer-panel">.*?)(?=<a\b[^>]*class="jgo-drawer-link)',
                  lambda x: x[1] + link, html, count=1, flags=re.S)


def find(root, path):
    path = path.strip("/")
    for c in ([f"{path}.html", f"{path}/index.html"] if path else ["index.html"]):
        if (root / c).is_file():
            return root / c
    return None


def main():
    root, write = pathlib.Path(sys.argv[1]), "--write" in sys.argv
    changed = same = 0
    problems = []
    for path in (pathlib.Path(__file__).parent / "pages.txt").read_text().split():
        f = find(root, path)
        if not f:
            problems.append(f"missing: {path}")
            continue
        with f.open(encoding="utf-8", newline="") as fh:
            old = fh.read()
        try:
            new = patch(old)
        except ValueError as e:
            problems.append(f"{e}: {path}")
            continue
        if new == old:
            same += 1
            continue
        changed += 1
        if write:
            with f.open("w", encoding="utf-8", newline="") as fh:
                fh.write(new)
    print(f"{'changed' if write else 'would change'}: {changed}, already done: {same}, problems: {len(problems)}")
    print("\n".join(problems))
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
