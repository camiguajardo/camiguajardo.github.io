"""Genera en/index.html y ca/index.html a partir de index.html (castellano).
El texto de cada idioma lo pone el propio index.html al cargar (según la dirección /en/ o /ca/);
aquí solo se cambian las etiquetas del <head> que leen Google y las vistas previas de WhatsApp/LinkedIn.
Uso, desde la carpeta del repositorio:  python3 tools/idiomas.py   (correrlo cada vez que cambie index.html)"""
import os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(RAIZ, 'index.html'), encoding='utf-8').read()
DESC_ES = 'Diseño gráfico, dirección de arte, edición de video y motion graphics para cine y publicidad.'
IDIOMAS = {
    'en': ('Graphic design, art direction, video editing and motion graphics for film and advertising.', 'en_GB'),
    'ca': ('Disseny gràfic, direcció d’art, edició de vídeo i motion graphics per a cinema i publicitat.', 'ca_ES'),
}
for lang, (desc, locale) in IDIOMAS.items():
    s = src
    for a, b in [
        ('<html lang="es">', f'<html lang="{lang}">'),
        (DESC_ES, desc),
        ('content="https://camiguajardo.github.io/"', f'content="https://camiguajardo.github.io/{lang}/"'),
        ('content="es_ES"', f'content="{locale}"'),
    ]:
        assert a in s, a
        s = s.replace(a, b)
    s = s.replace('<head>', '<head>\n<!-- ARCHIVO GENERADO con tools/idiomas.py a partir de /index.html: no editar a mano -->', 1)
    os.makedirs(os.path.join(RAIZ, lang), exist_ok=True)
    open(os.path.join(RAIZ, lang, 'index.html'), 'w', encoding='utf-8').write(s)
    print('ok', lang)
