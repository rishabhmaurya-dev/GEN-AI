from dotenv import load_dotenv
load_dotenv()

from typing import List, Optional
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich.prompt import Prompt
from rich.syntax import Syntax
from rich import box

console = Console()
model = ChatGroq(model="qwen/qwen3.8-27b", temperature=0)


# ── Pydantic Model ──────────────────────────────────────────────────
class CricketMatchData(BaseModel):
    match_format: Optional[str] = Field(None, description="T20I, ODI, or Test")
    series_status: Optional[str] = Field(None, description="e.g., 2-1 in 5-match series")
    match_date: Optional[str] = Field(None, description="YYYY-MM-DD format")
    venue: Optional[str] = None
    city: Optional[str] = None
    winner: Optional[str] = None
    loser: Optional[str] = None
    win_margin: Optional[str] = None
    teams: List[str] = Field(default_factory=list, description="e.g., ['India: 189/6 (20 overs)', 'Australia: 177/8']")
    top_batters: List[str] = Field(default_factory=list, description="e.g., ['Virat: 58 (34 balls, 6 fours, 2 sixes)']")
    top_bowlers: List[str] = Field(default_factory=list, description="e.g., ['Jasprit Bumrah: 4/21']")
    player_of_the_match: Optional[str] = None
    next_match_city: Optional[str] = None
    next_match_date: Optional[str] = Field(None, description="YYYY-MM-DD format")


parser = PydanticOutputParser(pydantic_object=CricketMatchData)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Extract structured cricket match information from unstructured commentary or report. "
        "Only use facts explicitly stated in the text.\n{instructions}",
    ),
    ("human", "{match_text}"),
])


def safe_val(val: Optional[str]) -> str:
    return val if val else "[dim]Not mentioned[/dim]"


def render_dashboard(data: CricketMatchData) -> None:
    console.print()

    # 1. Winner / Result Spotlight Banner
    result_text = (
        f"[bold green]WINNER:[/bold green] [bold white]{safe_val(data.winner)}[/bold white]   "
        f"[dim]|[/dim]   [bold red]LOSER:[/bold red] {safe_val(data.loser)}\n"
        f"[bold yellow]MARGIN:[/bold yellow] {safe_val(data.win_margin)}   "
        f"[dim]|[/dim]   [bold magenta]POTM:[/bold magenta] {safe_val(data.player_of_the_match)}"
    )
    console.print(
        Panel(
            result_text,
            title=f"[bold green]MATCH RESULT ({safe_val(data.match_format)})[/bold green]",
            border_style="green",
            box=box.DOUBLE,
            padding=(1, 2),
        )
    )

    # 2. Match Overview Table
    info_table = Table(
        title="[bold cyan]Match Details[/bold cyan]",
        box=box.ROUNDED,
        border_style="cyan",
        show_header=False,
        expand=True,
    )
    info_table.add_column("Field", style="bold cyan", no_wrap=True)
    info_table.add_column("Value", style="white")

    info_table.add_row("Format", safe_val(data.match_format))
    info_table.add_row("Series Status", safe_val(data.series_status))
    info_table.add_row("Match Date", safe_val(data.match_date))
    info_table.add_row("Venue", safe_val(data.venue))
    info_table.add_row("City", safe_val(data.city))

    # 3. Teams Scoreboard Table
    teams_table = Table(
        title="[bold green]Team Scores[/bold green]",
        box=box.ROUNDED,
        border_style="green",
        show_header=False,
        expand=True,
    )
    teams_table.add_column("Team Score", style="bold white")
    if data.teams:
        for team in data.teams:
            teams_table.add_row(f"• {team}")
    else:
        teams_table.add_row("[dim]Not mentioned[/dim]")

    # Side-by-side layout
    console.print(Columns([info_table, teams_table], expand=True, equal=True))

    # 4. Top Batters Table
    bat_table = Table(
        title="[bold yellow]Top Batters[/bold yellow]",
        box=box.SIMPLE_HEAVY,
        border_style="yellow",
        expand=True,
    )
    bat_table.add_column("#", style="dim", width=3)
    bat_table.add_column("Performance", style="white")
    if data.top_batters:
        for i, batter in enumerate(data.top_batters, 1):
            bat_table.add_row(str(i), batter)
    else:
        bat_table.add_row("-", "[dim]Not mentioned[/dim]")

    # 5. Top Bowlers Table
    bowl_table = Table(
        title="[bold magenta]Top Bowlers[/bold magenta]",
        box=box.SIMPLE_HEAVY,
        border_style="magenta",
        expand=True,
    )
    bowl_table.add_column("#", style="dim", width=3)
    bowl_table.add_column("Performance", style="white")
    if data.top_bowlers:
        for i, bowler in enumerate(data.top_bowlers, 1):
            bowl_table.add_row(str(i), bowler)
    else:
        bowl_table.add_row("-", "[dim]Not mentioned[/dim]")

    console.print(Columns([bat_table, bowl_table], expand=True, equal=True))

    # 6. Next Match Bar
    console.print(
        Panel(
            f"[bold cyan]Next Match City:[/bold cyan] {safe_val(data.next_match_city)}    "
            f"[dim]|[/dim]    [bold cyan]Next Match Date:[/bold cyan] {safe_val(data.next_match_date)}",
            title="[bold white]UPCOMING[/bold white]",
            border_style="bright_black",
            box=box.ROUNDED,
            padding=(0, 2),
        )
    )


# ── App Header ──────────────────────────────────────────────────────
console.print(
    Panel(
        "[bold green]CRICKET MATCH DATA EXTRACTOR[/bold green]\n"
        "[dim]Powered by Groq + LangChain + Pydantic + Rich[/dim]",
        border_style="green",
        box=box.HEAVY,
        expand=False,
    )
)

paragraph = Prompt.ask("\n[bold cyan]Paste unstructured match commentary[/bold cyan]").strip()

if not paragraph:
    console.print("[bold red]No commentary entered. Exiting.[/bold red]")
else:
    final_prompt = prompt.invoke({
        "match_text": paragraph,
        "instructions": parser.get_format_instructions(),
    })

    with console.status("[bold green]Analyzing commentary & extracting stats...[/bold green]", spinner="dots"):
        response = model.invoke(final_prompt)

    try:
        parsed_data: CricketMatchData = parser.parse(response.content)
        render_dashboard(parsed_data)
    except Exception as e:
        console.print(f"\n[bold red]Parsing Error:[/bold red] {e}\n")
        console.print(
            Panel(
                Syntax(response.content, "json", theme="monokai", word_wrap=True),
                title="[bold yellow]Raw Model Output[/bold yellow]",
                border_style="yellow",
            )
        )