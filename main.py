import requests
import json
from pathlib import Path
from datetime import datetime, timezone

# GitHub repository details
OWNER = "VENKATESHYARAMACHA"
REPO = "caresync-github-api-ingestion"

# GitHub REST API endpoint
URL = f"https://api.github.com/repos/{OWNER}/{REPO}/commits"

# Request headers
headers = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28"
}

# Optional: Add a GitHub token through an environment variable
import os

token = os.getenv("GITHUB_TOKEN")

if token:
    headers["Authorization"] = f"Bearer {token}"

# API parameters
params = {
    "per_page": 100,
    "page": 1
}

# Make API request
response = requests.get(
    URL,
    headers=headers,
    params=params,
    timeout=30
)

# Check API response
if response.status_code == 200:

    commits = response.json()

    # Create data folder if it doesn't exist
    data_folder = Path("data")
    data_folder.mkdir(exist_ok=True)

    # Generate output filename
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    output_file = data_folder / f"github_commits_{timestamp}.json"

    # Save API response
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(commits, file, indent=4)

    print("GitHub API extraction successful!")
    print(f"Total commits extracted: {len(commits)}")
    print(f"File saved at: {output_file}")

else:
    print("API request failed!")
    print(f"Status code: {response.status_code}")
    print(response.text)

