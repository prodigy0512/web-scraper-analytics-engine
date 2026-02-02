import requests
from scraper.base import BaseScraper

class JSONScraper(BaseScraper):
    def __init__(self, url):
        self.url = url

    def fetch(self):
        return requests.get(self.url, timeout=10).json()

    def parse(self, raw):
        return raw.get("data", [])
