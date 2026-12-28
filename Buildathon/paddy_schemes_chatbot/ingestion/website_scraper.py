
import requests
from bs4 import BeautifulSoup
from pathlib import Path


# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "data" / "schemes.md"


# 2. Fetch the TNAU webpage
url = "https://agritech.tnau.ac.in/expert_system/paddy/Schemes.html"

response = requests.get(
    url,
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=30
)

response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")


# 3. Extract readable content from HTML tables
def extract_table_rows(table):

    extracted_rows = []

    for row in table.find_all("tr"):

        # Skip rows belonging to nested tables
        if row.find_parent("table") != table:
            continue

        cells = row.find_all(["td", "th"], recursive=False)

        cell_texts = []

        for cell in cells:

            text = cell.get_text(" ", strip=True)
            text = " ".join(text.split())

            if text:
                cell_texts.append(text)

        if cell_texts:

            row_text = " | ".join(cell_texts)
            normalized_row = row_text.strip().lower()

            # Remove navigation-only and duplicate section headings
            if normalized_row not in ["top", "central schemes"]:
                extracted_rows.append(row_text)

    return extracted_rows


# 4. Locate the State Level Schemes table
sls_anchor = soup.find("a", id="sls")

if not sls_anchor:
    raise ValueError("State Level Schemes anchor not found")

sls_table = sls_anchor.find_parent("table")

if not sls_table:
    raise ValueError("State Level Schemes table not found")

state_rows = extract_table_rows(sls_table)


# 5. Extract only Tamil Nadu schemes
tamil_nadu_rows = []

inside_tamil_nadu = False

for row in state_rows:

    normalized = row.lower().strip()

    # Identify the Tamil Nadu section
    if "tamil nadu" in normalized and "agriculture schemes" in normalized:

        inside_tamil_nadu = True
        tamil_nadu_rows.append(row)
        continue

    # Stop before Kerala and Karnataka sections
    if normalized.startswith("kerala") or normalized.startswith("karnataka"):

        inside_tamil_nadu = False
        continue

    if inside_tamil_nadu:
        tamil_nadu_rows.append(row)


if not tamil_nadu_rows:
    raise ValueError("Tamil Nadu scheme content could not be extracted")


# 6. Locate the Central Schemes table
cs_anchor = soup.find("a", id="cs")

if not cs_anchor:
    raise ValueError("Central Schemes anchor not found")

cs_table = cs_anchor.find_parent("table")

if not cs_table:
    raise ValueError("Central Schemes table not found")

central_rows = extract_table_rows(cs_table)


if not central_rows:
    raise ValueError("Central Schemes content could not be extracted")


# 7. Build the Markdown content
markdown_content = "# TNAU Paddy Schemes\n\n"

markdown_content += (
    "Source: https://agritech.tnau.ac.in/expert_system/paddy/Schemes.html\n\n"
)

markdown_content += "## State Level Schemes - Tamil Nadu\n\n"

markdown_content += "\n\n".join(
    f"- {row}" for row in tamil_nadu_rows
)

markdown_content += "\n\n## Central Schemes\n\n"

markdown_content += "\n\n".join(
    f"- {row}" for row in central_rows
)


# 8. Save the Markdown file
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE.write_text(
    markdown_content,
    encoding="utf-8"
)


# 9. Display extraction summary
print("\nScraping completed successfully!")

print("Tamil Nadu rows:", len(tamil_nadu_rows))

print("Central scheme rows:", len(central_rows))

print("Total characters:", len(markdown_content))

print("Saved file:", OUTPUT_FILE)
