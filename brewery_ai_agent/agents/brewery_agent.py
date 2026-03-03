from pydantic_ai import Agent 
from tools.brewery_tool import getBreweries, getBrewery

agent = Agent(
    model="openai:gpt-4o",
    system_prompt = "You are an expert brewery agent, who will give data related to top breweries",
    tools = [getBreweries, getBrewery]
)


async def runQueryForBrewery(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end="")
        
    