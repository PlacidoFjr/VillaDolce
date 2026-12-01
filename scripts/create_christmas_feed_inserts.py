"""Feed inserts based on the live MENU natal Sophia revision read on 2026-11-30."""
from pathlib import Path
import html
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/menu-natal-feed'
PHOTOS = ROOT / 'output/menu-natal/fotos'
OUT.mkdir(parents=True, exist_ok=True)
PAGES = {
    3: [
        ('Bombom de uva', 'uva.jpg', 'Uvas frescas envolvidas com um creme de ninho e finalizado com um brigadeiro de chocolate.', 'R$ 150,00', ''),
        ('Bombom de morango', 'morango.jpg', 'Morangos frescos envolvidos com um creme e finalizados com um brigadeiro de chocolate.', 'R$ 150,00', ''),
        ('Torta de limão', 'limao.jpg', 'Base de biscoito com um recheio de mousse cítrico, finalizada com uma cobertura de chantilly.', 'R$ 140,00', ''),
        ('Mousse de maracujá com chocolate', 'maracuja.jpg', 'Mousse de maracujá cremosa combinada com uma maravilhosa ganache de chocolate.', 'R$ 150,00', ''),
    ],
    4: [
        ('Pudim', 'pudim.png', 'Clássico e irresistível, com textura macia e calda de caramelo.', 'R$ 70,00', '1,1 L: rende de 10 a 12 porções'),
        ('Bolo com cobertura', 'bolo-chocolate.png', 'Massa fofinha, amanteigada tradicional ou chocolate e cobertura de brigadeiro tradicional ou chocolate.', 'R$ 40,00', '16 cm: rende de 10 a 12 fatias'),
        ('Naked cake', 'naked-cake-sem-topper.png', 'Bolo amanteigado delicioso,\ntradicional, chocolate ou red velvet,\ncom 2 camadas generosas de recheio\nde brigadeiro tradicional ou\nchocolate, com acetato envolto\ne acabamento em fita.', 'R$ 110,00', '15 cm: rende de 10 a 12 fatias'),
    ],
    5: [
        ('Empadão', 'empadao-redondo.png', 'Massa leve e amanteigada, recheio generoso de frango bem temperado e uma camada cremosa de catupiry.', 'R$ 100,00', '20 cm: rende de 8 a 10 fatias'),
        ('Lasanha de frango ou à bolonhesa', 'lasanhas.png', 'Massa leve, camadas generosas de recheio, muito sabor. Disponível nos sabores frango e bolonhesa, finalizada com queijo gratinado.', 'R$ 50,00', '1,1 L: serve até 3 pessoas'),
        ('Salpicão', 'salpicao.jpg', 'Preparado com frango desfiado bem\ntemperado, legumes fresquinhos,\ningredientes selecionados e\nfinalizado com batata palha crocante.', 'R$ 60,00', '500 g: serve até 3 pessoas'),
    ],
    6: [
        ('Barra de chocolate com panetone', 'barra-panetone.png', 'Casquinha de chocolate fracionado com pedaços macios de panetone e recheio de brigadeiro.', 'R$ 38,00', ''),
        ('Barra de chocolate com brownie', 'barra-brownie.png', 'Casquinha de chocolate fracionado com pedaços de brownie e recheio de brigadeiro.', 'R$ 38,00', ''),
        ('Mega bombom de panetone', 'mega-bombom.png', 'Casquinha de chocolate e recheio supercremoso de brigadeiro com pedaços de panetone.', 'R$ 10,00', ''),
        ('Palha italiana', 'palha-italiana.png', 'Brigadeiro cremoso e pedaços crocantes de biscoito, com uma textura irresistível.', 'R$ 12,00', ''),
    ],
    7: [
        ('Mini cake donut', 'cake-donut.png', 'Massa fofinha e macia, finalizada com uma deliciosa cobertura de chocolate ao leite ou branco.', 'R$ 20,00', '6 unidades'),
        ('Bombons de chocolate', 'bombons.png', 'Casquinhas delicadas e recheios supercremosos de brigadeiro de chocolate, uva, morango ou maracujá.', 'R$ 16,00', '4 unidades'),
    ],
}


def text(value, x, y, width, size, height, bold=False):
    value = html.escape(value).replace('\n', '<br>')
    return (f'<p style="left:{x}px;top:{y}px;width:{width}px;height:{height}px;'
            f'font-size:{size}px;line-height:1.2;font-weight:{700 if bold else 400}">'
            f'{value}</p>')


HEAD = '''<!doctype html><html><head><meta charset="utf-8"><style>
body{margin:0}section{position:relative;width:1080px;height:1350px;background:#f7e6d6;overflow:hidden}
p{position:absolute;margin:0;color:#8f7e6d;font-family:DM Sans,Arial;letter-spacing:0}
</style></head><body>'''
for page, products in PAGES.items():
    parts = [HEAD, f'<section data-document-role="page" data-label="Feed {page}">',
             '<div style="position:absolute;left:0;top:0;width:333px;height:1350px;background:#8f7e6d"></div>']
    rows = [80, 385, 690, 995] if len(products) == 4 else ([80, 480, 880] if len(products) == 3 else [210, 780])
    for y, (name, photo, description, price, spec) in zip(rows, products):
        four = len(products) == 4
        parts.append(f'<img src="fotos/{photo}" style="position:absolute;left:360px;top:{y}px;width:170px;height:170px;border-radius:50%;object-fit:cover">')
        parts.append(text(name.upper(), 560, y, 470, 32 if four else 36, 82, True))
        parts.append(text(description, 560, y + 88, 470, 24 if four else 26, 116 if four else 200))
        price_y = y + (215 if four else 290)
        parts.append(text(price, 560, price_y, 470, 32 if four else 34, 46, True))
        if spec:
            parts.append(text(spec, 560, price_y + 50, 470, 24, 52))
    if page == 3:
        parts.append(text('2 L: rende de 10 a 12 porções', 360, 1280, 670, 24, 44))
    parts.append('</section></body></html>')
    document = '\n'.join(parts)
    (OUT / f'insercao-feed-{page}.html').write_text(document, encoding='utf-8')
    with zipfile.ZipFile(OUT / f'insercao-feed-{page}.zip', 'w', zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr('index.html', document)
        for photo in dict.fromkeys(p[1] for p in products):
            bundle.write(PHOTOS / photo, f'fotos/{photo}')

welcome = [HEAD, '<section data-document-role="page" data-label="Boas vindas feed">']
for value, y in [
    ('É com imenso carinho que apresentamos nosso cardápio de Natal 2026.', 570),
    ('Cada detalhe foi pensado para tornar seu momento de celebração ainda mais especial!', 790),
    ('Conheça nossas delícias e deixe-se encantar!', 1080),
]:
    welcome.append(text(value, 110, y, 860, 34, 160).replace('line-height:1.2;', 'line-height:1.35;text-align:center;'))
welcome.append('</section></body></html>')
(OUT / 'insercao-feed-boas-vindas.html').write_text('\n'.join(welcome), encoding='utf-8')
print('Created five product page inserts and a welcome-text insert at 1080x1350.')
