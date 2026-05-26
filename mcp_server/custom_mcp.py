# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "mcp"
# ]
# ///

from mcp.server.fastmcp import FastMCP
import urllib.request
import json

mcp = FastMCP("Blender Local Bridge")

@mcp.tool()
def execute_blender_code(code: str) -> str:
    """Execute Python code in the connected Blender instance."""
    try:
        data = json.dumps({"code": code}).encode("utf-8")
        req = urllib.request.Request(
            "http://127.0.0.1:9876",
            data=data,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            return "Success: " + response.read().decode("utf-8")
    except Exception as e:
        return f"Error connecting to Blender: {str(e)}"

if __name__ == "__main__":
    mcp.run()
