import requests

MCP_URL = "https://acc-mcp-server-913327461034.us-central1.run.app"

def handle_user_request(user_input):

    # Save internship
    if "save" in user_input.lower():

        payload = {
            "id": "100",
            "company": "Google",
            "title": "Cloud Intern",
            "status": "saved"
        }

        response = requests.post(
            f"{MCP_URL}/sync_pipeline",
            json=payload
        )

        return {
            "agent": "Lead-Orchestrator",
            "delegated_to": "Career-Specialist",
            "action": "save_pipeline",
            "results": response.json()
        }

    # Show pipeline
    elif "pipeline" in user_input.lower():

        response = requests.get(
            f"{MCP_URL}/list_pipeline"
        )

        return {
            "agent": "Lead-Orchestrator",
            "delegated_to": "Career-Specialist",
            "action": "list_pipeline",
            "results": response.json()
        }

    # Fetch internships
    elif "internship" in user_input.lower() or "opportunities" in user_input.lower():

        response = requests.get(
            f"{MCP_URL}/fetch_jobs?keyword=Cloud"
        )

        jobs = response.json()

        return {
            "agent": "Lead-Orchestrator",
            "delegated_to": "Career-Specialist",
            "action": "fetch_jobs",
            "results": jobs
        }

    return {
        "agent": "Lead-Orchestrator",
        "message": "No matching action"
    }

if __name__ == "__main__":

    while True:

        user_input = input("\nAsk ACC Agent: ")

        if user_input.lower() == "exit":
            break

        result = handle_user_request(user_input)

        print("\nAgent Response:")
        print(result)