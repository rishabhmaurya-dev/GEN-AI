
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


model = ChatGroq(model="qwen/qwen3.8-27b")
 
prompt = ChatPromptTemplate.from_messages(
  ("system", """You are an expert sports data extraction engine. Your task is to accurately extract structured match information from the provided unstructured cricket commentary or report.

Rules:
1. Extract ONLY facts explicitly stated in the text. Do NOT guess, infer, or calculate missing values.
2. If any field is not mentioned in the text, set its value to null (or an empty list [] for arrays).
3. Return numbers as integers/floats (e.g., runs: 58, overs: 20.0) and dates in ISO format (YYYY-MM-DD) when the full date is available.
4. Preserve player and team names exactly as written in the report.

Required Output Schema (JSON):
{
  "match_format": "string | null (e.g., T20I, ODI, Test)",
  "series_status": "string | null (e.g., 2-1 in 5-match series)",
  "match_date": "string | null (YYYY-MM-DD)",
  "venue": "string | null",
  "city": "string | null",
  "winner": "string | null",
  "loser": "string | null",
  "win_margin": "string | null (e.g., 12 runs, 5 wickets)",
  "teams": [
    {
      "name": "string",
      "score": "integer | null",
      "wickets": "integer | null",
      "overs": "float | null"
    }
  ],
  "top_batters": [
    {
      "name": "string",
      "runs": "integer | null",
      "balls": "integer | null",
      "fours": "integer | null",
      "sixes": "integer | null"
    }
  ],
  "top_bowlers": [
    {
      "name": "string",
      "wickets": "integer | null",
      "runs_conceded": "integer | null",
      "overs": "float | null"
    }
  ],
  "player_of_the_match": "string | null",
  "next_match_city": "string | null",
  "next_match_date": "string | null (YYYY-MM-DD)"
}

Unstructured Match Text:
{match_text}""")
)
final_prompt = prompt.invoke({"match_text": paragraph})
response = model.invoke(final_prompt)
print(response.content) 