import requests
from bs4 import BeautifulSoup


stars_needed = input("Enter the rating you're looking for (1 to 5): ").strip()

rating_map = {"1": "One", "2": "Two", "3": "Three", "4": "Four", "5": "Five"}
desired_rating = rating_map.get(stars_needed)
if not desired_rating:
    print("Invalid rating. Please enter a number from 1 to 5.")
    exit()

url = "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"
response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")
books = soup.find_all("article", class_="product_pod")

matched_books = []
for book in books:
    title = book.h3.a["title"]
    rating = book.p["class"][1]  # e.g., "Three"
    price = book.find("p", class_="price_color").text
    
    if rating == desired_rating:
        matched_books.append((title, rating, price))

if not matched_books:
    print(f"No books found with a {desired_rating} star rating.")
else:
    print("\n" + "="*60)
    print(f"Summary: Travel Books with {desired_rating} Star Rating")
    print("="*60)
    for idx, (title, _, _) in enumerate(matched_books, start=1):
        print(f"{idx}. {title}")
    
    # Print a separator.
    print("\n" + "-"*60)
    print("Detailed Book Information")
    print("-"*60)
    
    # Print detailed information for each matching book.
    for title, rating, price in matched_books:
        print(f"📖 Title : {title}")
        print(f"⭐ Rating: {rating}")
        print(f"💰 Price : {price}")
        print("-"*60)
