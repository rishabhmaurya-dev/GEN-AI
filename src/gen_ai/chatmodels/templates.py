# from dotenv import load_dotenv
# load_dotenv()

# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate

# model = ChatGroq(model="qwen/qwen3.8-27b")
 
# prompt = ChatPromptTemplate.from_messages([
#     (
#         "human",
#         """You are an expert sports data extraction engine. Extract the required match details from the provided unstructured cricket commentary or report.

# Rules:
# 1. Extract ONLY facts explicitly stated in the text. Do NOT guess, infer, or calculate missing values.
# 2. If any field is not mentioned in the text, write "Not mentioned".
# 3. Format dates as YYYY-MM-DD when the full date is available.
# 4. Preserve player and team names exactly as written in the report.
# 5. Output ONLY in the exact plain-text template below—do NOT use JSON, code blocks, or extra commentary.

# Match Overview:
# - Match Format: <value>
# - Series Status: <value>
# - Match Date: <value>
# - Venue: <value>
# - City: <value>
# - Winner: <value>
# - Loser: <value>
# - Win Margin: <value>

# Teams:
# - <Team Name>: <Score>/<Wickets> (<Overs> overs)

# Top Batters:
# - <Name>: <Runs> runs off <Balls> balls (<Fours> fours, <Sixes> sixes)

# Top Bowlers:
# - <Name>: <Wickets>/<Runs Conceded> in <Overs> overs

# Highlights & Next Match:
# - Player of the Match: <value>
# - Next Match City: <value>
# - Next Match Date: <value>

# Unstructured Match Text:
# # {match_text}"""
# #     )
# # ])
# # paragraph = input("Enter the unstructured cricket match commentary or report: ")

# # final_prompt = prompt.invoke({"match_text" : paragraph  })

# # response = model.invoke(final_prompt)
# # print(response.content) 

#----------------------------Normal Chat using prompt template with ui------------------------------------------------------------------

# from dotenv import load_dotenv
# load_dotenv()

# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from rich.console import Console
# from rich.panel import Panel
# from rich.markdown import Markdown
# from rich.prompt import Prompt

# console = Console()

# model = ChatGroq(model="qwen/qwen3.8-27b", temperature=0)

# prompt = ChatPromptTemplate.from_messages([
#     (
#         "human",
#         """You are an expert sports data extraction engine. Extract the required match details from the provided unstructured cricket commentary or report.

# Rules:
# 1. Extract ONLY facts explicitly stated in the text. Do NOT guess, infer, or calculate missing values.
# 2. If any field is not mentioned in the text, write "Not mentioned".
# 3. Format dates as YYYY-MM-DD when the full date is available.
# 4. Preserve player and team names exactly as written in the report.
# 5. Output ONLY in the exact plain-text template below—do NOT use JSON, code blocks, or extra commentary.

# Match Overview:
# - Match Format: <value>
# - Series Status: <value>
# - Match Date: <value>
# - Venue: <value>
# - City: <value>
# - Winner: <value>
# - Loser: <value>
# - Win Margin: <value>

# Teams:
# - <Team Name>: <Score>/<Wickets> (<Overs> overs)

# Top Batters:
# - <Name>: <Runs> runs off <Balls> balls (<Fours> fours, <Sixes> sixes)

# Top Bowlers:
# - <Name>: <Wickets>/<Runs Conceded> in <Overs> overs

# Highlights & Next Match:
# - Player of the Match: <value>
# - Next Match City: <value>
# - Next Match Date: <value>

# Unstructured Match Text:
# {match_text}"""
#     )
# ])

# # Header Banner
# console.print(
#     Panel(
#         "[bold green]Cricket Match Data Extractor[/bold green]\n"
#         "[dim]Paste unstructured match commentary below to extract clean stats.[/dim]",
#         border_style="green",
#         expand=False,
#     )
# )

# paragraph = Prompt.ask("\n[bold cyan]Enter match commentary[/bold cyan]").strip()

# if not paragraph:
#     console.print("[bold red]No text entered. Exiting.[/bold red]")
# else:
#     final_prompt = prompt.invoke({"match_text": paragraph})

#     with console.status("[bold green]Extracting match data...[/bold green]", spinner="dots"):
#         response = model.invoke(final_prompt)

#     console.print("\n")
#     console.print(
#         Panel(
#             Markdown(response.content),
#             title="[bold green]Extracted Match Summary[/bold green]",
#             title_align="left",
#             border_style="green",
#             padding=(1, 2),
#         )
#     )

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.prompt import Prompt

console = Console()

model = ChatGroq(model="qwen/qwen3.8-27b", temperature=0)

prompt = ChatPromptTemplate.from_messages([
    (
        "human",
        """You are an expert sports data extraction engine. Extract the required match details from the provided unstructured cricket commentary or report.

Rules:
1. Extract ONLY facts explicitly stated in the text. Do NOT guess, infer, or calculate missing values.
2. If any field is not mentioned in the text, write "Not mentioned".
3. Format dates as YYYY-MM-DD when the full date is available.
4. Preserve player and team names exactly as written in the report.
5. Output ONLY in the exact plain-text template below—do NOT use JSON, code blocks, or extra commentary.

Match Overview:
- Match Format: <value>
- Series Status: <value>
- Match Date: <value>
- Venue: <value>
- City: <value>
- Winner: <value>
- Loser: <value>
- Win Margin: <value>

Teams:
- <Team Name>: <Score>/<Wickets> (<Overs> overs)

Top Batters:
- <Name>: <Runs> runs off <Balls> balls (<Fours> fours, <Sixes> sixes)

Top Bowlers:
- <Name>: <Wickets>/<Runs Conceded> in <Overs> overs

Highlights & Next Match:
- Player of the Match: <value>
- Next Match City: <value>
- Next Match Date: <value>

Unstructured Match Text:
{match_text}"""
    )
])

# Header Banner
console.print(
    Panel(
        "[bold green]Cricket Match Data Extractor[/bold green]\n"
        "[dim]Paste unstructured match commentary below to extract clean stats.[/dim]",
        border_style="green",
        expand=False,
    )
)

paragraph = Prompt.ask("\n[bold cyan]Enter match commentary[/bold cyan]").strip()

if not paragraph:
    console.print("[bold red]No text entered. Exiting.[/bold red]")
else:
    final_prompt = prompt.invoke({"match_text": paragraph})

    with console.status("[bold green]Extracting match data...[/bold green]", spinner="dots"):
        response = model.invoke(final_prompt)

    console.print("\n")
    console.print(
        Panel(
            Markdown(response.content),
            title="[bold green]Extracted Match Summary[/bold green]",
            title_align="left",
            border_style="green",
            padding=(1, 2),
        )
    )