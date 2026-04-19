import requests

username = "merintheres"

url = "https://api.github.com/search/issues"
params = {
    "q": f"author:{username} type:pr",
    "per_page": 100
}

prs = requests.get(url, params=params).json()["items"]

lines = ["# PRs\n"]

for pr in prs:
    repo = pr["repository_url"].split("/")[-1].capitalize()
    number = pr["number"]
    link = pr["html_url"]

    pr_details = requests.get(pr["pull_request"]["url"]).json()

    if pr_details["state"] == "open":
        color = "28a745"
    elif pr_details["merged_at"]:
        color = "6c757d"
    else:
        color = "6f42c1"

    badge = f"[![{repo}](https://img.shields.io/badge/{repo}-%23{number}-{color}?style=for-the-badge)]({link})"
    lines.append(badge)

open("README.md", "w").write("\n\n".join(lines))