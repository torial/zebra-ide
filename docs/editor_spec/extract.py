import re,json
SRC='src/src/ide.zbr'
L=open(SRC).read().split('\n')
sites=[]
def split_args(s):
    out=[];depth=0;cur=''
    for ch in s:
        if ch in '([': depth+=1
        if ch in ')]': depth-=1
        if ch==',' and depth==0: out.append(cur.strip());cur=''
        else: cur+=ch
    out.append(cur.strip()); return out
def enclosing(i):
    # nearest preceding top-level def
    j=i
    while j>=0:
        m=re.match(r'def (\w+)',L[j])
        if m: return m.group(1),j+1
        j-=1
    return '',0
def handler(i):
    j=i
    while j>=0:
        m=re.match(r'\s+on (Msg\.\w+)',L[j])
        if m: return m.group(1)
        if re.match(r'def ',L[j]): break
        j-=1
    return ''
pat=re.compile(r'(\b[\w!.]+?)\.(sci|sciStr)\((.*)\)\s*(?:#.*)?$')
for i,line in enumerate(L):
    if '.sci(' not in line and '.sciStr(' not in line: continue
    code=line.split('#')[0].rstrip()
    m=re.search(r'([\w!]+(?:\.[\w!]+)*)\.(sciStr|sci)\(',code)
    recv,kind=m.group(1),m.group(2)
    # find matching paren
    k=m.end();depth=1
    while depth and k<len(code):
        if code[k]=='(':depth+=1
        elif code[k]==')':depth-=1
        k+=1
    inner=code[m.end():k-1]
    a=split_args(inner)
    assert len(a)==3,(i+1,a)
    before=code[:m.start()].strip()
    after=code[k:].strip()
    # result read: assigned, returned, compared, or used inside an expression
    read=False; how='ignored'
    if re.match(r'(var\s+\w+(:\s*\w+)?\s*=|\w[\w.!]*\s*=)\s*$',before) or re.match(r'(var\s+[\w]+\s*(:\s*\w+)?\s*=|[\w.!]+\s*=)\s*$',before):
        read=True;how='assigned'
    elif before.startswith('return'):
        read=True;how='returned'
    elif before!='' or after!='':
        read=True;how='inside an expression'
    fn,fl=enclosing(i)
    sites.append(dict(file='src/ide.zbr',line=i+1,receiver=recv,call=kind,message=a[0],w=a[1],l=a[2],result_read=read,result_use=how,function=fn,function_line=fl,handler=handler(i),source=line.strip()))
json.dump(sites,open('sites_raw.json','w'),indent=1)
print(len(sites), sum(1 for s in sites if s['call']=='sciStr'), len({s['message'] for s in sites}))
from collections import Counter
for k,v in Counter(s['message'] for s in sites).most_common(): print(v,k)
