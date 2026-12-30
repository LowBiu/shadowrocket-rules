"""Build ordered Shadowrocket lists. Fail closed on missing or malformed sources."""
import concurrent.futures, json, subprocess, ipaddress
from pathlib import Path
groups=json.loads(Path('sources.json').read_text())
def load(src):
    path,*opts=src.split()
    if path.startswith('rules/'):
        data=Path(path).read_text()
    else:
        assert path.startswith('https://raw.githubusercontent.com/')
        data=subprocess.check_output(['curl','-qfsS','--max-time','30','--retry','3',path]).decode('utf-8-sig')
    rows=[]
    for line in data.splitlines():
        line=line.strip()
        if not line or line.startswith(('#',';')):continue
        kind,value,*extra=line.split(',')
        assert kind in ('DOMAIN','DOMAIN-SUFFIX','DOMAIN-KEYWORD','DOMAIN-WILDCARD','IP-CIDR','IP-CIDR6','IP-ASN','USER-AGENT','URL-REGEX') and value and extra in ([],['no-resolve']), (src,line)
        if kind.startswith('IP-CIDR'):ipaddress.ip_network(value,strict=False)
        if opts and not extra and kind.startswith('IP-'):line+=',no-resolve'
        rows.append(line)
    assert rows,src
    return rows
sources=sum(groups.values(),[])
with concurrent.futures.ThreadPoolExecutor(8) as pool:
    cache=dict(zip(sources,pool.map(load,sources)))
# Preserve two public Max domains at media priority.
early=['DOMAIN-SUFFIX,'+x for x in ('discomax.com','brightline.tv')]
assert all(x in cache[groups['Global'][-1]] for x in early)
for name,items in groups.items():
    rows=early.copy() if name=='Media' else []
    for item in items:rows.extend(cache[item])
    rows=list(dict.fromkeys(rows))
    Path('merged').mkdir(exist_ok=True)
    Path('merged',name+'.list').write_text('\n'.join(rows)+'\n')
    print(name,len(rows))
