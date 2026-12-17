from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader(r"C:\Users\LENOVO\OneDrive\Desktop\gen-ai\src\gen_ai\rag\document_loaders\fwd.pdf")
docs = data.load()

print(docs[0].page_content)