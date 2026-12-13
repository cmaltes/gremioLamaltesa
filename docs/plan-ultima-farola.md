# Plan de «La Última Farola»

Segunda aventura, continuación de «La Feria del Misterio» (PR 23). Fases pensadas para hacer `/clear` entre ellas; cada una termina con `npm run build`, revisión y commit. Guion: `src/content/aventuras/la-ultima-farola/aventura.md`. Se mantiene en `estado: borrador` y no se fusiona hasta la fase 7.

## Fase 0 · Reglas y texto — hecha
- Herrería: mejoras y trastos útiles en lugar de armas peores que las de las fichas.
- Poción: 5 vidas, como en las fichas (10 PO).
- Botín de la primera aventura explicado.
- Puntos débiles con tirada (DC 12) y segunda oportunidad en combate; las tiendas ya no los destripan.
- Errata del cofre: el diario solo daba tres de las cuatro puntas.
- Recorte opcional del barco (C1, C3, C4).

## Decisiones (Fernando, 12-dic-2026)
- Juego de memoria con velas en lugar de los retos de clase; acertijos sombra, fuego y espejo.
- Edades 7-10 y tres sesiones: velas; pueblo y barco; playa y decisión.
- El barco usa el mapa del kit de inicio (lo tiene).
- Imágenes y música generadas aquí.

## Fases 1 a 6 — hechas el 12-dic-2026
| Qué | Herramienta |
|---|---|
| Personajes y escenas (SD1.5 local) | `tools/ia_ultima_farola.py`, `tools/procesar_farola.py` (originales en `_originales/farola/`) |
| Mapa de la playa (dibujado por código, A4/A3) | `tools/mapa_playa.py` |
| Tokens y muñecos | `tools/tokens.py la-ultima-farola`, `tools/munecos.py la-ultima-farola` |
| Carta, pistas, precios, mapa del capitán, cartas de objeto, velas | `tools/material_farola.py` |
| Seis pistas de música de 5 min | `tools/musica_farola.py` |
| PDF de guion, pantalla y seguimiento | `scripts/generar-pdfs.sh` (regenera también los de La Feria y las fichas: descartarlos si no han cambiado) |

## Fase 7 · Publicar (pendiente)
- Leer el guion entero y probar los puzles.
- Probar la música y las pestañas en un móvil real.
- Imprimir una hoja de cada y medir la escala con regla.
- Con una foto del mapa del barco (`_originales/referencia/barco.jpg`), ajustar la estética de la playa.
- `estado: publicada` y fusionar el PR 23.
