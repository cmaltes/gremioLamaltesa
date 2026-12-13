"""Material imprimible de «La Última Farola». Reutiliza el estilo y las funciones de material_fisico.py.
Uso: tools/.venv/bin/python tools/material_farola.py   (necesita google-chrome y los retratos ya creados)
Salida: public/aventuras/la-ultima-farola/material/*.pdf + miniaturas *-min.jpg"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import material_fisico as mf

BASE = mf.RAIZ / "public/aventuras/la-ultima-farola"
mf.SAL = BASE / "material"; mf.SAL.mkdir(parents=True, exist_ok=True)
e = mf.e
url = lambda r: f"file://{BASE / r}"
SLUG = "la-ultima-farola"
CARTA_DAMA = [
    "A los héroes que no son Silas:",
    "Habéis demostrado tener ingenio, memoria y corazón. Tengo un recado para vosotros.",
    "Hace muchos años, un barco llamado <b>la Rosa de los Vientos</b> naufragó en la costa. Su capitán, Brisa, guardaba un cofre que me pertenece. Dentro hay oro, y el oro será vuestro: es vuestra paga. Solo quiero una cosa que encontraréis envuelta en un velo. No la destapéis. Traédmela a esta farola.",
    "Bajad por el río hasta el mar, a <b>Puerto Salitre</b>, el pueblo de los pescadores. Allí encontraréis lo que os haga falta para el viaje. Preguntad por la Rosa de los Vientos: la gente del mar lo recuerda todo.",
]


def carta_dama():
    css = (".sobre{position:absolute;left:25mm;top:16mm;width:160mm;height:78mm;border:.25mm dashed #aaa;background:#e9d8b0;display:flex;flex-direction:column;align-items:center;justify-content:center}"
           ".sobre .para{font-size:15pt;font-style:italic;color:#4a2c1a;margin-bottom:5mm}"
           ".sello{width:24mm;height:24mm;border-radius:50%;background:radial-gradient(#f3d77a,#b8891c);border:1mm solid #8a6410;display:flex;align-items:center;justify-content:center;font-size:14mm;color:#7a5410}"
           ".hoja{position:absolute;left:25mm;top:102mm;width:160mm;height:180mm;border:.25mm dashed #aaa;background:#fbf3de;padding:11mm 14mm;display:flex;flex-direction:column}"
           ".hoja p{font-size:13.5pt;line-height:1.45;font-style:italic;margin-bottom:4mm}"
           ".hoja .f{margin-top:auto;text-align:right;font-size:15pt;font-weight:700;color:#4a2c6e;font-style:italic}"
           ".hoja .velos{text-align:center;letter-spacing:.4em;color:#b8891c;margin-bottom:6mm}")
    cuerpo = (f"<style>{css}</style><div class=sobre><div class=para>A los héroes que no son Silas</div><div class=sello>✦</div></div>"
              "<div class=hoja><div class=velos>✦ ✦ ✦</div>" + "".join(f"<p>{p}</p>" for p in CARTA_DAMA) + "<div class=f>La Dama de los Mil Velos</div></div>")
    return [mf.pagina(cuerpo, "Carta de la Dama (aparece en la cera al final de la sesión 1) · recorta, dobla y mete en el sobre")]


# ---------- tarjetas de pistas ----------
PERSONAS = [
    ("marela", "Tía Marela", "pescadora", "El barco está en las Rocas Negras y la Playa del Ancla Rota, justo al lado. Se llega andando con la marea baja: mañana al amanecer.",
     "El capitán Brisa remó hasta la playa con un cofre, cavó como un loco y volvió al barco a por sus papeles."),
    ("ortiga", "Doña Ortiga", "boticaria", "En el barco viven arpías: mitad mujer, mitad pájaro. Su canto es mágico.",
     "Las arpías no son malas del todo. Una le cambió un frasquito por un botón dorado, muy educada."),
    ("bruno", "Bruno Yunque", "herrero", "En la playa duerme un cangrejo gigante, Pinzarrota, grande como un carro y duro como un yunque.",
     "Es un glotón: le chifla el pescado seco. Con un buen paquete se olvida hasta de pellizcar."),
    ("lino", "Lino", "grumete", "La arpía jefa sacó del camarote un tubo de metal brillante y lo tiene en su nido, en lo alto del mástil.",
     "Las arpías no salen cuando llueve. Ni cuando alguien canta mejor que ellas."),
    ("tomas", "El viejo Tomás", "farero", "El cofre del capitán no tiene cerradura: se abre con el sol. Y su mapa está en clave de números.",
     "Brisa guardaba en el cofre algo que no era suyo. Nunca lo destapó."),
]
DEBILES = [
    ("ortiga", "Las arpías", ["👂 Con tapones de cera su canto no hace nada.", "💧 Con las alas mojadas no pueden volar.", "✨ Son presumidas: les encanta que alaben su canto y todo lo que brilla."]),
    ("bruno", "El cangrejo gigante", ["🔄 La barriga es blanda: hay que darle la vuelta (la palanca ayuda).", "🔥 La luz fuerte le molesta en los ojos.", "↔️ Solo anda de lado: ponte delante o detrás."]),
]


def ficha(foto, tipo, titulo, cuerpo, clase="frente"):
    return (f"<div class='carta'><div class='marco {clase}'><div class=tipo>{e(tipo)}</div>"
            f"<img src='{url(f'personajes/{foto}-retrato.jpg')}' style='width:38mm;height:38mm;border-radius:50%;border:1mm solid #9a6f1d;margin:3mm 0'>"
            f"<div class=nombre>{e(titulo)}</div>{cuerpo}</div></div>")


def hojas4(cartas, nota):
    pags = []
    for i in range(0, len(cartas), 4):
        pags.append(mf.pagina(mf.rejilla(cartas[i:i + 4], 2, 90, 125), nota))
    return pags


def pistas():
    cartas = [ficha(f, f"Pista · {oficio}", n, f"<div class=desc>{e(p)}</div>") for f, n, oficio, p, _ in PERSONAS]
    cartas += [ficha(f, "Puntos débiles (solo si superan la tirada)", n, "".join(f"<div class=txt style='font-style:normal;margin-top:2.5mm;font-size:9.5pt'>{e(x)}</div>" for x in l), "dorso") for f, n, l in DEBILES]
    cartas += [ficha(f, "Secreto (solo si se lo ganan)", n, f"<div class=desc><i>«{e(s)}»</i></div>", "dorso") for f, n, _, _, s in PERSONAS]
    return hojas4(cartas, "Tarjetas de pistas · imprime al 100 % y recorta. Entrega cada una solo cuando se la ganen")


# ---------- precios ----------
TIENDAS = [("Ultramarinos Mareta", [("Raciones para un día", 1), ("Cuerda (15 m)", 1), ("3 antorchas", 1), ("Pala", 2), ("Pescado seco", 1), ("Red de pesca", 1)]),
           ("La botica de Doña Ortiga", [("Poción de curación (5 vidas)", 10), ("Tapones de cera", 1), ("Sales de despertar", 5), ("Pomada de algas (1d4 vidas)", 3)]),
           ("La herrería de Bruno Yunque", [("Afilar un arma (+1 daño)", 10), ("Reforzar armadura (+1 Defensa)", 15), ("Gancho con cuerda", 5), ("Palanca de hierro", 2), ("Cucharón bruñido", 3)])]


def precios():
    css = (".t{margin:0 18mm 7mm;border:1mm double #9a6f1d;border-radius:4mm;padding:4mm 7mm;background:#fbf3de}"
           ".t h2{font-size:16pt;color:#4a2c6e;margin-bottom:2mm}.t table{width:100%;border-collapse:collapse;font-size:13pt}"
           ".t td{padding:1.3mm 0;border-bottom:.2mm dashed #c9b27a}.t td+td{text-align:right;font-weight:700;white-space:nowrap}")
    cuerpo = f"<style>{css}</style><div style='padding-top:14mm'><div style='text-align:center;font-size:22pt;font-weight:700;color:#4a2c6e;margin-bottom:6mm'>Tiendas de Puerto Salitre</div>"
    for n, filas in TIENDAS:
        cuerpo += f"<div class=t><h2>{e(n)}</h2><table>" + "".join(f"<tr><td>{e(o)}</td><td>{p} PO</td></tr>" for o, p in filas) + "</table></div>"
    return [mf.pagina(cuerpo + "</div>")]


# ---------- mapa del capitán ----------
def sol(x, y, tipo):
    """Dibujo de cada punta de la rosa: amanecer, mediodía, atardecer, noche."""
    g = f"<g transform='translate({x},{y})'><circle r='15' fill='#fbf3de' stroke='#6b4a1c' stroke-width='.8'/>"
    mar = "<path d='M-11 4 q3 -3 5.5 0 t5.5 0 t5.5 0 t5.5 0' fill='none' stroke='#2f6f8f' stroke-width='1.2'/>"
    rayos = lambda r0, r1, n, a0, a1: "".join(
        f"<line x1='0' y1='0' x2='0' y2='0' transform='rotate({a0 + (a1 - a0) * i / (n - 1)})' />".replace("y1='0' x2='0' y2='0'", f"y1='-{r0}' x2='0' y2='-{r1}'") for i in range(n))
    if tipo == "amanecer":
        g += f"<g stroke='#c98a10' stroke-width='1.1' transform='translate(0,3)'>{rayos(8, 12, 5, -70, 70)}</g><path d='M-6 3 a6 6 0 0 1 12 0 z' fill='#ffc93c'/>{mar}"
    elif tipo == "mediodia":
        g += f"<g stroke='#c98a10' stroke-width='1.2'>{rayos(8, 12.5, 10, 0, 324)}</g><circle r='6' fill='#ffc93c'/>"
    elif tipo == "atardecer":
        g += f"<path d='M-8 4 a8 8 0 0 1 16 0 z' fill='#d9482b'/>{mar}<path d='M-9 8 q3 -3 5.5 0 t5.5 0 t5.5 0' fill='none' stroke='#2f6f8f' stroke-width='1.2'/>"
    else:
        g += "<circle r='14' fill='#27305c'/><path d='M0 -9 L2.4 -2.6 L9 -2.4 L3.8 1.8 L5.6 8.4 L0 4.6 L-5.6 8.4 L-3.8 1.8 L-9 -2.4 L-2.4 -2.6 Z' fill='#ffe08a'/>"
    return g + "</g>"


def rosa():
    s = "<svg viewBox='-60 -60 120 120' style='width:62mm;height:62mm'>"
    s += "<path d='M0 -34 L6 -6 L34 0 L6 6 L0 34 L-6 6 L-34 0 L-6 -6 Z' fill='#9a6f1d' stroke='#4a2c1a'/><circle r='4' fill='#fbf3de'/>"
    s += sol(0, -44, "noche") + sol(44, 0, "amanecer") + sol(0, 44, "mediodia") + sol(-44, 0, "atardecer")
    return s + "</svg>"


ABC = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
cifra = lambda frase: " &nbsp;/&nbsp; ".join("-".join(str(ABC.index(c) + 1) for c in pal) for pal in frase.split())


def mapa_capitan():
    css = (".m{position:absolute;left:10mm;top:10mm;width:190mm;height:277mm;background:#f1dfb4;border:1.5mm double #7a5410;border-radius:3mm;padding:6mm 9mm;text-align:center}"
           ".m h1{font-size:17pt;color:#5a3a10;margin-bottom:3mm}.m img{width:150mm;filter:sepia(.75) saturate(.8);border:.6mm solid #7a5410}"
           ".f{display:flex;align-items:center;gap:4mm;margin-top:3mm}.poema{flex:1;font-size:12.5pt;font-style:italic;line-height:1.55;text-align:left}"
           ".clave{font-size:17pt;font-weight:700;letter-spacing:.03em;margin-top:3mm;color:#3a2a1a}"
           ".abc{border-collapse:collapse;margin:3mm auto 0;font-size:9pt}.abc td{border:.25mm solid #7a5410;width:11.5mm;padding:.6mm}")
    filas = ""
    for ini in (0, 14):
        trozo = list(ABC[ini:ini + 14])
        filas += "<tr>" + "".join(f"<td><b>{c}</b></td>" for c in trozo) + "</tr><tr>" + "".join(f"<td>{ini + i + 1}</td>" for i in range(len(trozo))) + "</tr>"
    cuerpo = (f"<style>{css}</style><div class=m><h1>Mapa del capitán Brisa</h1><img src='{url('mapas/playa.jpg')}'>"
              "<div class=f><div class=poema>Ancla rota que muerde la arena,<br>nariz de tortuga que mira la luna llena:<br>camina del ancla a la tortuga sin parar,<br>"
              f"luego, desde la palmera, camina hacia el mar.<br>Allí donde se crucen, cava, y me vas a encontrar.</div>{rosa()}</div>"
              f"<div class=clave>{cifra('CUIDADO CANGREJO')}</div><div class=clave>{cifra('SIGUE AL SOL')}</div><table class=abc>{filas}</table></div>")
    return [mf.pagina(cuerpo)]


# ---------- cartas de objeto ----------
def obj(nombre, emoji, frente, dorso, tipo="Objeto", titulo="Cómo se usa", tirada="", libre="Es vuestro: dale la vuelta ya", precio=""):
    return dict(nombre=nombre, emoji=emoji, tipo=tipo, frente=frente, dorso_titulo=titulo, dorso=[("", dorso)], tirada=tirada, libre=libre, precio=precio)


OBJETOS = [
    obj("Vela-guía", "🕯️", "Una vela corta que arde sin consumirse.", "No se apaga con el agua ni con el viento e ilumina como una antorcha. Una vez por sesión su llama se inclina hacia lo que buscáis: ventaja en una tirada de orientación o de búsqueda.", "Regalo de Velina"),
    obj("Ojo de Polilla", "🦋", "Una canica de cristal gris con una polilla dorada dentro.", "Una vez por sesión, quien la mire ve en la oscuridad total durante una escena y tiene ventaja en una tirada para encontrar algo escondido.", "Regalo de Velina"),
    obj("Tapones de cera", "👂", "Dos bolitas de cera blanda.", "Con ellos puestos no oyes nada: ni ruidos, ni canciones, ni a tus amigos.", precio="1 PO"),
    obj("Red de pesca", "🕸️", "Una red con pesas de plomo.", "Como acción, lánzala: Destreza DC 11. El enemigo queda enredado hasta que gaste su turno en soltarse. Después se rompe.", precio="1 PO"),
    obj("Pescado seco", "🐟", "Un paquete que huele muchísimo.", "Se come… aunque quizá a alguien le guste más que a vosotros. Sirve una vez.", precio="1 PO"),
    obj("Palanca de hierro", "🔩", "Una barra de hierro con la punta doblada.", "Da ventaja en las tiradas de Fuerza para levantar, forzar o dar la vuelta a algo muy pesado.", precio="2 PO"),
    obj("Gancho con cuerda", "🪝", "Un gancho de tres puntas atado a una cuerda.", "Se lanza y se engancha arriba: trepas sin tirada.", precio="5 PO"),
    obj("Cucharón bruñido", "🥄", "No sirve para cocinar, pero brilla muchísimo.", "Brilla tanto que alguien muy presumido podría cambiarlo por algo valioso.", precio="3 PO"),
    obj("Diario del capitán", "📔", "Un cuaderno hinchado por el agua. Casi todo está borroso.", "«He enterrado el cofre en la playa, donde dice el mapa. El cofre no tiene llave: se abre recorriendo un día entero: donde nace el sol, donde está más alto, donde se va a dormir y, al final, donde brilla la primera estrella. Lo que lleva envuelto en el velo no es mío.»", titulo="La última página", tirada="Inteligencia (investigación) · DC 10"),
    obj("Brújula de la Rosa", "🧭", "Una brújula de bronce cuya aguja no se está quieta.", "No señala el norte, sino lo que más deseas ahora. Una vez por sesión, ventaja para orientarte o para encontrar algo.", "Tesoro del cofre"),
    obj("Paquete del velo", "🎁", "Algo envuelto en un velo dorado. La etiqueta dice: «Para la Dama. No lo destapéis».", "Notáis algo plano, frío y con mango. Destaparlo o no es decisión vuestra.", "Tesoro del cofre", "Si lo palpáis"),
    obj("Carta de la Dama", "✉️", "Una carta con un sello de cera en forma de velo.", "Recuperad el cofre del capitán Brisa. El oro es vuestro; lo que va envuelto en el velo, para la Dama. Puerto Salitre, río abajo.", "Misión", "El recado"),
]


# ---------- velas del juego de memoria ----------
def vela(nombre, color):
    return ("<div class='carta'><div class='marco' style='justify-content:center;background:#1f1840'>"
            "<svg viewBox='0 0 60 90' style='width:66mm;height:99mm'>"
            f"<ellipse cx='30' cy='19' rx='17' ry='21' fill='{color}' opacity='.3'/><path d='M30 2 C40 16 41 25 30 32 C19 25 20 16 30 2 Z' fill='{color}'/><path d='M30 15 C35 22 35 27 30 30 C25 27 25 22 30 15 Z' fill='#fff' opacity='.75'/>"
            f"<rect x='29' y='29' width='2' height='8' fill='#ddd'/><rect x='15' y='36' width='30' height='50' rx='4' fill='{color}'/><ellipse cx='30' cy='37' rx='15' ry='4' fill='#fff' opacity='.35'/></svg>"
            f"<div style='color:#fff;font-size:14pt;font-weight:700'>{nombre}</div></div></div>")


def velas():
    return [mf.pagina(mf.rejilla([vela("Roja", "#e5484d"), vela("Azul", "#3b82f6"), vela("Verde", "#30a46c"), vela("Amarilla", "#f5c518")], 2, 90, 125),
                      "Juego de memoria de Velina · imprime en cartulina y recorta")]


if __name__ == "__main__":
    for nombre, pags in [("carta-dama", carta_dama()), ("pistas", pistas()), ("precios", precios()), ("mapa-capitan", mapa_capitan()),
                         ("cartas-objeto", mf.pares(OBJETOS)), ("velas-memoria", velas())]:
        mf.miniatura(mf.pdf(f"{SLUG}-{nombre}.pdf", pags))
