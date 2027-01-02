# Guía EPG unificada

Panel para consultar y seleccionar canales de los 12 proyectos EPG de ottlat.

- Inventario: `inventory/channels.json` y `inventory/channels.csv`.
- Panel: `index.html`.
- La selección personal se conserva en el repositorio privado `ottlat/guia-config`.
- No se modifican los repositorios fuente.

## Fuentes

- Movistar Perú (`mov.pe`): 218 canales; XML https://ottlat.github.io/mov.pe/epg.xml; rama gh-pages, ruta epg.xml.
- Movistar Colombia (`mov.co`): 96 canales; XML https://ottlat.github.io/mov.co/epg.xml; rama gh-pages, ruta epg.xml.
- Movistar Argentina (`mov.ar`): 134 canales; XML https://ottlat.github.io/mov.ar/epg.xml; rama gh-pages, ruta epg.xml.
- Movistar Chile (`mov.cl`): 197 canales; XML https://ottlat.github.io/mov.cl/epg.xml; rama gh-pages, ruta epg.xml.
- Movistar España (`mov.es`): 149 canales; XML https://ottlat.github.io/mov.es/epg.xml; rama gh-pages, ruta epg.xml.
- DIRECTV Perú (`dtv.pe`): 364 canales; XML https://ottlat.github.io/dtv.pe/epg.xml; rama gh-pages, ruta epg.xml.
- DIRECTV Colombia (`dtv.co`): 370 canales; XML https://ottlat.github.io/dtv.co/epg.xml; rama gh-pages, ruta epg.xml.
- DIRECTV Chile (`dtv.cl`): 370 canales; XML https://ottlat.github.io/dtv.cl/epg.xml; rama gh-pages, ruta epg.xml.
- DIRECTV Uruguay (`dtv.uy`): 619 canales; XML https://ottlat.github.io/dtv.uy/epg.xml; rama gh-pages, ruta epg.xml.
- Claro Video (`clarotv`): 475 canales; XML https://ottlat.github.io/clarotv/epg.xml; rama main, ruta public/epg.xml.
- GatoTV (`gatotv`): 470 canales; XML https://ottlat.github.io/gatotv/epg.xml; rama main, ruta public/epg.xml.
- 40media Group (`40media`): 12 canales; XML https://ottlat.github.io/40media/epg.xml; publicado mediante GitHub Pages Actions. Solo se consulta cuando se selecciona al menos uno de sus canales.

## Privacidad

No subir `selection.json` a este repositorio público. La selección debe permanecer en `ottlat/guia-config`.

## Activación inicial

1. En **Settings → Pages**, configura **Deploy from a branch**, rama `main`, carpeta `/ (root)`. La dirección del panel será `https://ottlat.github.io/guia/`.
2. Crea un token **Fine-grained** de GitHub con acceso únicamente al repositorio privado `ottlat/guia-config` y permiso **Contents: Read-only**.
3. En `ottlat/guia`, entra en **Settings → Secrets and variables → Actions → New repository secret**. Nombre: `CONFIG_REPO_TOKEN`; valor: el token recién creado. No compartas el token ni lo publiques.
4. En el panel, exporta `selection.json` y súbelo al repositorio privado `ottlat/guia-config`, reemplazando el archivo existente.
5. En `ottlat/guia`, abre **Actions → Build combined XMLTV guide → Run workflow** para generar la primera guía. Después se actualizará cada tres horas.

La acción cancela la publicación si una fuente falla, si falta algún canal seleccionado o si la selección está vacía. Los archivos públicos resultantes serán `epg.xml`, `epg.xml.gz` y `validation.json`.
