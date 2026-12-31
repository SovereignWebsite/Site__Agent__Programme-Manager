"""Make the folders of new issues in a clone of Issues__Send, from GitHub. Writes files only, never to GitHub.
Usage, from the root of the clone:  python3 folders.py plan.json
plan.json: {"1149": {"parent": 521, "stage": "next", "labels": ["next"], "maker": "cl-1.send.issues@dinis"}, ...}
After mkf.py of cl-1.send.pm; new here: the plan is a file, and a folder that is there is never touched."""
import datetime, json, os, subprocess, sys, time
R = 'repos/SovereignWebsite/Issues__Send'; G = 'https://github.com/SovereignWebsite/Issues__Send/issues/'
W = 'https://sovereignwebsite.github.io/Issues__Send/'
AXES = {'area': 'area', 'focus': 'focus', 'dinis': 'from-dinis', 'maturity': 'maturity'}
ms = lambda s: int(datetime.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp() * 1000)
for n, p in json.load(open(sys.argv[1])).items():
    d = f'issues/send-{n}'
    if os.path.exists(d + '/issue.json'): print(n, 'is there, not touched'); continue
    i = json.loads(subprocess.run(['gh', 'api', f'{R}/issues/{n}'], capture_output=True, text=True, check=True).stdout)
    body = i['body'] or ''; par = p.get('parent'); labels = sorted({l['name'] for l in i['labels']} | set(p.get('labels', [])))
    os.makedirs(d, exist_ok=True)
    part = f' / Part of [send-{par}](../send-{par}/README.md)' if par else ''
    nav = (f'# {n}: {i["title"]}\n\n<!-- nav: made by nav.py, do not edit by hand -->\n> [All issues]({W}){part} / **send-{n}**<br>\n'
           f'> **[Comment on issue #{n}]({G}{n})** · [This issue on the web]({W}issues/send-{n}/)\n<!-- /nav -->\n\n')
    open(d + '/README.md', 'w').write(nav + body.replace('\r\n', '\n').rstrip('\n') + '\n')
    first = next((l for l in body.split('\n') if l.strip() and not l.startswith(('>', '#', '**cl-'))), i['title'])
    J = {"node_type": "task", "node_index": int(n), "label": f"send-{n}", "title": i['title'], "description": first.strip()[:240], "status": i['state'],
         "created_at": ms(i['created_at']), "updated_at": ms(i['updated_at']), "created_by": p.get('maker', 'unknown'), "tags": labels,
         "links": [{"verb": "part-of", "target": f"send-{par}", "url": f"{G}{par}"}] if par else [],
         "properties": {"github": {"repository": "SovereignWebsite/Issues__Send", "number": int(n), "url": i['html_url'], "state": i['state']},
                        "github_comments": {"read_up_to": 0, "read_at": time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), "api": f"https://api.github.com/{R}/issues/{n}/comments"}}}
    place = {"kind": "product", "platform": ["any"], "clarity": "full"}
    for l in labels:
        k, _, v = l.partition(':')
        if k == 'area': place.setdefault('area', []).append(v)
        elif k in AXES and v: place[AXES[k]] = v
        elif k == 'site': place['site'] = v
        elif l == 'backend:no': place['backend'] = 'no'
        elif l == 'ready': place['ready'] = 'ready'
        elif l == 'every-account': place['passes'] = 'every-account'
    if p.get('stage'): place['stage'] = p['stage']
    O = {"v": 1, "level": "issue", "issue": f"send-{n}", "extends": "../../ontology", "place": place, "links": []}
    for f, x in (('issue.json', J), ('ontology.json', O)): open(f'{d}/{f}', 'w').write(json.dumps(x, indent=1, ensure_ascii=False) + "\n")
    print(n, 'made, parent', par, labels)
