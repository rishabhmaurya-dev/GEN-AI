from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_classic.retrievers.multi_query import MultiQueryRetriever
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

docs = [
  Document(
    page_content="gradient descent is an optimisation used in machine learning"
  ),
  Document(
    page_content="gradient descent minimizes the loss function"
  ),
  Document(
    page_content="gradient descent is an optimisation that minimizes the loss function"
  ),
  Document(
    page_content="Neural networks use gradient descent for training"
  ),
  Document(
    page_content="LLm stands for large language model"
  ),
  Document(
    page_content="CHatgpt is developed by openai in 2022"
  ),
]
embeddings = HuggingFaceEmbeddings()

vector_store = Chroma.from_documents(docs,embedding=embeddings) 

retriever = vector_store.as_retriever()

llm = ChatGroq(model="qwen/qwen3.8-27b")

multi_query_retriever = MultiQueryRetriever.from_llm(
    retriever=retriever,
    llm=llm)

query = "what is gradient descent"

docs = multi_query_retriever.invoke(query)

print("==========MultiQuery Search Results:==========")

for doc in docs:
  print(doc.page_content) 