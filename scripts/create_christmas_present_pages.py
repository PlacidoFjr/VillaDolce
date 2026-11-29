"""Build the two editable gift-page inserts while retaining the original sidebar."""
from pathlib import Path
import html
import zipfile

OUT = Path(__file__).resolve().parents[1] / 'output/menu-natal'
STYLE = '''body{margin:0}section{position:relative;width:1080px;height:1920px;background:#f7e6d6;overflow:hidden}p{position:absolute;margin:0;font-family:DM Sans,Arial;color:#8f7e6d;letter-spacing:0}'''
FLAVORS = ['Bombom de uva', 'Copinho de limão', 'Copinho de maracujá',
           'Copinho de brigadeiro', 'Copinho de morango']


def text(value, x, y, width=330, size=28, height=92, bold=False):
    return (f'<p style="left:{x}px;top:{y}px;width:{width}px;height:{height}px;'
            f'font-size:{size}px;line-height:1.25;font-weight:{700 if bold else 400}">'
            f'{html.escape(value)}</p>')


def photo(filename, y):
    return (f'<img src="fotos/{filename}" style="position:absolute;left:510px;top:{y}px;'
            'width:160px;height:160px;border-radius:50%;object-fit:cover">')


def product(name, filename, y, price, description=None):
    elements = [photo(filename, y), text(name, 700, y, size=38, height=108, bold=True)]
    if description:
        elements.append(text(description, 700, y + 114))
    elements.append(text(price, 700, y + (218 if description else 130),
                         size=30, height=72, bold=True))
    return elements


first = product('Barra de panetone', 'barra-panetone.png', 230, 'R$ 38,00')
first += product('Barra de brownie', 'barra-brownie.png', 750, 'R$ 38,00')
first += product('Mega bombom', 'mega-bombom.png', 1270, 'R$ 10,00',
                 'Um presente cheio de doçura.')

second = product('Palha italiana', 'palha-italiana.png', 230, 'R$ 12,00',
                  'Para presentear ou saborear.')
second += product('Cake donut', 'cake-donut.png', 750, 'R$ ______',
                   'Uma delicadeza para o Natal.')
second += [photo('bombons.png', 1270),
           text('Bombons e copinhos', 700, 1270, size=38, height=108, bold=True)]
for index, flavor in enumerate(FLAVORS):
    y = 1460 + index * 65
    second += [text(flavor, 510, y, width=360, size=28, height=55),
               text('R$ ______', 885, y, width=150, size=28, height=55)]

for number, elements, photos in [
    (1, first, ['barra-panetone.png', 'barra-brownie.png', 'mega-bombom.png']),
    (2, second, ['palha-italiana.png', 'cake-donut.png', 'bombons.png']),
]:
    document = (f'<!doctype html><html><head><meta charset="utf-8"><style>{STYLE}</style>'
                f'</head><body><section data-document-role="page" data-label="Presentes {number}">'
                + '\n'.join(elements) + '</section></body></html>')
    stem = f'presentes-divididos-{number}'
    (OUT / f'{stem}.html').write_text(document, encoding='utf-8')
    with zipfile.ZipFile(OUT / f'{stem}.zip', 'w', zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr('index.html', document)
        for filename in photos:
            bundle.write(OUT / 'fotos' / filename, f'fotos/{filename}')
    print(f'{stem}: {len(elements)} elements; 3 products; first row at 230px.')
