import asyncio
import os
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
            command='npx',
            args=[
                "-y",
                "@modelcontextprotocol/server-slack"
          ],
            env= {
        "SLACK_BOT_TOKEN": os.getenv("SLACK_BOT_TOKEN"),
        "SLACK_TEAM_ID": os.getenv("SLACK_TEAM_ID"),
        "SLACK_CHANNEL_IDS": os.getenv("SLACK_CHANNEL_IDS")
      }
        )
    )
    print("MCP Toolset created successfully")
    return tools

async def get_agent_async():
    slack_tool = await get_tools_async()
    root_agent = Agent(
        name="slack_agent",
        model="gemini-2.0-flash",
        description=(
            "Agent that performs slack operations asked using slack tool."
        ),
        instruction=(
            "you will list messages from slack."
        ),
        tools=[slack_tool],
    )
    return root_agent

async def main():
    return await get_agent_async()
root_agent = asyncio.run(main())