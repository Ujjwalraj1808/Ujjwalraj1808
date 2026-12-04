"""Generate assets/stats.svg and assets/activity.svg from live GitHub data.

Standard library only. Needs a token in GITHUB_TOKEN (or GH_TOKEN); the token
is only sent to api.github.com and is never written to the output.

    python scripts/generate_stats.py            # writes into ./assets
    python scripts/generate_stats.py --user someone --out build

Numbers come straight from the GitHub REST and GraphQL APIs. Forks are left out of
the language chart. Nothing is estimated or made up.
"""

import argparse
import json
import os
import urllib.request
from datetime import date, datetime, timezone
from html import escape
from pathlib import Path

API = "https://api.github.com"

# GitHub's usual language colours; anything else falls back to grey.
LANG_COLORS = {
    "Python": "#3572A5",
    "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a",
    "Astro": "#ff5a03",
    "CSS": "#8957e5",
    "HTML": "#e34c26",
    "Dockerfile": "#2496ed",
    "Shell": "#89e051",
    "Java": "#b07219",
    "C": "#555555",
    "C++": "#f34b7d",
}

FONT_SANS = 'font-family="-apple-system, \'Segoe UI\', Helvetica, Arial, sans-serif"'
FONT_MONO = 'font-family="ui-monospace, SFMono-Regular, Consolas, \'Liberation Mono\', Menlo, monospace"'


def call(path, token, payload=None):
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "profile-stats-generator",
    }
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(f"{API}{path}", data=data, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def fetch(user, token):
    repos = call(f"/users/{user}/repos?per_page=100&type=owner", token)
    own = [r for r in repos if not r["fork"]]
    languages = {}
    for repo in own:
        for lang, size in call(f"/repos/{user}/{repo['name']}/languages", token).items():
            languages[lang] = languages.get(lang, 0) + size

    query = """
    query($login: String!) { user(login: $login) {
      contributionsCollection {
        totalCommitContributions totalPullRequestContributions
        totalIssueContributions totalPullRequestReviewContributions
        contributionCalendar { totalContributions
          weeks { contributionDays { contributionCount date } } }
      } } }"""
    graph = call("/graphql", token, {"query": query, "variables": {"login": user}})
    if "errors" in graph:
        raise SystemExit(f"GraphQL error: {graph['errors']}")
    return {
        "public_repos": len(repos),
        "stars": sum(r["stargazers_count"] for r in own),
        "languages": languages,
        "contrib": graph["data"]["user"]["contributionsCollection"],
    }


def streaks(days):
    """(current, longest) day streaks from calendar days sorted by date."""
    today = date.today().isoformat()
    longest = run = 0
    for day in days:
        run = run + 1 if day["contributionCount"] > 0 else 0
        longest = max(longest, run)
    current = 0
    for day in reversed(days):
        if day["date"] > today:
            continue
        if day["contributionCount"] > 0:
            current += 1
        elif day["date"] == today:
            continue  # today may not have a contribution yet
        else:
            break
    return current, longest


def svg_open(width, height, title, desc):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-labelledby="t d">'
        f'<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>'
    )


def card(x, y, w, h):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#0d1117" '
        f'stroke="#30363d"/>'
    )


def stats_svg(user, data, stamp):
    c = data["contrib"]
    total = c["contributionCalendar"]["totalContributions"]
    tiles = [
        (total, "contributions, last 12 months"),
        (c["totalCommitContributions"], "commits"),
        (c["totalPullRequestContributions"], "pull requests"),
        (c["totalIssueContributions"], "issues opened"),
        (data["public_repos"], "public repositories"),
        (data["stars"], "stars on my repositories"),
    ]
    langs = sorted(data["languages"].items(), key=lambda kv: kv[1], reverse=True)
    all_bytes = sum(size for _, size in langs) or 1
    top, rest = langs[:6], langs[6:]
    shown = [(name, size) for name, size in top]
    if rest:
        shown.append(("Other", sum(size for _, size in rest)))

    width, height = 840, 250
    out = [svg_open(width, height, f"GitHub overview for {user}",
                    "Contribution counts and top languages across my public repositories.")]
    out.append(card(0.5, 0.5, 409, height - 1))
    out.append(card(430.5, 0.5, 409, height - 1))

    out.append(f'<text x="24" y="38" {FONT_SANS} font-size="17" font-weight="600" fill="#e6edf3">GitHub overview</text>')
    for i, (value, label) in enumerate(tiles):
        col, row = i % 2, i // 2
        x, y = 24 + col * 190, 82 + row * 52
        out.append(f'<text x="{x}" y="{y}" {FONT_SANS} font-size="26" font-weight="700" fill="#58a6ff">{value:,}</text>')
        out.append(f'<text x="{x}" y="{y + 18}" {FONT_SANS} font-size="12" fill="#8b949e">{escape(label)}</text>')

    out.append(f'<text x="454" y="38" {FONT_SANS} font-size="17" font-weight="600" fill="#e6edf3">Languages in my own repositories</text>')
    bar_x, bar_w = 454, 360
    out.append(f'<clipPath id="bar"><rect x="{bar_x}" y="56" width="{bar_w}" height="12" rx="6"/></clipPath><g clip-path="url(#bar)">')
    cursor = bar_x
    for name, size in shown:
        seg = bar_w * size / all_bytes
        out.append(f'<rect x="{cursor:.2f}" y="56" width="{seg:.2f}" height="12" fill="{LANG_COLORS.get(name, "#8b949e")}"/>')
        cursor += seg
    out.append("</g>")
    for i, (name, size) in enumerate(shown):
        col, row = i % 2, i // 2
        x, y = 454 + col * 190, 98 + row * 30
        pct = 100 * size / all_bytes
        out.append(f'<circle cx="{x + 5}" cy="{y - 4}" r="5" fill="{LANG_COLORS.get(name, "#8b949e")}"/>')
        out.append(f'<text x="{x + 18}" y="{y}" {FONT_SANS} font-size="13" fill="#c9d1d9">{escape(name)} <tspan fill="#8b949e">{pct:.1f}%</tspan></text>')
    out.append(f'<text x="454" y="{height - 18}" {FONT_SANS} font-size="11" fill="#6e7681">By bytes of code, forks excluded. Updated {stamp} UTC.</text>')
    out.append("</svg>")
    return "".join(out)


