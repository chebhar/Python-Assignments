import json

from entity_extraction import extract_entities


def map_relationships(entities):

    relationships = []

    for entity in entities:

        scheme_name = entity["scheme"]
        department = entity["department"]
        beneficiary = entity["beneficiary"]
        benefit = entity["benefit"]

        # Scheme to Department
        if scheme_name and department:

            relationships.append({
                "source": scheme_name,
                "relationship": "BELONGS_TO",
                "target": department
            })

        # Scheme to Beneficiary
        if scheme_name and beneficiary:

            relationships.append({
                "source": scheme_name,
                "relationship": "AVAILABLE_TO",
                "target": beneficiary
            })

        # Scheme to Benefit
        if scheme_name and benefit:

            relationships.append({
                "source": scheme_name,
                "relationship": "PROVIDES",
                "target": benefit
            })

    return relationships


if __name__ == "__main__":

    # Load scheme data
    with open(
        "data/agriculture_scheme_details.json",
        "r",
        encoding="utf-8"
    ) as file:

        schemes = json.load(file)

    # Extract entities
    entities = extract_entities(schemes)

    # Map relationships
    relationships = map_relationships(entities)

    print("Relationship mapping completed!")
    print("Total entities processed:", len(entities))
    print("Total relationships created:", len(relationships))

    print("\nFirst 5 relationships:")

    for relationship in relationships[:5]:
        print(relationship)