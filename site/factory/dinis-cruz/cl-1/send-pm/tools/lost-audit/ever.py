import sys,re,os
S='/tmp/claude-0/s/394719340526/scratchpad'
ever=set(l.rstrip('\n') for l in open(S+'/w/everlines.txt',errors='replace'))
for line in open(S+'/w/patch.tsv'):
    r=line.rstrip('\n').split('\t')
    if len(r)<4: continue
    p=S+'/issues/'+r[1]; adds=[]
    cur=None
    for l in open(p,errors='replace'):
        if l.startswith('+++ '): cur=l[4:].strip(); continue
        if l.startswith('+') and cur and 'issues/' not in cur:
            s=l[1:].strip()
            if len(s)>=15: adds.append(s)
    h=sum(1 for s in adds if s in ever)
    print('%s\t%s\t%d/%d\t%.2f'%(r[0],r[1].replace('issues/send-',''),h,len(adds),h/len(adds) if adds else -1))
