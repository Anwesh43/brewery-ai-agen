from agents.brewery_agent import runQueryForBrewery
import sys 
import asyncio 

if len(sys.argv) > 1 and __name__ == "__main__":
    prompt = " ".join(sys.argv[1:])
    asyncio.run(runQueryForBrewery(prompt=prompt))
