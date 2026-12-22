#!/usr/bin/env python3
"""Pre-publish check for the SISU static site. Run from the repo root. Standard library only, reads files and changes nothing."""
import re, subprocess, sys
from datetime import date, datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path.cwd().resolve()
HOST = 'sisutrainingacademy.com'
fails, warns = [], []

SECRET = re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}'
                    r'|sk[-_](?:live|ant|proj)[-_][\w-]{16,}|xox[abpr]-[\w-]{10,}|AIza[\w-]{35}')
PRIVATE = re.compile(r'(^|/)(\.env(\..+)?|id_rsa|id_ed25519|credentials\.json)$|\.(pem|key|csv|xlsx?|sql)$', re.I)

MONTHS = {m: i for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split(), 1)}
DATED = re.compile(r'\b(\d{1,2}) (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*(?: (20\d\d))?\b', re.I)


def past_dates(text, today):
    """Dates that have gone. With no year written, take the one nearest today."""
    out = []
    for m in DATED.finditer(text):
        years = [int(m[3])] if m[3] else [today.year - 1, today.year, today.year + 1]
        try: d = min((date(y, MONTHS[m[2].lower()], int(m[1])) for y in years), key=lambda x: abs((x - today).days))
        except ValueError: continue
        if d < today and m[0] not in out: out.append(m[0])
    return out


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.text, self.ids, self.noalt = [], [], set(), 0
        self.title = self.desc = self.redirect = self.base = self.skip = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'): self.ids.add(a['id'])
        if tag in ('script', 'style'): self.skip = tag
        if tag == 'title': self.title = True
        if tag == 'base': self.base = a.get('href')
        if tag == 'meta':
            if a.get('name') == 'description': self.desc = a.get('content')
            if (a.get('http-equiv') or '').lower() == 'refresh':
                self.redirect = True
                m = re.search(r'url=(.+)', a.get('content') or '', re.I)
                if m: self.links.append(m[1].strip(' \'"'))
        if tag == 'img' and 'alt' not in a: self.noalt += 1
        for k in ('href', 'src', 'poster'):
            if a.get(k) and tag != 'base': self.links.append(a[k])
        for part in (a.get('srcset') or '').split(','):
            if part.strip(): self.links.append(part.split()[0])

    def handle_endtag(self, tag):
        if tag == self.skip: self.skip = None

    def handle_data(self, data):
        if not self.skip: self.text.append(data)


def tracked():
    out = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                         capture_output=True, text=True, check=True).stdout
    return [f for f in out.split('\0') if f and (ROOT / f).is_file()]


def resolve(page, base, url):
    """Local file a link points to, or None when it leaves the site."""
    u = urlsplit(url)
    if u.scheme in ('http', 'https') or u.netloc:
        if u.netloc.removeprefix('www.') != HOST: return None
        path = u.path or '/'
    elif u.scheme: return None
    else: path = u.path
    path = unquote(path)
    if not path: return page
    if path.startswith('/'): t = ROOT / path.lstrip('/')
    elif base and base.startswith('/'): t = ROOT / base.strip('/') / path
    else: t = page.parent / path
    if t.is_dir(): t = t / 'index.html'
    if not t.exists() and not t.suffix: t = t.with_suffix('.html')
    return t.resolve()


def main():
    files, pages = tracked(), {}
    for f in files:
        if PRIVATE.search(f): fails.append(f'{f}: looks like a private file')
        p = ROOT / f
        if p.stat().st_size < 2_000_000 and SECRET.search(p.read_text('utf-8', 'ignore')):
            fails.append(f'{f}: contains something that looks like a key')
        if f.endswith('.html') and not f.startswith(('_', '.')):
            pg = Page(); pg.feed(p.read_text('utf-8')); pages[p.resolve()] = pg

    for p, pg in pages.items():
        name = p.relative_to(ROOT).as_posix()
        for link in sorted(set(pg.links)):
            t = resolve(p, pg.base, link)
            if t is None: continue
            frag = urlsplit(link).fragment
            if not t.exists(): fails.append(f'{name}: broken link {link}')
            elif frag and t in pages and frag not in pages[t].ids: fails.append(f'{name}: no #{frag} on the page {link} points to')
        if pg.redirect: continue
        if not pg.title: fails.append(f'{name}: no title')
        if not pg.desc and name != '404.html': warns.append(f'{name}: no meta description')
        if pg.noalt: fails.append(f'{name}: {pg.noalt} image(s) with no alt attribute')
        text = ' '.join(pg.text)
        if '\u2014' in text and not name.startswith('blogs/'): warns.append(f'{name}: em dash in the copy')
        if re.search(r'\[NEEDS|lorem ipsum|\bTODO\b|\bTBC\b|to be confirmed', text, re.I): fails.append(f'{name}: placeholder or unconfirmed text')
        if not name.startswith('blogs/'):
            gone = past_dates(text, datetime.now().date())
            if gone: warns.append(f'{name}: dates that have passed: ' + ', '.join(gone))

    sm = ROOT / 'sitemap.xml'
    if sm.exists():
        listed = set()
        for u in re.findall(r'<loc>\s*(.*?)\s*</loc>', sm.read_text('utf-8')):
            t = resolve(sm, None, u); listed.add(t)
            if t is None or not t.exists(): fails.append(f'sitemap.xml: {u} does not exist')
        for p, pg in pages.items():
            if p not in listed and not pg.redirect and p.name != '404.html':
                warns.append(f'{p.relative_to(ROOT).as_posix()}: not in sitemap.xml')

    for x in fails: print('FAIL ', x)
    for x in warns: print('WARN ', x)
    print(f'{len(pages)} pages checked: {len(fails)} fail, {len(warns)} warn. External links, forms and layout are not covered.')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
