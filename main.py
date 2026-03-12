import asyncio
from dotenv import load_dotenv 
from src.research_manager import ResearchManager

load_dotenv(override=True)

async def main():
    query = input("Give me a research on humanity work on going to mars:")

    async for chunk in ResearchManager().run(query):
        print(chunk)

if __name__ == "__main__":
    asyncio.run(main()) 

