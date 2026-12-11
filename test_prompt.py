
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


async def main():

    # Locate MCP server
    server_path = (
        Path(__file__).resolve().parent
        / "server"
        / "main.py"
    )

    # Configure server
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)]
    )

    # Connect to MCP server
    async with Client(server_params) as client:

        print("Connected to MCP Server!")

        # Discover available prompts
        response = await client.list_prompts()

        print("\nAvailable MCP Prompts:")

        for prompt in response.prompts:
            print("\nName:", prompt.name)
            print("Description:", prompt.description)

            if prompt.arguments:
                for argument in prompt.arguments:
                    print(
                        "Argument:",
                        argument.name,
                        "| Required:",
                        argument.required
                    )

        # Render employee analysis prompt
        result = await client.get_prompt(
            "employee_analysis",
            {"department": "IT"}
        )

        print("\n========== GENERATED PROMPT ==========")

        for message in result.messages:
            if hasattr(message.content, "text"):
                print(message.content.text)


if __name__ == "__main__":
    asyncio.run(main())
