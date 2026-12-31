import json,subprocess,time,os,datetime
R='repos/SovereignWebsite/Issues__Send'
for n in (1062,1063,1064,1065):
    if os.path.exists(f'issues/send-{n}/issue.json'): print(n,'exists'); continue
    i=json.loads(subprocess.run(['gh','api',f'{R}/issues/{n}'],capture_output=True,text=True).stdout)
    par=json.loads(subprocess.run(['gh','api',f'{R}/issues/{n}/parent'],capture_output=True,text=True).stdout or '{}') if True else {}
    pn=par.get('number') if isinstance(par,dict) else None
    title=i['title']; body=i['body'] or ''
    os.makedirs(f'issues/send-{n}',exist_ok=True)
    part=f' / Part of [send-{pn}](../send-{pn}/README.md)' if pn else ''
    nav=f'# {n}: {title}\n\n<!-- nav: made by nav.py, do not edit by hand -->\n> [All issues](https://sovereignwebsite.github.io/Issues__Send/){part} / **send-{n}**<br>\n> **[Comment on issue #{n}](https://github.com/SovereignWebsite/Issues__Send/issues/{n})** · [This issue on the web](https://sovereignwebsite.github.io/Issues__Send/issues/send-{n}/)\n<!-- /nav -->\n\n'
    open(f'issues/send-{n}/README.md','w').write(nav+body+('\n' if not body.endswith('\n') else ''))
    ts=lambda s:int(datetime.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()*1000)
    labels=[l['name'] for l in i['labels']]
    d={"node_type":"task","node_index":n,"label":f"send-{n}","title":title,"description":body.split('\n')[0][:240] if body else title,
       "status":i['state'],"created_at":ts(i['created_at']),"updated_at":ts(i['updated_at']),"created_by":"cl-1.send.conductor@dinis" if 'conductor' in body[:80] else "cl-1.send.ambassador@dinis" if 'ambassador' in body[:80] else "unknown",
       "tags":labels,"links":([{"verb":"part-of","target":f"send-{pn}","url":f"https://github.com/SovereignWebsite/Issues__Send/issues/{pn}"}] if pn else []),
       "properties":{"github":{"repository":"SovereignWebsite/Issues__Send","number":n,"url":i['html_url'],"state":i['state']},
       "github_comments":{"read_up_to":0,"read_at":time.strftime('%Y-%m-%dT%H:%MZ',time.gmtime()),"api":f"https://api.github.com/repos/SovereignWebsite/Issues__Send/issues/{n}/comments"}}}
    open(f'issues/send-{n}/issue.json','w').write(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
    o={"v":1,"level":"issue","issue":f"send-{n}","extends":"../../ontology","place":{"kind":"product","platform":["any"],"clarity":"full"},"links":[]}
    if 'every-account' in labels: o['place']['passes']='every-account'
    open(f'issues/send-{n}/ontology.json','w').write(json.dumps(o,indent=1,ensure_ascii=False)+"\n")
    print(n,'made, parent',pn,labels[:5])
