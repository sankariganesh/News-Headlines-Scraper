from datetime import datetime
from pathlib import Path
import requests
from bs4 import BeautifulSoup
URL="https://www.bbc.com/news"
OUTPUT_FILE=Path(__file__).with_name("headlines.txt")
HEADERS={
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}
SECTION_LABELS={
    "more to explore",
    "also in news",
    "most watched",
    "most read",
    "sport",
    "business",
    "culture",
    "travel",
    "future",
    "in pictures",
}
def scrape_headlines(url=URL):
    response=requests.get(
        url,headers=HEADERS,timeout=15
    )
    response.raise_for_status()
    soup=BeautifulSoup(response.text,"html.parser")
    headline_elements=soup.select("h2")
    if not headline_elements:
        headline_elements=soup.select("h1")
    headlines=[]
    seen=set()
    for element in headline_elements:
        headline=element.get_text(" ",strip=True)
        normalized=headline.casefold()
        if not headline:
            continue
        if normalized in SECTION_LABELS:
            continue
        if normalized in seen:
            continue
        seen.add(normalized)
        headlines.append(headline)
    return headlines
def save_headlines(headlines):
    with OUTPUT_FILE.open("w",encoding="utf-8") as file:
        file.write("NEWS HEADLINES\n")
        file.write(f"Source: {URL}\n")
        file.write(
            f"Scraped on: {datetime.now():%Y-%m-%d %H:%M:%S}\n"
        )
        file.write("=" * 60 + "\n\n")
        for number, headline in enumerate(headlines,start=1):
            file.write(f"{number}.{headline}\n")
    print(
        f"\nSaved {len(headlines)} headline(s) "
        f"to: {OUTPUT_FILE.name}"
    )
def main():
    print("News Headlines Scraper")
    print("-" * 25)
    try:
        headlines=scrape_headlines()
        if not headlines:
            print(
                "No headlines found. "
                "The website layout may have changed."
            )
            return
        print(f"\nFound {len(headlines)} headline(s):\n")
        for number, headline in enumerate(headlines, start=1):
            print(f"{number}.{headline}")
        save_headlines(headlines)
    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please try again.")
    except requests.exceptions.HTTPError as error:
        print(f"HTTP error:{error}")
    except requests.exceptions.RequestException as error:
        print(f"Network error:{error}")
    except Exception as error:
        print(f"Unexpected error:{error}")
if __name__ == "__main__":
    main()