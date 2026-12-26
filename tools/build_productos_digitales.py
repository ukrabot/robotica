# -*- coding: utf-8 -*-
"""Genera productos-digitales.html (listado de productos de descarga) y una página
propia para cada pack en producto-digital/<slug>.html, con el esqueleto de about.html,
desde tools/digital_products.json.
Uso: python3 tools/build_productos_digitales.py"""
import os, re, json, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ab = open('about.html', encoding='utf-8').read()
css = re.search(r'<style>(.*?)</style>', ab, re.S).group(1)
tracking = ab[ab.index('</style>') + len('</style>'):ab.index('</head>')]
header = re.search(r'<header class="site-header">.*?</header>', ab, re.S).group(0).replace(' aria-current="page"', '')
header = header.replace('<a href="/productos-digitales">', '<a href="/productos-digitales" aria-current="page">')
footer = ab[ab.index('<footer'):]
products = json.load(open('tools/digital_products.json', encoding='utf-8'))
esc = lambda s: html.escape(s, quote=True)
fmt = lambda n: '$' + f'{n:,}'.replace(',', '.')

cards = []
for p in products:
    name = p['name'].split(':')[0].strip()
    guide_link = f'<a class="dp-guide" href="{esc(p["article"])}">Leer la guía gratuita</a>' if p.get('article') else ''
    price_html = ('<div class="dp-price"><strong>Gratis</strong><span>Sin pago ni registro</span></div>' if p.get('free') else
                  f'<div class="dp-price"><strong data-price-slug="{esc(p["slug"])}">{fmt(p["price"])}</strong><span>Pago único</span></div>')
    cards.append(f'''<article class="dp-card" id="{esc(p['slug'])}">
  <a class="dp-img" href="{esc(p['url'])}" tabindex="-1" aria-hidden="true"><img src="{esc(p.get('cover', p['img']))}" alt="" width="1200" height="800" loading="lazy"></a>
  <div class="dp-body">
    <span class="dp-tag">{'Gratis · descarga directa' if p.get('free') else 'Descarga inmediata'}</span>
    <h2><a href="{esc(p['url'])}">{esc(name)}</a></h2>
    <p>{esc(p.get('desc', ''))}</p>
    {price_html}
    <a class="dp-btn" href="{esc(p['url'])}">{'Ver y descargar' if p.get('free') else 'Ver el pack'}</a>
    {guide_link}
  </div>
</article>''')

page_css = '''
.dp-hero{max-width:1240px;margin:0 auto;padding:56px 24px 12px}
.dp-eyebrow{font-size:.76rem;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#a97b23}
.dp-hero h1{font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:clamp(2.2rem,5vw,3.4rem);line-height:1.08;margin:10px 0 14px}
.dp-hero p{max-width:640px;color:#57534a;font-size:1.08rem;margin:0}
.dp-wrap{max-width:1240px;margin:0 auto;padding:28px 24px 30px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px}
.dp-card{display:flex;flex-direction:column;background:#fff;border:1px solid rgba(30,25,15,.1);border-radius:18px;overflow:hidden;transition:box-shadow .2s,transform .2s}\n.dp-card:hover{box-shadow:0 16px 36px rgba(30,25,15,.1);transform:translateY(-2px)}\n.dp-body{display:flex;flex-direction:column;flex:1;padding:16px 18px 18px}
.dp-img img{display:block;width:100%;height:auto}
.dp-tag{align-self:flex-start;display:inline-block;padding:3px 10px;border-radius:999px;background:#e7f0e4;color:#3f7a4b;font-size:.75rem;font-weight:700}
.dp-card h2{font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:1.3rem;line-height:1.2;margin:10px 0 8px}
.dp-card h2 a{color:inherit;text-decoration:none}
.dp-card h2 a:hover{text-decoration:underline}
.dp-card p{color:#57534a;margin:0 0 14px;font-size:.92rem;line-height:1.55;flex:1}\n.dp-btn{display:block;text-align:center;padding:11px 14px;border-radius:999px;background:#a97b23;color:#fff;font-weight:700;text-decoration:none;margin-top:10px}\n.dp-btn:hover{background:#8d6519}\n.dp-guide{display:block;text-align:center;margin-top:10px;font-size:.88rem;color:#2f6fb0;font-weight:600;text-decoration:none}\n.dp-guide:hover{text-decoration:underline}
.dp-card ul{margin:0 0 16px;padding-left:20px;color:#1e1b15}
.dp-card li{margin-bottom:6px}
.dp-price{display:flex;align-items:baseline;gap:12px}
.dp-price strong{font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:1.7rem}
.dp-price span{color:#57534a;font-size:.9rem}
.dp-links{display:flex;flex-wrap:wrap;gap:8px 20px;margin:14px 0 0!important}
.dp-links a{color:#2f6fb0;font-weight:600;text-decoration:none}
.dp-links a:hover{text-decoration:underline}
.dp-steps{max-width:1240px;margin:0 auto;padding:10px 24px 70px}
.dp-steps h2{font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:1.7rem;margin:0 0 16px}
.dp-steps ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:18px;counter-reset:s}
.dp-steps li{background:#fff;border:1px solid rgba(30,25,15,.1);border-radius:16px;padding:20px;counter-increment:s}
.dp-steps li:before{content:counter(s);display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:#a97b23;color:#fff;font-weight:700;margin-bottom:10px}
.dp-steps b{display:block;margin-bottom:4px}
.dp-steps li span{color:#57534a;font-size:.95rem}
.dp-fine{color:#8b8577;font-size:.86rem;margin:18px 0 0}
@media (max-width:1100px){.dp-wrap{grid-template-columns:repeat(3,minmax(0,1fr))}}\n@media (max-width:860px){.dp-wrap{grid-template-columns:repeat(2,minmax(0,1fr))}.dp-steps ol{grid-template-columns:1fr}}\n@media (max-width:540px){.dp-wrap{grid-template-columns:1fr}}
'''

