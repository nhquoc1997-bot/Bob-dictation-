import json,glob,os
D={x['id']:x for x in json.load(open('sentences.json'))}
qa=json.load(open('qa.json'))
for f in sorted(glob.glob('tools/q_*.txt')):
  for ln in open(f):
    ln=ln.strip()
    if not ln:continue
    i,k,en,vi=ln.split('|')
    assert i in D,i
    lab='Câu hỏi' if en.rstrip().endswith('?') else ('Câu đáp lại' if k=='A' else 'Câu nói trước')
    qa[i]=[lab,en,vi]
json.dump(qa,open('qa.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(qa),sum(1 for i in D if i not in qa))
