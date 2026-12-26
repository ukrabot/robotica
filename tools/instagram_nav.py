# -*- coding: utf-8 -*-
"""Agrega el botón «Síguenos en Instagram» al encabezado (.nav-inner) de las páginas.
Idempotente: no duplica si la página ya tiene class="ig-link" o <style id="ig-css">.
Uso: python3 tools/instagram_nav.py archivo.html [...]   (sin argumentos: todas las páginas del repo)

El botón se inserta justo después del logo; el orden visual lo fija el CSS (flex order):
logo · enlaces · Instagram · carrito · menú (celular).
Los generadores (build_index.py, build_productos.py, build_productos_digitales.py,
build_tienda_pages.py) copian el <head> de about.html, así que heredan el CSS; las
plantillas con encabezado propio usan LINK desde este módulo.
"""
import re, sys, subprocess

URL = 'https://www.instagram.com/ukrabot.ia/'

LINK = ('<a class="ig-link" href="' + URL + '" target="_blank" rel="noopener" '
        'aria-label="Síguenos en Instagram" title="Síguenos en Instagram">'
        '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        '<rect x="3" y="3" width="18" height="18" rx="5.2" fill="none" stroke="currentColor" stroke-width="1.9"/>'
        '<circle cx="12" cy="12" r="4.1" fill="none" stroke="currentColor" stroke-width="1.9"/>'
        '<circle cx="17.4" cy="6.6" r="1.25" fill="currentColor"/></svg>'
        '<span class="ig-txt">Síguenos</span></a>')

CSS = '''<style id="ig-css">
.nav-inner .nav-links{margin-left:auto}
.nav-toggle,.mnav-btn{order:2}
.ig-link{order:1;flex:none;display:inline-flex;align-items:center;gap:7px;height:38px;margin-left:16px;padding:0 15px 0 12px;border:0;border-radius:999px;background:#d62976;background:linear-gradient(45deg,#feda75 0%,#fa7e1e 22%,#d62976 50%,#962fbf 76%,#4f5bd5 100%);color:#fff;text-decoration:none;font:600 .8rem/1 Inter,system-ui,sans-serif;white-space:nowrap;box-shadow:0 2px 8px rgba(214,41,118,.25);transition:filter .15s,box-shadow .15s}
.ig-link:hover{color:#fff;filter:brightness(1.08) saturate(1.1);box-shadow:0 4px 14px rgba(214,41,118,.38)}
.ig-link:focus-visible{outline:2px solid #2f6fb0;outline-offset:2px}
.ig-link svg{flex:none}
@media (max-width:1000px){.ig-link{width:38px;padding:0;justify-content:center;margin-left:12px}.ig-txt{display:none}.nav-inner .nav-links{gap:14px}}
@media (max-width:760px){.ig-link{width:44px;height:44px;border-radius:12px;margin-left:auto;margin-right:8px}.ig-link~.ukr-cart-link{margin-left:0}}
@media (min-width:761px) and (max-width:860px){.nav-inner{flex-wrap:nowrap;gap:10px;padding-left:16px;padding-right:16px}.nav-inner .nav-links{gap:11px;flex-wrap:nowrap}.nav-inner .nav-links a{font-size:.76rem;letter-spacing:0;white-space:nowrap}.ig-link{margin-left:4px}}
@media (prefers-reduced-motion:reduce){.ig-link{transition:none}}
</style>
'''

LOGO = re.compile(r'(<a\b[^>]*class="logo"[^>]*>.*?</a>)', re.S)


def apply(html):
    """Devuelve el HTML con el CSS y el botón, o el mismo texto si no hay encabezado o ya está."""
    if 'class="nav-inner"' not in html:
        return html
    if 'class="ig-link"' not in html:
        i = html.find('class="nav-inner"')
        m = LOGO.search(html, i)
        if not m:
            return html
        html = html[:m.end()] + LINK + html[m.end():]
    if 'id="ig-css"' in html:
        html = re.sub(r'<style id="ig-css">.*?</style>\n?', lambda m: CSS, html, count=1, flags=re.S)
    elif '</head>' in html:
        html = html.replace('</head>', CSS + '</head>', 1)
    return html


def main(paths):
    if not paths:
        paths = [p for p in subprocess.check_output(['git', 'ls-files', '*.html']).decode().split()
                 if not p.startswith('worker/')]
    n = 0
    for p in paths:
        s = open(p, encoding='utf-8').read()
        t = apply(s)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            n += 1
    print(f'instagram_nav: {n} páginas actualizadas de {len(paths)}')


if __name__ == '__main__':
    main(sys.argv[1:])
