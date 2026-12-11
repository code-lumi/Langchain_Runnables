from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.8)

prompt = PromptTemplate(
    template="Give the 3 uses of following {product}",
    input_variables=['product'],
)



parser = StrOutputParser()

chain = prompt | llm | parser

product = input("Enter the product: ")

result = chain.invoke({"product": product})

print(f"Uses of {product}: \n", result)


