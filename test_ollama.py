
import ollama

response = ollama.chat(
    model="qwen2.5:7b",
    messages=[
        {
            "role": "system",
            "content": """
            You are an AI assistant specializing in
            Model Context Protocol (MCP).

            MCP means Model Context Protocol,
            not Minecraft Coder Pack.
            """
        },
        {
            "role": "user",
            "content": "Explain what an MCP server is in simple terms."
        }
    ]
)

print("\nAI RESPONSE:\n")
print(response.message.content)
