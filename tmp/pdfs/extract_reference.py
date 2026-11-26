import pdfplumber
from pathlib import Path
p = r'C:\Users\riahi\Downloads\DriveEasy-Report-Backend-Mrabet.pdf'
doc = pdfplumber.open(p)
out = Path('tmp/pdfs/reference.txt')
text = '\n\n'.join(f'--- PAGE {i+1} ---\n{page.extract_text() or ""}' for i, page in enumerate(doc.pages))
out.write_text(text, encoding='utf-8')
print(f'Wrote {out}; pages={len(doc.pages)}')
for i, page in enumerate(doc.pages):
    lines = (page.extract_text() or '').splitlines()
    print(f'{i+1}: ' + ' | '.join(lines[:4]))
