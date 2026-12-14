# News Headlines Scraper

A Python web scraper that collects news headlines from the BBC News website and saves them in a text file.

## Objective

To automate the collection of top news headlines from a public website using Python web-scraping tools.

## Tools and Technologies

- Python
- Requests
- BeautifulSoup

## Project Structure

    News-Headlines-Scraper/
    ├── scraper.py
    ├── headlines.txt
    ├── requirements.txt
    ├── README.md
    └── .gitignore

## Installation

Install the required packages:

    py -m pip install -r requirements.txt

## Run the Scraper

    py scraper.py

## How It Works

1. Sends an HTTP GET request to BBC News.
2. Retrieves the webpage HTML.
3. Parses HTML using BeautifulSoup.
4. Extracts headlines from h2 tags.
5. Removes duplicate headlines and common section labels.
6. Saves the headlines into headlines.txt.

## Output

The headlines.txt file contains:

- Source website URL
- Date and time of scraping
- Numbered news headlines

## Error Handling

The script handles:

- Network errors
- Request timeouts
- HTTP errors
- Unexpected errors
- Empty headline results

## Concepts Practised

- HTTP GET requests
- Web scraping
- HTML parsing
- BeautifulSoup selectors
- User-Agent headers
- File handling
- Exception handling
- Duplicate removal

## Responsible Scraping

Always follow the website's terms of use,robots.txt guidance and rate limits.

## Internship

Python Developer Internship – Elevate Labs