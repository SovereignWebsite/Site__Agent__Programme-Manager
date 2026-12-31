import sys, os, re, subprocess, json
S='/tmp/claude-0/s/394719340526/scratchpad'
W=S+'/w'
trees={'dev':S+'/wt-dev','274':S+'/wt-274'}
def apply(tree,p,rev=False):
    a=['git','apply','--check']+(['-R'] if rev else [])+[p]
    return subprocess.run(a,cwd=tree,capture_output=True).returncode==0
def parse(p):
    files={};cur=None
    for l in open(p,errors='replace'):
        if l.startswith('+++ '):
            n=l[4:].strip()
            cur=n[2:] if n.startswith('b/') else n
            files.setdefault(cur,{'add':[],'del':[]})
        elif l.startswith('--- '): continue
        elif cur and l.startswith('+') :
            s=l[1:].strip()
            if len(s)>=15: files[cur]['add'].append(s)
        elif cur and l.startswith('-'):
            s=l[1:].strip()
            if len(s)>=15: files[cur]['del'].append(s)
    return files
cache={}
def content(tree,f):
    k=(tree,f)
    if k not in cache:
        try: cache[k]=open(os.path.join(tree,f),errors='replace').read()
        except: cache[k]=None
    return cache[k]
out=[]
for n in open(W+'/taken.txt').read().split():
    for fn in open(W+'/f/%s.txt'%n).read().split('\n'):
        if not re.search(r'\.(patch|diff)$',fn): continue
        p=S+'/issues/'+fn
        if not os.path.exists(p): out.append([n,fn,'MISSING']); continue
        files=parse(p)
        r=[n,fn]
        for t,tr in trees.items():
            fwd=apply(tr,p); rev=apply(tr,p,True)
            tot=0;hit=0;miss=[]
            for f,d in files.items():
                if f=='/dev/null': continue
                c=content(tr,f)
                for s in d['add']:
                    tot+=1
                    if c is not None and s in c: hit+=1
                    else: miss.append(f)
            r+= [t,'F' if fwd else '-','R' if rev else '-','%d/%d'%(hit,tot)]
        r.append(','.join(sorted(files))[:200])
        out.append(r)
for r in out: print('\t'.join(map(str,r)))
