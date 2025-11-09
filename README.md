# 📚 Travel Books Scraper

This project is a **Python web scraping tool** that extracts information about travel books from https://books.toscrape.com.  
It uses **requests** and **BeautifulSoup** to get book titles, ratings, and prices.

---

## 📂 Project Structure

travel-books-scraper/
│
├── scraper.py
├── README.md
└── requirements.txt

---

## 🚀 Run the Scraper

Make sure you have **Python 3+** installed.

python scraper.py

- The script will ask for a rating (1 to 5 stars) to filter books.
- If you skip the rating, it will list all travel books by default.

---

## 💡 Example Output

---

Enter the rating you're looking for (1 to 5): 3
📖 Title : Sharp Objects
⭐ Rating: Three
💰 Price : £47.82

---

📖 Title : It's Only the Himalayas
⭐ Rating: Three
💰 Price : £45.17

---

📖 Title : Full Moon over Noah's Ark
⭐ Rating: Three
💰 Price : £49.43

---

---

## 🧩 Features

- Web scraping using **requests** and **BeautifulSoup**
- Filter books by rating (1 to 5 stars)
- Display title, rating, and price
- Friendly CLI interface

---

## 🧑‍💻 Author

Created with ❤️ by Abdelrahman Ismat
