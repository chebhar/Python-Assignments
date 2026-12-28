import json
from pathlib import Path


# 1. Define the project path
BASE_DIR = Path(__file__).resolve().parent.parent
CATALOG_FILE = BASE_DIR / "data" / "schemes_catalog.json"


# 2. Load the scheme catalogue
def load_scheme_catalog():

    if not CATALOG_FILE.exists():
        raise FileNotFoundError(
            f"Scheme catalogue not found: {CATALOG_FILE}"
        )

    with open(CATALOG_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# 3. Count schemes
def count_schemes(category=None):

    catalog = load_scheme_catalog()

    total = 0
    category_counts = {}

    for item in catalog["categories"]:

        category_name = item["category_name"]
        scheme_count = len(item["schemes"])

        category_counts[category_name] = scheme_count

        total += scheme_count

    # Return the count for a requested category
    if category:

        for category_name, count in category_counts.items():

            if category.lower() in category_name.lower():
                return count

        return 0

    return total


# 4. Display the summary
if __name__ == "__main__":

    catalog = load_scheme_catalog()

    print("\nScheme Count Summary")
    print("--------------------")

    for category in catalog["categories"]:

        print(
            category["category_name"] + ":",
            len(category["schemes"])
        )

    print("--------------------")
    print("Total schemes:", count_schemes())