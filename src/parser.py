from bs4 import BeautifulSoup
from urllib.parse import urljoin

def parse_books(html, source_url):
    rows = []
    source_url = "https://books.toscrape.com/catalogue/page-1.html"
    soup = BeautifulSoup(html, "html.parser")
    book_cards = soup.select("article.product_pod")

    for card in book_cards:
        title_element = card.select_one("h3 a")
        title = title_element.get("title")

        price_element = card.select_one("p.price_color")
        
        if price_element:
            price = price_element.get_text(strip=True)        
        else:
            price = "" 
        
        availability_element = card.select_one("p.instock.availability")
        availability = availability_element.get_text(strip=True)

        raiting_element = card.select_one("p.star-rating")
        raiting_classes = raiting_element.get("class")
        raiting = raiting_classes[1]

        href = title_element.get("href")
        product_url = urljoin(source_url, href)

        row = {
            "title": title,
            "price": price,
            "availability": availability,
            "raiting": raiting,
            "product_url": product_url,
            "source_page": source_url
        }

        rows.append(row)

    return rows

def find_next_page_url(html, current_url):
    soup = BeautifulSoup(html, "html.parser")

    next_link_element = soup.select_one("li.next a")

    if not next_link_element:
        return None

    next_href = next_link_element.get("href")

    if not next_href:
        return None

    full_next_url = urljoin(current_url, next_href)

    return full_next_url