# -*- coding: utf-8 -*-
"""Inserta o actualiza la tarjeta del pack digital (<aside id="pack">) y su CSS en el
artículo de cada pack de tools/digital_products.json. La compra se hace en la página
/producto-digital/<slug>; la tarjeta solo la presenta y enlaza.
Uso: python3 tools/build_pack_cards.py"""
import os, re, json, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
esc = lambda s: html.escape(s, quote=True)
fmt = lambda n: '$' + f'{n:,}'.replace(',', '.')

CSS = '''<style>
.pack-link{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:30px;align-items:center;margin:48px 0;padding:28px;border:1px solid rgba(169,123,35,.35);border-radius:18px;background:#fff;box-shadow:0 18px 40px rgba(30,25,15,.07)}
.pack-link .pack-link-img img{width:100%;height:auto;border-radius:12px;display:block}
.pack-link .pack-tag{font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:#a97b23}
.pack-link h2{font-family:Georgia,serif;font-weight:400;font-size:1.75rem;line-height:1.2;margin:8px 0 12px;color:#1e1b15}
.pack-link h2 a{color:inherit;text-decoration:none}
.pack-link h2 a:hover{text-decoration:underline}
.pack-link p{margin:0 0 12px}
.pack-link ul{padding-left:20px;margin:0 0 16px}
.pack-link li{margin-bottom:6px}
.pack-link .pack-price{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:4px 0 14px}
.pack-link .pack-price strong{font-family:Georgia,serif;font-size:2rem;font-weight:400;color:#1e1b15}
.pack-link .pack-price span{color:#57534a;font-size:.9rem}
.pack-link .pack-link-btn{display:inline-block;padding:13px 24px;border-radius:999px;background:#a97b23;color:#fff;font-weight:700;text-decoration:none;font-size:1rem}
.pack-link .pack-link-btn:hover{background:#8d6519}
.pack-callout a{font-weight:600}
@media (max-width:820px){.pack-link{grid-template-columns:1fr;gap:20px;padding:20px}.pack-link h2{font-size:1.5rem}}
</style>'''

for p in json.load(open('tools/digital_products.json', encoding='utf-8')):
    if not p.get('article'):
        continue  # pack independiente, sin artículo asociado
    f = p['article'].lstrip('/') + '.html'
    s = open(f, encoding='utf-8').read()
    u, slug = p['url'], p['slug']
    inc = ''.join(f'<li>{esc(i)}</li>' for i in p.get('includes', []) if not i.startswith('Se entrega'))
    card = f'''<aside id="pack" class="pack-link" data-ukr-pack="{slug}" aria-labelledby="pack-t">
  <a class="pack-link-img" href="{u}" tabindex="-1" aria-hidden="true"><img src="{esc(p.get('cover', p['img']))}" alt="" width="1200" height="800" loading="lazy"></a>
  <div>
    <span class="pack-tag">Pack digital de esta guía · descarga inmediata</span>
    <h2 id="pack-t"><a href="{u}">{esc(p['headline'])}</a></h2>
    <p>{esc(p['desc'])}</p>
    <ul>{inc}</ul>
    <div class="pack-price"><strong data-price-slug="{slug}">{fmt(p['price'])}</strong><span>Pago único · archivo .zip</span></div>
    <a class="pack-link-btn" href="{u}">Ver el pack completo</a>
  </div>
</aside>'''
    s, n1 = re.subn(r'<aside id="pack" class="pack-link".*?</aside>', lambda m: card, s, flags=re.S)
    s, n2 = re.subn(r'<style>\n\.pack-link\{.*?</style>', lambda m: CSS, s, flags=re.S)
    assert (n1, n2) == (1, 1), (f, n1, n2)
    open(f, 'w', encoding='utf-8').write(s)
    print('ok', f)
