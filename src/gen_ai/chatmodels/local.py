from dotenv import load_dotenv

load_dotenv()

from langchain_huggingface import ChatHuggingFace ,HuggingFacePipeline
llm =HuggingFacePipeline.from_model_id(
  model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
  task="text-generation",
  pipeline_kwargs=dict(
    max_length=512,
    do_sample=False,
    repetition_penalty=1.03,
  )
)
model = ChatHuggingFace(llm=llm)

res = model.invoke('what is cricket?')
print(res.content)