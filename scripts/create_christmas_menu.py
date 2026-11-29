"""Product-page draft for the Christmas Canva menu; preserves the original design."""
from pathlib import Path
import shutil
import json
import pymupdf
from PIL import Image, ImageOps, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/menu-natal'
OUT.mkdir(parents=True, exist_ok=True)
ASSETS = OUT / 'fotos'
ASSETS.mkdir(exist_ok=True)
ATTACH = Path('C:/Users/placi/.codex/codex-remote-attachments/019f0af7-9886-7e93-bbeb-4cc9152e7951')
SOURCE = ATTACH / '6EC9D37B-1736-4F42-A06B-20B2707F2A94'
SOURCES = {
    'uva.jpg': SOURCE / '8-Foto-8.jpg',
    'morango.jpg': ATTACH / 'AA429DF0-3A97-4EC2-8B1F-DBE063EA9D99/1-Foto-1.jpg',
    'limao.jpg': SOURCE / '1-Foto-1.jpg',
    'maracuja.jpg': SOURCE / '2-Foto-2.jpg',
    'pudim.png': SOURCE / '13-pudim.png',
    'bolo.jpg': SOURCE / '3-Foto-3.jpg',
    'empadao.png': SOURCE / '9-empadao.png',
    'lasanhas.png': SOURCE / '10-lasanha_bandejas.png',
    'salpicao.jpg': SOURCE / '7-Foto-7.jpg',
    'brownie.jpg': SOURCE / '4-Foto-4.jpg',
}
for name, source in SOURCES.items():
    shutil.copy2(source, ASSETS / name)
for name, path in [('Title','GARA.TTF'), ('Text','arial.ttf'), ('Strong','arialbd.ttf')]:
    pdfmetrics.registerFont(TTFont(name, 'C:/Windows/Fonts/' + path))
W,H = 432,768
BG = '#f7e6d6'
INK = '#6b5849'
MUTED = '#8f7e6d'
PDF = OUT / 'menu-natal-paginas-produtos-rascunho.pdf'
c=canvas.Canvas(str(PDF), pagesize=(W,H))
c.setTitle('Villa Dolce | Natal 2026 | Rascunho de produtos')
c.setAuthor('Villa Dolce Ateliê')
photo_frames=[]

def text(x,y,value,font='Text',size=11,color=INK):
    c.setFillColor(HexColor(color)); c.setFont(font,size); c.drawString(x,y,value)

def lines(value,font,size,width):
    out=[]; part=''
    for word in value.split():
        test=(part+' '+word).strip()
        if part and pdfmetrics.stringWidth(test,font,size)>width:
            out.append(part); part=word
        else: part=test
    return out+[part]

def base(title, subtitle, number):
    c.setFillColor(HexColor(BG)); c.rect(0,0,W,H,stroke=0,fill=1)
    text(32,H-66,title,'Title',33)
    text(32,H-94,subtitle,'Text',10,MUTED)
    c.setFillColor(HexColor(MUTED)); c.setFont('Text',8)
    c.drawCentredString(W/2,24,str(number))

def row(y,title,desc,price,image=None,height=115):
    # Circular layout masks preserve the original photo files.
    x=32
    if image:
        diameter=104
        bottom=y-98
        photo=ImageReader(str(ASSETS/image))
        iw,ih=photo.getSize()
        scale=max(diameter/iw,diameter/ih)
        dw,dh=iw*scale,ih*scale
        c.saveState()
        mask=c.beginPath()
        mask.circle(32+diameter/2,bottom+diameter/2,diameter/2)
        c.clipPath(mask,stroke=0,fill=0)
        c.drawImage(photo,32+(diameter-dw)/2,bottom+(diameter-dh)/2,dw,dh,mask='auto')
        c.restoreState()
        photo_frames.append({'page':c.getPageNumber(),'file':image,'left':32,
                             'top':H-bottom-diameter,'diameter':diameter})
        x=150
    yy=y
    for value in lines(title,'Title',20,W-32-x):
        text(x,yy,value,'Title',20); yy-=23
    yy-=3
    for value in lines(desc,'Text',10.5,W-32-x):
        text(x,yy,value,size=10.5); yy-=15
    yy-=7
    for price_line in price.splitlines():
        for value in lines(price_line,'Strong',11.5,W-32-x):
            text(x,yy,value,'Strong',11.5); yy-=16
    assert yy > y-height, (title, yy, y-height)
    c.setStrokeColor(HexColor('#d8c1aa')); c.setLineWidth(.4)
    c.line(32,y-height+25,W-32,y-height+25)

