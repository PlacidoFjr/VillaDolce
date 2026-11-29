"""Export positioned text and original photos for an editable Canva HTML import."""
from pathlib import Path
import base64
import html
import pymupdf

OUT=Path(__file__).resolve().parents[1]/'output/menu-natal'
doc=pymupdf.open(OUT/'menu-natal-paginas-produtos-rascunho.pdf')
parts=['<!doctype html><html><head><meta charset="utf-8"><style>',
       'body{margin:0;background:white}section{position:relative;width:1080px;height:1920px;background:#f7e6d6;overflow:hidden}p{margin:0;position:absolute;white-space:pre;font-weight:normal;letter-spacing:0}img{position:absolute;object-fit:contain}',
       '</style></head><body>']
S=2.5
for i,page in enumerate(doc):
    parts.append(f'<section data-document-role="page" data-label="Produtos Natal {i+1}">')
    for block in page.get_text('dict')['blocks']:
        if block['type']==1:
            x0,y0,x1,y1=block['bbox']
            data=base64.b64encode(block['image']).decode()
            parts.append(f'<img src="data:image/{block["ext"]};base64,{data}" style="left:{x0*S}px;top:{y0*S}px;width:{(x1-x0)*S}px;height:{(y1-y0)*S}px">')
            continue
        for line in block.get('lines',[]):
            for span in line['spans']:
                x0,y0,x1,y1=span['bbox']
                font='Garamond' if 'Garamond' in span['font'] else 'Arial'
                weight='700' if 'Bold' in span['font'] else '400'
                color=f'#{span["color"]:06x}'
                parts.append(f'<p style="left:{x0*S}px;top:{y0*S}px;font-family:{font};font-size:{span["size"]*S}px;font-weight:{weight};line-height:1.12;color:{color}">{html.escape(span["text"])}</p>')
    # Dividers are HTML elements, not rasterized page content.
    for drawing in page.get_drawings():
        for item in drawing['items']:
            if item[0]=='l':
                start,end=item[1],item[2]
                parts.append(f'<div style="position:absolute;left:{start.x*S}px;top:{start.y*S}px;width:{(end.x-start.x)*S}px;height:1px;background:#d8c1aa"></div>')
    parts.append('</section>')
parts.append('</body></html>')
(OUT/'menu-natal-canva.html').write_text('\n'.join(parts),encoding='utf-8')
print('Created 4-page Canva HTML with independently positioned text and original images.')
