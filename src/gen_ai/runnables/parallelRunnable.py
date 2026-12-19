# 1. RunnableParallel (Ek Saath Multiple Kaam Karna)
# Yeh multiple chains ya tasks ko parallel (ek hi time par) run karta hai aur sabke results ko ek dictionary mein return karta hai.

# JavaScript Comparison: Yeh bilkul JavaScript ke Promise.all() jaisa hai—jab 2–3 independent kaam (jaise short summary, pros/cons, aur quiz) ek saath chalane hon taaki time bache, tab RunnableParallel use hota hai.

# Important Rule: Yeh input ko har branch ko copy karke bhejta hai.

# =======================================================


# 2. RunnableLambda (Apna Custom Python Function Chain Mein Jodna)
# Agar aapko chain ke beech mein apna koi bhi normal Python function (jaise text clean karna, word count nikalna, uppercase karna, ya dict se specific key extract karna) run karna ho, toh aap use RunnableLambda mein wrap karke | (pipe) ke saath use kar sakte hain.

# Bina RunnableLambda ke normal Python function ko chain ke beech mein direct nahi daala ja sakta—yeh use ek LangChain Runnable bana deta hai (jisme .invoke(), .batch(), .stream() kaam karte hain).

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableLambda

#1 prompt template
short_prompt = ChatPromptTemplate.from_template("Explain the following text in 1-2 lines: {topic}")

long_prompt = ChatPromptTemplate.from_template("Explain the following text in detail : {topic}")

#2  model
model = ChatGroq(model="qwen/qwen3.8-27b",max_tokens=300)

#output parser
parser = StrOutputParser()
 

chain = RunnableParallel({
          "short":RunnableLambda(lambda x: x["short"]) | short_prompt | model | parser,
         "long": RunnableLambda(lambda x: x["long"]) | long_prompt | model | parser}
)
res = chain.invoke({"short": {"topic": "llm"}, "long": {"topic": "machine learning"}})

print(res["short"])
print("=====================================================================")
print(res["long"])