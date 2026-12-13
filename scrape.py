"""Stáhne výsledky hledání z muj-antikvariat.cz do data.json.

Web neumí listovat dál než 10 000 výsledků, proto se kromě hlavního hledání
projdou i jeho filtry podle antikvariátů a měst (kromě Prahy) a výsledky se sloučí.

Použití:  python scrape.py [dotaz]      (výchozí dotaz: atlas)
"""
import json
import re
import sys
import time
import datetime
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse, parse_qs

import requests
from bs4 import BeautifulSoup

BASE = "https://muj-antikvariat.cz/hledani"
LIMIT = 10000
STEP = 50
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0 (atlas-scraper; github.com/fandaverner/atlas)"


def fetch(q, offs):
    for attempt in range(3):
        try:
            r = S.get(BASE, params={"q": q, "offs": offs}, timeout=30)
            if r.status_code >= 500:
                return None  # za hranicí 10 000 web vrací chybu
            r.raise_for_status()
            return r.text
        except requests.RequestException:
            time.sleep(2 + attempt * 3)
    return None


def price(text):
    # "789 Kč" nebo "50.00 € / 1225 Kč" -> vezme částku v Kč
    m = re.search(r"([\d\s\xa0]+)\s*Kč", text)
    if not m:
        return None
    digits = re.sub(r"\D", "", m.group(1))
    return int(digits) if digits else None


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    out = []
    for li in soup.select("#content-list > li"):
        a = li.select_one("h5 a")
        if not a:
            continue
        ps = li.select(".main-section > p")
        img = li.select_one("img")
        pr = li.select_one("p.float-right")
        small = li.select_one("p.small")
        out.append({
            "t": clean(a.get_text()),
            "p": price(pr.get_text() if pr else ""),
            "img": img.get("src", "") if img else "",
            "u": a.get("href", ""),
            "m": clean(ps[1].get_text()) if len(ps) > 1 else "",
            "d": clean(small.get_text())[:220] if small else "",
            "s": clean(ps[-1].get_text()) if ps else "",
        })
    return out, soup


def all_pages(q):
    items = []
    for offs in range(1, LIMIT, STEP):
        html = fetch(q, offs)
        if html is None:
            break
        got, _ = parse(html)
        if not got:
            break
        items.extend(got)
        time.sleep(0.3)
    print(f"  {q!r}: {len(items)}", flush=True)
    return items


def main():
    q = sys.argv[1] if len(sys.argv) > 1 else "atlas"
    first = fetch(q, 1)
    if first is None:
        sys.exit("Hledání se nepodařilo načíst.")
    _, soup = parse(first)
    facets = []
    for a in soup.select(".side-box a"):
        fq = parse_qs(urlparse(a.get("href", "")).query).get("q", [""])[0]
        if ("kod=" in fq or "mis=" in fq) and "Praha" not in fq and fq not in facets:
            facets.append(fq)
    print(f"Dotaz {q!r}, filtrů: {len(facets)}", flush=True)

    with ThreadPoolExecutor(3) as ex:
        results = list(ex.map(all_pages, [q] + facets))

    seen, items = set(), []
    for r in (x for lst in results for x in lst):
        k = (r["u"], r["t"], r["p"])
        if k not in seen:
            seen.add(k)
            items.append(r)
    items.sort(key=lambda r: r["t"].casefold())
    for i, r in enumerate(items):
        r["o"] = i

    data = {
        "meta": {"q": q, "date": datetime.date.today().strftime("%-d. %-m. %Y"), "count": len(items)},
        "items": items,
    }
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Uloženo {len(items)} nabídek do data.json")
    if len(items) < 100:
        sys.exit("Podezřele málo výsledků, data.json se nemá commitovat.")


if __name__ == "__main__":
    main()
