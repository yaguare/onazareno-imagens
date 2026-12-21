# Sopas de letras de ¿Jugamos?

Programas de las tandas. Se corren desde una carpeta de trabajo vacía; N es el número de la tanda.

1. Banco nuevo `sN.py` en la carpeta de trabajo, con la forma de `bancos/s5.py`.
2. Guardar en archivo los `list-posts` del sitio (dan los títulos de los tests).
3. `python3 RUTA/armar.py N`: arma y controla `sopaN-*.html`, el índice, los grupos de 3 (`sopaN-m1.json`…) y las copias `ngrN-*` para `compare-ngrams`. Las fotos salen de `img.json`.
4. `python3 RUTA/otros.py N tema1 tema2 …`: frases repetidas con pizzajuegos y juegaletras.
5. `python3 RUTA/jugar.py N PRIMER_ID`: juega las 27 variantes en 390 px.
6. `bash RUTA/subir.sh TICKET archivos…`
7. Al terminar, copiar el banco a `bancos/` y subirlo en el mismo commit que el mapa.
