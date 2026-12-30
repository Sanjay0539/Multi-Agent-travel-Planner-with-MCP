import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

AVIATIONSTACK_API_KEY = os.getenv("AVIATIONSTACK_API_KEY")
AVIATIONSTACK_PYTHON = (
    Path(__file__).resolve().parent
    / "aviationstack-mcp"
    / ".venv"
    / "Scripts"
    / "python.exe"
)

client = MultiServerMCPClient(
    {
        "aviationstack": {
            "transport": "stdio",
            "command": str(AVIATIONSTACK_PYTHON),
            "args": [
                "-m",
                "aviationstack_mcp",
                "mcp",
                "run"
            ],
            "env": {
                "AVIATIONSTACK_API_KEY": AVIATIONSTACK_API_KEY  

            }
        }
    }
)

import asyncio
async def main():
    tools = await client.get_tools()

    print("\n Available MCP Tools:\n")

    for tool in tools:
        print(tool.name)

asyncio.run(main())