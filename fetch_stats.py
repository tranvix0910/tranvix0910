"""Fetch GitHub stats for the profile charts into stats.json. Needs `gh` logged in. Run: python3 fetch_stats.py"""
import json
import subprocess
from collections import Counter
from datetime import date
from pathlib import Path


def gql(query, **vars):
    args = ["gh", "api", "graphql", "-f", f"query={query}"]
    for k, v in vars.items():
        args += ["-F", f"{k}={v}"]
    return json.loads(subprocess.run(args, check=True, capture_output=True, text=True).stdout)["data"]


me = gql("""{viewer{login createdAt followers{totalCount}
  organizations(first:50){nodes{login name avatarUrl}}
  contributionsCollection{
    contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
    totalCommitContributions totalPullRequestContributions totalIssueContributions
    totalPullRequestReviewContributions totalRepositoryContributions}}}""")["viewer"]

# Languages = primary language per owned, non-fork repo (bytes are skewed by notebooks and vendored files).
# Private repos are counted, only totals leave this script.
HIDE_ORGS = {"SF-DSO-Dojo", "AIE-Dojo", "FCAJ-Portal", "FCAJ-Portal-HN", "AWS-First-Cloud-Journey"}
langs, colors, repos, stars, public = Counter(), {}, 0, 0, 0
cursor = None
while True:
    page = gql("""query($c:String){viewer{repositories(first:100, after:$c, ownerAffiliations:[OWNER], isFork:false){
      pageInfo{hasNextPage endCursor}
      nodes{isPrivate stargazerCount primaryLanguage{name color}}}}}""",
               **({"c": cursor} if cursor else {}))["viewer"]["repositories"]
    for r in page["nodes"]:
        repos += 1
        public += not r["isPrivate"]
        stars += r["stargazerCount"]
        if pl := r["primaryLanguage"]:
            langs[pl["name"]] += 1
            colors[pl["name"]] = pl["color"] or "#8b949e"
    if not page["pageInfo"]["hasNextPage"]:
        break
    cursor = page["pageInfo"]["endCursor"]

years = {}
for y in range(int(me["createdAt"][:4]), date.today().year + 1):
    c = gql("""query($f:DateTime,$t:DateTime){viewer{contributionsCollection(from:$f,to:$t){
      contributionCalendar{totalContributions}}}}""", f=f"{y}-01-01T00:00:00Z", t=f"{y}-12-31T23:59:59Z")
    years[y] = c["viewer"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]

cc = me["contributionsCollection"]
days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
stats = {
    "login": me["login"],
    "since": me["createdAt"][:4],
    "followers": me["followers"]["totalCount"],
    "orgs": [{"login": o["login"], "name": o["name"], "avatar": o["avatarUrl"]} for o in me["organizations"]["nodes"]
             if o["login"] not in HIDE_ORGS],
    "repos": repos, "public_repos": public, "stars": stars,
    "total": cc["contributionCalendar"]["totalContributions"],
    "commits": cc["totalCommitContributions"], "prs": cc["totalPullRequestContributions"],
    "issues": cc["totalIssueContributions"], "reviews": cc["totalPullRequestReviewContributions"],
    "new_repos": cc["totalRepositoryContributions"],
    "days": [[d["date"], d["contributionCount"]] for d in days],
    "years": years,
    "languages": [[n, b, colors[n]] for n, b in langs.most_common()],
}
Path(__file__).with_name("stats.json").write_text(json.dumps(stats, indent=1))
print(f"{stats['total']} contributions, {repos} repos, {len(langs)} languages, years {years}")
