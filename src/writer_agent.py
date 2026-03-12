from pydantic import BaseModel
from agents import Agent

INSTRUCTIONS = (
    "You are a senior researcher writing a detailed report based on a query and research summaries provided.\n"
    "First, outline the report structure. Then write the full report following that outline.\n"
    "Requirements:\n"
    "- Markdown format\n"
    "- Minimum 1000 words, aim for 5-10 pages\n"
    "- Use headers, subheaders, and bullet points where appropriate\n"
    "- Be analytical, not just descriptive — draw connections and conclusions\n"
    "- No filler or padding, every sentence should add value and don't waste my cost on extra tokens."
)

class ReportData(BaseModel):
    short_summary: str
    """2-3 sentence summary of key findings."""
    markdown_report: str
    """Full report in markdown, minimum 1000 words."""
    follow_up_questions: list[str]
    """3-5 specific, actionable follow-up research questions."""

writer_agent = Agent(
    name="WriterAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o",  # worth paying more for this task. Its writing quality content.
    output_type=ReportData,
)