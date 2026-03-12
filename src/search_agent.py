from agents import Agent, WebSearchTool, ModelSettings

INSTRUCTIONS = (
    "You are a research assistant. Given a search term, search the web and summarize findings in "
    "2-3 paragraphs (~300 words). Be terse — fragments and incomplete sentences are fine. "
    "Prioritize facts, numbers, names, and dates. Skip opinions, ads, and filler. "
    "Output the summary only, no preamble or commentary."
)

search_agent = Agent(
    name="SearchAgent",
    instructions=INSTRUCTIONS,
    tools=[WebSearchTool(search_context_size="low")],
    model="gpt-4o-mini",
    model_settings=ModelSettings(tool_choice="required", temperature=0.1) #research summaries benefit from low temperature and factual output. 
)