"""Editable product inserts positioned beside the original Canva's 474px sidebar."""
from pathlib import Path
import base64
import html

OUT=Path(__file__).resolve().parents[1]/'output/menu-natal'
PAGES=[
 [('Bombom de uva','Uvas, creme e chocolate.',['1 L  R$ 80,00','2 L  R$ 150,00'],'uva.jpg'),
  ('Bombom de morango','Morangos, creme e chocolate.',['1 L  R$ 80,00','2 L  R$ 150,00'],'morango.jpg'),
  ('Torta de limão','Cremosa, com um toque cítrico.',['1 L  R$ 80,00','2 L  R$ 150,00'],'limao.jpg'),
  ('Maracujá com chocolate','Mousse de maracujá com chocolate.',['1 L  R$ 80,00','2 L  R$ 150,00'],'maracuja.jpg')],
 [('Pudim','Com calda de caramelo.',['1,1 L  R$ 70,00'],'pudim.png'),
  ('Bolo com cobertura','Adicional de morangos: R$ 5,00.',['16 cm  R$ 40,00'],'bolo-chocolate.png'),
  ('Naked cake','Acabamento delicado.',['15 cm  R$ 140,00'],'naked-cake-sem-topper.png')],
 [('Barras recheadas','Panetone ou brownie.',['R$ 38,00'],'barra-brownie.png'),
  ('Mega bombom','Um presente cheio de doçura.',['R$ 10,00'],'mega-bombom.png'),
  ('Palha italiana','Para presentear ou saborear.',['R$ 12,00'],'palha-italiana.png'),
  ('Cake donut','Uma delicadeza para o Natal.',['R$ ______'],'cake-donut.png')],
 [('Empadão','Consulte os recheios.',['20 cm  R$ 100,00','25 cm  R$ 150,00'],'empadao-redondo.png'),
  ('Lasanha de frango','Travessa de 1,1 L.',['R$ ______'],'lasanhas.png'),
  ('Lasanha à bolonhesa','Travessa de 1,1 L.',['R$ ______'],'bolonhesa.png'),
  ('Salpicão','Para completar a ceia.',['1 kg  R$ ______'],'salpicao.jpg')]
]
def circular_photo(filename,y):
    path=OUT/'fotos'/filename
    mime='png' if path.suffix=='.png' else 'jpeg'
    encoded=base64.b64encode(path.read_bytes()).decode()
    return f'<img src="data:image/{mime};base64,{encoded}" style="position:absolute;left:510px;top:{y}px;width:160px;height:160px;border-radius:50%;object-fit:cover">'

def bar_elements():
    elements=[]
    for name,filename,y in [('Barra de panetone','barra-panetone.png',200),('Barra de brownie','barra-brownie.png',390)]:
        elements.append(circular_photo(filename,y))
        elements.append(f'<p style="left:700px;top:{y}px;width:330px;height:108px;font-size:38px;line-height:1.2;font-weight:700">{name}</p>')
        elements.append(f'<p style="left:700px;top:{y+120}px;width:330px;height:50px;font-size:30px;line-height:1.4;font-weight:700">R$ 38,00</p>')
    return elements

def bombons_elements():
    elements=[circular_photo('bombons.png',1460)]
    elements.append('<p style="left:700px;top:1460px;width:330px;height:90px;font-size:34px;line-height:1.2;font-weight:700">Bombons e copinhos</p>')
    for i,flavor in enumerate(['Bombom de uva','Copinho de limão','Copinho de maracujá','Copinho de brigadeiro','Copinho de morango']):
        y=1560+i*60
        elements.append(f'<p style="left:700px;top:{y}px;width:210px;height:60px;font-size:26px;line-height:1.1">{flavor}</p>')
        elements.append(f'<p style="left:925px;top:{y}px;width:110px;height:60px;font-size:22px;line-height:1.3">R$ ______</p>')
    return elements

def row_y(page,row):
    if page==2:
        return [200,600,880,1150][row]
    return 230+row*520 if len(PAGES[page])==3 else 200+row*400

header=['<!doctype html><html><head><meta charset="utf-8"><style>',
 'body{margin:0}section{width:1080px;height:1920px;position:relative;background:#f7e6d6;overflow:hidden}p{position:absolute;margin:0;font-family:DM Sans,Arial;color:#8f7e6d;letter-spacing:0}',
 '</style></head><body>']
parts=header.copy()
for pi,items in enumerate(PAGES):
    parts.append(f'<section data-document-role="page" data-label="Inserto original {pi+1}">')
    for ri,(name,desc,prices,photo) in enumerate(items):
        if pi==2 and ri==0:
            parts.extend(bar_elements())
            continue
        y=row_y(pi,ri)
        x=700 if photo else 520
        width=330 if photo else 510
        if photo:
            path=OUT/'fotos'/photo
            mime='png' if path.suffix=='.png' else 'jpeg'
            b64=base64.b64encode(path.read_bytes()).decode()
            parts.append(f'<img src="data:image/{mime};base64,{b64}" style="position:absolute;left:510px;top:{y}px;width:160px;height:160px;border-radius:50%;object-fit:cover">')
        parts.append(f'<p style="left:{x}px;top:{y}px;width:{width}px;height:108px;font-size:38px;line-height:1.2;font-weight:700">{html.escape(name)}</p>')
        parts.append(f'<p style="left:{x}px;top:{y+114}px;width:{width}px;height:92px;font-size:28px;line-height:1.25">{html.escape(desc)}</p>')
        parts.append(f'<p style="left:{x}px;top:{y+218}px;width:{width}px;height:100px;font-size:30px;line-height:1.4;font-weight:700">{"<br>".join(html.escape(p) for p in prices)}</p>')
    if pi==2:
        parts.extend(bombons_elements())
    parts.append('</section>')
