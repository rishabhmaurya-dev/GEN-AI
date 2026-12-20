from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain.tools import tool
from rich import print

# creating a tool

def get_text_length(text: str) -> int:
  """Returns the number of character in a given text"""
  return len(text)

model = ChatGroq(model="qwen/qwen3.8-27b")

# tool binding

llm_with_tool = model.bind_tools([get_text_length])

result = model.invoke("hello")
result2 = llm_with_tool.invoke("hello")

print(result)
print("======================================================")
print(result2)