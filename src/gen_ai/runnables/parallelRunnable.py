from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableLambda

#1 prompt template
short_prompt = ChatPromptTemplate.from_template("Explain the following text in 1-2 lines: {topic}")

long_prompt = ChatPromptTemplate.from_template("Explain the following text in detail : {topic}")

#2  model
model = ChatGroq(model="qwen/qwen3.8-27b",max_tokens=300)

#output parser
parser = StrOutputParser()
 

chain = RunnableParallel({
          "short":RunnableLambda(lambda x: x["short"]) | short_prompt | model | parser,
         "long": RunnableLambda(lambda x: x["long"]) | long_prompt | model | parser}
)
res = chain.invoke({"short": {"topic": "llm"}, "long": {"topic": "machine learning"}})

print(res["short"])
print("=====================================================================")
print(res["long"])