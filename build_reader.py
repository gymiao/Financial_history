import json,pathlib
R=pathlib.Path(__file__).parent
content=json.loads((R/'content.json').read_text(encoding='utf8'))
ids=[x['id'] for x in content['articles']]+[x['id'] for x in content['books']]
assert len(ids)==len(set(ids)), 'duplicate IDs'
for row in content['articles']:
 assert row['text'].strip()
 if row['kind']=='summary': assert row.get('locator') and row.get('source') and row.get('bookId')
for b in content['books']:assert all(any(a['id']==s and a.get('bookId')==b['id'] for a in content['articles']) for s in b['summaryIds'])
html=(R/'template.html').read_text(encoding='utf8')
data=json.dumps(content,ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
for key,val in [('__STYLE__',(R/'reader.css').read_text(encoding='utf8')),('__SCRIPT__',(R/'reader.js').read_text(encoding='utf8')),('__DATA__',data)]: html=html.replace(key,val)
(R/'金融史阅读馆.html').write_text(html,encoding='utf8')
print('Built standalone HTML:',len(html.encode('utf8')),'bytes;',len(content['articles']),'readable articles;',len(content['books']),'books')
