# Plan de «La Última Farola»

Segunda aventura, continuación de «La Feria del Misterio» (PR 23). Fases pensadas para hacer `/clear` entre ellas; cada una termina con `npm run build`, revisión y commit. Guion: `src/content/aventuras/la-ultima-farola/aventura.md`. Se mantiene en `estado: borrador` y no se fusiona hasta la fase 7.

## Fase 0 · Reglas y texto — hecha
- Herrería: mejoras y trastos útiles en lugar de armas peores que las de las fichas.
- Poción: 5 vidas, como en las fichas (10 PO).
- Botín de la primera aventura explicado.
- Puntos débiles con tirada (DC 12) y segunda oportunidad en combate; las tiendas ya no los destripan.
- Errata del cofre: el diario solo daba tres de las cuatro puntas.
- Recorte opcional del barco (C1, C3, C4).

## Fase 1 · Acertijos, puzles y duración (necesita decisiones)
- Elegir los acertijos de Velina y si hay una prueba con objetos.
- Revisar el mapa en clave (longitud de los mensajes) y el puzle de las líneas en la playa.
- Decidir 2 o 3 sesiones; si son 3, mover el corte y ajustar `duracion`, pantalla y seguimiento.
- Actualizar el guion y probar los puzles con un niño si se puede.

## Fase 2 · Personajes e imágenes
- Retratos y cuerpo entero: Velina, Graznilda (y hermanas), Pinzarrota, candelillas, Cirio Mayor, marinero de niebla.
- Gente del pueblo: Marela, Ortiga, Bruno, Lino, Tomás.
- Portada 16:9 e ilustraciones de escena (colina, puerto, naufragio, playa).
- Con `tools/ia_personaje.py` o Gemini (ver `docs/prompts-imagenes.md`); campo `imagen` en `pnj`.

## Fase 3 · Mapas
- Colina: se reutiliza «feria maldita».
- Playa (ancla, roca-tortuga, palmera): mapa propio, también para resolver el puzle.
- Barco: mapa propio o el del kit (decisión).
- Pueblo: solo ilustración, salvo que se quiera mapa.
- Rejilla de 25 mm, mosaico A4/A3; añadir los mapas a `MAPAS` en `tools/mapas_pdf.py`.

## Fase 4 · Miniaturas
- Tokens y muñecos de enemigos y PNJ (`tools/tokens.py`, `tools/munecos.py` con el slug; comprobar qué personajes leen).

## Fase 5 · Material imprimible
`tools/material_fisico.py` está escrito para la primera aventura: separar lo común antes de añadir lo nuevo.
- Carta de la Dama con sello de velo.
- Tarjetas de pistas (pista y secreto por separado, para no repartir lo no ganado).
- Lista de precios de las tres tiendas.
- Mapa del capitán: dibujo, poema, rosa de los cuatro soles, mensajes y tabla de letras.
- Cartas de objeto: Vela-guía, Ojo de Polilla, Brújula, Diario, tapones, red, palanca, gancho, cucharón, pescado seco y paquete del velo.

## Fase 6 · Música
- Escenas: colina de noche, puerto, barco que cruje, playa; y combate.
- `tools/musica_ambiente.py` (parametrizar la carpeta de salida); campo `escena` en `musica`.
- Opcional: canción de Graznilda (fatal) o de Fliflas.

## Fase 7 · Publicar
- Revisar pantalla del master y seguimiento; generar PDF (`scripts/generar-pdfs.sh`).
- Rellenar `mapas`, `ilustraciones`, `musica`, `miniaturas` y `descargas`.
- Probar en móvil (360-390 px) y a escala real los imprimibles.
- `estado: publicada` y fusionar el PR.
