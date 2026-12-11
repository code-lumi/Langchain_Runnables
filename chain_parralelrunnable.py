from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel

load_dotenv()

model= ChatGroq(model="openai/gpt-oss-20b")

prompt1 = PromptTemplate(
    template="Create a tweeter post on {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template="create a linkedin post on {topic}",
    input_variables=['topic']
)

parser = StrOutputParser()

topic = input("Enter the topic: ").strip()

chain = RunnableParallel({
    "tweet": RunnableSequence(prompt1, model, parser),
    "linkedin": RunnableSequence(prompt2, model , parser)
})

result = chain.invoke({'topic': topic})
print(result)