base('Sobremesas na travessa','Quatro sabores para compartilhar à mesa.',2)
for y,title,desc,image in [
    (620,'Bombom de uva','Uvas, creme e cobertura de chocolate.','uva.jpg'),
    (496,'Bombom de morango','Morangos, creme e cobertura de chocolate.','morango.jpg'),
    (372,'Torta de limão','Cremosidade e um delicado toque cítrico.','limao.jpg'),
    (248,'Maracujá com chocolate','Mousse de maracujá com chocolate.','maracuja.jpg')]:
    row(y,title,desc,'1 L  R$ 80,00  |  2 L  R$ 150,00',image,124)
c.showPage()

base('Para adoçar o Natal','Pudim e bolos para a sua celebração.',3)
row(620,'Pudim','Clássico com calda de caramelo.','1,1 L  R$ 70,00','pudim.png',150)
row(450,'Bolo com cobertura','Cobertura especial para celebrar.','16 cm  R$ 40,00','bolo.jpg',150)
text(150,331,'Adicional de morangos: R$ 5,00',size=10)
row(260,'Naked cake','Bolo de acabamento delicado.','15 cm  R$ 140,00',None,126)
c.showPage()

base('Para a ceia','Salgados para reunir quem você ama.',4)
row(620,'Empadão','Consulte as opções de recheio.','20 cm  R$ 100,00\n25 cm  R$ 150,00','empadao.png',130)
row(480,'Lasanha de frango','Travessa de 1,1 L.','R$ ______','lasanhas.png',120)
row(350,'Lasanha à bolonhesa','Travessa de 1,1 L.','R$ ______',None,105)
row(235,'Salpicão','Uma opção para completar a ceia.','1 kg  R$ ______','salpicao.jpg',115)
c.showPage()

base('Carinho para presentear','Pequenas delícias, grandes gestos.',5)
row(620,'Barra recheada','Brownie / panetone.','R$ 38,00','brownie.jpg',135)
row(468,'Mega bombom','Um presente cheio de doçura.','R$ 10,00',None,105)
row(345,'Palha italiana','Para presentear ou saborear.','R$ 12,00',None,105)
row(222,'Cake donut','Uma delicadeza para o seu Natal.','R$ ______',None,105)
text(32,69,'Imagens ilustrativas. Apresentações sujeitas à confirmação.',size=8,color=MUTED)
c.showPage();c.save()
(OUT/'photo-frames.json').write_text(json.dumps(photo_frames,indent=2),encoding='utf-8')

doc=pymupdf.open(PDF)
assert len(doc)==4
for page in doc:
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines',[]):
            for span in line['spans']:
                assert page.rect.contains(pymupdf.Rect(span['bbox'])),span['text']
thumbs=[]
for i,page in enumerate(doc):
    page.get_pixmap(dpi=120).save(OUT/f'pagina-{i+2}.png')
    thumbs.append(ImageOps.contain(page.get_pixmap(dpi=72).pil_image().convert('RGB'),(324,576)))
preview=Image.new('RGB',(4*340,610),'white')
for i,img in enumerate(thumbs):preview.paste(img,(i*340+8,8))
preview.save(OUT/'visao-geral.jpg',quality=92)
print('Draft validated: 4 compact product pages; dessert photos separate within one page; four missing prices kept blank.')