body = f'''<main id="main">
<section class="dp-hero">
  <div class="dp-eyebrow">Tienda digital</div>
  <h1>Productos digitales</h1>
  <p>Planillas, guías y herramientas para tus proyectos de electrónica y movilidad eléctrica. Pagas en línea y descargas al instante.</p>
</section>
<section class="dp-wrap" aria-label="Productos">
{chr(10).join(cards)}
</section>
<section class="dp-steps" aria-labelledby="dp-steps-t">
  <h2 id="dp-steps-t">Cómo funciona</h2>
  <ol>
    <li><b>Elige y paga</b><span>Agrega el producto al carrito y paga en línea. Solo te pedimos nombre y correo.</span></li>
    <li><b>Descarga al instante</b><span>Apenas se confirma el pago, la página de tu pedido muestra el botón para descargar.</span></li>
    <li><b>Vuelve cuando quieras</b><span>Guarda el enlace de tu pedido: te permite volver a descargar tus archivos.</span></li>
  </ol>
  <p class="dp-fine">Licencia de uso personal. Por ser contenido digital de descarga inmediata, no tiene derecho a retracto; si un archivo llega dañado o no abre, te lo reponemos o devolvemos el dinero. Detalles en los <a href="/terms#compras">términos de compra</a>. ¿Dudas? Escríbenos a <a href="mailto:contacto@ukrabot.cl">contacto@ukrabot.cl</a>.</p>
</section>
</main>'''

page = f'''<!DOCTYPE html>
<html lang="es-CL">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#f6f4ee">
<title>Productos digitales: planillas y guías descargables | ukrabot.cl</title>
<meta name="description" content="Planillas Excel y guías en PDF para proyectos de electrónica y conversión a eléctrico en Chile. Pago en línea y descarga inmediata.">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="https://www.ukrabot.cl/productos-digitales">
<meta property="og:type" content="website">
<meta property="og:title" content="Productos digitales | ukrabot.cl">
<meta property="og:description" content="Planillas y guías descargables para tus proyectos. Descarga inmediata.">
<meta property="og:image" content="https://www.ukrabot.cl{products[0].get('cover', products[0]['img'])}">
<meta property="og:url" content="https://www.ukrabot.cl/productos-digitales">
<meta property="og:locale" content="es_CL">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{css}{page_css}</style>
<link rel="stylesheet" href="/tienda/tienda.css?v=7">
{tracking}</head>
<body>
<a class="skip-link" href="#main">Saltar al contenido</a>

{header}

{body}

<script src="/tienda/tienda.js?v=7" defer></script>
{footer}'''
open('productos-digitales.html', 'w', encoding='utf-8').write(page)
print('ok productos-digitales.html', len(page))

