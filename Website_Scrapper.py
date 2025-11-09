import requests
from bs4 import BeautifulSoup

response = requests.get("https://books.toscrape.com/catalogue/category/books/travel_2/index.html")
soup = BeautifulSoup(response.content, "html.parser")

books = soup.find_all("article")

print("\n-------------------- 📚 Travel Books --------------------\n")

for book in books:
    title = book.h3.a["title"]
    rating = book.p["class"][1]
    price = book.find("p", class_="price_color").text

    print(f"📖 Title : {title}")
    print(f"⭐ Rating: {rating}")
    print(f"💰 Price : {price}")
    print("-" * 50)
