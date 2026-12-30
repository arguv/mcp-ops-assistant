import asyncio
import json
import sys

from mcp import Client, StdioServerParameters


async def main() -> None:
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_ops_assistant"],
    )

    async with Client(server, read_timeout_seconds=10) as client:
        result = await client.call_tool("get_cpu_usage", {})

        if result.is_error:
            raise RuntimeError(str(result.content))

        print(json.dumps(result.structured_content, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
