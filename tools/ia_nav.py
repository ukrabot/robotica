# -*- coding: utf-8 -*-
"""Agrega «Productos IA» al menú, justo después de «Inicio». Idempotente.
Uso: python3 tools/ia_nav.py [archivo.html ...]   (sin argumentos: todas las páginas del repo)"""
import re, sys, subprocess

LINK = '<a href="/productos-ia">Productos IA</a>'
HOME = re.compile(r'(<a href="/"(?: aria-current="page")?>Inicio</a>)(\s*)(?=<a href="/blog/"(?: aria-current="page")?>Tutoriales</a>)')


def apply(html):
    return HOME.sub(lambda m: m.group(1) + m.group(2) + LINK + m.group(2), html, count=1)


if __name__ == '__main__':
    paths = sys.argv[1:] or [p for p in subprocess.check_output(['git', 'ls-files', '*.html']).decode().split()
                             if not p.startswith('worker/')]
    n = 0
    for p in paths:
        s = open(p, encoding='utf-8', newline='').read()
        t = apply(s)
        if t != s:
            open(p, 'w', encoding='utf-8', newline='').write(t)
            n += 1
    print(f'ia_nav: {n} páginas actualizadas de {len(paths)}')
