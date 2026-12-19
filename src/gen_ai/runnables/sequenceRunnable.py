# RunnableSequence (LangChain mein LCEL — LangChain Expression Language ka core building block) alag-alag steps—jaise Prompt → LLM → OutputParser—ko ek ke baad ek (chain ki tarah) execute karne ke liye use hota hai.

# Iska matlab hai ki ek step ka output, agle step ka input ban jata h



# ==================== normal llm call ===================
# from dotenv import load_dotenv
# load_dotenv()

# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser


# #1 prompt template
# prompt = ChatPromptTemplate.from_template("Explain the following text in simple terms: {topic}")

# #2  model
# model = ChatGroq(model="qwen/qwen3.8-27b")

# #output parser
# parser = StrOutputParser()
 

# final_prompt = prompt.format_messages(topic="llm")

# response = model.invoke(final_prompt)

# final_output = parser.parse(response.content)

# print(final_output) 


from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


#1 prompt template
prompt = ChatPromptTemplate.from_template("Explain the following text in simple terms: {topic}")

#2  model
model = ChatGroq(model="qwen/qwen3.8-27b")

#output parser
parser = StrOutputParser()

chain = prompt | model | parser 

result = chain.invoke({"topic": "llm"})
# result = chain.invoke("llm")


print(result) 