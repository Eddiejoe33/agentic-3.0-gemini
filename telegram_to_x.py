from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.service import Service
import time

# === CONFIG ===
X_USERNAME = "EddieJoe44"
X_PASSWORD = "Eddie3322@@"  # replace with your X password
MESSAGE = "https://t.me/RemoteJobsAlertsHQ: Your Telegram job bot is now posting to X!"

# === SETUP FIREFOX DRIVER ===
service = Service("/usr/local/bin/geckodriver")  # <-- correct path
options = webdriver.FirefoxOptions()
options.add_argument("--headless")  # remove if you want to see browser

driver = webdriver.Firefox(service=service, options=options)

try:
    driver.get("https://twitter.com/login")
    time.sleep(5)

    # Enter username/email
    username_input = driver.find_element(By.NAME, "text")
    username_input.send_keys(X_USERNAME)
    username_input.send_keys(Keys.RETURN)
    time.sleep(5)

    # Enter password
    password_input = driver.find_element(By.NAME, "password")
    password_input.send_keys(X_PASSWORD)
    password_input.send_keys(Keys.RETURN)
    time.sleep(10)

    # Type the tweet
    tweet_box = driver.find_element(By.XPATH, '//div[@aria-label="Tweet text"]')
    tweet_box.click()
    tweet_box.send_keys(MESSAGE)
    time.sleep(2)

    # Click Tweet button
    tweet_button = driver.find_element(By.XPATH, '//div[@data-testid="tweetButtonInline"]')
    tweet_button.click()
    time.sleep(5)

    print("✅ Message posted successfully!")

finally:
    driver.quit()
