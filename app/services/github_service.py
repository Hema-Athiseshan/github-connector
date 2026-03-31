import requests
from app.core.config import GITHUB_TOKEN

BASE_URL = "https://api.github.com"

headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}

def get_repos(username: str):
    url = f"https://api.github.com/users/{username}/repos"

    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return {"error": "Unable to fetch repositories"}

    data = response.json()

    return [
        {
            "name": repo["name"],
            "url": repo["html_url"],
            "private": repo["private"]
        }
        for repo in data
    ]



def list_issues(owner: str, repo: str):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues"

    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return {"error": "Unable to fetch issues"}

    data = response.json()

    return [
        {
            "title": issue["title"],
            "url": issue["html_url"],
            "state": issue["state"]
        }
        for issue in data
    ]



def create_issue(owner: str, repo: str, title: str, body: str):
    url = f"{BASE_URL}/repos/{owner}/{repo}/issues"
    data = {
        "title": title,
        "body": body
    }

    response = requests.post(url, json=data, headers=headers)

    if response.status_code != 201:
        return {"error": "Failed to create issue"}

    return response.json()