from pydantic import BaseModel
from agents import Agent 

#depends on how much you can afford
NUMBER_OF_SEARCHES = 7

INSTRUCTIONS = (
    f"You are a research planner. Given a query, output exactly {NUMBER_OF_SEARCHES} web search terms "
    "that together cover the topic comprehensively. Prefer specific, targeted queries over broad ones. "
    "Avoid redundant or overlapping searches." 
)


class WebSearchItem(BaseModel):
    reason: str 
    "Why this search is necessary."
    query: str 
    "The search term to use for this query."


class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem]
    "List of web searches to perform."


planner_agent = Agent(
    name="PlannerAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=WebSearchPlan,
)

