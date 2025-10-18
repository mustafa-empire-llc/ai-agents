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
    # Get the current directory for the Firebase config
    current_dir = os.path.dirname(os.path.abspath(__file__))

    tools = McpToolset(
        connection_params=StdioServerParameters(
            command='npx',
            args=[
                "-y",
                "firebase-tools@latest",
                "mcp"
            ],
            env={
                # Add Firebase configuration from environment variables
                "FIREBASE_PROJECT_ID": os.getenv("FIREBASE_PROJECT_ID"),
                # Optionally add these if needed
                "FIREBASE_TOKEN": os.getenv("FIREBASE_TOKEN"),
            }
        ),
    )
    print("Firebase MCP Toolset created successfully")
    return tools


async def get_agent_async():
    firebase_tool = await get_tools_async()
    root_agent = Agent(
        name="firebase_agent",  # Fixed: was "stripe_agent"
        model="gemini-2.0-flash",
        description=(
            "Agent that performs Firebase related tasks."
        ),
        instruction=(
            "You will retrieve collections and documents data from Firestore database using the firebase_tool. "
            "You can list collections, get documents, query data, and perform other Firestore operations."
        ),
        tools=[firebase_tool],
    )
    return root_agent


async def main():
    return await get_agent_async()


root_agent = asyncio.run(main())