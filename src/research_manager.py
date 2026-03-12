import asyncio 
from agents import Runner, trace, gen_trace_id
from search_agent import search_agent
from planner_agent import planner_agent, WebSearchItem, WebSearchPlan
from writer_agent import writer_agent, ReportData
from push_agent import push_agent


class ResearchManager:
    async def run(self, query: str):
        """Run the deep research process, yielding status updates and the final report."""
        trace_id = gen_trace_id()
        with trace("Research trace",  trace_id=trace_id):
            yield f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"

            yield "Planning searches..."
            search_plan = await self.plan_searches(query)
            yield f"Planned {len(search_plan.searches)} searches. Searching the web..."

            search_results = await self.perform_searches(search_plan)
            yield f"Completed {len(search_results)} searches. Writing report..."

            report = await self.write_report(query, search_results)
            yield "Report written. Sending notification..."

            await self.send_notification(report)
            yield "Done! Research complete."

            yield report.markdown_report





    async def plan_searches(self, query: str) -> WebSearchPlan:
        """Use the PlannerAgent to generate a comprehensive search plan for the given query."""
        result = await Runner.run(
            planner_agent, 
            f"Query: {query}",
        )
        return result.final_output_as(WebSearchPlan)
  



    async def perform_searches(self, search_plan: WebSearchPlan) -> list[str]:
        """Perform all searches concurrently and return results."""
        tasks = [asyncio.create_task(self.search(item)) for item in search_plan.searches]
        results = []
        num_completed = 0

        for task in asyncio.as_completed(tasks):
            result = await task 
            num_completed += 1
            print(f"Searching... {num_completed}/{len(tasks)} completed.")
            if result is not None:
                results.append(result)
        return results




    async def search(self, item: WebSearchItem) -> str | None:
        """Perform a single search and return the summary."""
        try: 
            result = await Runner.run(
                search_agent, 
                f"Search term: {item.query}\nReason: {item.reason}"
            )
            return str(result.final_output)
        except Exception as e: 
            print(f"Search failed for query '{item.query}': {e}")
            return None




    async def write_report(self, query: str, search_results: list[str]) -> ReportData:
        """Synthesize search results into a full report."""
        formatted = "\n\n".join(
            f"--- Result {i+1} ---\n{r}" for i, r in enumerate(search_results)
        )
        result = await Runner.run(
            writer_agent, 
            f"Original query: {query}\n\nResearch findings:\n{formatted}"
        )
        return result.final_output_as(ReportData)
    



    async def send_notification(self, report: ReportData) -> None:
        """Send a desktop notification with the report summary."""
        await Runner.run(push_agent, report.summary)