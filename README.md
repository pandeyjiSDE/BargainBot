# 🛒 Amazon Product Scraper

A clean, modular web scraper for Amazon product listings and details, built with Python and structured using a clean architecture approach.

This scraper allows you to extract key product data (like titles, prices, ratings, and more) and explore it via a user-friendly Streamlit interface.

---

## 🚀 Features

- 🔍 Search for any product on Amazon by keyword  
- 🌍 Supports location-based scraping (e.g. `us`, `uk`, `fr`)  
- 🧠 Clean and maintainable architecture (controllers, models, enums, helpers)  
- 🧵 Multi-threaded for improved performance  
- 🖥️ Streamlit UI for interactive use  
- 📦 Organized codebase ready for extensions (LLM integration, analysis, etc.)

---


### 📁 Project Structure


amazon_scraper/

├── controllers/
│ └── scraper_controller.py # Handles scraping logic (listing + product page)
├── enums/
│ └── constant_urls.py # Enum for Amazon base URLs per location
├── helpers/
│ └── scraper_utils.py # Utility functions (like fetch, parse)
├── models/
│ └── product_data.py # Dataclasses for structured product data
├── llm/
│ └── openai_client.py # (Optional) For future LLM integration
├── ui/
│ └── app.py # Streamlit interface
├── main.py # Entrypoint for CLI use
├── requirements.txt # Python dependencies
└── README.md # Project overview

#### 💡 How It Works

1. **Product Listing Scrape**  
   Using `scraper_controller.py`, the script navigates to Amazon search results and collects product blocks.

2. **Product Page Scrape**  
   For each product, the scraper fetches its detailed page and extracts structured data.

3. **Streamlit UI**  
   Run the app and search interactively from your browser!

---

##### 🧪 Quickstart

### 1. Clone the repo
https://github.com/pandeyjiSDE/BargainBot.git
---

### 2. Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.bat

### 3. Install Dependencies

pip install --break-system-packages -r requirements.txt

### 4. Install Dependencies

streamlit run app.py


🧰 Tech Stack
Python

BeautifulSoup4 – HTML parsing

Requests – HTTP client

Streamlit – UI

Dataclasses – Typed models

Enum – URL handling

Threading – Faster scraping

📌 Notes
This project is for educational purposes. Scraping Amazon may violate their Terms of Service.

Use responsibly, and consider adding proxies or delays if scaling.

