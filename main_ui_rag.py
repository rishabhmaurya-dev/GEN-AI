from dotenv import load_dotenv
load_dotenv()

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich import box

console = Console(force_terminal=True, color_system="truecolor")

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector_store = Chroma(persist_directory="chroma-db-new", embedding_function=embeddings)

retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 3, "fetch_k": 10, "lambda_mult": 0.5},
)

llm = ChatGroq(model="qwen/qwen3.8-27b")
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful assistant that answers questions based on the provided context.
Context:
{context}""",
    ),
    ("human", "{question}"),
])

console.print(
    Panel(
        "[bold bright_cyan]RAG Search Results[/bold bright_cyan]\n[bold bright_yellow]press 0 to exit[/bold bright_yellow]",
        border_style="bright_magenta",
        box=box.DOUBLE,
    )
)

while True:
    console.print("[bold bright_cyan]You : [/bold bright_cyan]", end="")
    query = input()
    if query == "0":
        console.print("[bold bright_magenta]Bye![/bold bright_magenta]")
        break
    docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in docs])
    final_prompt = prompt.invoke({"context": context, "question": query})
    response = llm.invoke(final_prompt.to_messages())
    console.print(
        Panel(
            Markdown(response.content),
            title="[bold bright_green]AI[/bold bright_green]",
            border_style="bright_green",
            box=box.ROUNDED,
            padding=(0, 2),
        )
    )