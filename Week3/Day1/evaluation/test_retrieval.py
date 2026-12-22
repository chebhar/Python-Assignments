import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root / "ingestion"))

from hybrid_retriever import hybrid_search

query = "What subsidies are available for farmers?"

results = hybrid_search(
    query,
    k=5,
    candidate_k=20
)
print("DEBUG: Test retrieval script is running")
print("DEBUG: Number of results:", len(results))
print("Total results returned:", len(results))

for index, (document, score) in enumerate(results, start=1):
    print(f"\n{'=' * 50}")
    print(f"Result {index}")
    print("Scheme:", document.metadata.get("scheme_name"))
    print("Score:", score)
    print("Content:", document.page_content)