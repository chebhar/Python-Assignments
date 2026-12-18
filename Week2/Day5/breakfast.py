from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=api_key,
    temperature=0
)
prompt = """
Give me exactly 5 healthy breakfast ideas.
Present them as a numbered list, one idea per line.
Do not include any introduction or preamble.
"""

response = llm.invoke(prompt)
print(response.content)