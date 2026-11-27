# Corazón eco LabSim-IDEALS · v4.4 — manual de impresión y montaje

Modelo docente de corazón a escala 1:1, desmontable por los planos habituales de ecocardiografía. Dos colores: blanco (pared, válvulas, papilares, cuerdas) y negro (sangre). Las piezas se unen con imanes.

- **Modelo A (7 cuñas, A1–A7):** se abre por apical 4 cámaras, apical 2 cámaras y paraesternal eje largo.
- **Modelo B (5 rodajas, B1–B5):** eje corto en grandes vasos, mitral, papilares y ápex.

## 1. Qué hay que imprimir

Un juego completo son **4 placas** (256 × 256 mm). Blanco en el filamento 1, negro en el filamento 2.

| Placa | Piezas | Filamento (blanco + negro) | Tiempo estimado |
|---|---|---|---|
| A-1 | A1, A2, A4 | 115 g + 24 g | 5 h 45 min |
| A-2 | A3, A7, A6, A5 | 182 g + 15 g | 8 h 35 min |
| B-1 | B1, B4, B5 | 111 g + 16 g | 5 h 55 min |
| B-2 | B2, B3 | 132 g + 14 g | 6 h 5 min |
| **Total** | 12 piezas | **≈ 540 g blanco + 67 g negro** | **≈ 26 h 20 min** |

Las cifras salen de laminar los cuatro 3MF con PrusaSlicer 2.7.2 y un perfil genérico (ver ajustes abajo). **No están laminados en Bambu Studio:** el tiempo y los gramos reales serán los que dé Bambu, más la purga de los cambios de color.

El negro solo está en los **primeros 2,4 mm** (12 capas) de cada pieza, así que hay 12 cambios de color por placa y el resto se imprime en blanco sin cambios. A5 y B5 solo llevan negro en el **sello** (QR y logotipos, 0,8 mm = 4 capas) de la cara que apoya en la cama: coincide con las primeras capas de las demás piezas, así que no añade cambios de color.

## 2. Ajustes de laminado

- PLA mate, boquilla 0,4 mm, capa 0,2 mm.
- 3 perímetros, relleno giroide 12 %.
- Soportes en árbol, solo blanco. Cada pieza ya viene orientada con su cara de corte apoyada en la placa: **no girarlas ni voltearlas**.
- Sin borde (brim) en la cara de corte si la adherencia lo permite; deja marca en el dibujo.
- Piezas separadas 16 mm o más (A3 y A7, más). Queda libre la franja derecha de cada placa para la torre de purga.

## 3. Cómo abrir los archivos en Bambu Studio

**Opción recomendada — STL por pieza (`stl/`).**
1. Arrastra a la vez los dos archivos de una pieza (por ejemplo `A1_blanco.stl` y `A1_negro.stl`).
2. Cuando pregunte si cargarlos como un único objeto con varias partes, responde **Sí**.
3. En la lista de objetos, asigna el filamento 2 (negro) a la parte `_negro`.
4. No muevas una parte respecto a la otra: ya están en su posición y con la cara de corte en Z = 0.
5. Coloca las piezas según `3mf/placas_resumen.png`.

**Opción rápida — 3MF por placa (`3mf/`).** Están en formato PrusaSlicer, con las piezas ya colocadas y los dos filamentos asignados. PrusaSlicer los abre y lamina sin errores. Aún no se han probado en Bambu Studio: si al importar se pierden los colores, asigna el filamento 2 a las partes `_negro` o usa la opción de los STL.

## 4. Imanes

> La aorta descendente del modelo A es un arco que rodea la aurícula por detrás (se ve en 4C, eje largo y 2C). Va unida al corazón por una aleta de 6 mm: **no la cortes ni la uses para separar las cuñas**; tira siempre del cuerpo de la pieza.


- **46 imanes de neodimio de 6 × 3 mm por juego** (28 el modelo A, 18 el modelo B). Compra de más.
- Mejor con recubrimiento negro (epoxi). Si son niquelados, un toque de rotulador permanente negro en la cara que queda a la vista: van sobre la «sangre» y así no se confunden con una estructura.
- Todos los alojamientos son de Ø 6,3 mm. Hay tres profundidades:

| Dónde | Profundidad | Cómo queda el imán |
|---|---|---|
| Cara de corte (la del dibujo en blanco y negro) | 4,0 mm | Hundido 1 mm |
| Cara lisa que encaja con una cara de corte | 2,2 mm | Sobresale 0,8 mm y hace de centrador |
| Unión A1–A2 (dos caras lisas) | 3,1 mm | Enrasado |

**Antes de imprimir nada, imprime `imanes/PRUEBA_imanes_6x3.stl`** (pieza pequeña, un color). Tiene alojamientos de Ø 6,2 / 6,3 / 6,4 mm, marcados con 1, 2 y 3 puntos, con 4,0 mm de fondo por abajo y 2,2 mm por arriba. Si el imán no entra bien en el de 6,3 (2 puntos), no sigas: ajusta el diámetro de los alojamientos y regenera los archivos (ver `scripts/`), o abre una incidencia (*issue*) en el repositorio.

