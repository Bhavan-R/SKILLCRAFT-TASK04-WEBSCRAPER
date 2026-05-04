import requests
from bs4 import BeautifulSoup
import csv

BASE_URL = "http://books.toscrape.com/"

# Convert rating text → number
def get_rating(text):
    ratings = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }
    return ratings.get(text, 0)

# Scrape one page
def scrape_page(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
    except:
        print(f"❌ Error loading {url}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    products = soup.find_all("article", class_="product_pod")

    data = []

    for product in products:
        name = product.h3.a["title"]
        price = product.find("p", class_="price_color").text.strip()
        rating_text = product.find("p")["class"][1]
        rating = get_rating(rating_text)

        data.append([name, price, rating])

    return data

# Scrape all pages
def scrape_all():
    all_data = []
    page = 1

    while True:
        url = BASE_URL + f"catalogue/page-{page}.html"
        print(f"🔄 Scraping Page {page}...")

        data = scrape_page(url)

        if not data:
            break

        all_data.extend(data)
        page += 1

    return all_data

# Save to CSV
def save_csv(data):
    with open("products.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Product Name", "Price", "Rating"])

        for row in data:
            writer.writerow(row)

# Main function
def main():
    print("🚀 Starting Scraper...\n")

    data = scrape_all()

    if data:
        save_csv(data)
        print(f"\n✅ Saved {len(data)} products to products.csv")
    else:
        print("\n❌ No data found")

if __name__ == "__main__":
    main()