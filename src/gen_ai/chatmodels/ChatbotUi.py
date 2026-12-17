from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.prompt import Prompt

load_dotenv()

console = Console()
model = ChatGroq(model="qwen/qwen3.8-27b")

history = [
    SystemMessage(content="You are a chhapri harami assistant."),
]

# Header Banner
console.print(
    Panel(
        "[bold emerald_green]Groq AI Chatbot[/bold emerald_green]\n"
        "[dim]Type your message below. Enter [bold yellow]0[/bold yellow] to exit.[/dim]",
        border_style="green",
        expand=False,
    )
)

while True:
    prompt = Prompt.ask("\n[bold cyan]You[/bold cyan]").strip()

    if prompt == "0":
        console.print("\n[bold yellow]Bye! Chat ended.[/bold yellow]")
        break

    if not prompt:
        continue

    history.append(HumanMessage(content=prompt))

    with console.status("[bold green]Thinking...[/bold green]", spinner="dots"):
        response = model.invoke(history)

    history.append(AIMessage(content=response.content))

    console.print(
        Panel(
            Markdown(response.content),
            title="[bold green]Bot[/bold green]",
            title_align="left",
            border_style="green",
            padding=(0, 1),
        )
    )

# Clean Chat History Summary on Exit
console.print("\n[bold magenta]── Chat History Summary ──[/bold magenta]")
for msg in history:
    if isinstance(msg, HumanMessage):
        console.print(f"[cyan]You:[/cyan] {msg.content}")
    elif isinstance(msg, AIMessage):
        console.print(f"[green]Bot:[/green] {msg.content}")