# Builds index.html from programme.json: python3 build.py (run in this folder)
import json, html
d = json.load(open('programme.json'))
B = 'https://sovereignwebsite.github.io/Site__Agent__Programme-Manager'
U = B + '/factory/dinis-cruz/cl-8/programme/'
e = html.escape
T = 'Programme board: all projects'
D = 'One view of every project across the accounts: owner, state, what waits on Dinis, dependencies.'
cls = {'running': 'ok', 'in progress': 'ok', 'blocked': 'no', 'partly blocked': 'cond', 'idle': 'muted', 'on hold': 'cond'}
waits = sum(len(p['waits_on_dinis']) for p in d['projects'])
blocked = sum(1 for p in d['projects'] if 'blocked' in p['state'])
rows = ''.join(f"<tr><td><b>{e(p['name'])}</b><br><span class=\"muted\">{e(p['owner'])}</span></td><td class=\"{cls.get(p['state'].split(' since')[0], 'muted')}\">{e(p['state'])}</td><td>{e(p['summary'])}</td><td>{'<ul>' + ''.join('<li>'+e(w)+'</li>' for w in p['waits_on_dinis']) + '</ul>' if p['waits_on_dinis'] else 'nothing'}</td><td>{e('; '.join(p['depends_on'])) or 'none'}</td></tr>" for p in d['projects'])
acc = ''.join(f"<tr><td><b>{e(a['id'])}</b></td><td>{e(a['maestro'])}</td><td>{e(a['focus'])}</td><td>{e(a.get('last_seen','') or '')}</td><td>{e(a['detail'])}</td></tr>" for a in d['accounts'])
src = ''.join('<li>'+e(s)+'</li>' for s in d['sources'])
head = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T}</title>
<meta name="description" content="{D}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Programme Manager">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{U}">
<meta property="og:title" content="{T}">
<meta property="og:description" content="{D}">
<meta property="og:image" content="{B}/assets/share/card-1200x630.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Programme Manager">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{T}">
<meta name="twitter:description" content="{D}">
<meta name="twitter:image" content="{B}/assets/share/card-1200x630.jpg">
<link rel="canonical" href="{U}">
<style>
:root{{--bg:#fbfaf7;--fg:#1d1d1b;--muted:#5d5c57;--accent:#2f6b4f;--line:#e4e1d8;--warn:#8a5a00;--bad:#9b2c2c}}
@media (prefers-color-scheme:dark){{:root{{--bg:#141513;--fg:#ecebe6;--muted:#a8a69e;--accent:#7fc3a0;--line:#2c2d29;--warn:#e0b25a;--bad:#f08a8a}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}}
main{{max-width:80rem;margin:0 auto;padding:2rem 1rem 3rem}}.skip{{position:absolute;left:-999px}}.skip:focus{{left:1rem;top:1rem}}
h1{{font-size:1.8rem;margin:.2rem 0 .5rem}}h2{{font-size:1.25rem;margin:2rem 0 .6rem;border-bottom:2px solid var(--accent);padding-bottom:.2rem}}
.mark{{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:600;margin:0}}
.big{{display:grid;grid-template-columns:repeat(auto-fit,minmax(9rem,1fr));gap:.8rem;margin:1rem 0}}.big div{{border:1px solid var(--line);border-radius:8px;padding:.6rem .8rem}}.big b{{display:block;font-size:1.8rem;color:var(--accent)}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:.9rem}}th,td{{text-align:left;vertical-align:top;padding:.45rem .5rem;border-bottom:1px solid var(--line)}}td ul{{margin:0;padding-left:1.1rem}}
.ok{{color:var(--accent);font-weight:600}}.cond{{color:var(--warn);font-weight:600}}.no{{color:var(--bad);font-weight:600}}.muted{{color:var(--muted)}}a{{color:var(--accent)}}
footer{{max-width:80rem;margin:0 auto;padding:0 1rem 2rem;color:var(--muted);font-size:.85rem}}
@media print{{@page{{size:A4 landscape;margin:12mm}}body{{font-size:10pt}}}}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to the board</a>
<main id="main">
<p class="mark">Programme board v0.1</p>
<h1>All projects, one view</h1>
<p class="muted">As of {e(d['as_of'])}, by {e(d['owner'])}. cl-8 in detail; other accounts listed, detail to come from their maestros. Data: <a href="programme.json">programme.json</a>.</p>
<div class="big"><div><b>{len(d['projects'])}</b>projects on cl-8</div><div><b>{blocked}</b>blocked or partly blocked</div><div><b>{waits}</b>items waiting on Dinis</div><div><b>{len(d['accounts'])}</b>accounts</div></div>
<h2>cl-8 projects</h2>
<div class="scroll"><table><thead><tr><th scope="col">Project and owner</th><th scope="col">State</th><th scope="col">Where it is</th><th scope="col">Waiting on Dinis</th><th scope="col">Depends on</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>Accounts</h2>
<div class="scroll"><table><thead><tr><th scope="col">Account</th><th scope="col">Maestro</th><th scope="col">Focus</th><th scope="col">Last seen</th><th scope="col">Project detail</th></tr></thead><tbody>{acc}</tbody></table></div>
<h2>Sources</h2><ul>{src}</ul>
</main>
<footer><p>{e(d['basis'])}</p></footer>
</body>
</html>
'''
open('index.html', 'w').write(head)
print('built', len(head))
