from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import WebBaseLoader
url = "https://no-js.dev/"
data = WebBaseLoader(url)
docs = data.load()
print(docs[0].page_content)