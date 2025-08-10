import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target URL (this is a real, legal test site for scraping)
url = "https://books.toscrape.com/"

# Send HTTP request
response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")

# Scrape data
books = soup.find_all("article", class_="product_pod")

titles = []
prices = []
links = []

for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    link = book.h3.a["href"]
    
    titles.append(title)
    prices.append(price)
    links.append("https://books.toscrape.com/" + link)

# Save to CSV
df = pd.DataFrame({
    "Title": titles,
    "Price": prices,
    "Link": links
})

df.to_csv("books.csv", index=False)

print("Scraped and saved to books.csv ✅")
