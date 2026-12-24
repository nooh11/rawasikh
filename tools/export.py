# -*- coding: utf-8 -*-
"""Builds the static site (index.html, services.html, about.html, request.html, css/site.css)
from the shared parts in gen.py.  Run:  python3 tools/export.py"""
import hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = {gen.HOME: 'index.html', gen.SERV: 'services.html', gen.ABOUT: 'about.html', gen.REQ: 'request.html'}
ASSETS = {
    '/_blob/5830a9e9f7064d341d3e9f31d737a72e': 'assets/fonts/thmanyah-sans-Regular.woff2',
    '/_blob/e6a00d7c26175acecd40cf93bcbc7784': 'assets/fonts/thmanyah-sans-Medium.woff2',
    '/_blob/135146db2b4396a046d17b27f487cf85': 'assets/fonts/thmanyah-sans-Bold.woff2',
    '/_blob/77c06de5c83f44086a653978dd0e9367': 'assets/logo-ink.svg',
    '/_blob/f56654bd62b4f2e931846d3fd7a05251': 'assets/logo-white.svg',
}


def swap(text, prefix=''):
    for k, v in ASSETS.items():
        text = text.replace(k, prefix + v)
    return text


css = swap(gen.CSS.strip() + '\n', '../')
with open(os.path.join(ROOT, 'css', 'site.css'), 'w', encoding='utf-8') as f:
    f.write(css)

# version tags, so browsers never mix an old stylesheet or script with a new page
def ver(path):
    with open(os.path.join(ROOT, path), 'rb') as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


css = re.sub(r'url\(\.\./(assets/(?!fonts)[^)]+)\)', lambda m: 'url(../%s?v=%s)' % (m.group(1), ver(m.group(1))), css)
with open(os.path.join(ROOT, 'css', 'site.css'), 'w', encoding='utf-8') as f:
    f.write(css)

for src, title, fn in gen.PAGES:
    body = swap(fn())
    for a, b in NAMES.items():
        body = body.replace('href="%s"' % a, 'href="%s"' % b)
    html = '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<link rel="stylesheet" href="css/site.css?v=%s">
</head>
<body>
<div class="root" dir="rtl" style="font-family: 'Thmanyah Sans', system-ui, sans-serif; color: #271A34; background: #F6F8F7; line-height: 1.75">

%s
</div>
<script src="js/site.js?v=%s"></script>
</body>
</html>
''' % (title, ver('css/site.css'), body, ver('js/site.js'))
    assert '/_blob/' not in html and '.dc.html' not in html
    with open(os.path.join(ROOT, NAMES[src]), 'w', encoding='utf-8') as f:
        f.write(html)
    print(NAMES[src], len(html))
