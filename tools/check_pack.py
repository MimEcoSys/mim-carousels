from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parents[1]
m=json.loads((P/'manifest.json').read_text(encoding='utf-8'))
errors=[]
for entry in m['files']:
    p=P/entry['path']
    if not p.is_file():errors.append('Missing: '+entry['path']);continue
    b=p.read_bytes()
    if len(b)!=entry['bytes'] or hashlib.sha256(b).hexdigest()!=entry['sha256']:errors.append('Changed: '+entry['path'])
if errors:
    print('\n'.join(errors));sys.exit(1)
print(f"OK · pack {m['version']} · {len(m['files'])} files · SHA-256 match")
