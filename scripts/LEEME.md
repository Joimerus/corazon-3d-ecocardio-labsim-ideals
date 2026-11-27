# Scripts

Código con el que se ha generado el modelo (Python 3 con numpy, scipy, scikit-image, trimesh, manifold3d, fast-simplification y matplotlib).

- `01`–`10`: generación del corazón a partir de la malla media de Rodero et al. 2021 (`average.vtk` de Zenodo 4593739, que **no se incluye**: descárgala de su DOI). `run_all.sh` ejecuta la cadena completa; las rutas de `common.py` y `01_parse.py` son absolutas y hay que ajustarlas.
- `11_sellos.py`: graba el sello (QR + logotipos + licencia) en la cara de cama de A5 y B5. Uso: `python3 11_sellos.py <stl_entrada> <stl_salida> <carpeta_logos> <url>` (logos como `IDEALS.png` y `LabSim.png`). Requiere además segno, opencv-python-headless y shapely.
- `12_placas_desde_stl.py`: rehace las 4 placas 3MF a partir de los STL.
- `prusaslicer_validacion.ini`: perfil genérico con el que se laminaron las placas para estimar tiempos y material.

Si modificas el modelo, recuerda: la licencia (CC BY-NC-SA 4.0) exige citar a los autores y compartir con la misma licencia, y los logotipos no están licenciados (ver README).
