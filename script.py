import requests
from urllib.parse import quote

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
    print("no prs found, skipping update")
    exit(0)

prs.sort(key=lambda x: x["created_at"], reverse=True)

lines = ["# PRs\n"]

for pr in prs:
    repo = pr["repository_url"].split("/")[-1]
    number = pr["number"]
    link = pr["html_url"]
    title = pr["title"]
    pr_state = pr.get("state", "unknown")

    # Determine color based on PR state from search results
    if pr_state == "closed":
        # Try to get merged status - if available in pr data, otherwise assume merged if closed
        is_merged = pr.get("pull_request", {}).get("merged_at") is not None
        if is_merged:
            color = "6f42c1"  # Violet for merged
        else:
            color = "dc3545"  # Red for closed
    elif pr_state == "open":
        # Check if it's a draft
        if pr.get("draft") is True:
            color = "6c757d"  # Gray for draft
        else:
            color = "28a745"  # Green for open
    else:
        color = "dc3545"  # Red as fallback

    repo_encoded = quote(repo, safe='')
    badge = f"[![#{number}](https://img.shields.io/badge/PR-%23{number}-{color}?style=for-the-badge)]({link}) {repo} - {title}"

    lines.append(badge)

new_section = "\n\n".join(lines)

try:
    with open("README.md", "r") as f:
        content = f.read()
except:
    content = ""

start = content.find("# PRs")

if start == -1:
    updated = content + "\n\n" + new_section
else:
    updated = content[:start] + new_section

with open("README.md", "w") as f:
    f.write(updated)