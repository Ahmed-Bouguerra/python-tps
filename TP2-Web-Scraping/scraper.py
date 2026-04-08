import requests
from bs4 import BeautifulSoup

# ============================================================
# Web Scraping Example - Scraping books from books.toscrape.com
# ============================================================

URL = "https://books.toscrape.com/"

def scrape_books():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, 'html.parser')

    books = soup.find_all('article', class_='product_pod')

    print(f"Found {len(books)} books:\n")

    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        rating = book.p['class'][1]  # e.g. "Three"
        print(f"Title  : {title}")
        print(f"Price  : {price}")
        print(f"Rating : {rating}")
        print("-" * 50)


if __name__ == "__main__":
    scrape_books()
