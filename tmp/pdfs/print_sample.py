from pathlib import Path
s=Path('tmp/pdfs/reference.txt').read_text(encoding='utf-8')
pages=s.split('--- PAGE ')[1:]
for item in pages:
    n=int(item.split(' ---',1)[0])
    if n in [1,3,4,5,6,8,9,10,13,14,16,17,18,19,20,21,22,23,24,25,26]:
        body=item.split('\n',1)[1]
        print(f'\n===== SAMPLE PAGE {n} =====\n{body[:1800]}')
