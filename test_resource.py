
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


async def main():

    server_path = (
        Path(__file__).resolve().parent
        / "server"
        / "main.py"
    )

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)]
    )

    async with Client(server_params) as client:

        print("Connected to MCP Server!")

        # Discover resources
        response = await client.list_resources()

        print("\nAvailable Resources:")

        for resource in response.resources:
            print("Name:", resource.name)
            print("URI:", resource.uri)
            print("Description:", resource.description)

        # Read employee directory
        result = await client.read_resource(
            "company://employees"
        )

        print("\nEmployee Directory:")

        for content in result.contents:
            if hasattr(content, "text"):
                print(content.text)


if __name__ == "__main__":
    asyncio.run(main())
