from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("nmmcp")

# Constants
NM_API_BASE = "https://analytics.babelstreet.com/rest/v1/name-similarity"
NM_KEY = "put API key here"

# Get the two name and format the call to the
# name similarity endpoint in the Analytics cloud
# Get an API key at https://developer.babelstreet.com/
async def make_nm_request(url: str, name1: str, name2: str) -> dict[str, Any] | None:
    """Make a request to the Babel Street Analytics API with proper error handling."""
    headers = {"X-BabelStreetAPI-Key": NM_KEY, "Accept": "application/json", "Content-Type": "application/json"}
    data = {"name1": name1, "name2": name2}
    payload = {
        "name1": name1,
        "name2": name2
    }
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(url, json=payload, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception:
            return None

# receive the two names from the application
# and pass them to the function which returns
# similarity score
@mcp.tool()
async def get_name_score(name1: str, name2: str) -> str:
    """Get a numerical score for how two names match or compare.  Input is
       two names passed as parameters and output is the score in JSON format.

    Args:
        name1: first of two names passed as a string 
        name2: second of two names passed as a string
    """
    url = NM_API_BASE
    data = await make_nm_request(url, name1, name2)

    if not data:
        return "Unable to fetch score."

    if not data["score"]:
        return "No score for these names."

    score = f"name score = {data['score']}"
    return score

def main():
    # Initialize and run the server
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()

