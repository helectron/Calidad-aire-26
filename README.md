# El aire que no vemos

Especial de periodismo ambiental sobre el PM2,5 en el Valle de Aburrá. Explora las 24 horas en 23 estaciones, consulta un día, compara dos paradas o descarga los registros en CSV. El corte abarca enero a octubre de 2026.

## Leer y publicar

Descarga y abre [docs/index.html](docs/index.html) en un navegador con JavaScript. La experiencia funciona sin conexión salvo los enlaces a las fuentes. En GitHub Pages la fuente es la rama `main`, carpeta `/docs`, con publicación desde rama.

## Reconstruir

Desde la raíz, con Python 3.12, ejecuta `python generar.py` dentro de `src` o directamente `python src/generar.py` desde la raíz. El generador combina la [plantilla con HTML, CSS y JavaScript](src/plantilla.html), las mediciones, los nombres y los archivos geográficos. Edita la plantilla y regenera la página antes de guardar los cambios.

Para probar la edición desde la raíz en un entorno virtual activo usa

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
cd src
python comprobar.py
python test.py
python comprobar_ui.py
```

Para volver a descargar los diez paquetes se requiere curl y ejecutar `python preparar.py` desde `src`. Reutiliza los ZIP presentes en `src/raw`. Compara las huellas SHA-256 antes de aceptar revisiones y verifica los textos, cifras y pruebas si cambian las fuentes.

## Datos y autoría

Consulta la [metodología](docs/metodologia.md) y las referencias al pie del especial. Las distancias del mapa son aproximadas. Las mediciones corresponden al entorno de cada estación.

La obra original de esta edición, incluidos el código, los textos y las visualizaciones propias, se ofrece bajo [Creative Commons Atribución 4.0 Internacional](LICENSE). Para reutilizarla, cita «El aire que no vemos», helectron, enlaza [el proyecto](https://github.com/helectron/Calidad-aire-26) y [la licencia](https://creativecommons.org/licenses/by/4.0/deed.es) e indica los cambios. Los datos, la cartografía, las publicaciones y demás materiales de terceros conservan sus condiciones de origen. La dedicación CC0 de los archivos iniciales sigue vigente para esas versiones.
