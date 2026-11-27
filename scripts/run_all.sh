#!/bin/bash
# Regenera el corazon v4. Requiere: python3 con numpy scipy scikit-image trimesh manifold3d fast-simplification matplotlib;
# average.vtk de Zenodo 4593739 (average.tar.gz). Ajustar las rutas de common.py y 01_parse.py; three.js 0.147 en viewer/package.
set -e
python3 scripts/01_parse.py; python3 scripts/02_voxel.py; python3 scripts/03_cav.py; python3 scripts/04_landmarks.py; python3 scripts/05_base.py
for M in A B; do python3 scripts/06_build.py $M; python3 scripts/07_pieces.py $M out/stl; done
python3 scripts/08_verify.py out/cortes; python3 scripts/09_plates.py out/3mf; python3 scripts/10_viewer.py out
