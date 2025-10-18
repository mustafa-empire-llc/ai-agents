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
            command='docker',
            args=[
                "run",
                "-i",
                "--rm",
                "-e",
                "STRIPE_SECRET_KEY",
                "mcp/stripe",
                "--tools=all"
            ],
            env= {
                "STRIPE_SECRET_KEY": os.getenv("STRIPE_SECRET_KEY")
            }
        ),
    )
    print("MCP Toolset created successfully")
    return tools

async def get_agent_async():
    stripe_tool = await get_tools_async()
    root_agent = Agent(
        name="stripe_agent",
        model="gemini-2.0-flash",
        description=(
            "Agent that performs Stripe related tasks."
        ),
        instruction=(
            "you will create a stripe customer using the stripe_tool."
        ),
        tools=[stripe_tool],
    )
    return root_agent

async def main():
    return await get_agent_async()
root_agent = asyncio.run(main())