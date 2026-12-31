import sys
S='/tmp/claude-0/s/394719340526/scratchpad'
ever=set(l.rstrip('\n') for l in open(S+'/w/everlines.txt',errors='replace'))
for p in sys.argv[1:]:
    print('=== '+p.split('issues/send-')[-1]); cur=None; n=0
    for l in open(p,errors='replace'):
        if l.startswith('+++ '): cur=l[6:].strip(); continue
        if l.startswith('+') and cur and 'tests/' not in cur:
            s=l[1:].strip()
            if len(s)>=15 and s not in ever and n<4: print('  '+cur+': '+s[:170]); n+=1
