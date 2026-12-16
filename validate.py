from pathlib import Path
import json, xml.etree.ElementTree as ET
p=Path(__file__).parent
a=json.loads((p/'layout.json').read_text()); letters=set(a['alphabet']); assert len(letters)==37
assert set(sum(a['touch_rows'],[])) | set(a['long_press'].values()) == letters
j=json.loads((p/'keyman/source/altai.keyman-touch-layout').read_text())
layers={l['id']:l for l in j['phone']['layer']}
for name,expected in [('default',letters),('shift',{x.upper() for x in letters}),('numeric',set('0123456789'))]:
 keys=[k for r in layers[name]['row'] for k in r['key']]; assert expected <= {k.get('text') for k in keys} | {s.get('text') for k in keys for s in k.get('sk',[])}
 assert all(k.get('nextlayer',name) in layers for k in keys)
 assert any(k['id']=='K_LOPT' for k in keys)
for f in (p/'cldr').glob('*.xml'): ET.parse(f)
print('PASS: alphabet, touch layers, switch references, XML well-formedness. No compiler or schema validation.')

import re, unicodedata
kmn=(p/'keyman/source/altai.kmn').read_text(encoding='utf-8-sig')
rules=re.findall(r'^\+ \[([^]]+)\] > U\+([0-9A-F]+)$',kmn,re.M)
assert len({key for key,code in rules})==len(rules), 'Duplicate hardware rule'
outputs={chr(int(code,16)) for key,code in rules}
assert letters | {c.upper() for c in letters} <= outputs
for layer in layers.values():
 for row in layer['row']:
  for key in row['key']:
   if key['id'].startswith('U_'):
    assert chr(int(key['id'][2:],16))==key['text']
    assert unicodedata.normalize('NFC',key['text'])==key['text']
print('PASS: hardware rule coverage, unique hardware rules, touch Unicode IDs and NFC.')
expected_rows=['йцуӱкенҥгшщзх','фывапроӧлдјжэ','ячсмитьбю']
assert [''.join(r) for r in a['touch_rows']]==expected_rows
for name in ('default','shift'):
 rows=layers[name]['row']; assert len(rows)==5
 assert ''.join(k['text'] for k in rows[0]['key'])=='1234567890'
 actual=[''.join(k['text'] for k in r['key'] if k['id'].startswith('U_')) for r in rows[1:4]]
 assert actual==[r.upper() if name=='shift' else r for r in expected_rows]
 assert all(sum(int(k['width']) for k in r['key'])==1300 for r in rows)
 for r in rows:
  for k in r['key']:
   for s in k.get('sk',[]): assert chr(int(s['id'][2:],16))==s['text']
 assert {s['text'] for r in rows for k in r['key'] for s in k.get('sk',[])}==set('ЁЪ' if name=='shift' else 'ёъ')
rulemap=dict(rules)
for key,c in a['desktop_altgr'].items():
 for alt in ('LALT','RALT'):
  assert chr(int(rulemap[f'{alt} NCAPS K_{key}'],16))==c
  assert chr(int(rulemap[f'SHIFT {alt} NCAPS K_{key}'],16))==c.upper()
print('PASS: exact three letter rows and both Alt modifier mappings (static only).')

for digit, symbol in zip('1234567890', '!"№;%:?*()'):
 assert chr(int(rulemap[f'SHIFT K_{digit}'],16)) == symbol
for key, symbol in [('SHIFT K_HYPHEN','_'),('SHIFT K_EQUAL','+'),('K_BKSLASH',chr(92)),('SHIFT K_BKSLASH','/')]:
 assert chr(int(rulemap[key],16)) == symbol
ET.parse(p/'keyman/source/altai.kps')
print('PASS: Russian shifted digit mappings and package XML well-formedness (not schema validation).')

for key,c in a['desktop_altgr'].items():
 for alt in ('LALT','RALT'):
  for caps in (False,True):
   for shift in (False,True):
    rule=('SHIFT ' if shift else '')+alt+(' CAPS ' if caps else ' NCAPS ')+'K_'+key
    assert chr(int(rulemap[rule],16))==(c.upper() if caps != shift else c)
print('PASS: all 32 explicit Alt/Caps/Shift mappings (static only).')

for name, target in [("default","shift"),("shift","caps"),("caps","default")]:
 keys=[k for r in layers[name]["row"] for k in r["key"]]
 assert any(k.get("nextlayer")==target and k["id"].startswith("K_SHIFT") for k in keys), (name,target)

for name, pairs, target in [('default', {'е':'ё','ь':'ъ'}, 'default'), ('shift', {'Е':'Ё','Ь':'Ъ'}, 'default'), ('caps', {'Е':'Ё','Ь':'Ъ'}, 'caps')]:
    keys = [k for r in layers[name]['row'] for k in r['key']]
    for letter, expected in pairs.items():
        key = next(k for k in keys if k.get('text') == letter)
        assert len(key['sk']) == 1
        sub = key['sk'][0]
        assert sub['text'] == expected and sub.get('default') is True and sub['nextlayer'] == target
print('PASS: all six default long-press selections and case transitions.')
