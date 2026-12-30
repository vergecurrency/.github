#!/usr/bin/env python3
"""Update local SVG stats for the Verge organization profile (no Shields.io runtime)."""
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from html import escape

ROOT = Path(__file__).resolve().parents[1]
API = "https://api.github.com"
TOKEN = os.getenv("GITHUB_TOKEN", "")

def github(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "verge-profile-stats", "X-GitHub-Api-Version": "2022-11-28"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = Request(API + path, headers=headers)
    with urlopen(req, timeout=25) as response:
        return json.load(response)

def compact(x):
    if x >= 1000000:
        return f"{x/1000000:.1f}M"
    if x >= 10000:
        return f"{x/1000:.1f}k"
    return format(x, ",")

repo = github('/repos/vergecurrency/verge')
# Subscribers are people watching the repository, not organization followers.
values = [compact(repo['stargazers_count']), compact(repo['forks_count']), compact(repo['subscribers_count'])]
# Sum releases asset downloads; stop at a short page (GitHub API max page size 100).
downloads = 0
for page in range(1, 21):
    releases = github(f'/repos/vergecurrency/verge/releases?per_page=100&page={page}')
    for release in releases:
        downloads += sum(asset.get('download_count', 0) for asset in release.get('assets', []))
    if len(releases) < 100:
        break
values.append(compact(downloads))
# Match the charcoal surfaces and accent colors of vergecurrency.com.
metrics = [
    ('Core stars', '#57e2e5'),
    ('Forks', '#ef95ce'),
    ('Watchers', '#c8ed9b'),
    ('Release downloads', '#f5c979'),
]

parts = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="236" '
    'viewBox="0 0 960 236" role="img" aria-labelledby="title">',
    '  <title id="title">Verge Core GitHub statistics</title>',
    '  <defs>',
    '    <linearGradient id="surface" x2="0" y2="1">',
    '      <stop stop-color="#1d2228"/>',
    '      <stop offset="1" stop-color="#171a1f"/>',
    '    </linearGradient>',
    '  </defs>',
    '  <style>',
    '    @media (max-width: 500px) {',
    '      .label { font-size: 31px; }',
    '      .value { font-size: 51px; }',
    '    }',
    '    @media (prefers-reduced-motion: no-preference) {',
    '      .metric-outline { animation: reveal-outline 2s ease-out both; }',
    '      @keyframes reveal-outline { from { stroke-opacity: .14; } }',
    '    }',
    '  </style>',
    '  <rect x=".5" y=".5" width="959" height="235" rx="12" fill="#101215" stroke="#363e48"/>',
]

for index, ((label, color), value) in enumerate(zip(metrics, values)):
    x = 16 + (index % 2) * 472
    y = 16 + (index // 2) * 110
    parts.extend([
        f'  <g transform="translate({x} {y})">',
        f'    <rect class="metric-outline" x=".5" y=".5" width="455" height="93" rx="8" '
        f'fill="url(#surface)" stroke="{color}" stroke-opacity=".48"/>',
        f'    <circle cx="24" cy="25" r="4" fill="{color}"/>',
        f'    <text class="label" x="39" y="32" fill="{color}" '
        'font-family="JetBrains Mono, ui-monospace, Consolas, monospace" '
        f'font-size="23">{escape(label)}</text>',
        '    <text class="value" x="18" y="77" fill="#edf1f5" '
        'font-family="Space Grotesk, Segoe UI, Arial, sans-serif" '
        f'font-size="45" font-weight="650">{escape(value)}</text>',
        '  </g>',
    ])

parts.append('</svg>')
(ROOT / 'assets' / 'core-stats.svg').write_text('\n'.join(parts) + '\n', encoding='utf-8')
print('Updated Verge Core stats:', dict(zip((label for label, _ in metrics), values)))
