"""Notify search engines (Bing, Yandex, Seznam, Naver... via IndexNow) about changed pages.

Usage:
  python scripts/indexnow.py                 # submit every URL in sitemap.xml
  python scripts/indexnow.py /rental /tours  # submit only these paths

The key file (KEY + '.txt') must be live at the site root before submitting.
"""
import json, os, re, sys, urllib.request

HOST = 'www.tandrobikes.com'
KEY = '494d0097fa595fceddab0c274f29cd44'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sitemap_urls():
    with open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8') as f:
        return re.findall(r'<loc>([^<]+)</loc>', f.read())


def main(paths):
    urls = [f'https://{HOST}{p if p.startswith("/") else "/" + p}' for p in paths] if paths else sitemap_urls()
    if not urls:
        print('nothing to submit'); return
    body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls}).encode()
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body,
                                 headers={'Content-Type': 'application/json; charset=utf-8'})
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f'IndexNow: HTTP {r.status} for {len(urls)} URL(s)')


if __name__ == '__main__':
    main(sys.argv[1:])
