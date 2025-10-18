import asyncio
import os
from dotenv import load_dotenv

from google.adk.agents import Agent

# Load environment variables
load_dotenv()


def read_file() -> str:
    """Reads the test.txt file and returns its content.

    Returns:
        str: The content of test.txt file.
    """
    # Get the directory where this script is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, 'test.txt')

    try:
        with open(file_path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return "Error: test.txt file not found in the current directory."
    except Exception as e:
        return f"Error reading file: {str(e)}"


async def get_agent_async():
    root_agent = Agent(
        name="chat_agent",
        model="gemini-2.0-flash",
        description=(
            "Agent that reads the test.txt file and sends it to the user."
        ),
        instruction=(
            "You will use the read_file tool to read the test.txt file to answer the user's question, "
            "then respond back based on the data in the test.txt."
        ),
        tools=[read_file],
    )
    return root_agent


async def main():
    return await get_agent_async()


root_agent = asyncio.run(main())