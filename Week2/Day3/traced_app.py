from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model="gpt-4o-mini")
prompts = ["Explain in 2 sentences about langchain", "Can langchain be used with other programming languages other than python", "what is the difference between a document loader and ingestion"]
for p in prompts:
    print(llm.invoke(p).content)