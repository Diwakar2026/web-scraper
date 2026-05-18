import requests
import time
import json

from bs4 import BeautifulSoup
from fake_useragent import UserAgent


PROXY_FILE = "proxies.txt"


class ProxyRotatingScraper:
    def __init__(self):
        self.user_agent = UserAgent()

    def get_headers(self):
        return {
            "User-Agent": self.user_agent.random
        }

    def scrape_page(self, url, retries=3):

        for attempt in range(retries):

            proxy = None
            proxy_config = None

            try:
                print(f"\nAttempt {attempt + 1}")
                print(f"Using Proxy: {proxy}")

                response = requests.get(
                    url,
                    headers=self.get_headers(),
                    proxies=proxy_config,
                    timeout=5
                )

                response.raise_for_status()

                print("Request successful.")

                return self.parse_data(response.text)

            except requests.RequestException as error:
                print(f"Request failed: {error}")

                wait_time = 2 ** attempt

                print(f"Retrying in {wait_time} seconds...")

                time.sleep(wait_time)

        print("All retries failed.")
        return None

    def parse_data(self, html):
        soup = BeautifulSoup(html, "html.parser")

        title = soup.title.text.strip() if soup.title else "No title found"

        headings = [
            heading.text.strip()
            for heading in soup.find_all("h1")
        ]

        return {
            "page_title": title,
            "headings": headings
        }

    def save_data(self, data):

        with open("scraped_data.json", "w") as file:
            json.dump(data, file, indent=4)

        print("\nData saved to scraped_data.json")


def main():

    scraper = ProxyRotatingScraper()

    url = "https://example.com"

    data = scraper.scrape_page(url)

    if data:
        print("\nExtracted Data")
        print(data)

        scraper.save_data(data)


if __name__ == "__main__":
    main()