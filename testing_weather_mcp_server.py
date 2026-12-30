import os
import sys
from pathlib import Path
from dotenv import load_dotenv

import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
WEATHER_SERVER_PATH = Path(__file__).resolve().with_name("weather_mcp_server.py")

client = MultiServerMCPClient(
    {
        "weather": {
            "transport": "stdio",
            "command": sys.executable,
            "args": [
                str(WEATHER_SERVER_PATH)
            ],
            "env": {
                "OPENWEATHER_API_KEY": OPENWEATHER_API_KEY 

            }
        }
    }
)

#tool discovering

async def main():
    print("Loading tools...")
    tools = await client.get_tools()

    print("\nTools Loaded!\n")

    for tool in tools:
        print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())