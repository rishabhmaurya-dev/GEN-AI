from dotenv import load_dotenv

load_dotenv()

# ---------------------------Normal Chat Model with normal array memory------------------------------------------------------------------
# from langchain_groq import ChatGroq

# model = ChatGroq(model="qwen/qwen3.8-27b")

# history = []

# print("------------ 0 for Exit -------------")
# while True:
#   prompt = input("You : ")
#   history.append(prompt)
#   if prompt == "0":
#     break
#   response = model.invoke(history)
#   history.append(response.content)
#   print("Bot : ",response.content)

# print("Chat History : ", history)

# ----------------------------Normal Chat Model with normal array memory------------------------------------------------------------------



#----------------- history with role : user , bot [human_msg, ai_msg,system msg]-------------------------------------------------------------

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

model = ChatGroq(model="qwen/qwen3.8-27b")

history = [
  SystemMessage(content="You are a chhapri harami assistant."),
]

print("------------ 0 for Exit -------------")
while True:
  prompt = input("You : ")
  history.append(HumanMessage(content=prompt))
  if prompt == "0":
    break
  response = model.invoke(history)
  history.append(AIMessage(content=response.content))
  print("Bot : ",response.content)

print("Chat History : ", history)

