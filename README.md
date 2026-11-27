# Corazón eco LabSim-IDEALS

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24584810.svg)](https://doi.org/10.5281/zenodo.24584810)

**Modelo 3D de corazón, desmontable y a escala 1:1, para enseñar los planos de la ecocardiografía.** Se imprime en blanco y negro y sus piezas se unen con imanes.

[Català](README.ca.md) · [English](README.en.md) · Versión actual: **v4.4** (27/11/2026)

![Cortes del modelo](cortes_2D/00_hoja_cortes.png)

## Qué es

El modelo reproduce un corazón adulto sano a tamaño real. Al separar sus piezas aparecen las caras de corte de los planos ecográficos habituales. La pared, las válvulas, los músculos papilares y las cuerdas son blancos; la sangre es negra. Así la cara de corte se parece a la imagen del ecógrafo.

Son dos modelos que se imprimen por separado:

| Modelo | Piezas | Planos que enseña |
|---|---|---|
| **A** | 7 cuñas (A1–A7) | Apical 4 cámaras, apical 2 cámaras y paraesternal eje largo |
| **B** | 5 rodajas (B1–B5) | Paraesternal eje corto: grandes vasos, mitral, papilares y ápex |

Lo ha diseñado el **LabSim (Laboratori de Simulació Clínica)** a través de **IDEALS**, su área de innovación, investigación y desarrollo. Se usa en la docencia de ecografía clínica y se difunde desde la web del [Màster Enfermo Crítico y Emergencias](https://masterenfermocritico.ub.edu/). Allí también están los vídeos de uso.

## Autores

- **Jaime Barreiro López**: diseño y coordinación del proyecto
- **Silvia Ramos Valenzuela**: revisión anatómica y ecográfica, y mejora del diseño
- **Miguel Zaragoza Vidal**: impresión, pruebas de fabricación y montaje

LabSim-IDEALS

## Cómo citarlo

> Barreiro López J, Ramos Valenzuela S, Zaragoza Vidal M. *Corazón eco LabSim-IDEALS: modelo 3D desmontable para la enseñanza de planos ecocardiográficos* (v4.4) [modelo 3D]. LabSim-IDEALS; 2026. doi:10.5281/zenodo.24584810

GitHub muestra el botón **«Cite this repository»** con esta cita en APA y BibTeX, porque la información está en [`CITATION.cff`](CITATION.cff). El DOI [10.5281/zenodo.24584810](https://doi.org/10.5281/zenodo.24584810) apunta siempre a la última versión; la v4.4 tiene su propio DOI, [10.5281/zenodo.24584811](https://doi.org/10.5281/zenodo.24584811). Repositorio: https://github.com/Joimerus/corazon-3d-ecocardio-labsim-ideals

## Licencia

El modelo, los archivos y la documentación tienen licencia **[Creative Commons Reconocimiento-NoComercial-CompartirIgual 4.0 Internacional (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es)**. Esto significa:

- **Puedes** imprimirlo, usarlo en clase, compartirlo y modificarlo.
- **Debes citarnos** como se indica arriba, enlazar la licencia e indicar si has hecho cambios.
- **No puedes** venderlo ni venderlo impreso ni usarlo con fines comerciales.
- **Si lo modificas y lo compartes**, tiene que ser con esta misma licencia.

El texto legal completo está en [`LICENSE`](LICENSE).

### Marcas y sello

Los logotipos de **LabSim** y de **IDEALS** son marcas de sus titulares y **no forman parte de la licencia**. Las piezas **A5 y B5 de la versión oficial** llevan un sello impreso en negro: los dos logotipos, un código QR que lleva a este repositorio y, en B5, el texto «CC BY-NC-SA 4.0». Quien imprima los archivos oficiales tal como están puede conservar el sello.

Quien publique una **versión modificada** debe citar a los autores igualmente. Además, no puede presentarla como versión oficial de LabSim-IDEALS ni usar los logotipos para darlo a entender.


![Sello de A5 y B5, visto desde fuera](docs/img/sellos_A5_B5.png)

## Qué hay en este repositorio

| Carpeta | Contenido |
|---|---|
| [`stl/`](stl) | 24 STL, ya orientados para imprimir: cada pieza en blanco y, si lleva dibujo, en negro |
| [`3mf/`](3mf) | 4 placas preparadas (formato PrusaSlicer) con los colores asignados, más un esquema de colocación |
| [`cortes_2D/`](cortes_2D) | Cómo debe verse cada cara de corte, en la orientación del ecógrafo |
| [`visor/`](visor) | Visor 3D en un solo archivo HTML. Se abre con doble clic, sin conexión |
| [`imanes/`](imanes) | Pieza de prueba para ajustar los alojamientos de los imanes |
| [`docs/`](docs) | Manual de impresión y montaje, resumen en PDF e imágenes del sello |
| [`scripts/`](scripts) | Código con el que se ha generado el modelo, los sellos y las placas |
| [`marca/`](marca) | Logotipos (no licenciados; ver «Marcas y sello») |

## Cómo imprimirlo (resumen)

El manual completo está en [`docs/MANUAL_impresion_y_montaje.md`](docs/MANUAL_impresion_y_montaje.md) y también [en PDF](docs/MANUAL_impresion_y_montaje.pdf).

1. **Material:**
   - PLA mate blanco y negro, con una impresora de dos colores (por ejemplo, Bambu Lab con AMS).
   - 46 imanes de neodimio de 6 × 3 mm por juego.
2. **Imprime primero la prueba de imanes** (`imanes/PRUEBA_imanes_6x3.stl`). Comprueba que el imán entra bien en el alojamiento de 6,3 mm.
3. **Ajustes:**
   - boquilla de 0,4 mm y capa de 0,2 mm
   - 3 perímetros y relleno giroide del 12 %
   - soportes en árbol, solo de material blanco
   - no gires ni voltees las piezas: ya vienen con la cara de corte apoyada en la cama
4. **Carga las placas:**
   - o bien abre los 4 archivos de `3mf/`
   - o bien, en Bambu Studio, carga juntos los dos STL de cada pieza (`_blanco` y `_negro`) como un solo objeto y asigna el filamento negro a la parte `_negro`
5. **Coste aproximado de un juego completo:**
   - 4 placas
   - unos 540 g de blanco y 67 g de negro
   - unas 26 h de impresión (estimación con PrusaSlicer; Bambu Studio dará sus propias cifras)
6. **Monta los imanes** siguiendo el método de polaridad del manual. Así es imposible equivocarse de polo.

## Cómo usarlo en clase (manual breve)

1. **Enseña primero el corazón cerrado**, con las piezas unidas, para orientar la anatomía: ápex, base, cavidades derechas e izquierdas.
2. **Abre el plano que quieras trabajar** quitando estas piezas:

   | Plano | Quitar | Se mira la cara de |
   |---|---|---|
   | Apical 4 cámaras | A5 + A6 + A7 | A1 y A4 |
   | Apical 2 cámaras | A4 + A5 + A6 | A7 y A3 |
   | Paraesternal eje largo | A3 + A4 + A5 | A6 y A2 |
   | PSAX grandes vasos | B2 a B5 | B1 (cara inferior) |
   | PSAX mitral | B3 a B5 | B2 (cara inferior) |
   | PSAX papilares | B4 y B5 | B3 (cara inferior) |
   | PSAX ápex | B5 | B4 (cara inferior) |

3. **Coloca la sonda (real o simulada) sobre el corazón cerrado**, en la posición y orientación del plano. Después abre el modelo y compara la cara de corte con la imagen ecográfica real. La hoja [`cortes_2D/00_hoja_cortes.png`](cortes_2D/00_hoja_cortes.png) muestra cada cara en la orientación del ecógrafo.
4. **Para practicar en grupo**, da a cada grupo un juego. Un alumno coloca la sonda y otro predice qué estructuras aparecerán antes de abrir.
5. **Cuidados:**
   - Tira siempre del cuerpo de la pieza.
   - En el modelo A, nunca tires de la aorta descendente: es un arco unido por una aleta fina.
   - Guarda las piezas unidas: los imanes las protegen.

## Limitaciones

- Es un **modelo docente**, idealizado a partir de la anatomía media de un corazón sano. No representa variantes ni patología.
- Es **macizo**: las válvulas se ven en las caras de corte, no como estructuras huecas en 3D.
- El tronco pulmonar y la aorta descendente se han añadido y están idealizados. La aorta descendente del modelo A es un arco para que salga redonda en los tres planos apicales.
- Los velos valvulares miden 2,3 mm, más que los reales, para que se impriman y se vean. Las cuerdas tendinosas son esquemáticas.
- Las cifras de tiempo y material se han calculado con PrusaSlicer y un perfil genérico. En la impresión real pueden variar.

## Créditos

- **Anatomía de partida:** malla media de corazón sano de Rodero C. et al. *Linking statistical shape models and simulated function in the healthy adult human heart.* PLoS Comput Biol. 2021. Datos en Zenodo, [doi:10.5281/zenodo.4593739](https://doi.org/10.5281/zenodo.4593739), licencia CC BY 4.0.
  - Se ha modificado: paredes engrosadas, y válvulas, papilares, cuerdas, tronco pulmonar y aorta descendente añadidos.

## Uso de inteligencia artificial

Esta declaración sigue las *Bones pràctiques en l'ús de la IA generativa* de la Universitat de Barcelona (2026) y la lista CANGARU.

- **Qué herramienta:** un asistente de IA generativa (Claude, de Anthropic).
- **Para qué se ha usado:**
  - el modelado geométrico y los scripts que generan las piezas, los sellos y las placas
  - la redacción de esta documentación
- **Cómo se ha usado:** siempre a partir de las especificaciones, las imágenes de referencia y las revisiones de los autores.
- **Responsabilidad:** los autores han revisado los cortes anatómicos y ecográficos y el contenido, y asumen toda la responsabilidad sobre ellos.
- **Autoría:** la IA no figura como autora.

---

© 2026 Jaime Barreiro López, Silvia Ramos Valenzuela y Miguel Zaragoza Vidal · LabSim-IDEALS. Licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
