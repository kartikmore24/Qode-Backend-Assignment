from scraper import scrape_tweets
from processor import clean_data, save_parquet
from analysis import generate_signals, visualize_signals
from dotenv import load_dotenv

def main():
    hashtags = ["nifty50", "sensex", "intraday", "banknifty"]

    # Read credentials securely (set as env vars before running)
    import os
    load_dotenv()
    username = os.getenv("X_USERNAME")
    password = os.getenv("X_PASSWORD")
    phone_number = os.getenv("X_PHONE")

    df = scrape_tweets(username, password, hashtags,target_tweets=2000,phone_number=phone_number)

    print(f"✅ Scraped {len(df)} tweets")
    df = clean_data(df)
    save_parquet(df)

    df, _ = generate_signals(df)
    df.to_csv("sample_output/signals.csv", index=False)
    visualize_signals(df)

if __name__ == "__main__":
    main()

