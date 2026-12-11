from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
from dotenv import load_dotenv


load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

base_prompt = PromptTemplate(
    template="Write a joke on given {topic}",
    input_variables=['topic'],
)

parallel_prompt1 = PromptTemplate(
    template="Explain the joke {explain}",
    input_variables=['explain']
)

parser = StrOutputParser()

topic = input("Enter the topic for joke: ")

joke_gen_chain = RunnableSequence(base_prompt, model, parser)

parallel_chain = RunnableParallel({
    "joke":RunnablePassthrough(),
    "explain": RunnableSequence(parallel_prompt1, model, parser)
})


final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

result = final_chain.invoke({'topic':topic})

print("\n")
print("************************")
print(result['joke'])
print("\n")
print("************************")
print(result['explain'])