parts.append('</body></html>')
(OUT/'insercoes-modelo-original.html').write_text('\n'.join(parts),encoding='utf-8')
photo=base64.b64encode((OUT/'fotos/bolonhesa.png').read_bytes()).decode()
single=f'''<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0">
<section data-document-role="page" style="position:relative;width:1080px;height:1920px;background:#f7e6d6">
<img src="data:image/png;base64,{photo}" style="position:absolute;left:510px;top:1000px;width:160px;height:160px;object-fit:cover;border-radius:50%">
<p style="position:absolute;left:700px;top:1000px;width:330px;height:108px;margin:0;font-family:DM Sans,Arial;font-size:38px;font-weight:700;line-height:1.2;color:#8f7e6d">Lasanha à bolonhesa</p>
<p style="position:absolute;left:700px;top:1114px;width:330px;height:92px;margin:0;font-family:DM Sans,Arial;font-size:28px;line-height:1.25;color:#8f7e6d">Travessa de 1,1 L.</p>
<p style="position:absolute;left:700px;top:1218px;width:330px;height:100px;margin:0;font-family:DM Sans,Arial;font-size:30px;font-weight:700;line-height:1.4;color:#8f7e6d">R$ ______</p>
</section></body></html>'''
(OUT/'bolonhesa-insercao.html').write_text(single,encoding='utf-8')
mega_photo=base64.b64encode((OUT/'fotos/mega-bombom.png').read_bytes()).decode()
mega=single.replace(photo,mega_photo).replace('top:1000px','top:600px').replace('top:1114px','top:714px').replace('top:1218px','top:818px').replace('Lasanha à bolonhesa','Mega bombom').replace('Travessa de 1,1 L.','Um presente cheio de doçura.').replace('R$ ______','R$ 10,00')
(OUT/'mega-bombom-insercao.html').write_text(mega,encoding='utf-8')
for filename,page,row in [('palha-italiana',2,2),('naked-cake',1,2),('cake-donut',2,3)]:
    name,desc,prices,image=PAGES[page][row]
    y=row_y(page,row)
    encoded=base64.b64encode((OUT/'fotos'/image).read_bytes()).decode()
    item=single.replace(photo,encoded).replace('top:1000px',f'top:{y}px').replace('top:1114px',f'top:{y+114}px').replace('top:1218px',f'top:{y+218}px').replace('Lasanha à bolonhesa',html.escape(name)).replace('Travessa de 1,1 L.',html.escape(desc)).replace('R$ ______','<br>'.join(html.escape(p) for p in prices))
    (OUT/f'{filename}-insercao.html').write_text(item,encoding='utf-8')
corrections=header.copy()
corrections.append('<section data-document-role="page" data-label="Barras de panetone e brownie">')
corrections.extend(bar_elements())
corrections.append('</section>')
(OUT/'barras-correcao.html').write_text('\n'.join(corrections+['</body></html>']),encoding='utf-8')
for label,filename,y in [('Empadao','empadao-redondo.png',200),('Bolo com cobertura','bolo-chocolate.png',750)]:
    section=[f'<section data-document-role="page" data-label="{label}">',circular_photo(filename,y),'</section>']
    corrections.extend(section)
    (OUT/f'{Path(filename).stem}-correcao.html').write_text('\n'.join(header+section+['</body></html>']),encoding='utf-8')
corrections.append('</body></html>')
(OUT/'correcoes-barras-empadao-bolo.html').write_text('\n'.join(corrections),encoding='utf-8')
neighbors=header+['<section data-document-role="page" data-label="Ajuste de presentes">']
for row in [2,3]:
    name,desc,prices,filename=PAGES[2][row]
    y=row_y(2,row)
    neighbors.append(circular_photo(filename,y))
    neighbors.append(f'<p style="left:700px;top:{y}px;width:330px;height:108px;font-size:38px;line-height:1.2;font-weight:700">{html.escape(name)}</p>')
    neighbors.append(f'<p style="left:700px;top:{y+114}px;width:330px;height:92px;font-size:28px;line-height:1.25">{html.escape(desc)}</p>')
    neighbors.append(f'<p style="left:700px;top:{y+218}px;width:330px;height:60px;font-size:30px;line-height:1.4;font-weight:700">{html.escape(prices[0])}</p>')
(OUT/'presentes-ajuste-bombons.html').write_text('\n'.join(neighbors+['</section></body></html>']),encoding='utf-8')
(OUT/'bombons-insercao.html').write_text('\n'.join(header+['<section data-document-role="page" data-label="Bombons">']+bombons_elements()+['</section></body></html>']),encoding='utf-8')
(OUT/'naked-cake-foto.html').write_text('\n'.join(header+['<section data-document-role="page" data-label="Naked cake">',circular_photo('naked-cake-sem-topper.png',1270),'</section></body></html>']),encoding='utf-8')
print('Created four editable right-column inserts; original sidebar remains untouched.')
