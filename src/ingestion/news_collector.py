import hashlib
import feedparser
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2]))

from src.storage.sqlite_store import create_tables, insert_document


RSS_FEEDS = [
    {
        "source": "Google News - BMW",
        "source_type": "News",
        "url": "https://news.google.com/rss/search?q=BMW+electric+vehicles+geopolitical+risk"
    },
    {
        "source": "Google News - BMW China",
        "source_type": "News",
        "url": "https://news.google.com/rss/search?q=BMW+China+EV+market"
    },
    {
        "source": "Google News - EU China EV Tariffs",
        "source_type": "Regulatory News",
        "url": "https://news.google.com/rss/search?q=EU+China+EV+tariffs+BMW"
    },
    {
        "source": "Google News - BMW Supply Chain",
        "source_type": "Supply Chain News",
        "url": "https://news.google.com/rss/search?q=BMW+battery+supply+chain+semiconductor"
    },
    {
        "source": "Google News - BMW Competitors",
        "source_type": "Competitor News",
        "url": "https://news.google.com/rss/search?q=BMW+Tesla+BYD+Mercedes+EV+competition"
    }
]


def create_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def collect_from_rss():
    create_tables()

    total_inserted = 0

    for feed in RSS_FEEDS:
        parsed_feed = feedparser.parse(feed["url"])

        for entry in parsed_feed.entries:
            title = entry.get("title", "")
            url = entry.get("link", "")
            published_date = entry.get("published", "")
            summary = entry.get("summary", "")

            content = f"{title}\n\n{summary}"
            document_hash = create_hash(title + url)

            insert_document(
                title=title,
                url=url,
                source=feed["source"],
                source_type=feed["source_type"],
                published_date=published_date,
                content=content,
                company="BMW",
                document_hash=document_hash
            )

            total_inserted += 1

    print(f"RSS collection completed. Processed {total_inserted} documents.")


if __name__ == "__main__":
    collect_from_rss()