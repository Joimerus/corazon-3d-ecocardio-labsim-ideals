# LabSim-IDEALS echo heart

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24584810.svg)](https://doi.org/10.5281/zenodo.24584810)

**A 1:1 scale 3D heart model that comes apart along the standard echocardiography views, for teaching.** It is printed in white and black, and its pieces are joined with magnets.

[Castellano](README.md) · [Català](README.ca.md) · Current version: **v4.4** (27 Nov 2026)

![Model cut faces](cortes_2D/00_hoja_cortes.png)

## What it is

The model reproduces a healthy adult heart at real size. When you separate its pieces, you see the cut faces of the usual echocardiographic views. The wall, valves, papillary muscles and chordae are white; the blood is black. That way the cut face looks like the image on the ultrasound screen.

There are two models, printed separately:

| Model | Pieces | Views |
|---|---|---|
| **A** | 7 wedges (A1–A7) | Apical 4-chamber, apical 2-chamber and parasternal long axis |
| **B** | 5 slices (B1–B5) | Parasternal short axis: great vessels, mitral, papillary muscles and apex |

It was designed by **LabSim (Laboratori de Simulació Clínica)** through **IDEALS**, its innovation, research and development area. It is used to teach clinical ultrasound and is shared from the website of the [Màster Enfermo Crítico y Emergencias](https://masterenfermocritico.ub.edu/), where you will also find videos on how to use it.

## Authors

- **Jaime Barreiro López**: design and project coordination
- **Silvia Ramos Valenzuela**: anatomical and echocardiographic review, and design improvements
- **Miguel Zaragoza Vidal**: printing, manufacturing tests and assembly

LabSim-IDEALS

## How to cite

> Barreiro López J, Ramos Valenzuela S, Zaragoza Vidal M. *Corazón eco LabSim-IDEALS: modelo 3D desmontable para la enseñanza de planos ecocardiográficos* (v4.4) [3D model]. LabSim-IDEALS; 2026. doi:10.5281/zenodo.24584810

GitHub shows a **"Cite this repository"** button with this citation in APA and BibTeX, because the details are in [`CITATION.cff`](CITATION.cff). The DOI [10.5281/zenodo.24584810](https://doi.org/10.5281/zenodo.24584810) always points to the latest version; v4.4 has its own DOI, [10.5281/zenodo.24584811](https://doi.org/10.5281/zenodo.24584811). Repository: https://github.com/Joimerus/corazon-3d-ecocardio-labsim-ideals

## License

The model, files and documentation are licensed under **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/)**. This means:

- **You may** print it, use it in class, share it and modify it.
- **You must credit us** as shown above, link to the license and say whether you made changes.
- **You may not** sell it, sell printed copies or use it for commercial purposes.
- **If you modify it and share it**, you must use this same license.

The full legal text is in [`LICENSE`](LICENSE).

### Trademarks and seal

The **LabSim** and **IDEALS** logos are trademarks of their owners and **are not covered by the license**. Pieces **A5 and B5 of the official version** carry a seal printed in black: both logos, a QR code that links to this repository and, on B5, the text "CC BY-NC-SA 4.0". Anyone printing the official files unchanged may keep the seal.

Anyone who publishes a **modified version** must still credit the authors. They also may not present it as an official LabSim-IDEALS version or use the logos to suggest it is one.


![Seal on A5 and B5, seen from outside](docs/img/sellos_A5_B5.png)

## What is in this repository

| Folder | Contents |
|---|---|
| [`stl/`](stl) | 24 STL files, already oriented for printing: each piece in white and, where it has a drawing, in black |
| [`3mf/`](3mf) | 4 ready-made plates (PrusaSlicer format) with colours assigned, plus a layout image |
| [`cortes_2D/`](cortes_2D) | What each cut face should look like, in ultrasound orientation |
| [`visor/`](visor) | 3D viewer in a single HTML file. Open it with a double click; it works offline |
| [`imanes/`](imanes) | Test piece for checking the magnet pockets |
| [`docs/`](docs) | Printing and assembly manual (in Spanish), PDF summary and images of the seal |
| [`scripts/`](scripts) | Code used to generate the model, the seals and the plates |
| [`marca/`](marca) | Logos (not licensed; see "Trademarks and seal") |

## How to print it (summary)

The full manual is in [`docs/MANUAL_impresion_y_montaje.md`](docs/MANUAL_impresion_y_montaje.md), in Spanish.

1. **Materials:**
   - Matte white and black PLA, on a two-colour printer (for example, a Bambu Lab with AMS).
   - 46 neodymium magnets, 6 × 3 mm, per set.
2. **Print the magnet test first** (`imanes/PRUEBA_imanes_6x3.stl`). Check that the magnet fits the 6.3 mm pocket.
3. **Settings:**
   - 0.4 mm nozzle and 0.2 mm layers
   - 3 perimeters and 12 % gyroid infill
   - tree supports, in white only
   - do not rotate or flip the pieces: they already sit with their cut face on the bed
4. **Load the plates:**
   - either open the 4 files in `3mf/`
   - or, in Bambu Studio, load the two STL files of each piece (`_blanco` and `_negro`) together as one object and assign the black filament to the `_negro` part
5. **Approximate cost of a full set:**
   - 4 plates
   - about 540 g of white and 67 g of black
   - about 26 h of printing (PrusaSlicer estimate; Bambu Studio will give its own figures)
6. **Fit the magnets** using the polarity method in the manual. That way you cannot get a pole wrong.

## How to use it in class (short guide)

1. **Start with the closed heart**, pieces joined, to orient the anatomy: apex, base, right and left chambers.
2. **Open the view you want to work on** by removing these pieces:

   | View | Remove | Look at the face of |
   |---|---|---|
   | Apical 4-chamber | A5 + A6 + A7 | A1 and A4 |
   | Apical 2-chamber | A4 + A5 + A6 | A7 and A3 |
   | Parasternal long axis | A3 + A4 + A5 | A6 and A2 |
   | PSAX great vessels | B2 to B5 | B1 (lower face) |
   | PSAX mitral | B3 to B5 | B2 (lower face) |
   | PSAX papillary | B4 and B5 | B3 (lower face) |
   | PSAX apex | B5 | B4 (lower face) |

3. **Place the probe (real or mock) on the closed heart**, in the position and orientation of the view. Then open the model and compare the cut face with the real ultrasound image. The sheet [`cortes_2D/00_hoja_cortes.png`](cortes_2D/00_hoja_cortes.png) shows each face in ultrasound orientation.
4. **For group practice**, give each group a set. One student places the probe and another predicts which structures will appear before opening it.
5. **Care:**
   - Always pull on the body of the piece.
   - On model A, never pull on the descending aorta: it is an arch joined by a thin fin.
   - Store the pieces joined together: the magnets protect them.

## Limitations

- It is a **teaching model**, idealised from the average anatomy of a healthy heart. It does not show anatomical variants or disease.
- It is **solid**: you see the valves on the cut faces, not as hollow structures in 3D.
- The pulmonary trunk and descending aorta were added and are idealised. On model A the descending aorta is an arch, so that it appears round in all three apical views.
- The valve leaflets are 2.3 mm thick, thicker than real ones, so that they print and are visible. The chordae tendineae are schematic.
- The time and material figures were calculated with PrusaSlicer and a generic profile. Real prints may differ.

## Credits

- **Source anatomy:** mean healthy heart mesh from Rodero C. et al. *Linking statistical shape models and simulated function in the healthy adult human heart.* PLoS Comput Biol. 2021. Data on Zenodo, [doi:10.5281/zenodo.4593739](https://doi.org/10.5281/zenodo.4593739), CC BY 4.0 license.
  - Modified: walls thickened, and valves, papillary muscles, chordae, pulmonary trunk and descending aorta added.

## Use of artificial intelligence

This statement follows the University of Barcelona's *Good practice in the use of generative AI* (2026) and the CANGARU checklist.

- **Tool:** a generative AI assistant (Claude, by Anthropic).
- **What it was used for:**
  - the geometric modelling and the scripts that generate the pieces, seals and plates
  - drafting this documentation
- **How it was used:** always working from the authors' specifications, reference images and reviews.
- **Responsibility:** the authors reviewed the anatomical and echocardiographic sections and the content, and take full responsibility for them.
- **Authorship:** the AI is not listed as an author.

---

© 2026 Jaime Barreiro López, Silvia Ramos Valenzuela and Miguel Zaragoza Vidal · LabSim-IDEALS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
