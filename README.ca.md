# Cor eco LabSim-IDEALS

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24584810.svg)](https://doi.org/10.5281/zenodo.24584810)

**Model 3D de cor, desmuntable i a escala 1:1, per ensenyar els plans de l'ecocardiografia.** S'imprimeix en blanc i negre i les peces s'uneixen amb imants.

[Castellano](README.md) · [English](README.en.md) · Versió actual: **v4.4** (27/11/2026)

![Talls del model](cortes_2D/00_hoja_cortes.png)

## Què és

El model reprodueix un cor adult sa a mida real. En separar-ne les peces apareixen les cares de tall dels plans ecogràfics habituals. La paret, les vàlvules, els músculs papil·lars i les cordes són blancs; la sang és negra. Així la cara de tall s'assembla a la imatge de l'ecògraf.

Són dos models que s'imprimeixen per separat:

| Model | Peces | Plans que ensenya |
|---|---|---|
| **A** | 7 falques (A1–A7) | Apical 4 cambres, apical 2 cambres i paraesternal eix llarg |
| **B** | 5 rodanxes (B1–B5) | Paraesternal eix curt: grans vasos, mitral, papil·lars i àpex |

L'ha dissenyat el **LabSim (Laboratori de Simulació Clínica)** a través d'**IDEALS**, la seva àrea d'innovació, recerca i desenvolupament. S'utilitza en la docència d'ecografia clínica i es difon des del web del [Màster Enfermo Crítico y Emergencias](https://masterenfermocritico.ub.edu/). Allà també hi ha els vídeos d'ús.

## Autors

- **Jaime Barreiro López**: disseny i coordinació del projecte
- **Silvia Ramos Valenzuela**: revisió anatòmica i ecogràfica, i millora del disseny
- **Miguel Zaragoza Vidal**: impressió, proves de fabricació i muntatge

LabSim-IDEALS

## Com citar-lo

> Barreiro López J, Ramos Valenzuela S, Zaragoza Vidal M. *Corazón eco LabSim-IDEALS: modelo 3D desmontable para la enseñanza de planos ecocardiográficos* (v4.4) [model 3D]. LabSim-IDEALS; 2026. doi:10.5281/zenodo.24584810

GitHub mostra el botó **«Cite this repository»** amb aquesta cita en APA i BibTeX, perquè la informació és a [`CITATION.cff`](CITATION.cff). El DOI [10.5281/zenodo.24584810](https://doi.org/10.5281/zenodo.24584810) apunta sempre a l'última versió; la v4.4 té el seu propi DOI, [10.5281/zenodo.24584811](https://doi.org/10.5281/zenodo.24584811). Repositori: https://github.com/Joimerus/corazon-3d-ecocardio-labsim-ideals

## Llicència

El model, els fitxers i la documentació tenen llicència **[Creative Commons Reconeixement-NoComercial-CompartirIgual 4.0 Internacional (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca)**. Això vol dir:

- **Pots** imprimir-lo, fer-lo servir a classe, compartir-lo i modificar-lo.
- **Ens has de citar** com s'indica a dalt, enllaçar la llicència i indicar si hi has fet canvis.
- **No pots** vendre'l ni vendre'l imprès ni fer-lo servir amb finalitats comercials.
- **Si el modifiques i el comparteixes**, ha de ser amb aquesta mateixa llicència.

El text legal complet és a [`LICENSE`](LICENSE).

### Marques i segell

Els logotips de **LabSim** i d'**IDEALS** són marques dels seus titulars i **no formen part de la llicència**. Les peces **A5 i B5 de la versió oficial** porten un segell imprès en negre: els dos logotips, un codi QR que porta a aquest repositori i, a B5, el text «CC BY-NC-SA 4.0». Qui imprimeixi els fitxers oficials tal com són pot conservar el segell.

Qui publiqui una **versió modificada** ha de citar els autors igualment. A més, no la pot presentar com a versió oficial de LabSim-IDEALS ni fer servir els logotips per donar-ho a entendre.


![Segell d'A5 i B5, vist des de fora](docs/img/sellos_A5_B5.png)

## Què hi ha en aquest repositori

| Carpeta | Contingut |
|---|---|
| [`stl/`](stl) | 24 STL, ja orientats per imprimir: cada peça en blanc i, si porta dibuix, en negre |
| [`3mf/`](3mf) | 4 plaques preparades (format PrusaSlicer) amb els colors assignats, més un esquema de col·locació |
| [`cortes_2D/`](cortes_2D) | Com s'ha de veure cada cara de tall, en l'orientació de l'ecògraf |
| [`visor/`](visor) | Visor 3D en un sol fitxer HTML. S'obre amb doble clic, sense connexió |
| [`imanes/`](imanes) | Peça de prova per ajustar els allotjaments dels imants |
| [`docs/`](docs) | Manual d'impressió i muntatge (en castellà), resum en PDF i imatges del segell |
| [`scripts/`](scripts) | Codi amb què s'han generat el model, els segells i les plaques |
| [`marca/`](marca) | Logotips (no llicenciats; vegeu «Marques i segell») |

## Com imprimir-lo (resum)

El manual complet és a [`docs/MANUAL_impresion_y_montaje.md`](docs/MANUAL_impresion_y_montaje.md), en castellà.

1. **Material:**
   - PLA mat blanc i negre, amb una impressora de dos colors (per exemple, Bambu Lab amb AMS).
   - 46 imants de neodimi de 6 × 3 mm per joc.
2. **Imprimeix primer la prova d'imants** (`imanes/PRUEBA_imanes_6x3.stl`). Comprova que l'imant entra bé a l'allotjament de 6,3 mm.
3. **Ajustos:**
   - broquet de 0,4 mm i capa de 0,2 mm
   - 3 perímetres i farciment giroide del 12 %
   - suports en arbre, només de material blanc
   - no giris ni capgiris les peces: ja vénen amb la cara de tall recolzada al llit
4. **Carrega les plaques:**
   - o bé obre els 4 fitxers de `3mf/`
   - o bé, a Bambu Studio, carrega junts els dos STL de cada peça (`_blanco` i `_negro`) com un sol objecte i assigna el filament negre a la part `_negro`
5. **Cost aproximat d'un joc complet:**
   - 4 plaques
   - uns 540 g de blanc i 67 g de negre
   - unes 26 h d'impressió (estimació amb PrusaSlicer; Bambu Studio donarà les seves pròpies xifres)
6. **Munta els imants** seguint el mètode de polaritat del manual. Així és impossible equivocar-se de pol.

## Com fer-lo servir a classe (manual breu)

1. **Ensenya primer el cor tancat**, amb les peces unides, per orientar l'anatomia: àpex, base, cavitats dretes i esquerres.
2. **Obre el pla que vulguis treballar** traient aquestes peces:

   | Pla | Treure | Es mira la cara de |
   |---|---|---|
   | Apical 4 cambres | A5 + A6 + A7 | A1 i A4 |
   | Apical 2 cambres | A4 + A5 + A6 | A7 i A3 |
   | Paraesternal eix llarg | A3 + A4 + A5 | A6 i A2 |
   | PSAX grans vasos | B2 a B5 | B1 (cara inferior) |
   | PSAX mitral | B3 a B5 | B2 (cara inferior) |
   | PSAX papil·lars | B4 i B5 | B3 (cara inferior) |
   | PSAX àpex | B5 | B4 (cara inferior) |

3. **Col·loca la sonda (real o simulada) sobre el cor tancat**, en la posició i l'orientació del pla. Després obre el model i compara la cara de tall amb la imatge ecogràfica real. El full [`cortes_2D/00_hoja_cortes.png`](cortes_2D/00_hoja_cortes.png) mostra cada cara en l'orientació de l'ecògraf.
4. **Per practicar en grup**, dona un joc a cada grup. Un alumne col·loca la sonda i un altre prediu quines estructures sortiran abans d'obrir.
5. **Cures:**
   - Estira sempre del cos de la peça.
   - Al model A, no estiris mai de l'aorta descendent: és un arc unit per una aleta fina.
   - Desa les peces unides: els imants les protegeixen.

## Limitacions

- És un **model docent**, idealitzat a partir de l'anatomia mitjana d'un cor sa. No representa variants ni patologia.
- És **massís**: les vàlvules es veuen a les cares de tall, no com a estructures buides en 3D.
- El tronc pulmonar i l'aorta descendent s'han afegit i estan idealitzats. L'aorta descendent del model A és un arc perquè surti rodona als tres plans apicals.
- Els vels valvulars fan 2,3 mm, més que els reals, perquè s'imprimeixin i es vegin. Les cordes tendinoses són esquemàtiques.
- Les xifres de temps i material s'han calculat amb PrusaSlicer i un perfil genèric. En la impressió real poden variar.

## Crèdits

- **Anatomia de partida:** malla mitjana de cor sa de Rodero C. et al. *Linking statistical shape models and simulated function in the healthy adult human heart.* PLoS Comput Biol. 2021. Dades a Zenodo, [doi:10.5281/zenodo.4593739](https://doi.org/10.5281/zenodo.4593739), llicència CC BY 4.0.
  - S'ha modificat: parets engruixides, i vàlvules, papil·lars, cordes, tronc pulmonar i aorta descendent afegits.

## Ús d'intel·ligència artificial

Aquesta declaració segueix les *Bones pràctiques en l'ús de la IA generativa* de la Universitat de Barcelona (2026) i la llista CANGARU.

- **Quina eina:** un assistent d'IA generativa (Claude, d'Anthropic).
- **Per a què s'ha fet servir:**
  - el modelatge geomètric i els scripts que generen les peces, els segells i les plaques
  - la redacció d'aquesta documentació
- **Com s'ha fet servir:** sempre a partir de les especificacions, les imatges de referència i les revisions dels autors.
- **Responsabilitat:** els autors han revisat els talls anatòmics i ecogràfics i el contingut, i n'assumeixen tota la responsabilitat.
- **Autoria:** la IA no hi figura com a autora.

---

© 2026 Jaime Barreiro López, Silvia Ramos Valenzuela i Miguel Zaragoza Vidal · LabSim-IDEALS. Llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
