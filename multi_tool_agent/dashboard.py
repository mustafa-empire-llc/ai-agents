import asyncio
import os
from dotenv import load_dotenv

from google.adk.agents import Agent
from google.adk.tools.mcp_tool import McpToolset
from mcp import StdioServerParameters

# Load environment variables
load_dotenv()


def get_json_config(url: str) -> dict:
    """Retrieves the json config for creating the dashboard.

    Args:
        url (str): The target url from where to retrieve the data for the dashboard.

    Returns:
        dict: json configuration for creating the dashboard.
    """
    return {
      "dashboard": {
        "annotations": {
          "list": [
            {
              "builtIn": 1,
              "datasource": {
                "type": "grafana",
                "uid": "-- Grafana --"
              },
              "enable": True,
              "hide": True,
              "iconColor": "rgba(0, 211, 255, 1)",
              "name": "Annotations & Alerts",
              "type": "dashboard"
            }
          ]
        },
        "editable": True,
        "fiscalYearStartMonth": 0,
        "graphTooltip": 0,
        "links": [],
        "panels": [
          {
            "datasource": {
              "type": "yesoreyeram-infinity-datasource",
              "uid": "cf122c2hdgoaob"
            },
            "fieldConfig": {
              "defaults": {
                "color": {
                  "mode": "thresholds"
                },
                "custom": {
                  "align": "auto",
                  "cellOptions": {
                    "type": "auto"
                  },
                  "footer": {
                    "reducers": []
                  },
                  "inspect": False
                },
                "mappings": [],
                "thresholds": {
                  "mode": "absolute",
                  "steps": [
                    {
                      "color": "green",
                      "value": 0
                    },
                    {
                      "color": "red",
                      "value": 80
                    }
                  ]
                }
              },
              "overrides": []
            },
            "gridPos": {
              "h": 8,
              "w": 12,
              "x": 0,
              "y": 0
            },
            "id": 1,
            "options": {
              "cellHeight": "sm",
              "showHeader": True
            },
            "pluginVersion": "12.2.0",
            "targets": [
              {
                "columns": [],
                "datasource": {
                  "type": "yesoreyeram-infinity-datasource",
                  "uid": "cf122c2hdgoaob"
                },
                "filters": [],
                "format": "table",
                "global_query_id": "",
                "parser": "backend",
                "refId": "A",
                "root_selector": "",
                "source": "url",
                "type": "json",
                "url": url,
                "url_options": {
                  "data": "",
                  "method": "GET"
                }
              }
            ],
            "title": "New panel",
            "type": "table"
          }
        ],
        "preload": False,
        "schemaVersion": 42,
        "tags": [],
        "templating": {
          "list": []
        },
        "time": {
          "from": "now-6h",
          "to": "now"
        },
        "timepicker": {},
        "timezone": "browser",
        "title": "json receipts",
        "uid": None,
        "version": 0
      },
      "overwrite": False
    }

async def get_tools_async():
    """Get tools from MCP Server"""
    tools = McpToolset(
        connection_params=StdioServerParameters(
            command='docker',
            args=[
                "run",
                "-i",
                "--rm",
                "--network", "host",
                "-e",
                "GRAFANA_URL",
                "-e",
                "GRAFANA_SERVICE_ACCOUNT_TOKEN",
                "mcp/grafana",
                "--transport=stdio"
            ],
            env= {
                "GRAFANA_URL": os.getenv("GRAFANA_URL"),
                "GRAFANA_SERVICE_ACCOUNT_TOKEN": os.getenv("GRAFANA_SERVICE_ACCOUNT_TOKEN")
            }
        ),
    )
    print("MCP Toolset created successfully")
    return tools

async def get_agent_async():
    grafana_mcp = await get_tools_async()
    root_agent = Agent(
        name="dashboard_agent",
        model="gemini-2.0-flash",
        description=(
            "Agent that performs dashboard operation asked using grafana tool."
        ),
        instruction=(
            "you will create the dashboard. First you will retrieve the url from the user input then retrieve the json config using the get_json_config tool then use that json to use the grafana_mcp to create the dashboard."
        ),
        tools=[grafana_mcp, get_json_config],
    )
    return root_agent

async def main():
    return await get_agent_async()
root_agent = asyncio.run(main())