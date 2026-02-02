from scraper.html_scraper import HTMLScraper
from processing.cleaner import clean
from processing.validator import validate
from processing.transformer import transform
from analytics.metrics import basic_metrics
import pandas as pd
from pathlib import Path

def main():
    scraper = HTMLScraper("https://example.com")
    data = scraper.run()

    df = pd.DataFrame(data)
    df = clean(df)
    validate(df)
    df = transform(df)

    metrics = basic_metrics(df)
    print("Metrics:", metrics)

    Path("data/analytics").mkdir(parents=True, exist_ok=True)
    df.to_csv("data/analytics/output.csv", index=False)

if __name__ == "__main__":
    main()
