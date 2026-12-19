from dotenv import load_dotenv
load_dotenv()

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector_store = Chroma(persist_directory="chroma-db-new", embedding_function=embeddings)

retriever = vector_store.as_retriever(search_type="mmr", search_kwargs={"k": 3,
"fetch_k": 10,
"lambda_mult": 0.5}) 

llm = ChatGroq(model="qwen/qwen3.8-27b")
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful assistant that answers questions based on the provided context.
Context:
{context}""",
    ),
    ("human", "{question}"),
])
print("==========RAG Search Results:==========")
    
print("press 0 to exit")

while True:
    query = input("You : ")
    if query == "0":
        break
    docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in docs])
    final_prompt = prompt.invoke({"context": context, "question": query})    
    response = llm.invoke(final_prompt.to_messages())
    print("AI: " + response.content)