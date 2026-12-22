import json
from langchain_core.documents import Document


def create_documents(schemes):

    documents = []

    for scheme in schemes:

        # Create the searchable text
        page_content = f"""
        Scheme Name: {scheme.get("scheme_name", "")}
        Department: {scheme.get("Concerned Department:", "")}
        Organisation: {scheme.get("Organisation Name:", "")}
        Funding Pattern: {scheme.get("Funding Pattern:", "")}
        Beneficiaries: {scheme.get("Beneficiaries:", "")}
        Types of Benefits: {scheme.get("Types of Benefits:", "")}
        How To Avail: {scheme.get("How To avail:", "")}
        Description: {scheme.get("Description:", "")}
        """

        # Store additional information
        metadata = {
            "scheme_name": scheme.get("scheme_name", ""),
            "source": scheme.get("scheme_url", ""),
            "department": scheme.get("Concerned Department:", "")
        }

        # Create LangChain Document
        document = Document(
            page_content=page_content,
            metadata=metadata
        )

        documents.append(document)

    return documents


# Execute this section only when this file is run directly
if __name__ == "__main__":

    # Read the detailed scheme JSON file
    with open("data/agriculture_scheme_details.json", "r", encoding="utf-8") as file:
        schemes = json.load(file)

    print("Total schemes loaded:", len(schemes))

    # Call the function
    documents = create_documents(schemes)

    print("Total LangChain documents created:", len(documents))

    # Display the first document
    print("\nFirst Document:")
    print(documents[0])
