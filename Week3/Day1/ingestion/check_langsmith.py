
import os
from dotenv import load_dotenv
from langsmith import Client

load_dotenv()

client = Client()

print("\n1. CHECKING LANGSMITH CONNECTION")

try:
    projects = list(
        client.list_projects(
            name_contains="TN_Scheme_RAG",
            limit=10
        )
    )

    if projects:
        print("Project found!")

        for project in projects:
            print("Project name:", project.name)
            print("Project ID:", project.id)

            print("\n2. CHECKING TRACES")

            runs = list(
                client.list_runs(
                    project_name=project.name,
                    limit=5
                )
            )

            print("Number of runs retrieved:", len(runs))

            for run in runs:
                print("Run:", run.name)

    else:
        print("Project not found in LangSmith.")

except Exception as error:
    print("LangSmith API error:", repr(error))
