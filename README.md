> [!NOTE]
> This repository is archived and no longer maintained.
> It has been superseded by [Multi-Page Catalog Scraper](https://github.com/Mr-sanabi/multi-page-catalog-scraper), which provides reliable pagination, correct URL resolution, configurable outputs, validation, and structured reporting.

# Public Directory Extractor

A Python CLI tool that extracts listings from a public multi-page catalog and exports structured data to CSV.

This project demonstrates a common freelance data extraction workflow: fetching listing pages, parsing repeated item cards, following pagination, and saving clean structured output.

## Features

- Fetches public catalog pages with `requests`
- Parses listing cards with `BeautifulSoup`
- Extracts title, price, availability, rating, product URL and source page
- Follows pagination across multiple pages
- Supports a `--max-pages` limit
- Exports structured results to CSV
- Logs progress for each scraped page
- Handles request errors and non-200 responses

## Tech Stack

- Python
- requests
- BeautifulSoup
- csv
- argparse
- logging

## Usage

```bash
python src/main.py <start_url> <output_file> --max-pages <number>
```

Example:

```bash
python src/main.py https://books.toscrape.com/catalogue/page-1.html data/books.csv --max-pages 3
```

## Example Output Fields

```text
title
price
availability
rating
product_url
source_page
```

## Example Summary

```text
Fetching page 1: https://books.toscrape.com/catalogue/page-1.html
Books found on page 1: 20
Fetching page 2: https://books.toscrape.com/catalogue/page-2.html
Books found on page 2: 20
Fetching page 3: https://books.toscrape.com/catalogue/page-3.html
Books found on page 3: 20

Pages scraped: 3
Books scraped: 60
Output file: data/books.csv
```

## What I Practiced

- Building a multi-page scraper
- Parsing repeated listing cards
- Extracting fields from HTML elements and attributes
- Building full URLs from relative links
- Handling pagination
- Saving structured rows to CSV
- Building a command-line interface with argparse
- Adding progress logging
- Handling encoding issues in HTTP responses