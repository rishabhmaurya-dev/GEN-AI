from dotenv import load_dotenv
load_dotenv()
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

search_tool = TavilySearchResults(max_result=5)

model = ChatGroq(model="qwen/qwen3.8-27b",max_tokens=600)
parser = StrOutputParser()

prompt = ChatPromptTemplate.from_template(
    """You are a helpful assistant that summarizes the following news into clear bullet points.{news}""")

chain = prompt | model | parser

res = search_tool.run("what is today date?")

result = chain.invoke({"news": res})

print(result)