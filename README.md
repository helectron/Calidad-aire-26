# El aire que no vemos

**[Explorar el especial interactivo](https://helectron.github.io/Calidad-aire-26/)** · [Ver el análisis en Python](analisis_calidad_aire.ipynb) · [Leer mis aprendizajes](APRENDIZAJES.md)

¿Qué cambia en el aire cuando pasamos por el mismo lugar a distintas horas? En este proyecto personal de periodismo ambiental apliqué lo aprendido en el **bootcamp EstudIA de la Universidad EAFIT** a las mediciones de PM2,5 del Valle de Aburrá.

En Belén Las Mercedes, la concentración media a las 6 de la mañana fue de **30,7 µg/m³**. A las 3 de la tarde fue de **8,7 µg/m³**. Para comparar las dos horas usé únicamente los 261 días con ambas lecturas entre enero y octubre de 2026.

[<img src="reloj.png" width="340" alt="Reloj de Belén Las Mercedes. La barra más larga corresponde a las 6 de la mañana.">](https://helectron.github.io/Calidad-aire-26/#consulta)

*El reloj muestra el promedio de todas las lecturas disponibles en cada hora. Por eso sus cifras pueden diferir de la comparación de días emparejados.*

## Del archivo a la historia

Con Python y apoyo de IA, reuní 230 archivos de SIATA y revisé los datos faltantes. Elegí un reloj de 24 horas para que cada lector pudiera buscar la hora de su viaje. El especial permite explorar 23 estaciones y descargar las mediciones en CSV.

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
