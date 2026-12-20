from langchain.tools import tool

@tool
def get_greeting(name:str) -> str:

  """Generate a greeting message for a user"""

  return f"Hello {name}, Welcome to AI tool"

result = get_greeting.invoke({"name" : "rishabh"})

print(result)
print(f"Name : {get_greeting.name}")
print(f"Description : {get_greeting.description}")
print(f"args : {get_greeting.args}")