import logging

from fetcher import fetch_page
from parser import parse_books, find_next_page_url


def scrape_pages(start_url, max_pages, headers):
    current_url = start_url
    all_books = []
    page_count = 0

    while current_url and page_count < max_pages:
        display_page_number = page_count + 1
        logging.info(f"Fetching page {display_page_number}: {current_url}")
        html = fetch_page(current_url, headers=headers)
        if html is None:
            break
        
        books = parse_books(html, current_url)
        all_books.extend(books)
        logging.info(f"Books found on page {display_page_number}: {len(books)}")

        next_url = find_next_page_url(html, current_url)
        current_url = next_url

        page_count+=1
    
    return all_books, page_count