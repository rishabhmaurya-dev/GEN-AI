from dotenv import load_dotenv

load_dotenv()

# from langchain.chat_models import init_chat_model

# model = init_chat_model("qwen/qwen3.8-27b", model_provider="groq")

# res = model.invoke("Hello, how are you?")
# print(res.content)
# .............................................

from langchain_groq import ChatGroq

model = ChatGroq(model="qwen/qwen3.8-27b")

response = model.invoke("Why do parrots talk?")
print(response.content)