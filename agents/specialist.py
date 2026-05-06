import requests

MCP_URL = "https://acc-mcp-server-913327461034.us-central1.run.app"

def fetch_jobs():

    response = requests.get(
        f"{MCP_URL}/fetch_jobs"
    )

    return response.json()

if __name__ == "__main__":

    print(fetch_jobs())