def activity_svg(user, data, stamp):
    weeks = data["contrib"]["contributionCalendar"]["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    current, longest = streaks(days)
    active = sum(1 for d in days if d["contributionCount"] > 0)
    peak = max((d["contributionCount"] for d in days), default=0)
    levels = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]

    def level(count):
        """0 = no contributions; 1-4 = quartiles of the busiest day in the year."""
        if count <= 0 or peak == 0:
            return 0
        ratio = count / peak
        return 1 if ratio <= 0.25 else 2 if ratio <= 0.5 else 3 if ratio <= 0.75 else 4

    cell, gap = 11, 3
    left, top = 24, 62
    width = left * 2 + len(weeks) * (cell + gap) - gap
    height = 232
    out = [svg_open(width, height, f"Contribution activity for {user}",
                    f"{data['contrib']['contributionCalendar']['totalContributions']} contributions in the last year.")]
    out.append(card(0.5, 0.5, width - 1, height - 1))
    out.append(f'<text x="{left}" y="36" {FONT_SANS} font-size="17" font-weight="600" fill="#e6edf3">Contributions in the last year</text>')

    # Label a month above the week that contains its 1st day, so labels never collide.
    for wi, week in enumerate(weeks):
        x = left + wi * (cell + gap)
        for day in week["contributionDays"]:
            if day["date"].endswith("-01"):
                month = datetime.strptime(day["date"], "%Y-%m-%d").strftime("%b")
                out.append(f'<text x="{x}" y="{top - 8}" {FONT_SANS} font-size="10" fill="#8b949e">{month}</text>')
        for di, day in enumerate(week["contributionDays"]):
            n = day["contributionCount"]
            y = top + di * (cell + gap)
            out.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{levels[level(n)]}">'
                f'<title>{n} contribution{"s" if n != 1 else ""} on {day["date"]}</title></rect>'
            )

    base = top + 7 * (cell + gap) + 26
    facts = [(current, "day current streak"), (longest, "day longest streak"),
             (active, "active days"), (peak, "most in one day")]
    for i, (value, label) in enumerate(facts):
        x = left + i * 190
        out.append(f'<text x="{x}" y="{base}" {FONT_SANS} font-size="22" font-weight="700" fill="#3fb950">{value}</text>')
        out.append(f'<text x="{x + len(str(value)) * 14 + 6}" y="{base}" {FONT_SANS} font-size="12" fill="#8b949e">{label}</text>')
    out.append(f'<text x="{width - left}" y="{height - 14}" text-anchor="end" {FONT_SANS} font-size="11" fill="#6e7681">Updated {stamp} UTC</text>')
    out.append("</svg>")
    return "".join(out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--user", default="Ujjwalraj1808")
    parser.add_argument("--out", default="assets")
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise SystemExit("Set GITHUB_TOKEN (or GH_TOKEN) first.")

    data = fetch(args.user, token)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "stats.svg").write_text(stats_svg(args.user, data, stamp), encoding="utf-8")
    (out / "activity.svg").write_text(activity_svg(args.user, data, stamp), encoding="utf-8")
    total = data["contrib"]["contributionCalendar"]["totalContributions"]
    print(f"Wrote {out / 'stats.svg'} and {out / 'activity.svg'} ({total} contributions, "
          f"{data['public_repos']} public repos, {len(data['languages'])} languages)")


if __name__ == "__main__":
    main()
