#!/usr/bin/env python3
"""Apply the silo link fixes to the JegoDigital site source folder.

  python3 apply.py SITE_FOLDER            check only, changes nothing
  python3 apply.py SITE_FOLDER --write    apply (originals are copied to --backup first)

SITE_FOLDER is the folder Firebase Hosting serves (the one with sitemap.xml in it).
If any edit does not match exactly once, no file is written. If a write fails
part-way, the originals are put back.
Safe to run twice: edits already in place are skipped. This script never deploys.
"""
import argparse, datetime, json, os, pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = 'https://jegodigital.com'

def source(root, page):
    rel = page.strip('/')
    return [root / c for c in (f'{rel}.html', f'{rel}/index.html') if (root / c).is_file()]

def sitemap(text, pages, day):
    """Add /omnipresencia and refresh <lastmod> on the pages this change touches."""
    nl = '\r\n' if '\r\n' in text else '\n'
    if f'<loc>{SITE}/omnipresencia</loc>' not in text:
        entry = (f'  <url>\n    <loc>{SITE}/omnipresencia</loc>\n    <lastmod>{day}</lastmod>\n'
                 '    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n  </url>\n')
        i = text.rindex('</urlset>')
        text = text[:i] + entry.replace('\n', nl) + text[i:]
    for p in pages:
        text = re.sub(rf'(<loc>{re.escape(SITE + p)}</loc>\s*<lastmod>)[^<]*', rf'\g<1>{day}', text)
    return text

def write_all(new, old, files):
    tmp = {f: f.with_name(f.name + '.silo-tmp') for f in files}
    done = []
    try:
        for f, t in tmp.items():
            with open(t, 'w', encoding='utf-8', newline='') as h: h.write(new[f])
            shutil.copymode(f, t)
        for f, t in tmp.items():
            os.replace(t, f); done.append(f)
    except BaseException:
        for f in done:
            with open(f, 'w', encoding='utf-8', newline='') as h: h.write(old[f])
        raise
    finally:
        for t in tmp.values(): t.unlink(missing_ok=True)

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('root', type=pathlib.Path)
    a.add_argument('--write', action='store_true')
    a.add_argument('--backup', type=pathlib.Path, help='where originals go (default: next to SITE_FOLDER)')
    a.add_argument('--date', type=lambda s: datetime.date.fromisoformat(s).isoformat(), default=datetime.date.today().isoformat(), help='lastmod for the sitemap')
    o = a.parse_args()
    root = o.root.resolve()
    new, old, bad, done, todo = {}, {}, [], 0, 0
    changed_pages = []
    for e in json.loads((HERE / 'edits.json').read_text('utf-8')):
        found = source(root, e['page'])
        if len(found) != 1:
            bad.append(f"{e['page']}: {len(found)} source files found, expected 1"); continue
        f = found[0]
        if f not in new:
            with open(f, encoding='utf-8', newline='') as h: new[f] = old[f] = h.read()
        nl = '\r\n' if '\r\n' in old[f] else '\n'
        find, rep = (e[k].replace('\n', nl) for k in ('find', 'replace'))
        if rep in new[f]:
            done += 1; continue
        n = new[f].count(find)
        if n != 1:
            bad.append(f"{e['page']}: \"{e['why']}\" matched {n} times, expected 1"); continue
        added = set(re.findall(r'href="([^"]+)"', rep)) - set(re.findall(r'href="([^"]+)"', find))
        if find in rep and any(f'href="{h}"' in new[f] for h in added):
            bad.append(f"{e['page']}: \"{e['why']}\" looks partly in place already, check by hand"); continue
        new[f] = new[f].replace(find, rep); todo += 1
        if e['page'] not in changed_pages: changed_pages.append(e['page'])
    sm = root / 'sitemap.xml'
    if not sm.is_file():
        bad.append('sitemap.xml: not found')
    else:
        with open(sm, encoding='utf-8', newline='') as h: old[sm] = h.read()
        new[sm] = sitemap(old[sm], changed_pages, o.date)
    files = [f for f in new if new[f] != old[f]]
    print(f'{todo} edits ready, {done} already in place, {len(bad)} problems, {len(files)} files to change')
    for f in files: print('  ', f.relative_to(root))
    if bad:
        print('\nNothing written. Fix these first:'); [print('  -', b) for b in bad]; return 1
    if not o.write:
        print('\nCheck only. Nothing written.'); return 0
    if files:
        b = o.backup or root.parent / f'backup-silo-links-{datetime.datetime.now():%Y%m%d-%H%M%S}'
        if root == b.resolve() or root in b.resolve().parents:
            print('\nNothing written. The backup folder cannot be inside the site folder.'); return 1
        if b.exists() and any(b.iterdir()):
            print(f'\nNothing written. Backup folder is not empty: {b}'); return 1
        for f in files:
            t = b / f.relative_to(root); t.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, t)
        write_all(new, old, files)
        print(f'\nWritten. Originals are in {b}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
