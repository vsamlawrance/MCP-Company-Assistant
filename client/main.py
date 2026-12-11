
import asyncio
import sys
import json
from pathlib import Path

import ollama
from mcp import Client, StdioServerParameters


MODEL = "qwen2.5:7b"


async def main():

    # Locate MCP server
    server_path = (
        Path(__file__).resolve().parents[1]
        / "server"
        / "main.py"
    )

    # Configure MCP server
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)]
    )

    # Connect to MCP server
    async with Client(server_params) as client:

        print("\nConnected to Company Assistant!")

        # Discover MCP tools
        response = await client.list_tools()
        available_tools = response.tools

        print("\nDiscovered MCP Tools:")

        for tool in available_tools:
            print("-", tool.name)

        # Convert MCP schemas into Ollama tool definitions
        ollama_tools = []

        for tool in available_tools:
            ollama_tools.append({
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description or "",
                    "parameters": tool.input_schema
                }
            })

        print("\nOllama is ready!")

        # Initialize conversation history ONCE
        messages = [
            {
                "role": "system",
                "content": """
                You are a Company Database AI Assistant.

                You work with Model Context Protocol (MCP).

                You can use available MCP tools to retrieve
                employee information from the company database.

                Rules:
                1. Use MCP tools when employee database
                   information is requested.
                2. Never invent employee information.
                3. Do not guess missing tool arguments.
                4. Explain database results clearly.
                5. If a tool returns an error, explain it.
                6. Use previous conversation context to
                   understand follow-up questions.
                """
            }
        ]

        # Start conversation
        while True:

            user_input = input("\nYou: ").strip()

            if user_input.lower() in ["exit", "quit"]:
                print("Assistant: Goodbye!")
                break

            if not user_input:
                continue

            # Append new question to existing conversation
            messages.append({
                "role": "user",
                "content": user_input
            })

            # LLM tool-calling loop
            for attempt in range(5):

                llm_response = await asyncio.to_thread(
                    ollama.chat,
                    model=MODEL,
                    messages=messages,
                    tools=ollama_tools,
                    options={"temperature": 0}
                )

                assistant_message = llm_response.message

                # If no tool is requested, display final answer
                if not assistant_message.tool_calls:

                    # Save assistant response to conversation history
                    messages.append(assistant_message)

                    print("\nAssistant:")
                    print(assistant_message.content)

                    break

                # Save assistant tool request
                messages.append(assistant_message)

                # Execute requested MCP tools
                for tool_call in assistant_message.tool_calls:

                    tool_name = tool_call.function.name
                    arguments = tool_call.function.arguments

                    print(f"\nCalling MCP Tool: {tool_name}")
                    print("Arguments:", arguments)

                    # Verify requested tool exists
                    known_tool_names = {
                        tool.name for tool in available_tools
                    }

                    if tool_name not in known_tool_names:
                        tool_output = {
                            "error": "Unknown MCP tool."
                        }

                    else:
                        try:
                            result = await client.call_tool(
                                tool_name,
                                arguments
                            )

                            if result.structured_content is not None:
                                tool_output = result.structured_content

                            else:
                                tool_output = [
                                    block.text
                                    for block in result.content
                                    if hasattr(block, "text")
                                ]

                            if result.is_error:
                                tool_output = {
                                    "error": tool_output
                                }

                        except Exception as error:
                            tool_output = {
                                "error": str(error)
                            }

                    print("Tool Result:", tool_output)

                    # Send MCP result back to LLM
                    messages.append({
                        "role": "tool",
                        "tool_name": tool_name,
                        "content": json.dumps(
                            tool_output,
                            default=str
                        )
                    })

            else:
                print(
                    "\nAssistant: Maximum tool-call attempts reached. "
                    "Please try a simpler question."
                )


if __name__ == "__main__":
    asyncio.run(main())
