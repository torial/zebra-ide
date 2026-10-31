import json,collections,html
S=json.load(open('out/sites.json')); O=json.load(open('out/operations.json')); A=json.load(open('out/editor_api.json'))
# markdown: sites
def esc(x): return x.replace('|','\\|')
md=['# Every `sci(` / `sciStr(` site of src/ide.zbr (131)\n','| # | line | call | message | w | l | result read | function / handler | operation |','|---|---|---|---|---|---|---|---|---|']
for s in S:
    md.append('| %d | %d | %s | %s | `%s` | `%s` | %s | %s | %s %s |'%(s['site'],s['line'],s['call'],s['message'],esc(s['w']),esc(s['l']),('yes ('+s['result_use']+')') if s['result_read'] else 'no',s['function']+((' / '+s['handler']) if s['handler'] else ''),s['operation'],s['operation_name']))
open('out/sites.md','w').write('\n'.join(md)+'\n')
# markdown: operations
m=['# Operations (31) with contracts and the three-backend classification\n','Backends: **Scintilla** (as is), **ui2** (`code_editor`: ui/component_editor*.v, ui/text_editor.v of vlang/ui2 master 7cffd01), **headless** (a plain text buffer, no view). Status: as-is / exists / close / partial / missing / n/a.\n']
for o in O:
    c=o['contract']
    m.append('## %s %s: %d site(s)\n'%(o['id'],o['name'],o['sites']))
    m.append('- Sites (lines of ide.zbr): %s. Messages: %s.'%(', '.join(map(str,o['site_lines'])),', '.join('%s x%d'%(k,v) for k,v in o['messages'].items())))
    m.append('- Serves: %s.'%'; '.join(o['features']))
    if o['callers']: m.append('- Callers of its helper(s) in ide.zbr: %s.'%', '.join('%s %d'%(k,v) for k,v in o['callers'].items()))
    for k in ('inputs','reads','leaves','must_hold','scintilla_free'):
        m.append('- **%s:** %s'%({'inputs':'Inputs','reads':'Reads','leaves':'Leaves','must_hold':'Must hold afterwards','scintilla_free':'Scintilla does for free'}[k],c[k]))
    for b,v in o['backends'].items(): m.append('- **%s: %s.** %s'%(b,v['status'],v['note']))
    m.append('')
open('out/operations.md','w').write('\n'.join(m))
# tallies
for b in ('scintilla','ui2','headless'):
    t=collections.Counter(); ts=collections.Counter()
    for o in O:
        t[o['backends'][b]['status']]+=1; ts[o['backends'][b]['status']]+=o['sites']
    print(b,dict(t),dict(ts))
