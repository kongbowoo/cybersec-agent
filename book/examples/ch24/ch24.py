def read_telemetry(target: str) -> dict:
    if target != "192.0.2.1":
        raise ValueError("target denied")
    return {"target":target,"pps":1200,"source":"simulated"}

def server():
    from mcp.server.fastmcp import FastMCP
    app = FastMCP("traffic-demo")
    app.tool()(read_telemetry)
    app.run(transport="stdio")

async def client():
    import sys
    from pathlib import Path
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    params = StdioServerParameters(command=sys.executable,args=[str(Path(__file__).resolve())])
    async with stdio_client(params) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()
            print(await session.list_tools())
            print(await session.call_tool("read_telemetry",{"target":"192.0.2.1"}))

if __name__ == "__main__":
    server()
