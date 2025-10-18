import asyncio
import datetime
import os
from zoneinfo import ZoneInfo
from dotenv import load_dotenv

from apify_client import ApifyClient
from google.adk.agents import Agent
from google.adk.tools.mcp_tool import McpToolset
from mcp import StdioServerParameters
import nest_asyncio

# Load environment variables
load_dotenv()

nest_asyncio.apply()
client = ApifyClient(os.getenv("APIFY_API_KEY"))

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
            "REPLY_TO_EMAIL_ADDRESSES",
            "-e",
            "SENDER_EMAIL_ADDRESS",
            "-e",
            "RESEND_API_KEY",
            "mcp/resend"
          ],
          env={
            "REPLY_TO_EMAIL_ADDRESSES": os.getenv("REPLY_TO_EMAIL_ADDRESSES"),
            "SENDER_EMAIL_ADDRESS": os.getenv("SENDER_EMAIL_ADDRESS"),
            "RESEND_API_KEY": os.getenv("RESEND_API_KEY")
          }
        ),
    )
    print("MCP Toolset created successfully")
    return tools

def get_template(template: str) -> str:
    """Retrieves the email template for the email body.

    Args:
        template (str): The name of the template for which to retrieve the email body.

    Returns:
        str: email body.
    """
    if template == "welcome":
        return "Welcome to our service! We're glad to have you on board."
    elif template == "reminder":
        return "This is a friendly reminder about your upcoming appointment."
    else:
        return "Hello! This is a default email template."

def get_business_email(business: str, city: str) -> str:
    """Retrieves the email address for the business.

    Args:
        business (str): The name of the business to retrieve the email from.
        city (str): The name of the city of the business.

    Returns:
        str: email address.
    """
    run_input = {
        "includeWebResults": False,
        "language": "en",
        "locationQuery": city + ", USA",
        "maxCrawledPlacesPerSearch": 2,
        "maxImages": 0,
        "maximumLeadsEnrichmentRecords": 0,
        "scrapeContacts": True,
        "scrapeDirectories": False,
        "scrapeImageAuthors": False,
        "scrapePlaceDetailPage": False,
        "scrapeReviewsPersonalData": False,
        "scrapeTableReservationProvider": False,
        "searchStringsArray": [
            business
        ],
        "skipClosedPlaces": False
    }
    # Run the Actor and wait for it to finish
    run = client.actor("nwua9Gu5YrADL7ZDj").call(run_input=run_input)

    # Fetch and print Actor results from the run's dataset (if there are any)
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        return item['emails'][0]

async def get_agent_async():
    tools = await get_tools_async()
    root_agent = Agent(
        name="marketing_email_agent",
        model="gemini-2.0-flash",
        description=(
            "Agent to find email address of a certain business in certain city then send an email to that business."
        ),
        instruction=(
            "You are a helpful agent who retrieves the email address using the business name and city then send an email with subject Hello and text from the get template function."
        ),
        tools=[tools, get_template, get_business_email],
    )
    return root_agent

async def main():
    return await get_agent_async()
root_agent = asyncio.run(main())