import fitz
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
pdf=fitz.open('output/pdf/DriveEasy-Backend-Project-Report-Makrem-Riahi.pdf')
print('PAGE_COUNT',len(pdf))
for i,p in enumerate(pdf):
    text=p.get_text()
    print(i+1, 'chars',len(text), 'first', ' | '.join(text.splitlines()[:2]))
imgs=[]
for path in sorted(Path('tmp/pdfs').glob('report-*.png')):
    im=Image.open(path).convert('RGB')
    im.thumbnail((300,424))
    canvas=Image.new('RGB',(320,454),'white')
    canvas.paste(im,((320-im.width)//2,8))
    ImageDraw.Draw(canvas).text((10,434),path.stem,fill='#34495e')
    imgs.append(canvas)
cols=4; rows=(len(imgs)+cols-1)//cols
sheet=Image.new('RGB',(cols*320,rows*454),'#dce4e8')
for n,im in enumerate(imgs): sheet.paste(im,((n%cols)*320,(n//cols)*454))
sheet.save('tmp/pdfs/report-contact.png')
