from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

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

similarity_retriever = vector_store.as_retriever(search_type="similarity",search_kwargs={"k":3})

similarity_docs = similarity_retriever.invoke("what is gradient descent")

print("==========Similarity Search Results:==========")

for doc in similarity_docs:
    print(doc.page_content)
  
print("==========MMR Search Results:==========")

mmr_retriever = vector_store.as_retriever(search_type="mmr",search_kwargs={"k":3})

mmr_docs = mmr_retriever.invoke("what is gradient descent")

for doc in mmr_docs:
    print(doc.page_content)
    