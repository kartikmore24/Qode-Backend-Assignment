# 🐍 Twitter/X Market Intelligence Scraper

This project collects, processes, and analyzes tweets related to the **Indian Stock Market**  
(e.g., `#nifty50`, `#sensex`, `#intraday`, `#banknifty`) without using paid APIs.  
It was built as part of a **Software Developer Assignment**.

---

## 🚀 Features
- **Scraping**: Uses `Selenium` + `BeautifulSoup` to log into [X.com](https://x.com) and fetch tweets.  
- **Data Cleaning**: Deduplicates, normalizes text, handles special characters.  
- **Storage**: Saves output in **Parquet** format for efficiency.  
- **Analysis**:
  - Converts tweet text → numerical signals via **TF-IDF**.
  - Aggregates sentiment-like features for algorithmic trading.
  - Generates lightweight **visualizations**.  
- **Scalability**: Can handle 2000+ tweets in the last 24 hours, extendable to larger volumes.

---

## Setup
- 1. Clone the repository
- 2. Create .env file as per the sample env file and enter your credentials.
- 3. Run .\setup.ps1 to create virtual environment and install all the libraries.
- 4. Activate the virtual environment venv\Scripts\Activate.ps1
- 5. Run the scrapper python main.py
