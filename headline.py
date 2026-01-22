import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

INPUT_CSV  = "urls.csv"          # input file: must contain a column named "url"
OUTPUT_CSV = "urls_with_h1.csv"  # output file

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; SEO-headline-bot/1.0; +https://example.com/bot)"
}

def get_h1(url):
    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        if resp.status_code != 200:
            return f"HTTP {resp.status_code}"
        soup = BeautifulSoup(resp.text, "html.parser")

        # 1) Try specific container if needed (adjust id/class if LH changes markup)
        # h1_tag = soup.select_one("#story > h1")  # example if you know exact selector

        # 2) Fallback: first <h1> on page
        h1_tag = soup.find("h1")
        if not h1_tag:
            return "H1 not found"

        # Clean inner text (remove any nested tags/whitespace)
        return " ".join(h1_tag.get_text(strip=True).split())
    except Exception as e:
        return f"ERROR: {e.__class__.__name__}"

def main():
    df = pd.read_csv(INPUT_CSV)      # expects a column named "url"
    if "url" not in df.columns:
        raise ValueError("Input CSV must have a 'url' column")

    headlines = []
    for i, url in enumerate(df["url"], start=1):
        print(f"{i}/{len(df)} -> {url}")
        h1 = get_h1(url)
        print("   H1:", h1)
        headlines.append(h1)
        time.sleep(0.5)             # be polite; adjust if needed

    df["headline"] = headlines
    df.to_csv(OUTPUT_CSV, index=False)
    print("Done, saved to:", OUTPUT_CSV)

if __name__ == "__main__":
    main()
