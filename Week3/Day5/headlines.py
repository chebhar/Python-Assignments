
import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(URL, headers=headers, timeout=10)

    # Check HTTP response
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract H2 headlines
    items = soup.select("h2")

    headlines = []

    for item in items:
        headline = item.get_text(" ", strip=True)

        if headline and headline not in headlines:
            headlines.append(headline)

        if len(headlines) == 5:
            break

    print("\nTop 5 News Headlines:\n")

    for i, headline in enumerate(headlines, 1):
        print(f"{i}. {headline}")

    if len(headlines) < 5:
        print(f"\nOnly {len(headlines)} unique headlines found.")

except requests.exceptions.RequestException as e:
    print("Error fetching the news website:", e)
