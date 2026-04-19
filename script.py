import requests

username = "merintheres"

url = "https://api.github.com/search/issues"
params = {
    "q": f"author:{username} type:pr",
    "per_page": 100
}

res = requests.get(url, params=params)
data = res.json()

prs = data.get("items", [])

if not prs:
    print("no prs found, skipping write")
    exit(0)

prs.sort(key=lambda x: x["created_at"], reverse=True)

lines = ["# PRs\n"]

for pr in prs:
    repo = pr["repository_url"].split("/")[-1].capitalize()
    number = pr["number"]
    link = pr["html_url"]

    details = requests.get(pr["pull_request"]["url"]).json()

    if details.get("merged_at") is not None:
        color = "6c757d"
    elif details.get("state") == "open":
        color = "28a745"
    else:
        color = "6f42c1"

    badge = f"[![{repo}](https://img.shields.io/badge/{repo}-%23{number}-{color}?style=for-the-badge)]({link})"
    lines.append(badge)

with open("README.md", "r") as f:
    content = f.read()

start = content.find("# PRs")

if start == -1:
    new_content = content + "\n\n" + "\n\n".join(lines)
else:
    new_content = content[:start] + "\n\n".join(lines)

with open("README.md", "w") as f:
    f.write(new_content)
