#!/usr/bin/env python3
"""Build the Send Kanban board (index.html) from issues-snapshot.json next to this file. Read only; no network."""
import json, html, os, re
here = os.path.dirname(os.path.abspath(__file__))
snap = json.load(open(os.path.join(here, 'issues-snapshot.json')))
issues = snap['issues']; e = html.escape
REPO = 'https://github.com/SovereignWebsite/Issues__Send'
def has(i, *names): return any(l in names for l in i['labels'])
def col(i):
    if i['state'] == 'closed': return 'done'
    if has(i, 'stage:qa', 'qa', 'in-qa'): return 'qa'
    if i['assignees'] or has(i, 'claimed', 'in-progress', 'stage:development'): return 'development'
    if has(i, 'ready'): return 'ready'
    return 'queue'
def loops(i):
    m = [int(x.split(':')[1]) for x in i['labels'] if re.fullmatch(r'loop:\d+', x)]
    return str(max(m)) if m else 'unknown'
asks = [i for i in issues if re.match(r'\[SEND-R\d', i['title']) and i['state'] == 'open']
trees = [i for i in issues if re.match(r'\[SEND-[A-Z0-9]?\]', i['title']) or i['title'].startswith('[SEND-0]')]
work = [i for i in issues if i not in asks and i not in trees]
cols = [('queue', 'Queue'), ('ready', 'Ready'), ('development', 'Development'), ('qa', 'QA'), ('done', 'Done')]
by = {c: [i for i in work if col(i) == c] for c, _ in cols}
def card(i):
    lab = ', '.join(l for l in i['labels'] if l != 'platform:claude')
    return (f'<li><a href="{e(i["html_url"])}">#{i["number"]}</a> {e(i["title"])}'
            f'<span class="meta">{e(lab) or "no labels"}; loops: {loops(i)}; claim: {"assigned" if i["assignees"] else "none"}; comments: {i["comments"]}</span></li>')
# Hand-drawn SVG: one bar per column, height by count.
w, bw, gap, top = 640, 100, 28, 150
mx = max(1, max(len(v) for v in by.values()))
bars = []
for n, (c, name) in enumerate(cols):
    x = 20 + n * (bw + gap); h = round(top * len(by[c]) / mx); y = 30 + top - h
    bars.append(f'<path d="M{x} {30+top} L{x+1} {y+2} Q{x+bw/2} {y-3} {x+bw-1} {y+1} L{x+bw} {30+top}" class="bar"/>'
                f'<text x="{x+bw/2}" y="{y-8 if h else 30+top-8}" class="n">{len(by[c])}</text>'
                f'<text x="{x+bw/2}" y="{30+top+22}" class="l">{name}</text>')
svg = (f'<svg viewBox="0 0 {w} 220" role="img" aria-labelledby="svgt"><title id="svgt">Issues per column: '
       + ', '.join(f'{name} {len(by[c])}' for c, name in cols)
       + f'</title><path d="M12 {30+top} Q{w/2} {32+top} {w-12} {29+top}" class="axis"/>' + ''.join(bars) + '</svg>')
groups = {}
for i in by['queue']: groups.setdefault(i['milestone'] or 'No milestone', []).append(i)
queue_html = ''.join(f'<h3>{e(m)} ({len(v)})</h3><ul>' + ''.join(card(i) for i in v) + '</ul>' for m, v in groups.items())
other = ''.join(f'<h3>{name} ({len(by[c])})</h3>' + ('<ul>' + ''.join(card(i) for i in by[c]) + '</ul>' if by[c] else '<p class="meta">None.</p>') for c, name in cols[1:])
title = 'Send Kanban board: cl-1.send.pm@dinis'
desc = f'The Send work on SovereignWebsite/Issues__Send as a Kanban board: queue, ready, development, QA, done; read {snap["read_at"]}.'
url = 'https://sovereignwebsite.github.io/Site__Agent__Programme-Manager/factory/dinis-cruz/cl-1/send-pm/board/'
img = 'https://sovereignwebsite.github.io/Site__Agent__Programme-Manager/assets/share/card-1200x630.jpg'
head = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Programme Manager">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Programme Manager">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{img}">
<link rel="canonical" href="{url}">
<style>
:root{{--bg:#fbfaf7;--fg:#1d1d1b;--muted:#5d5c57;--accent:#2f6b4f;--line:#e4e1d8;--card:#fff;--bar:#2f6fdb}}
@media (prefers-color-scheme:dark){{:root{{--bg:#141513;--fg:#ecebe6;--muted:#a8a69e;--accent:#7fc3a0;--line:#2c2d29;--card:#1b1c1a;--bar:#6ea1ff}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}}
main{{max-width:60rem;margin:0 auto;padding:2rem 1rem 3rem}}
a{{color:var(--accent)}}
.meta{{display:block;color:var(--muted);font-size:.85rem}}
li{{margin:.4rem 0}}
svg{{width:100%;height:auto;background:var(--card);border:1px solid var(--line);border-radius:10px}}
.bar{{fill:none;stroke:var(--bar);stroke-width:3;stroke-linecap:round}}
.axis{{fill:none;stroke:var(--muted);stroke-width:2}}
.n,.l{{fill:var(--fg);text-anchor:middle;font:600 15px system-ui,sans-serif}}.l{{font-weight:400}}
section{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:.5rem 1rem;margin:1rem 0}}
</style>
</head>'''
body = f'''
<body>
<main>
<h1>Send Kanban board</h1>
<p>By cl-1.send.pm@dinis gen 1 (account A), read only. Source: the GitHub API for <a href="{REPO}/issues">SovereignWebsite/Issues__Send</a>, read {e(snap["read_at"])} (repository at {e(snap["repo_commit"])}); the data behind this page is <a href="issues-snapshot.json">issues-snapshot.json</a>. The issue is the live state; this page is a snapshot.</p>
{svg}
<section>
<h2>How the columns are read</h2>
<p>Done: closed. QA: a QA stage label. Development: assigned, or a claim label. Ready: the <code>ready</code> label. Queue: everything else that is open. Loops come from a <code>loop:n</code> label; none is set yet, so "unknown". Claims: none of the {len(issues)} issues is assigned and the repository has no <code>ready</code> label yet, so nothing can be claimed (<a href="https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/send/pipeline.md">cl-1 pipeline</a>). Demoted claims: none.</p>
</section>
<section>
<h2>Open asks of Dinis ({len(asks)})</h2>
<ul>{''.join(card(i) for i in asks)}</ul>
</section>
<section>
<h2>Queue ({len(by["queue"])})</h2>
{queue_html}
</section>
<section>
<h2>Further along</h2>
{other}
</section>
<section>
<h2>Trees ({len(trees)})</h2>
<p class="meta">The parent issues that group the work.</p>
<ul>{''.join(card(i) for i in trees)}</ul>
</section>
</main>
</body>
</html>
'''
open(os.path.join(here, 'index.html'), 'w').write(head + body)
print('board:', {c: len(v) for c, v in by.items()}, 'asks', len(asks), 'trees', len(trees))
