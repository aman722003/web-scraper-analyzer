import requests
import logging
import time
import random

from parser import parse_quotes
from utils import save_to_csv

# Logging configuration
logging.basicConfig(
    filename="logs/scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Base URL
BASE_URL = "http://quotes.toscrape.com/page/{}/"

# User agents list
USER_AGENTS = [

    "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",

    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",

    "Mozilla/5.0 (X11; Linux x86_64)"
]

# Create session
session = requests.Session()

# Store all scraped data
all_quotes = []

# Loop through pages
for page in range(1, 4):

    retries = 3

    for attempt in range(retries):

        try:

            # Dynamic URL
            url = BASE_URL.format(page)

            # Random headers
            headers = {
                "User-Agent": random.choice(USER_AGENTS)
            }

            logging.info(f"Scraping page {page}")

            print(f"Scraping page {page}...")

            # Send request
            response = session.get(
                url,
                headers=headers,
                timeout=10
            )

            # Raise error if bad response
            response.raise_for_status()

            # Parse data
            parsed_quotes = parse_quotes(response.text)

            # Store data
            all_quotes.extend(parsed_quotes)

            # Delay between requests
            time.sleep(2)

            # Exit retry loop if successful
            break

        except requests.exceptions.RequestException as e:

            logging.error(
                f"Attempt {attempt + 1} failed for page {page}: {e}"
            )

            print(
                f"Attempt {attempt + 1} failed for page {page}: {e}"
            )

            # Wait before retrying
            time.sleep(2)

# Save CSV
save_to_csv(
    all_quotes,
    "data/raw/quotes.csv"
)

logging.info("Data saved successfully!")

print("Data saved successfully!")