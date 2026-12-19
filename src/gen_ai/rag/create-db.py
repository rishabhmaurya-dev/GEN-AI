#load pdf
#split into chunks
#create the embeddings
#store into chroma db

# retrievers =  A retriever in LangChain is a standardized interface that takes a user's query (string) and returns the most relevant documents (List[Document]) from a data source (like your chroma-db vector store). 

      #1 - by data source = retriever   connects with external sources using apis, databases, or other data storage systems to fetch relevant documents based on the user's query.

      #2 - by retrieval strategy (like similarity search, keyword search, MMR(maximun marginal relevance), MultiQuery etc.)

from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

#load pdf
 
data = PyPDFLoader(r"C:\Users\LENOVO\OneDrive\Desktop\gen-ai\src\gen_ai\rag\document_loaders\fwd.pdf")
docs = data.load()

# split into chunks

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=1)

chunks = splitter.split_documents(docs)

# create the embeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma.from_documents(documents=chunks,
embedding=embeddings,persist_directory="chroma-db-new" )