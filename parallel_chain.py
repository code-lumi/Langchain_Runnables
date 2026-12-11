from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableSequence
from dotenv import load_dotenv

load_dotenv()

prompt1 = PromptTemplate(
    template="Write a content for linkedin post on {topic}",
    input_variables=['topic']

)

prompt2 = PromptTemplate(
    template="Write an content for twitter post on {topic}",
    input_variables=['topic']
)

model = ChatGroq(model = "openai/gpt-oss-20b")

parser = StrOutputParser()

topic = input("Enter the topic: ")

chain = RunnableParallel({
    "tweet": RunnableSequence(prompt1, model, parser),
    "linkedin":RunnableSequence(prompt2, model, parser)   
})

result = chain.invoke({'topic': topic})
print("\n")
print(result['linkedin'])
print("\n")
print(result['tweet'])


