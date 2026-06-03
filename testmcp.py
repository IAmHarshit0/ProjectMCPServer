# test_client.py

import asyncio
from agents.mcp import MCPServerStdio


async def main():

    async with MCPServerStdio(
        params={
            "command": "python",
            "args": ["mcp_server.py"]
        }
    ) as server:

        tools = await server.list_tools()

        print(tools)


if __name__ == "__main__":
    asyncio.run(main())