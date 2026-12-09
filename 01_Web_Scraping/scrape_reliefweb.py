"""ReliefWeb humanitarian updates scraper (Stage 01).

Collects report titles, country, summary text, and URL from ReliefWeb updates pages
and saves both CSV and JSON outputs under `data/` (gitignored).
"""
from __future__ import annotations

import argparse
import csv
import json
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://reliefweb.int"
UPDATES_URL = f"{BASE_URL}/updates"
FIELDS = ["country", "title", "summary", "url"]
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def scrape_updates(limit: int = 100, delay: float = 0.8) -> list[dict[str, str]]:
    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0 (compatible; DataPipelineTutorial/1.0)"})

    records: list[dict[str, str]] = []
    seen_urls: set[str] = set()
    page = 0

    while len(records) < limit:
        resp = session.get(UPDATES_URL, params={"page": page}, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        articles = soup.select("article.rw-river-article")
        if not articles:
            break

        for art in articles:
            title_el = art.select_one("h3.rw-river-article__title a, h3 a")
            if not title_el:
                continue
            url = urljoin(BASE_URL, title_el.get("href", "").strip())
            if not url or url in seen_urls:
                continue
            seen_urls.add(url)

            country_el = art.select_one(".rw-entity-country-slug, .rw-river-article__country")
            body_el = art.select_one(".rw-river-article__content, p")
            records.append(
                {
                    "country": country_el.get_text(strip=True) if country_el else "",
                    "title": title_el.get_text(strip=True),
                    "summary": body_el.get_text(" ", strip=True) if body_el else "",
                    "url": url,
                }
            )
            if len(records) >= limit:
                break

        page += 1
        time.sleep(delay)

    return records


def save_outputs(records: list[dict[str, str]], out_dir: Path = DATA_DIR) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / "reliefweb_raw.csv"
    json_path = out_dir / "reliefweb_raw.json"

    with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)

    json_path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    return csv_path, json_path


def main() -> None:
    ap = argparse.ArgumentParser(description="Scrape ReliefWeb updates into data/")
    ap.add_argument("--limit", type=int, default=100, help="Maximum records to collect")
    ap.add_argument("--delay", type=float, default=0.8, help="Seconds to wait between pages")
    args = ap.parse_args()

    records = scrape_updates(limit=args.limit, delay=args.delay)
    csv_path, json_path = save_outputs(records)
    print(f"Saved {len(records)} records -> {csv_path} and {json_path}")


if __name__ == "__main__":
    main()
