# Portafolio de Cami — web estática

Web publicada en https://camiguajardo.github.io (GitHub Pages: cada push a `main` se publica solo en 1–2 minutos).

## Estructura

```
index.html        ← la web entera (castellano): home, carrusel, muñeca 3D, "Quién soy" y fichas. CSS y JS dentro.
en/index.html     ← inglés   } copias GENERADAS de index.html: no editarlas a mano,
ca/index.html     ← catalán  } regenerarlas con  python3 tools/idiomas.py
tools/idiomas.py  ← genera en/ y ca/ (cambia idioma, descripción y vista previa del <head>)
404.html          ← página de error (en el idioma de la dirección)
media/            ← portadas, piezas de cada ficha (media/categorias/<id>/), muñeca 3D (media/cami3d/), CVs, logos
vendor/three/     ← three.js para la muñeca 3D
nuevo/, es/, about-me/, digital-design/… ← direcciones de la web antigua: solo redirigen a la nueva
```

## Cómo editar

- Los textos en castellano están en `index.html`: el HTML de la cabecera y "Quién soy", y la lista `CONTENIDO` (fichas).
- Las traducciones están en `index.html`, bloque "Idiomas": `UI_TR` (textos de la página) y `TRAD` (textos de las fichas, con el texto en castellano como clave). Si cambias un texto en castellano, cambia también su clave en `TRAD`.
- Después de cualquier cambio en `index.html`: `python3 tools/idiomas.py`.
- Si reemplazas una imagen, súbela con un nombre nuevo (los navegadores guardan la vieja).
