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
                "SONARQUBE_URL",
                "-e",
                "SONARQUBE_ORG",
                "-e",
                "SONARQUBE_TOKEN",
                "mcp/sonarqube"
          ],
            env= {
                        "SONARQUBE_URL": os.getenv("SONARQUBE_URL"),
                        "SONARQUBE_ORG": os.getenv("SONARQUBE_ORG"),
                        "SONARQUBE_TOKEN": os.getenv("SONARQUBE_TOKEN")
            }
        ),
        tool_filter=lambda tool, index: tool.name != "change_sonar_issue_status"
    )
    print("MCP Toolset created successfully")
    return tools

async def get_agent_async():
    sonarqube_tool = await get_tools_async()
    root_agent = Agent(
        name="sonarqube_agent",
        model="gemini-2.0-flash",
        description=(
            "Agent that performs code analysis asked using sonarqube tool."
        ),
        instruction=(
            "you will do or read code analysis sonarqube mcp tool."
        ),
        tools=[sonarqube_tool],
    )
    return root_agent

async def main():
    return await get_agent_async()
root_agent = asyncio.run(main())