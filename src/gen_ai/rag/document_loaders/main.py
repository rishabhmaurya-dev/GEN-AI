# from dotenv import load_dotenv
# load_dotenv()
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
  
# data = PyPDFLoader(r"C:\Users\LENOVO\OneDrive\Desktop\gen-ai\src\gen_ai\rag\document_loaders\fwd.pdf")
# docs = data.load()

# template = ChatPromptTemplate.from_messages([
#     ("system", "You are a helpful assistant THAT SUMMARIZES the content of the provided PDF document. Please provide a concise summary of the key points and information contained within the document. If the document contains multiple sections or topics, please summarize each section separately. If there are any important figures, statistics, or data points mentioned in the document, please include them in your summary. Please ensure that your summary is clear, accurate, and easy to understand."),
#     ("user", "Please summarize the following PDF content: {data}")
# ])

# model = ChatGroq(model="qwen/qwen3.8-27b", temperature=0)
# prompt = template.format_messages(data={"docs": docs[0].page_content})


# res = model.invoke(prompt)
# print(res.content)




from dotenv import load_dotenv
load_dotenv()
from langchain_community.document_loaders import PyPDFLoader
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
  
data = PyPDFLoader(r"C:\Users\LENOVO\OneDrive\Desktop\gen-ai\src\gen_ai\rag\document_loaders\fwd.pdf")
docs = data.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=1)

chunks = splitter.split_documents(docs)


template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant THAT SUMMARIZES the content of the provided PDF document. Please provide a concise summary of the key points and information contained within the document. If the document contains multiple sections or topics, please summarize each section separately. If there are any important figures, statistics, or data points mentioned in the document, please include them in your summary. Please ensure that your summary is clear, accurate, and easy to understand."),
    ("user", "Please summarize the following PDF content: {data}")
])

model = ChatGroq(model="qwen/qwen3.8-27b", temperature=0)
prompt = template.format_messages(data={"docs": docs[0].page_content})


res = model.invoke(prompt)
print(res.content)
