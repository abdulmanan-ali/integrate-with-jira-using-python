import requests
from requests.auth import HTTPBasicAuth
import json
from dotenv import load_dotenv
import os
from flask import Flask

app = Flask(__name__)

@app.route("/createJira", methods=["POST"])

def jiraIntegration():
    
    load_dotenv()
    api_token = os.getenv("API_TOKEN")

    url = "https://abdulmananali46.atlassian.net/rest/api/3/issue"

    auth = HTTPBasicAuth("abdulmananali46@gmail.com", api_token)

    headers = {"Accept": "application/json", "Content-Type": "application/json"}

    payload = json.dumps(
        {
            "fields": {
                "description": {
                    "content": [
                        {
                            "content": [
                                {"text": "My first jira ticket", "type": "text"}
                            ],
                            "type": "paragraph",
                        }
                    ],
                    "type": "doc",
                    "version": 1,
                },
                "issuetype": {"id": "10009"},
                "project": {"key": "DT"},
                "summary": "First Jira Ticket",
            },
            "update": {},
        }
    )

    response = requests.request("POST", url, data=payload, headers=headers, auth=auth)

    return json.dumps(
        json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": ")
    )


if __name__ == "__main__":
    app.run("0.0.0.0")
    # app.run(host="0.0.0.0", port=5000)

# Simple API

# import requests
# from requests.auth import HTTPBasicAuth
# import json
# from dotenv import load_dotenv
# import os

# load_dotenv()

# api_token = os.getenv("API_TOKEN")

# url = "https://abdulmananali46.atlassian.net/rest/api/3/project"

# auth = HTTPBasicAuth("abdulmananali46@gmail.com", api_token)

# headers = {
#   "Accept": "application/json"
# }

# response = requests.request(
#    "GET",
#    url,
#    headers=headers,
#    auth=auth
# )

# with open("output.json", "w") as f:
#     f.write(json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": ")))

# print("done")
