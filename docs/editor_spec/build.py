import json,re,collections
from ops_data import OPS
S=json.load(open('sites_raw.json'))
op_of={}
for op in OPS:
    for l in op['lines']: op_of[l]=op
# --- sites.json
for i,s in enumerate(S,1):
    op=op_of[s['line']]
    s['site']=i
    s['operation']=op['id']; s['operation_name']=op['name']
    s['feature_context']=s['handler'] or s['function']
for s in S: s['w_use']=s['w']; s['l_use']=s['l']
json.dump(S,open('out/sites.json','w'),indent=1)
# --- operations.json
by=collections.defaultdict(list)
for s in S: by[s['operation']].append(s)
ops=[]
for op in OPS:
    ss=by[op['id']]
    msgs=collections.Counter(s['message'] for s in ss)
    d=dict(id=op['id'],name=op['name'],sites=len(ss),site_lines=[s['line'] for s in ss],messages=dict(msgs),distinct_messages=len(msgs),
           reads_result_at=[s['line'] for s in ss if s['result_read']],features=op['features'],callers=op.get('callers',{}),
           contract=op['contract'],backends={k:dict(status=v[0],note=v[1]) for k,v in op['backends'].items()})
    ops.append(d)
json.dump(ops,open('out/operations.json','w'),indent=1)
# --- message stats
mc=collections.Counter(s['message'] for s in S)
print('sites',len(S),'messages',len(mc),'operations',len(ops),'sciStr',sum(1 for s in S if s['call']=='sciStr'),'result read',sum(1 for s in S if s['result_read']))
# --- non-sci editor surface
src=open('src/src/ide.zbr').read().split('\n')
api=collections.defaultdict(list)
for i,l in enumerate(src,1):
    code=l.split('#')[0]
    for m in re.finditer(r'([\w!.]+)\.(getText|setText|setReadOnly|setLanguage|getLanguage|restyle|takeCharAdded|takeMarginClick|takeModified|takeKey|render)\(',code):
        recv=m.group(1)
        if recv in('g',): continue
        api[m.group(2)].append(dict(line=i,receiver=recv))
for i,l in enumerate(src,1):
    for m in re.finditer(r'CodeEditor\.(forZebra|forFile)\(',l): api['CodeEditor.'+m.group(1)].append(dict(line=i,receiver='CodeEditor'))
json.dump({k:dict(count=len(v),sites=v) for k,v in api.items()},open('out/editor_api.json','w'),indent=1)
print({k:len(v) for k,v in api.items()}, sum(len(v) for v in api.values()))
# ranking
rank=sorted(ops,key=lambda o:(-o['sites'],o['id']))
print([(o['id'],o['name'],o['sites']) for o in rank[:12]])
