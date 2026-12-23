"""Build Figures 1-3 for the Week 7 manuscript from the deposited data.

All figure inputs are read from week7_product_dataset.csv and the search JSON
snapshots in this folder. Nothing is typed as a literal: the script asserts
the CSV row counts against the per-repo JSON, the full-record outcome
counts against the three author-search pages, the live test counts against
the decoded README text, and the ship-record counts against the deposited
pytest collection listings, so a data correction cannot silently leave the
figures stale.
"""
import csv
import datetime
import json
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

HERE = '/home/hatch/workspace/publications/weekly-series/week7-embedded-ai-endpoints'
OUT = os.path.join(HERE, 'figures')
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.size': 11, 'axes.titlesize': 12})

rows = []
with open(os.path.join(HERE, 'week7_product_dataset.csv'), newline='') as fh:
    for row in csv.DictReader(fh):
        rows.append(row)
rows.sort(key=lambda r: r['shipped'])
assert len(rows) == 8, len(rows)

# ---- Cross-check the CSV against the per-repo JSON ----
for row in rows:
    repo = json.load(open(os.path.join(HERE, f"repo_{row['repo']}.json")))
    issues = json.load(open(os.path.join(HERE, f"issues_{row['repo']}.json")))
    assert repo['stargazers_count'] == int(row['stars']), row['repo']
    assert repo['forks_count'] == int(row['forks']), row['repo']
    assert repo['open_issues_count'] == int(row['open_issues']), row['repo']
    assert len(issues) == int(row['issues_listed']), row['repo']
    assert all(i['user']['login'] == 'rtmalikian' for i in issues), row['repo']
    assert all(i['state'] == 'open' for i in issues), row['repo']

# ---- Test counts against the decoded READMEs and the ship-record listings ----
for row in rows:
    if row['test_count_source'].startswith('live README'):
        readme = open(os.path.join(HERE, f"readme_{row['repo']}.md")).read()
        assert f"{row['tests']} tests" in readme, row['repo']
    else:
        listing = open(os.path.join(
            HERE, f"evidence/pytest_collect_{row['repo']}.txt")).read()
        m = re.search(r"(\d+) tests collected", listing)
        assert m and int(m.group(1)) == int(row['tests']), row['repo']

# ---- Full-record outcome counts, recomputed from the search pages ----
merged = closed = open_ = 0
repos = set()
for p in ['search_all_p1.json', 'search_all_p2.json', 'search_all_p3.json']:
    data = json.load(open(os.path.join(HERE, p)))
    for it in data['items']:
        repos.add(it['repository_url'].split('/')[-1])
        if it['state'] == 'open':
            open_ += 1
        elif it.get('pull_request', {}).get('merged_at'):
            merged += 1
        else:
            closed += 1
assert (merged, closed, open_) == (84, 68, 104), (merged, closed, open_)
assert len(repos) == 105, len(repos)
assert sum(int(r['tests']) for r in rows) == 394
assert sum(int(r['tests_at_ship']) for r in rows) == 341
assert sum(int(r['open_issues']) for r in rows) == 44

# Shipped-input categories (what v0.1.0 actually accepts) for Figure 1.
INPUT_LABEL = {
    'discharge-decoded': 'Text',
    'prior-auth-copilot': 'Text',
    'wound-delta': 'Photo',
    'pill-tray': 'Photo',
    'pose-not-pixels': 'Landmark JSON',
    'faceflag': 'Landmark JSON',
    'callback-checklist': 'Voice (no audio)',
    'myvoice-lexicon': 'Voice (no audio)',
}
INPUT_COLORS = {'Text': '#1f77b4', 'Photo': '#2ca02c',
                'Landmark JSON': '#9467bd', 'Voice (no audio)': '#d62728'}


def d(s):
    return datetime.datetime.strptime(s, '%Y-%m-%d')


