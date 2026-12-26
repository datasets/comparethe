#!/usr/bin/env python3
"""Check every published page of datahub.io/compare against this repo.

For each item in items.csv and each of its sub-pages (other .md files in the folder), fetch the live
page and report: HTTP status, MDX/parse errors, the <h1> against the title in the file, and the status
of every same-site link, image and raw file the page (or a chart embedded in it) uses.
External sites are not checked. Exits 1 if anything is broken.

Usage: scripts/check-live.py [slug ...]     (standard library only)
"""
import csv, html, re, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote, urldefrag, urljoin

SITE = "https://datahub.io"
ROOT = Path(__file__).resolve().parent.parent


@lru_cache(maxsize=None)
def fetch(url):
    """(status, body); DataHub can take 10+ seconds on a page's first load, so retry slow answers."""
    status = "no answer"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; compare-check)"})
            with urllib.request.urlopen(req, timeout=60) as r:
                is_text = "text/html" in r.headers.get("Content-Type", "")
                return r.status, r.read().decode("utf-8", "replace") if is_text else ""
        except urllib.error.HTTPError as e:
            status = e.code
            if e.code < 500 and e.code != 429:
                break
        except OSError as e:  # timeouts, connection errors
            status = f"no answer ({type(e).__name__})"
        time.sleep(3)
    return status, ""


def refs(text, base):
    found = re.findall(r'<(?:a|img|iframe|source|video)\b[^>]*?\s(?:href|src)="([^"]+)"', text)
    urls = (urldefrag(urljoin(base, html.unescape(u)))[0] for u in found)
    return {u for u in urls if u.startswith(SITE + "/")}


def check(page):
    slug, md = page
    folder = ROOT / slug
    rel = md.relative_to(folder).as_posix()
    url = f"{SITE}/compare/{slug}" + ("" if rel == "README.md" else "/" + quote(rel[:-3]))
    source = md.read_text()
    status, body = fetch(url)
    if status != 200:
        return url, "", 0, [f"page: HTTP {status}"]
    problems = []
    if "Error parsing MDX" in body:
        problems.append("page shows an MDX parse error")
    article = re.search(r'<article id="mdxcontent".*?</article>', body, re.S)
    if not article:
        problems.append("no article text on the page")
    h1s = [html.unescape(re.sub(r"<[^>]+>", "", h)).strip() for h in re.findall(r"<h1\b.*?</h1>", body, re.S)]
    title = re.search(r'^title: *(.+?) *$', source, re.M)
    want = title.group(1).strip('"').replace('\\"', '"') if title else None
    if h1s != [want]:
        problems.append(f"h1 is {h1s}, expected {want!r}")
    text = article.group(0) if article else ""
    links = refs(text, url)
    # headings that in-page links point to
    for anchor in set(re.findall(r'href="#([^"]+)"', text)):
        if f'id="{anchor}"' not in text:
            problems.append(f"no heading for link #{anchor}")
    # charts and tables load in the browser, so take their files from the source
    for f in re.findall(r'url: *"([^"]+)"', source):
        raw = urljoin(f"{SITE}/compare/{slug}/_r/-/{rel}", f)
        links.add(raw)
    for link in sorted(links):
        if link.endswith(".html") and "/_r/-/" in link:
            links |= refs(fetch(link)[1], link)
    for link in sorted(links):
        code, _ = fetch(link)
        if code != 200:
            problems.append(f"{link}: HTTP {code}")
    return url, h1s[0] if h1s else "", len(links), problems


def front_page(slugs):
    """Each item's title and description should show on the publication's front page."""
    status, body = fetch(f"{SITE}/compare")
    if status != 200:
        return [f"HTTP {status}"]
    page = 2
    while f"/compare?page={page}\"" in body:  # the last page read links to the next one
        body += fetch(f"{SITE}/compare?page={page}")[1]
        page += 1
    shown = html.unescape(re.sub(r"<script\b.*?</script>", "", body, flags=re.S))
    problems = []
    for slug in slugs:
        head = (ROOT / slug / "README.md").read_text().split("\n---", 1)[0]
        for key in ("title", "description"):
            m = re.search(rf"^{key}: *(.+?) *$", head, re.M)
            value = m.group(1).strip('"').replace('\\"', '"') if m else None
            if not value or value not in shown:
                problems.append(f"{slug}: {key} not shown ({value!r})")
    return problems


def main():
    want = set(sys.argv[1:])
    slugs = [r["slug"] for r in csv.DictReader(open(ROOT / "items.csv")) if not want or r["slug"] in want]
    pages = [(s, md) for s in slugs for md in sorted((ROOT / s).rglob("*.md"), key=lambda p: (p.name != "README.md", p))]
    bad = 0
    with ThreadPoolExecutor(4) as pool:
        for url, h1, n, problems in pool.map(check, pages):
            bad += bool(problems)
            print(f"{'BROKEN' if problems else 'ok    '} {url}  [{h1}]  {n} same-site links and files", flush=True)
            for p in problems:
                print("         -", p)
    problems = front_page(slugs)
    bad += bool(problems)
    print(f"{'BROKEN' if problems else 'ok    '} {SITE}/compare  [front page]")
    for p in problems:
        print("         -", p)
    print(f"\n{len(slugs)} items, {len(pages)} pages and the front page, {bad} with problems")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
