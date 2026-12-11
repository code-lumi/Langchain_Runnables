from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnablePassthrough, RunnableLambda, RunnableParallel, RunnableBranch
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model ="openai/gpt-oss-20b")

parser = StrOutputParser()

prompt1 = PromptTemplate(
    template= "Write a detailed report on {topic}\n",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template="Summarize the report {text}\n",
    input_variables=['text']
)

gen_report = RunnableSequence(prompt1, model, parser)

summary = RunnableBranch(
    (lambda x: len(x.split())>300, RunnableSequence(prompt2, model, parser)), 
    RunnablePassthrough
)

final_chain = RunnableSequence(gen_report, summary)

result = final_chain.invoke({'topic': 'India and China'})

print(result)