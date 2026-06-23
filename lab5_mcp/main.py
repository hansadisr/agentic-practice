# main.py
import asyncio, os
from agents import Agent, Runner
from agents.mcp import MCPServerStdio
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

sandbox_path = os.path.abspath(os.path.join(os.getcwd(), "sandbox"))
os.makedirs(sandbox_path, exist_ok=True)

files_params = {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", sandbox_path]}

async def main():
    async with MCPServerStdio(params=files_params, client_session_timeout_seconds=60) as mcp_server:
        agent = Agent(
            name="file_assistant",
            instructions="You help manage files inside the sandbox folder only.",
            model="gpt-4o-mini",
            mcp_servers=[mcp_server]
        )
        result = await Runner.run(agent, "Create a file called notes.txt with the text 'Hello from MCP!' inside it.")
        print(result.final_output)

asyncio.run(main())