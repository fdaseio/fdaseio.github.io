# Web del Grupo de Trabajo de Análisis de Datos Funcionales

Esta web está basada en la plantilla de la página de **Real World Data Science**, un proyecto de la [Royal Statistical Society](https://rss.org.uk/), en conjunto con la [American Statistical Association](https://www.amstat.org/). 

El repositorio con la página original se puede encontrar en [Github](https://github.com/realworlddatascience/realworlddatascience.github.io), agradecemos enormemente que los desarrolladores y contribuyentes mantengan su código abierto, gracias a ellos hemos podido crear esta web.

## Publicación y mantenimiento

GitHub Pages publica la carpeta `docs` de la rama `main`. Tras editar los archivos `.qmd`, ejecutar `quarto render` y subir también los archivos generados en `docs`. La versión utilizada para generar esta web es Quarto 1.3.353.

Las fotografías originales se conservan junto a sus versiones `.webp`, que son las utilizadas en los listados. Las fuentes se sirven localmente desde `fonts/`. El script `scripts/optimize-html.py` añade automáticamente carga diferida a las imágenes después de cada renderizado; requiere Python 3.

La pestaña Miembros está comentada en la configuración del menú de `_quarto.yml`. Para recuperarla, basta con descomentar sus dos líneas. Sus páginas y archivos se conservan.

## Contribuciones

- [Javier Liébana](https://github.com/dadosdelaplace) inició el repositorio y alojó la web en el repositorio Github. 
- [Antonio Elías](https://github.com/aefdz) editó la plantilla y actualizó la información con lo disponible de la antigüa web del grupo.
