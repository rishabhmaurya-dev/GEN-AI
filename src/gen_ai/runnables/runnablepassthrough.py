
# RunnablePassthrough ka kaam bilkul simple hai: yeh apne input ko bina kisi change ke seedha aage (output mein) pass kar deta hai.

# Iska sabse bada use tab hota hai jab aap RunnableParallel ke saath kisi ek key ko transform karna chahte hain (jaise retriever se context nikalna), aur doosri key (original question) ko same to same aage bhejna chahte hain.

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnablePassthrough

# model
model = ChatGroq(model="qwen/qwen3.8-27b",max_tokens=300)

# output parser
parser = StrOutputParser()
 
#1 prompt template
code_prompt = ChatPromptTemplate.from_messages([("system", "You are a code generator assistant."),
("human", "{topic}")])

explain_prompt = ChatPromptTemplate.from_messages([("system", "You are an explanation assistant."),
("human", "{topic}")])


seq = code_prompt | model | parser

seq2 = RunnableParallel({
    "code": RunnablePassthrough() | code_prompt | model | parser,
    "explain": RunnablePassthrough() | explain_prompt | model | parser
})

chain = seq | seq2

res = chain.invoke({"topic": "Write a Python function to calculate the factorial of a number."})



print(res["code"])
print("=====================================================================")
print(res["explain"])