# ---------------------------------------------------------------- /productos-ia: los packs con "ia": true
ia = [(p, c) for p, c in zip(products, cards) if p.get('ia')][::-1]   # el más nuevo primero
IA_URL = 'https://www.ukrabot.cl/productos-ia'
IA_DESC = 'Packs de inteligencia artificial para usar en tu computador: quitar fondos, transcribir audio, crear imágenes, chatear sin internet y atender WhatsApp.'
ia_ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "CollectionPage", "name": "Productos IA", "url": IA_URL, "description": IA_DESC, "inLanguage": "es-CL",
     "mainEntity": {"@type": "ItemList", "numberOfItems": len(ia), "itemListElement": [
         {"@type": "ListItem", "position": i, "name": p['name'].split(':')[0].strip(), "url": 'https://www.ukrabot.cl' + p['url']}
         for i, (p, _) in enumerate(ia, 1)]}},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://www.ukrabot.cl/"},
        {"@type": "ListItem", "position": 2, "name": "Productos IA", "item": IA_URL}]}]}
swap = [
    ('<a href="/productos-digitales" aria-current="page">', '<a href="/productos-digitales">'),
    ('<a href="/productos-ia">', '<a href="/productos-ia" aria-current="page">'),
    (chr(10).join(cards), chr(10).join(c for _, c in ia)),
    ('<div class="dp-eyebrow">Tienda digital</div>', '<div class="dp-eyebrow">Inteligencia artificial</div>'),
    ('<h1>Productos digitales</h1>', '<h1>Productos IA</h1>'),
    ('Planillas, guías y herramientas para tus proyectos de electrónica y movilidad eléctrica. Pagas en línea y descargas al instante.',
     'Herramientas de inteligencia artificial listas para usar, con su guía paso a paso. La mayoría trabaja en tu propio computador, sin mensualidad.'),
    ('<title>Productos digitales: planillas y guías descargables | ukrabot.cl</title>', '<title>Productos de Inteligencia Artificial para tu PC | ukrabot.cl</title>'),
    ('Planillas Excel y guías en PDF para proyectos de electrónica y conversión a eléctrico en Chile. Pago en línea y descarga inmediata.', IA_DESC),
    ('content="https://www.ukrabot.cl/productos-digitales"', f'content="{IA_URL}"'),
    ('<link rel="canonical" href="https://www.ukrabot.cl/productos-digitales">', f'<link rel="canonical" href="{IA_URL}">'),
    ('content="Productos digitales | ukrabot.cl"', 'content="Productos IA | ukrabot.cl"'),
    ('Planillas y guías descargables para tus proyectos. Descarga inmediata.', 'Herramientas de IA para tu computador, con guía paso a paso.'),
    (f'content="https://www.ukrabot.cl{products[0].get("cover", products[0]["img"])}"', f'content="https://www.ukrabot.cl{ia[0][0]["cover"]}"'),
    ('</style>\n<link rel="stylesheet" href="/tienda/tienda.css', '@media (min-width:861px){.dp-wrap{grid-template-columns:repeat(3,minmax(0,1fr))}}\n</style>\n<script type="application/ld+json">' + json.dumps(ia_ld, ensure_ascii=False) + '</script>\n<link rel="stylesheet" href="/tienda/tienda.css'),
]
ia_page = page
for a, b in swap:
    assert ia_page.count(a) == 1, (ia_page.count(a), a[:80])
    ia_page = ia_page.replace(a, b)
open('productos-ia.html', 'w', encoding='utf-8').write(ia_page)
print('ok productos-ia.html', len(ia), 'packs')


