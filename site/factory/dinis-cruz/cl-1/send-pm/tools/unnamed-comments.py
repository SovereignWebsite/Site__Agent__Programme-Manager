#!/usr/bin/env python3
"""List comments on SovereignWebsite/Issues__Send that do not name the agent or person who wrote them (issue 51).
A comment names its maker when one of its first three lines holds an agent id such as cl-1.send.pm@dinis, a short
name such as cl-1.send.conductor or cg-1.send.design, or "Dinis". Read only; uses `gh api` and prints a table.
Usage: python3 unnamed-comments.py [--since 2026-12-26T00:00:00Z]"""
import json, re, subprocess, sys
since = sys.argv[sys.argv.index('--since') + 1] if '--since' in sys.argv else '2026-12-20T00:00:00Z'
NAME = re.compile(r'\b(c[lg]-\d+\.[a-z0-9.-]+(@dinis)?|[a-z]+\.[a-z]@SovereignWebsite\.dinis|Dinis)\b', re.I)
out, page = [], 1
while True:
    r = subprocess.run(['gh', 'api', f'repos/SovereignWebsite/Issues__Send/issues/comments?since={since}&per_page=100&page={page}'], capture_output=True, text=True)
    batch = json.loads(r.stdout or '[]')
    if not batch: break
    for c in batch:
        head = '\n'.join((c.get('body') or '').strip().split('\n')[:3])
        if not NAME.search(head):
            out.append((c['issue_url'].rsplit('/', 1)[1], c['created_at'][:16], c['user']['login'], head[:80].replace('\n', ' ')))
    page += 1
print(f'{len(out)} comments since {since} name no maker in their first three lines')
for n, t, u, h in out: print(f'#{n}\t{t}\t{u}\t{h}')
