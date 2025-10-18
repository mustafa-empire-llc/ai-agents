import asyncio
from dotenv import load_dotenv

from google.adk.agents import Agent
from google.adk.tools.mcp_tool import McpToolset
from mcp import StdioServerParameters

# Load environment variables
load_dotenv()


async def get_tools_async():
    """Get tools from MCP Server"""
    tools = McpToolset(
        connection_params=StdioServerParameters(
            command='docker',
            args=[
                "run",
                "-i",
                "--rm",
                "mcp/playwright"
          ]
        ),
    )
    print("MCP Toolset created successfully")
    return tools

async def get_agent_async():
    tools = await get_tools_async()
    root_agent = Agent(
        name="browser_agent",
        model="gemini-2.0-flash",
        description=(
            "Agent that performs browser operation asked using playwright tool."
        ),
        instruction=(
            "you will navigate to the page requested using the playwright mcp tool."
        ),
        tools=[tools],
    )
    return root_agent

async def main():
    return await get_agent_async()
root_agent = asyncio.run(main())