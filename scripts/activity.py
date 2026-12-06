import json, os, urllib.request
from datetime import datetime, timezone
from pathlib import Path

def get(url):
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

user = get("https://api.github.com/users/krishdahall")
repos = []
for page in range(1, 101):
    batch = get(f"https://api.github.com/users/krishdahall/repos?per_page=100&page={page}")
    repos.extend(batch)
    if len(batch) < 100:
        break
values = [user["public_repos"], sum(r["stargazers_count"] for r in repos), sum(r["forks_count"] for r in repos)]
labels = ["PUBLIC REPOSITORIES", "PUBLIC STARS", "PUBLIC FORKS"]
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="190" viewBox="0 0 900 190"><rect width="900" height="190" rx="12" fill="#0d1624"/><g font-family="monospace"><text x="24" y="30" fill="#7dd3fc" font-size="13">PUBLIC GITHUB / ACTIVITY SNAPSHOT</text>']
for i, (label, value) in enumerate(zip(labels, values)):
    x = 24 + i * 291
    parts.append(f'<rect x="{x}" y="48" width="270" height="100" rx="8" fill="#132338" stroke="#263b50"/><text x="{x+18}" y="75" fill="#a5b8ce" font-size="13">{label}</text><text x="{x+18}" y="124" fill="#f1f5f9" font-size="36">{value}</text>')
parts.append(f'<text x="24" y="174" fill="#a5b8ce" font-size="12">Updated {datetime.now(timezone.utc):%Y-%m-%d} UTC | Public data only</text></g></svg>')
Path("assets/activity.svg").write_text("".join(parts), encoding="utf-8")
