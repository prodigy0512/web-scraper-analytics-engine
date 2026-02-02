import requests
from bs4 import BeautifulSoup
from scraper.base import BaseScraper
from scraper.rate_limiter import throttle
from scraper.user_agents import USER_AGENTS
import random

class HTMLScraper(BaseScraper):
    def __init__(self, url):
        self.url = url

    def fetch(self):
        headers = {"User-Agent": random.choice(USER_AGENTS)}
        throttle()
        return requests.get(self.url, headers=headers, timeout=10).text

    def parse(self, raw):
        soup = BeautifulSoup(raw, "lxml")
        records = []
        for item in soup.select("div"):
            records.append({"text": item.get_text(strip=True)})
        return records
