import argparse
import logging

from scraper import scrape_pages
from storage import save_csv
from logger_conifg import setup_logging

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/123.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-GB,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("start_url")
    parser.add_argument("output_file")
    parser.add_argument("--max-pages", type=int, default=3)
    return parser.parse_args()


def main():
    args = parse_args()
    setup_logging()

    books, pages_scraped = scrape_pages(
        args.start_url,
        args.max_pages,
        headers
    )



    save_csv("data/books.csv", books)
    summary = (
        f"Pages scraped: {pages_scraped}\n"
        f"Books scraped: {len(books)}\n"
        f"Output file: {args.output_file}"
    )

    logging.info(summary)

if __name__ == "__main__":
    main()