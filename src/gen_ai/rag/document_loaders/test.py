# split by characters
# -----------------------------------------------------
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import CharacterTextSplitter

# splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=1,separator="\n") 
# data = PyPDFLoader(r"C:\Users\LENOVO\OneDrive\Desktop\gen-ai\src\gen_ai\rag\document_loaders\fwd.pdf")
# docs = data.load()
# chunks = splitter.split_documents(docs)

# print(len(chunks))




# split by tokens
# -------------------------------------------------------------
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import TokenTextSplitter

# splitter = TokenTextSplitter(chunk_size=1000, chunk_overlap=1) 
# data = PyPDFLoader(r"C:\Users\LENOVO\OneDrive\Desktop\gen-ai\src\gen_ai\rag\document_loaders\fwd.pdf")
# docs = data.load()
# chunks = splitter.split_documents(docs)

# print(chunks[0].page_content)


#  recursive character text splitter ["/n/n, /n, " ",""]

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=1) 
data = PyPDFLoader(r"C:\Users\LENOVO\OneDrive\Desktop\gen-ai\src\gen_ai\rag\document_loaders\fwd.pdf")
docs = data.load()
chunks = splitter.split_documents(docs)

print(chunks[0].page_content)