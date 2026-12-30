# Guía EPG unificada

Panel para consultar y seleccionar canales de los 11 proyectos EPG de ottlat.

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

## Privacidad

No subir `selection.json` a este repositorio público. La selección debe permanecer en `ottlat/guia-config`.
