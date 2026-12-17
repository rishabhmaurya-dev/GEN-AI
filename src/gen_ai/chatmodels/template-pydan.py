from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel,Field
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
model = ChatGroq(model="qwen/qwen3.8-27b")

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
  ("system","""Extract structured cricket match information from unstructured commentary or report. Follow these rules:{instructions}"""),("human", "{match_text}")]
)
paragraph = input("Enter the unstructured cricket commentary or report: ")
final_prompt = prompt.invoke({"match_text": paragraph, "instructions": parser.get_format_instructions()})
response = model.invoke(final_prompt)
print(response.content) 