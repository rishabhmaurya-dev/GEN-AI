from dotenv import load_dotenv
load_dotenv()
from langchain_community.vectorstores import Chroma

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_core.documents import Document
docs = [
  Document(page_content="python is widely used in artificial intelligence",metadata={"source": "Ai-book"}),
  Document(page_content="pandas is used for data analysis in python",metadata={"source": "da-book"}),
  Document(page_content="neural network are used in deep learning",metadata={"source": "dl-book"})
]

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma.from_documents(documents=docs,
embedding=embeddings,
persist_directory="chroma-db"
)

result = vectorstore.similarity_search("what is used for data analysis",k=2)
for i in result:
    print(i.page_content,i.metadata)

