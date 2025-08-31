# scraper.py
import os
import time
import pickle
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager

COOKIES_FILE = "cookies.pkl"

def save_cookies(driver, path=COOKIES_FILE):
    with open(path, "wb") as f:
        pickle.dump(driver.get_cookies(), f)

def load_cookies(driver, path=COOKIES_FILE):
    with open(path, "rb") as f:
        cookies = pickle.load(f)
        for cookie in cookies:
            if "sameSite" in cookie:
                del cookie["sameSite"]
            driver.add_cookie(cookie)

def ensure_login(driver, username, password, phone_number=None):
    driver.get("https://x.com/i/flow/login")
    wait = WebDriverWait(driver, 20)

    if os.path.exists(COOKIES_FILE):
        driver.get("https://x.com/")
        load_cookies(driver)
        driver.refresh()
        time.sleep(5)
        print("✅ Logged in using saved cookies")
        return

    # Enter username/email
    username_input = wait.until(EC.presence_of_element_located((By.NAME, "text")))
    username_input.send_keys(username)
    username_input.send_keys(Keys.RETURN)
    time.sleep(2)

    try:
        # Case 1: password field appears
        password_input = wait.until(EC.presence_of_element_located((By.NAME, "password")))
        password_input.send_keys(password)
        password_input.send_keys(Keys.RETURN)
    except TimeoutException:
        if not phone_number:
            raise Exception("Phone number is required for verification")
        # Case 2: phone number prompt
        phone_input = wait.until(EC.presence_of_element_located((By.NAME, "text")))
        phone_input.send_keys(phone_number)
        phone_input.send_keys(Keys.RETURN)
        time.sleep(2)

        password_input = wait.until(EC.presence_of_element_located((By.NAME, "password")))
        password_input.send_keys(password)
        password_input.send_keys(Keys.RETURN)

    # Wait for home page / feed to load
    time.sleep(5)
    save_cookies(driver)
    print("✅ Logged in and cookies saved")

def scrape_tweets(username, password, hashtags, target_tweets=500, phone_number=None):
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # options.add_argument("--headless")  # comment out for testing

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    # Login
    ensure_login(driver, username, password, phone_number)

    tweets_data = []

    for tag in hashtags:
        url = f"https://x.com/search?q=%23{tag}&f=live"
        print(f"🔎 Scraping: {url}")
        driver.get(url)
        time.sleep(5)

        seen = set()
        last_height = driver.execute_script("return document.body.scrollHeight")

        while len(tweets_data) < target_tweets:
            tweets = driver.find_elements(By.CSS_SELECTOR, "article")

            for tweet in tweets:
                try:
                    content = tweet.find_element(By.CSS_SELECTOR, "div[data-testid='tweetText']").text
                    user = tweet.find_element(By.CSS_SELECTOR, "div[dir='ltr'] span").text
                    timestamp = tweet.find_element(By.TAG_NAME, "time").get_attribute("datetime")
                    unique_id = f"{user}_{timestamp}"
                    if unique_id in seen:
                        continue
                    seen.add(unique_id)
                    tweets_data.append([user, timestamp, content, tag])
                except Exception:
                    continue

            print(f"📊 Collected so far: {len(tweets_data)} tweets")

            # Scroll
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                print("⚠️ No more tweets loaded, stopping.")
                break
            last_height = new_height

        if len(tweets_data) >= target_tweets:
            break

    driver.quit()

    df = pd.DataFrame(
        tweets_data,
        columns=["username", "timestamp", "content", "hashtag"]
    )
    df.to_csv("tweets_x.csv", index=False, encoding="utf-8")
    print(f"✅ Finished! Collected {len(df)} tweets and saved to tweets_x.csv")
    return df
