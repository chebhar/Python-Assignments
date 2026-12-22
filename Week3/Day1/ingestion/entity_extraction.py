import json


def extract_entities(schemes):

    extracted_entities = []

    for scheme in schemes:

        entities = {
            "scheme": scheme.get("scheme_name", "").strip(),

            "department": scheme.get(
                "Concerned Department:", ""
            ).strip(),

            "beneficiary": scheme.get(
                "Beneficiaries:", ""
            ).strip(),

            "benefit": scheme.get(
                "Types of Benefits:", ""
            ).strip(),

            "funding_pattern": scheme.get(
                "Funding Pattern:", ""
            ).strip(),

            "description": scheme.get(
                "Description:", ""
            ).strip(),

            "source": scheme.get(
                "scheme_url", ""
            ).strip()
        }

        extracted_entities.append(entities)

    return extracted_entities


if __name__ == "__main__":

    # Load agriculture scheme data
    with open(
        "data/agriculture_scheme_details.json",
        "r",
        encoding="utf-8"
    ) as file:

        schemes = json.load(file)

    # Extract entities
    entities = extract_entities(schemes)

    print("Entity extraction completed!")
    print("Total scheme records processed:", len(schemes))
    print("Total extracted records:", len(entities))

    print("\nFirst extracted record:")
    print(entities[0])