import json, os, urllib.request
PRINTER = os.environ.get('PRINTER')
if not PRINTER:
    raise SystemExit('Set PRINTER, e.g. PRINTER=192.168.1.50 python3 apply.py')
BASE = os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(os.path.join(BASE, 'previous.json')):
    raise SystemExit('Run save.py first to save the current settings.')
data = json.load(open(os.path.join(BASE, 'macros.json'), encoding='utf-8'))
for key in ('stored', 'categories', 'expanded'):
    body = json.dumps({'namespace': 'fluidd', 'key': 'macros.' + key, 'value': data[key]}, ensure_ascii=False).encode('utf-8')
    req = urllib.request.Request(f'http://{PRINTER}:7125/server/database/item', data=body,
                                 headers={'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=10) as response:
        print(key, response.read().decode())
print('Reload Fluidd.')
