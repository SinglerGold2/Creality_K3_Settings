import json, os, urllib.request
PRINTER = os.environ.get('PRINTER')
if not PRINTER:
    raise SystemExit('Set PRINTER, e.g. PRINTER=192.168.1.50 python3 save.py')
BASE = os.path.dirname(os.path.abspath(__file__))

def get(key):
    url = f'http://{PRINTER}:7125/server/database/item?namespace=fluidd&key=macros.{key}'
    with urllib.request.urlopen(url, timeout=10) as response:
        return json.load(response)['result']['value']

data = {key: get(key) for key in ('stored', 'categories', 'expanded')}
with open(os.path.join(BASE, 'previous.json'), 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print('saved previous.json | stored:', len(data['stored']), '| categories:', len(data['categories']))
