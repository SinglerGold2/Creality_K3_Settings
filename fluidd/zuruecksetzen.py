import json, os, urllib.request
PRINTER = os.environ.get('PRINTER')
if not PRINTER:
    raise SystemExit('Set PRINTER, e.g. PRINTER=192.168.1.50 python3 zuruecksetzen.py')
BASE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(BASE, 'vorher.json'), encoding='utf-8'))
for key in ('stored', 'categories', 'expanded'):
    body = json.dumps({'namespace': 'fluidd', 'key': 'macros.' + key, 'value': data[key]}, ensure_ascii=False).encode('utf-8')
    req = urllib.request.Request(f'http://{PRINTER}:7125/server/database/item', data=body,
                                 headers={'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=10) as response:
        print(key, response.read().decode())
print('Old settings restored. Reload Fluidd.')
