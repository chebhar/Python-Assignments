import json
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def extract_scheme_details(scheme_url):

    response = requests.get(scheme_url, timeout=30)

    soup = BeautifulSoup(response.text, "html.parser")

    rows = soup.find_all("tr")

    scheme_details = {}

    for row in rows:

        cells = row.find_all("td")

        if len(cells) >= 2:

            field_name = cells[0].get_text(strip=True)
            field_value = cells[1].get_text(strip=True)

            if field_name and field_value:
                scheme_details[field_name] = field_value

    return scheme_details

# Step 1: Define the website URL
url = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="

# Step 2: Fetch the webpage
response = requests.get(url, timeout=30)
response.raise_for_status()

print("Status Code:", response.status_code)

# Step 3: Parse the HTML
soup = BeautifulSoup(response.text, "html.parser")

# Step 4: Find all anchor tags
links = soup.find_all("a")

# Step 5: Extract Agriculture scheme names and URLs
schemes = []

for link in links:
    href = link.get("href")

    if href and "scheme_details.php" in href:
        scheme_name = link.get_text(strip=True)
        scheme_url = urljoin(url, href)

        schemes.append({
            "scheme_name": scheme_name,
            "scheme_url": scheme_url
        })

# Step 6: Display the results
print("\nTotal schemes found:", len(schemes))

for scheme in schemes:
    print("\nScheme Name:", scheme["scheme_name"])
    print("Scheme URL:", scheme["scheme_url"])


# Save scheme information into JSON
with open("data/agriculture_schemes.json", "w", encoding="utf-8") as file:
    json.dump(schemes, file, indent=4, ensure_ascii=False)

print("\nScheme data saved successfully!")

# Extract details from all schemes

all_scheme_details = []

for scheme in schemes:

    try:
        details = extract_scheme_details(scheme["scheme_url"])

        # Add scheme name and URL to extracted details
        details["scheme_name"] = scheme["scheme_name"]
        details["scheme_url"] = scheme["scheme_url"]

        all_scheme_details.append(details)

        print("Extracted:", scheme["scheme_name"])

    except requests.RequestException as error:
        print("Failed:", scheme["scheme_name"], error)

with open("data/agriculture_scheme_details.json", "w", encoding="utf-8") as file:

    json.dump(all_scheme_details, file, indent=4, ensure_ascii=False)

print("\nTotal detailed schemes extracted:", len(all_scheme_details))
print("Detailed scheme data saved successfully!")