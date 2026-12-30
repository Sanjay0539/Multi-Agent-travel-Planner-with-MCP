import os 
import asyncio
import sys
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
AVIATIONSTACK_API_KEY = os.getenv("AVIATIONSTACK_API_KEY")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
PROJECT_ROOT = Path(__file__).resolve().parent
AVIATIONSTACK_PYTHON = (
    PROJECT_ROOT
    / "aviationstack-mcp"
    / ".venv"
    / "Scripts"
    / "python.exe"
)
WEATHER_SERVER_PATH = PROJECT_ROOT / "weather_mcp_server.py"

client = MultiServerMCPClient(     # creating mcp and connecting to tavily mcp server
    {
        "tavily": {
            "transport": "streamable_http",
            "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={TAVILY_API_KEY}",
        },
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
        },
        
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

# async def main():                   # defining async function to get tools from mcp server
#     tools = await client.get_tools()
#     print("\n Available MCP Tools:\n")
#     for tool in tools:
#         print(tool.name)

# async def main():                  
#     tools = await client.get_tools()
#     print("\n Available MCP Tools:\n")
#     search_tool = next(
#         tool
#         for tool in tools
#         if tool.name == "tavily_search"
#     )
#     result = await search_tool.ainvoke(
#         {
#             "query":"Best hotels in mysore"
#         }
#     )
#     print(result)

# asyncio.run(main())

# -------------------------------------------------------------------------------

# search_tool = None

# async def initialize_mcp():     # this initialize function is only for tavily search 
#     """
#     Connect to MCP server and discover tools once .
#     """
#     global search_tool

#     if search_tool is not None:
#         return

#     tools = await client.get_tools()

#     print("\n Available MCP Tools:\n")
#     for tool in tools:
#         print(tool.name)

#     search_tool = next(
#         tool
#         for tool in tools
#         if tool.name == "tavily_search"
#     )

search_tool: Any | None = None
aviation_tools: dict[str, Any] = {}

async def initialize_mcp():
    """
    Connect to MCP server and discover tools once .
    """
    global search_tool
    global aviation_tools

    if search_tool is not None and aviation_tools:
        return

    tools = await client.get_tools()

    print("\n Available MCP Tools:\n")
    for tool in tools:
        print(tool.name)

    search_tool = next(
        tool
        for tool in tools
        if tool.name == "tavily_search"
    )

    aviation_tools = {
        tool.name: tool
        for tool in tools
        if tool.name != "tavily_search"
    }

async def tavily_mcp_search(query: str):
    await initialize_mcp()
    if search_tool is None:
        raise RuntimeError("Tavily search tool was not initialized")
    result = await search_tool.ainvoke(
        {
            "query": query
        }
    )
    return result

async def aviation_mcp_call(
    tool_name: str,
    tool_args: dict[str, Any] | None = None,
):
    await initialize_mcp()
    tool = aviation_tools.get(tool_name)
    if tool is None:
        raise LookupError(f"Aviation MCP tool not found: {tool_name}")
    return await tool.ainvoke(tool_args or {})

async def get_airports():
    return await aviation_mcp_call("list_airports")


async def get_airlines():
    return await aviation_mcp_call("list_airlines")


from langchain_groq import ChatGroq

#LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b"
)

###################################
# Destination Extractor
###################################

def extract_destination(query: str):

    prompt = f"""
    Extract only the destination city or country.
    
    Query: {query}

    Return only the destination name.
    """

    response = llm.invoke(prompt)

    return response.content.strip()

weather_tool = None
forecast_tool = None

async def initialize_weather_mcp():

    global weather_tool, forecast_tool

    if weather_tool is not None:
        return

    await initialize_mcp()

    current_weather_tool = aviation_tools.get("get_current_weather")
    current_forecast_tool = aviation_tools.get("get_forecast")
    if current_weather_tool is None or current_forecast_tool is None:
        raise LookupError("Weather MCP tools are unavailable")
    weather_tool = current_weather_tool
    forecast_tool = current_forecast_tool

async def weather_mcp_search(city: str):
    await initialize_weather_mcp()
    if weather_tool is None:
        raise RuntimeError("Current weather tool was not initialized")
    return await weather_tool.ainvoke(
        {
            "city": city
        }
    )

async def forecast_mcp_search(city: str):
    await initialize_weather_mcp()
    if forecast_tool is None:
        raise RuntimeError("Weather forecast tool was not initialized")
    return await forecast_tool.ainvoke(
        {
            "city": city
        }
    )


async def main():
    await initialize_mcp()
    print("\nAvailable MCP tools:\n")
    if search_tool is None:
        raise RuntimeError("Tavily search tool was not initialized")
    print(search_tool.name)
    for tool in aviation_tools.values():
        print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())