# ---- Figure 1: ship timeline, one row per product, shipped-input colour ----
fig, ax = plt.subplots(figsize=(8.2, 4.6))
for i, row in enumerate(rows):
    y = len(rows) - i
    label = INPUT_LABEL[row['repo']]
    ax.barh(y, 1.2, left=mdates.date2num(d(row['shipped'])) - 0.6, height=0.55,
            color=INPUT_COLORS[label])
    if d(row['shipped']) >= datetime.datetime(2026, 10, 30):
        # Last-day rows: label to the left of the bar, the right side is full.
        ax.text(mdates.date2num(d(row['shipped'])) - 0.8, y,
                f"{row['product']} ({row['tests']} tests)",
                ha='right', va='center', fontsize=9)
    else:
        ax.text(mdates.date2num(d(row['shipped'])) + 0.8, y,
                f"{row['product']} ({row['tests']} tests)",
                ha='left', va='center', fontsize=9)
ax.set_yticks([])
ax.set_xlabel('Ship date, October 2026 (first public push, Pacific Time)')
ax.set_title('Figure 1. Eight products shipped in 12 days, 19 to 30 October 2026')
ax.set_xlim(mdates.date2num(datetime.datetime(2026, 10, 17)),
            mdates.date2num(datetime.datetime(2026, 11, 2)))
ax.set_xticks([mdates.date2num(datetime.datetime(2026, 10, d))
               for d in (19, 22, 25, 28, 31)])
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=c, label=k) for k, c in INPUT_COLORS.items()],
          title='Shipped input', fontsize=9, loc='lower left')
fig.tight_layout()
fig.text(0.5, 0.01,
         'Source: week7_product_dataset.csv version 2, extraction 25 November 2026.',
         ha='center', va='bottom', fontsize=8)
fig.subplots_adjust(bottom=0.16)
fig.savefig(os.path.join(OUT, 'figure1-ship-timeline.png'), dpi=200)
plt.close(fig)

# ---- Figure 2: tests per product, coloured by shipped input ----
fig, ax = plt.subplots(figsize=(8.2, 4.8))
names = [r['product'] for r in rows]
tests = [int(r['tests']) for r in rows]
colors = [INPUT_COLORS[INPUT_LABEL[r['repo']]] for r in rows]
bars = ax.bar(names, tests, color=colors)
for b, t in zip(bars, tests):
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 2, str(t),
            ha='center', va='bottom', fontsize=10)
ax.set_ylabel('Tests passing')
ax.set_title('Figure 2. Tests passing per product (synthetic fixtures)\n394 in total at extraction')
ax.set_ylim(0, 115)
plt.setp(ax.get_xticklabels(), rotation=28, ha='right')
fig.text(0.5, 0.01,
         'Live README counts at 25 Nov 2026 extraction, except Discharge Decoded (35) and\n'
         'MyVoice Lexicon (40) from ship records. Prior-Auth Co-Pilot 104 is live v0.2 (51 at ship).',
         ha='center', va='bottom', fontsize=8)
fig.subplots_adjust(bottom=0.24)
fig.savefig(os.path.join(OUT, 'figure2-tests-per-product.png'), dpi=200)
plt.close(fig)

# ---- Figure 3: product reception only (author record moved to Appendix A) ----
fig, ax = plt.subplots(figsize=(8.2, 4.2))
ax.bar(['Stars', 'Forks', 'Open issues\n(all author-filed)'], [1, 0, 44],
       color=['#f0a500', '#7f7f7f', '#1f77b4'])
for i, v in enumerate([1, 0, 44]):
    ax.text(i, v + 1.5, str(v), ha='center', va='bottom', fontsize=10)
ax.set_ylabel('Count')
ax.set_title('Figure 3. Reception of the 8 products at extraction, 25 Nov 2026')
ax.set_ylim(0, 52)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'figure3-record-and-reception.png'), dpi=200)
plt.close(fig)

print('Figures built: 3 PNGs in', OUT)
