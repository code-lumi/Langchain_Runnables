from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableSequence, RunnablePassthrough, RunnableLambda
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model = "openai/gpt-oss-20b")

prompt1 = PromptTemplate(
    template="Write a joke on {topic}",
    input_variables=['topic']
)

def word_count(text):
    return len(text.split())

parser = StrOutputParser()

joke_gen = RunnableSequence(prompt1, model, parser)

paralle_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(word_count)
})

final_chain = RunnableSequence(joke_gen, paralle_chain)

result = final_chain.invoke({'topic': 'AI'})
print(result)