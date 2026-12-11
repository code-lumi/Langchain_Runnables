from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b")

response = llm.invoke("What is Chemistry")

print(response.content)