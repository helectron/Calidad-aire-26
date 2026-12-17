# Cómo leímos el aire

## Mediciones

[SIATA](https://siata.gov.co/IDEAM/) publicó archivos mensuales de mediciones validadas. Se incorporaron 230 XLS de PM2,5 entre enero y octubre de 2026. Los originales se pueden descargar con el script de preparación y cotejar con src/huellas.json.

En src/datos.json cada código tiene 7.296 posiciones a partir del 1 de enero a las 00 h, ordenadas por FechaInicio sin conversión horaria. De 167.808 intervalos, 158.492 contienen concentraciones en µg/m³ y 9.316 se conservan como null.

Las medias diarias requieren 18 horas como mínimo. Los perfiles horarios exigen datos del 75 % de los días del período elegido. Las comparaciones de trayectos usan al menos 228 días coincidentes. El contraste de Belén usa 261 días con datos en ambas horas, seleccionadas tras explorar el perfil. Estos umbrales son decisiones editoriales. No se atribuyen causas ni exposición individual a partir de estas series.

## Geografía

Los archivos en src/fuentes son recortes para reproducir la edición. El inventario [IDEAM](https://www.datos.gov.co/d/kekd-7v7h) se filtró por AMVA y PM2.5. El cruce de 2025 por nombre se documenta en src/geografia.py. Verificar manualmente el orden y las correspondencias antes de cambiar el inventario. De 23 estaciones, 21 tienen posición aproximada. No se representan Envigado e INEM Santa Catalina.

Se usaron [Medellín](https://www.arcgis.com/home/item.html?id=854c4c97fe78450ab6174b3c454683d4) y [Itagüí](https://www.arcgis.com/home/item.html?id=317ad798a10e4943bae5871280af654b), capas 14 a 20 de Itagüí. Las geometrías en EPSG 4326 se simplificaron a 0,00025 y 0,00012 grados respectivamente. Se calcula un punto interior en la franja horizontal más ancha muestreada del polígono mayor. Se aproxima la distancia en línea recta ajustando la longitud por latitud. La mediana por comuna de Medellín usa áreas urbanas y estaciones poblacionales sin ponderación demográfica.

## Referencias

La sección de fuentes de [la página](index.html#referencias) identifica estudios, capítulos y páginas. Los estimados sanitarios corresponden a sus períodos de estudio y no se extrapolan a 2026.
