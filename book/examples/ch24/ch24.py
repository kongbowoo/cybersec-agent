import asyncio
import sys
from pathlib import Path

def read_telemetry(target: str) -> dict:
    """Read simulated telemetry for one authorized target."""
    if target != "192.0.2.1":
        raise ValueError("target denied")
    return {"target": target, "pps": 1200, "source": "simulated"}

def build():
    from mcp.server.fastmcp import FastMCP
    app = FastMCP("traffic-demo")
    app.tool()(read_telemetry)

    @app.resource("telemetry://policy")
    def policy() -> str:
        return "Simulation only; authorized target: 192.0.2.1"

    @app.prompt()
    def review_prompt() -> str:
        return "Review simulated telemetry; cite evidence and limitations."
    return app

async def client():
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    params = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).resolve())])
    async with asyncio.timeout(30):
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = await session.list_tools()
                if "read_telemetry" not in {tool.name for tool in tools.tools}:
                    raise RuntimeError("expected tool missing")
                result = await session.call_tool("read_telemetry", {"target": "192.0.2.1"})
                if result.isError:
                    raise RuntimeError("telemetry tool failed")
                return result

if __name__ == "__main__":
    if "--client" in sys.argv:
        print(asyncio.run(client()))
    else:
        build().run(transport="stdio")
