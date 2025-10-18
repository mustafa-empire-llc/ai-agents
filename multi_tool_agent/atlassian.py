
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
                "CONFLUENCE_URL",
                "-e",
                "CONFLUENCE_USERNAME",
                "-e",
                "JIRA_URL",
                "-e",
                "JIRA_USERNAME",
                "-e",
                "CONFLUENCE_API_TOKEN",
                "-e",
                "CONFLUENCE_PERSONAL_TOKEN",
                "-e",
                "JIRA_API_TOKEN",
                "-e",
                "JIRA_PERSONAL_TOKEN",
                "mcp/atlassian"
            ],
            env= {
                "CONFLUENCE_URL": os.getenv("CONFLUENCE_URL"),
                "CONFLUENCE_USERNAME": os.getenv("CONFLUENCE_USERNAME"),
                "JIRA_URL": os.getenv("JIRA_URL"),
                "JIRA_USERNAME": os.getenv("JIRA_USERNAME"),
                "CONFLUENCE_API_TOKEN": os.getenv("CONFLUENCE_API_TOKEN"),
                "CONFLUENCE_PERSONAL_TOKEN": os.getenv("CONFLUENCE_PERSONAL_TOKEN"),
                "JIRA_API_TOKEN": os.getenv("JIRA_API_TOKEN"),
                "JIRA_PERSONAL_TOKEN": os.getenv("JIRA_PERSONAL_TOKEN")
            }
        ),
    )
    print("MCP Toolset created successfully")
    return tools

async def get_agent_async():
    atlassian_tool = await get_tools_async()
    root_agent = Agent(
        name="atlassian_agent",
        model="gemini-2.0-flash",
        description=(
            "Agent that performs Jira related tasks."
        ),
        instruction=(
            "you will retrieve the jira tasks using the atlassian_tool."
        ),
        tools=[atlassian_tool],
    )
    return root_agent

async def main():
    return await get_agent_async()
root_agent = asyncio.run(main())