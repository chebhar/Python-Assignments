
import json

# Step 1: Read the detailed scheme JSON file
with open("data/agriculture_scheme_details.json", "r", encoding="utf-8") as file:
    schemes = json.load(file)

# Step 2: Check total records
print("Total schemes:", len(schemes))

# Step 3: Check duplicate scheme names
scheme_names = []

for scheme in schemes:
    scheme_names.append(scheme.get("scheme_name", "").strip().lower())

unique_names = set(scheme_names)

print("Unique scheme names:", len(unique_names))
print("Duplicate schemes:", len(scheme_names) - len(unique_names))

# Step 4: Check missing descriptions
missing_descriptions = []

for scheme in schemes:
    description = scheme.get("Description:", "")

    if not description.strip():
        missing_descriptions.append(scheme.get("scheme_name", "Unknown"))

print("Schemes with missing descriptions:", len(missing_descriptions))
print(missing_descriptions)

# Step 5: Check missing beneficiaries
missing_beneficiaries = []

for scheme in schemes:
    beneficiaries = scheme.get("Beneficiaries:", "")

    if not beneficiaries.strip():
        missing_beneficiaries.append(scheme.get("scheme_name", "Unknown"))

print("Schemes with missing beneficiaries:", len(missing_beneficiaries))
print(missing_beneficiaries)

# Step 6: Check source URLs
missing_urls = []

for scheme in schemes:
    if not scheme.get("scheme_url", "").strip():
        missing_urls.append(scheme.get("scheme_name", "Unknown"))

print("Schemes with missing URLs:", len(missing_urls))
print(missing_urls)
