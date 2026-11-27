# Historial de versiones

## v4.4 (27/11/2026)

- **Sello oficial LabSim-IDEALS** en la cara de cama de A5 y B5, incrustado en negro y enrasado (0,8 mm): código QR al repositorio (24 mm, 29 × 29 módulos de 0,83 mm, corrección de errores L) y logotipos de IDEALS y LabSim; en B5, además, «CC BY-NC-SA 4.0». Generado con `scripts/11_sellos.py`; comprobado que el QR se lee cortando el STL final y mirándolo desde fuera.
- A5 y B5 pasan a tener parte negra (`A5_negro.stl`, `B5_negro.stl`). La anatomía no cambia: el resto de piezas son idénticas a v4.3.
- Placas 3MF rehechas desde los STL (`scripts/12_placas_desde_stl.py`), con las mismas posiciones.
- Licencia cambiada de CC BY 4.0 a **CC BY-NC-SA 4.0**; autoría: Barreiro López, Ramos Valenzuela y Zaragoza Vidal · LabSim-IDEALS.

## Novedades de v4.3 (16/11/2026)

- **PSAX mitral como en el esquema de libro:** boca de pez en forma de lente, más cerrada y centrada en el VI. El velo anterior forma el arco superior (más curvo) y el posterior el inferior; se unen en punta en las dos comisuras. Mide unos 34 × 15 mm, con un orificio de 11 mm en el centro, y deja 4,7 mm de separación con la pared.
- Construcción: en el modelo B cada velo baja del anillo hasta esa lente, y el último tramo cae perpendicular al corte, así que los velos se ven como líneas finas (2,3 mm).
- Solo cambia la pieza B2; el modelo A no se toca.

## Novedades de v4.2 (15/11/2026, sustituidas por v4.3)

- **PSAX mitral rehecho:** en el modelo B la mitral está en diástole plena, con velos largos (anterior 25 mm, posterior 17,5 mm) que se abren hacia las paredes del VI. El corte la pilla a media altura de los velos, no en la punta: sale la «boca de pez» ancha que ocupa casi todo el VI, con el velo anterior arriba, el posterior abajo y las comisuras a las 3 y las 9. Ya no parece una estenosis.
- El plano del corte no se ha movido; uno paralelo al anillo habría dejado sin ver más de un tercio del VD. La separación mínima entre velo y pared es de 1,25 mm.
- Solo cambian las piezas B2 y B3; el modelo A no se toca.

## Novedades de v4.1 (15/11/2026)

- **Músculos papilares rehechos:** ahora son conos anatómicos, con la base ancha fundida en la pared (unión suave), el cuerpo afilado y una punta libre de la que salen las cuerdas. En el eje corto de papilares aparecen pegados a la pared a las 4 y las 8; ya no salen como monedas sueltas. También se han rehecho el papilar del eje largo y el anterior del VD, y la banda moderadora va ahora del septo a la base del papilar anterior.
- **Aorta descendente visible en apical 4C y 2C** además del eje largo. En el modelo A es un arco detrás de la AI que cruza en perpendicular los tres planos apicales: sale redonda en los tres y unida al corazón por una aleta de tejido de 6 mm.
- Corte de papilares bajado a 36 mm del ápex, para que se vea el cuerpo del papilar unido a la pared, y corte del ápex a 15 mm, para que salga limpio, sin las bases de los papilares.
- Ningún imán dentro de la aorta descendente.

## Qué cambia respecto a v2.1 y v3

- Malla base: corazón medio sano de Rodero 2021 (CC BY 4.0), no la del NIH.
- **PSAX de grandes vasos con corte propio**, perpendicular a la raíz aórtica (9° de corrección hacia la tricúspide): Mercedes redonda, tricúspide con dos velos a la izquierda, pulmonar y tronco pulmonar a la derecha, AI y aorta descendente debajo.
- **Válvulas con forma anatómica**: mitral y tricúspide abiertas en embudo, con velos curvos de 2,3 mm y borde engrosado; aórtica y pulmonar cerradas, con tres cúspides en bolsillo y zona de coaptación.
- Ejes largos: cuerdas desde los velos hasta los papilares, sigmoideas aórticas en «>» en el eje largo, banda moderadora y papilar del VD en el 4 cámaras.
- Imanes siempre sobre la sangre, a 1,8 mm o más de cualquier estructura (5 mm en la mayoría de las caras), y fuera del VI en los cortes mitral y papilar.

## Comprobado (v4.3)

- Los 22 STL son estancos y cada pieza blanca es un único cuerpo.
- Las 4 placas se laminan en PrusaSlicer 2.7.2 sin errores ni colisiones.
- Las caras de `01_cortes_2D/` están dibujadas cortando las mallas finales, no el modelo intermedio.
- El visor se ha abierto en Chrome sin errores.

## Limitaciones conocidas (v4.3)

1. **Sin validar en Bambu Studio** ni impreso: tiempos y gramos son de PrusaSlicer con un perfil genérico.
2. El modelo es **macizo**: las válvulas se ven en las caras de corte, no como piezas huecas en 3D.
3. El VD es grande respecto al VI en los ejes cortos; es la anatomía de la malla media (VD 150 ml, VI 127 ml en telediástole).
4. El corte mitral está inclinado 24° respecto al eje del VI para no cruzarse con el de grandes vasos: el VI sale un 9 % ovalado y falta una esquina pequeña del VD (≈ 3 % de la cara).
5. La malla original casi no trae arteria pulmonar: el tronco pulmonar está añadido, y la válvula pulmonar se ha separado 5 mm de la aorta. La aorta descendente también es añadida. En el modelo A es un arco detrás de la AI, idealizado: la real baja recta y vertical, pero así sale redonda en los tres planos apicales. Mirado en 3D, el arco no reproduce su trayecto real.
6. Las cuerdas tendinosas solo existen en los planos del modelo A; son esquemáticas.
7. Los velos tienen 2,3 mm de grosor (los reales, 1–2 mm) para que se impriman y se vean.