# ---------------------------------------------------------------- una página por pack
os.makedirs('producto-digital', exist_ok=True)
STEPS = body[body.index('<section class="dp-steps"'):body.index('</section>', body.index('<section class="dp-steps"')) + len('</section>')]
pd_css = page_css + """
.pd{max-width:1120px;margin:0 auto;padding:22px 24px 70px}
.pd-crumbs{font-size:.84rem;color:#8b8577;margin:0 0 18px}
.pd-crumbs a{color:#57534a;text-decoration:none}
.pd-dl{display:inline-block;padding:13px 26px;margin-top:4px;font-size:1.02rem}
.pd-howto h3{font-size:1.08rem;margin:22px 0 6px}
.pd-howto pre{background:#14181f;color:#e9e3d3;padding:12px 16px;border-radius:10px;overflow-x:auto;font-size:.92rem;margin:8px 0}
.pd-howto code{font-family:'DejaVu Sans Mono',Consolas,monospace}
.pd-howto p code,.pd-howto li code{background:#f3efe4;padding:1px 6px;border-radius:5px;font-size:.9em}
.pd-crumbs a:hover{text-decoration:underline}
.pd-top{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:36px;align-items:start}
.pd-media img{display:block;width:100%;height:auto;border-radius:18px;border:1px solid rgba(30,25,15,.1);box-shadow:0 18px 40px rgba(30,25,15,.08)}
.pd-buy h1{font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:clamp(2rem,4.4vw,2.9rem);line-height:1.08;margin:12px 0 8px}
.pd-sub{font-size:1.12rem;color:#1e1b15;margin:0 0 12px}
.pd-buy>p{color:#57534a}
.pd-buy .dp-price{margin:18px 0 12px}
.pd-buy .dp-price strong{font-size:2.2rem}
.pd-trust{list-style:none;padding:0;margin:18px 0 0;display:grid;gap:6px;color:#57534a;font-size:.92rem}
.pd-trust li:before{content:"\\2713";color:#3f7a4b;font-weight:700;margin-right:8px}
.pd-sec{margin:48px 0 0;background:#fff;border:1px solid rgba(30,25,15,.1);border-radius:20px;padding:30px}
.pd-sec h2,.pd-plain h2{font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:1.8rem;margin:0 0 12px}
.pd-sec>p{color:#57534a}
.pd-list{margin:16px 0 0;padding-left:20px}
.pd-list li{margin-bottom:10px;color:#57534a}
.pd-list strong{color:#1e1b15}
.pd-guide{display:grid;grid-template-columns:220px minmax(0,1fr);gap:24px;align-items:center;text-decoration:none;color:inherit}
.pd-guide img{width:100%;height:auto;border-radius:12px;display:block}
.pd-guide b{display:block;font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:1.35rem;line-height:1.2;color:#1e1b15}
.pd-guide span{display:inline-block;margin-top:8px;color:#2f6fb0;font-weight:600}
.pd-guide:hover span{text-decoration:underline}
.pd-plain{margin:48px 0 0}
.pd-more{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.pd-more a{display:block;background:#fff;border:1px solid rgba(30,25,15,.1);border-radius:16px;overflow:hidden;text-decoration:none;color:#1e1b15}
.pd-more img{display:block;width:100%;height:auto}
.pd-more span{display:block;padding:12px 14px;font-weight:600;font-size:.95rem;line-height:1.35}
.pd-more a:hover span{color:#2f6fb0}
main.pd .dp-steps{padding:48px 0 0}
@media (max-width:860px){.pd-top{grid-template-columns:1fr;gap:22px}.pd-sec{padding:22px}.pd-guide{grid-template-columns:1fr}.pd-more{grid-template-columns:1fr}}
"""
SITE = 'https://www.ukrabot.cl'
hdr = header
for k, p in enumerate(products):
    slug = p['slug']; url = SITE + p['url']
    name, _, rest = p['name'].partition(':')
    name, rest = name.strip(), rest.strip()
    head = p['headline'].split(':', 1)
    sub = head[1].strip() if len(head) > 1 else ''
    sub = sub[:1].upper() + sub[1:]
    intro = re.sub(r'^Todo lo de esta guía', f'Todo lo de la guía <a href="{esc(p["article"])}">«{esc(p["article_title"])}»</a>', p.get('intro', '')) if p.get('article') else p.get('intro', '')
    others = [products[(k + i) % len(products)] for i in (1, 2, 3)]
    more = ''.join(f'<a href="{esc(o["url"])}"><img src="{esc(o["img"])}" alt="" width="600" height="400" loading="lazy"><span>{esc(o["short"])}</span></a>' for o in others)
    art_slug = p['article'].rsplit('/', 1)[1] if p.get('article') else ''
    thumb = f'/blog/thumbs/{art_slug}.webp' if art_slug and os.path.exists(f'blog/thumbs/{art_slug}.webp') else p['img']
    guide_sec = f'''<section class="pd-sec" aria-labelledby="pd-g">
  <h2 id="pd-g">Basado en una guía gratuita</h2>
  <a class="pd-guide" href="{esc(p['article'])}"><img src="{esc(thumb)}" alt="" width="600" height="338" loading="lazy"><div><b>{esc(p['article_title'])}</b><span>Leer la guía en el blog →</span></div></a>
</section>
''' if art_slug else ''
    cover = p.get('cover', p['img'])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": name, "description": p['desc'], "image": [SITE + cover], "sku": slug,
         "brand": {"@type": "Brand", "name": "ukrabot.cl"}, "category": "Producto digital descargable",
         "offers": {"@type": "Offer", "price": str(p['price']), "priceCurrency": "CLP", "availability": "https://schema.org/InStock", "url": url,
                    "seller": {"@type": "Organization", "name": "ukrabot.cl"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Productos digitales", "item": SITE + "/productos-digitales"},
            {"@type": "ListItem", "position": 3, "name": name, "item": url}]}]}
    free = bool(p.get('free'))
    if free:
        buy_html = (f'<div class="dp-price"><strong>Gratis</strong><span>Sin pago ni registro · archivo .zip</span></div>\n'
                    f'    <a class="dp-btn pd-dl" href="{esc(p["download"])}"' + (' target="_blank" rel="noopener"' if p['download'].startswith('http') else ' download') + '>Descargar gratis (.zip)</a>')
        main_sec = f'''<section class="pd-sec pd-howto" aria-labelledby="pd-inc">
  <h2 id="pd-inc">Cómo ponerlo a funcionar</h2>
{p['steps_html']}
</section>'''
    else:
        items = ''.join(f'<li>{i}</li>' for i in p['items'])
        buy_html = f'''<div class="dp-price"><strong data-price-slug="{esc(slug)}">{fmt(p['price'])}</strong><span>Pago único · archivo .zip</span></div>
    <div class="ukr-buy" data-ukr-buy="{esc(slug)}" aria-label="Comprar {esc(p['short'])}"></div>
    <ul class="pd-trust"><li>Pago único, sin suscripción</li><li>Descarga apenas se confirma el pago</li><li>Vuelve a descargar cuando quieras desde el enlace de tu pedido</li></ul>'''
        main_sec = f'''<section class="pd-sec" aria-labelledby="pd-inc">
  <h2 id="pd-inc">Qué incluye</h2>
  <p>{intro}</p>
  <ul class="pd-list">{items}</ul>
  <p class="dp-fine">{p['fine']}</p>
</section>'''
    pbody = f'''<main id="main" class="pd">
<nav class="pd-crumbs" aria-label="Ruta"><a href="/">Inicio</a> › <a href="/productos-digitales">Productos digitales</a> › <span>{esc(name)}</span></nav>
<section class="pd-top">
  <div class="pd-media"><img src="{esc(cover)}" alt="{esc(p['cover_alt'])}" width="1200" height="800"></div>
  <div class="pd-buy">
    <span class="dp-tag">{'Pack digital gratuito · descarga directa' if free else 'Pack digital · descarga inmediata'}</span>
    <h1>{esc(name)}</h1>
    <p class="pd-sub">{sub}</p>
    <p>{esc(p['desc'])}</p>
    {buy_html}
  </div>
</section>
{main_sec}
{guide_sec}{'' if free else STEPS}
<section class="pd-plain" aria-labelledby="pd-o">
  <h2 id="pd-o">Otros packs digitales</h2>
  <div class="pd-more">{more}</div>
</section>
</main>'''
    pg = f'''<!DOCTYPE html>
<html lang="es-CL">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#f6f4ee">
<title>{esc(name)}: {esc(rest)} | ukrabot.cl</title>
<meta name="description" content="{esc(p['desc'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="product">
<meta property="og:title" content="{esc(name)} | ukrabot.cl">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:image" content="{SITE}{esc(cover)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="es_CL">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{css}{pd_css}</style>
<link rel="stylesheet" href="/tienda/tienda.css?v=7">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{tracking}</head>
<body>
<a class="skip-link" href="#main">Saltar al contenido</a>

{hdr}

{pbody}

<script src="/tienda/tienda.js?v=7" defer></script>
{footer}'''
    open(f'producto-digital/{slug}.html', 'w', encoding='utf-8').write(pg)
print('ok', len(products), 'páginas en producto-digital/')