**Montaje y polaridad**
1. Apila todos los imanes en una barra y marca con rotulador la cara superior de cada uno según los vas sacando: así todos tienen la marca en el mismo polo.
2. Pega (cianoacrilato en gel) los imanes de **todas las caras de corte** con la **marca hacia fuera**.
3. Para cada cara lisa: deja que un imán suelto se pegue solo al imán ya instalado en la cara de corte vecina; pon una gota de pegamento en el alojamiento de la cara lisa y presenta las dos piezas. Así es imposible equivocarse de polo.
4. Unión A1–A2: pega primero los dos de A1 con la marca hacia fuera y repite el paso 3 con A2. Estas dos cuñas pueden quedarse siempre juntas.
5. Deja curar el pegamento antes de separar las piezas.

## 5. Piezas

| Pieza | Tamaño en placa (mm) | Imanes | Cara de corte que muestra |
|---|---|---|---|
| A1 | 147 × 78 × 35 | 4 | Apical 4C (lado VD-AD) |
| A2 | 147 × 76 × 35 | 4 | Eje largo (lado anterior) |
| A3 | 146 × 62 × 66 | 4 | Apical 2C (pared anterior) |
| A4 | 141 × 53 × 37 | 4 | Apical 4C (lado VI-AI) |
| A5 | 139 × 53 × 41 | 4 | Ninguna · lleva el sello (QR, IDEALS y LabSim) |
| A6 | 139 × 53 × 53 | 4 | Eje largo (lado posterior) |
| A7 | 145 × 59 × 70 | 4 | Apical 2C (pared inferior) |
| B1 | 138 × 119 × 44 | 3 | PSAX grandes vasos |
| B2 | 113 × 111 × 75 | 5 | PSAX mitral |
| B3 | 115 × 93 × 45 | 4 | PSAX papilares |
| B4 | 103 × 78 × 24 | 4 | PSAX ápex |
| B5 | 79 × 57 × 22 | 2 | Ninguna · lleva el sello (QR, IDEALS, LabSim y licencia) |

## 6. Cómo se abre cada plano

| Plano | Quitar | Se mira |
|---|---|---|
| Apical 4 cámaras | A5 + A6 + A7 | Caras de A1 y A4 |
| Apical 2 cámaras | A4 + A5 + A6 | Caras de A7 y A3 |
| Paraesternal eje largo | A3 + A4 + A5 | Caras de A6 y A2 |
| PSAX grandes vasos | B2 a B5 | Cara inferior de B1 |
| PSAX mitral | B3 a B5 | Cara inferior de B2 |
| PSAX papilares | B4 y B5 | Cara inferior de B3 |
| PSAX ápex | B5 | Cara inferior de B4 |

`cortes_2D/00_hoja_cortes.png` enseña cómo debe verse cada cara, ya en la orientación del ecógrafo. `visor/visor_corazon.html` es un visor 3D que se abre con doble clic en cualquier navegador.

## 7. El sello

A5 y B5 llevan en la cara apoyada en la cama un sello en negro, enrasado con el blanco (no cambia el encaje con la pieza vecina):

- **A5:** código QR (24 mm) que lleva al repositorio del proyecto y los logotipos de IDEALS y LabSim.
- **B5:** el mismo QR, los dos logotipos y el texto «CC BY-NC-SA 4.0».

El dibujo está en espejo en el archivo para que se lea bien mirando la cara desde fuera. Se ve al desmontar la pieza. Imprime esa cara **sin borde (brim)** para que el QR salga limpio; antes de montar, comprueba con el móvil que se lee.

## 8. Licencia y créditos

**Autores:** Jaime Barreiro López (diseño y coordinación), Silvia Ramos Valenzuela (revisión anatómica y ecográfica, mejora del diseño) y Miguel Zaragoza Vidal (impresión, pruebas de fabricación y montaje). **LabSim-IDEALS.**

**Cita:** Barreiro López J, Ramos Valenzuela S, Zaragoza Vidal M. *Corazón eco LabSim-IDEALS: modelo 3D desmontable para la enseñanza de planos ecocardiográficos* (v4.4) [modelo 3D]. LabSim-IDEALS; 2026. doi:10.5281/zenodo.24584810 · https://github.com/Joimerus/corazon-3d-ecocardio-labsim-ideals

**Licencia:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es). Se puede imprimir, usar, compartir y modificar citando a los autores; no se puede vender ni usar con fines comerciales, y las versiones modificadas deben compartirse con la misma licencia. Los logotipos de LabSim e IDEALS son marcas de sus titulares y no están incluidos en la licencia.

Anatomía de partida: malla media de corazón sano de Rodero C. et al., *Linking statistical shape models and simulated function in the healthy adult human heart*, PLoS Comput Biol 2021; datos en Zenodo, [doi:10.5281/zenodo.4593739](https://doi.org/10.5281/zenodo.4593739), CC BY 4.0. Se ha modificado: paredes engrosadas, válvulas, papilares, cuerdas, tronco pulmonar y aorta descendente añadidos.

### Uso de inteligencia artificial

Siguiendo las *Bones pràctiques en l'ús de la IAG* de la UB (2026) y la lista CANGARU: el modelado geométrico, los scripts (incluidos los del sello y las placas) y la redacción de este manual se han hecho con un asistente de IA generativa (Claude, Anthropic), a partir de las especificaciones, las imágenes de referencia y las revisiones de los autores. Los autores han revisado los cortes y asumen la responsabilidad del contenido. La IA no figura como autora.
