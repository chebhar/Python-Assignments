import requests
from bs4 import BeautifulSoup

url = "https://agritech.tnau.ac.in/expert_system/paddy/Schemes.html"

response = requests.get(
    url,
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=30
)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

for section_id in ["sls", "cs"]:
    anchor = soup.find("a", id=section_id)

    print(f"\n{'=' * 60}")
    print(f"SECTION: {section_id}")
    print(f"{'=' * 60}")

    if not anchor:
        print("Anchor not found")
        continue

    row = anchor.find_parent("tr")

    if row:
        table = row.find_parent("table")

        print("\nAnchor row:")
        print(row.get_text(" ", strip=True)[:300])

        if table:
            print("\nContaining table details:")
            print("Number of rows:", len(table.find_all("tr")))
            print("Table text preview:")
            print(table.get_text(" ", strip=True)[:1000])

            print("\nFollowing table siblings:")
            current = table

            for i in range(5):
                current = current.find_next_sibling()

                if not current:
                    break

                print(
                    f"\nSibling {i + 1}:",
                    current.name,
                    current.get_text(" ", strip=True)[:300]
                )