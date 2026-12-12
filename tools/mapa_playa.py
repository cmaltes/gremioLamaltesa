"""Mapa de la Playa del Ancla Rota (La Última Farola), dibujado por código para que el puzle sea exacto.
Estilo de mapa de aventura pintado a vista de pájaro: tinta, mar turquesa, rocas oscuras, cuadrícula y rosa de los vientos.
Uso: tools/.venv/bin/python tools/mapa_playa.py
Salida: public/aventuras/la-ultima-farola/mapas/playa.jpg (+ min), playa-A4/A3.pdf y playa-solucion.jpg (solo master)."""
import math, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import mapas_pdf

RAIZ = Path(__file__).resolve().parent.parent
DIR = RAIZ / "public/aventuras/la-ultima-farola/mapas"; DIR.mkdir(parents=True, exist_ok=True)
COLS, ROWS, C = 16, 11, 170          # casillas y píxeles por casilla
W, H = COLS * C, ROWS * C
rng = np.random.default_rng(7)
# puzle (en casillas): línea ancla → tortuga y línea palmera → mar (recta hacia abajo)
ANCLA, TORTUGA, PALMERA = (2.5, 7.5), (13.5, 4.5), (9.5, 1.8)
X = (PALMERA[0], ANCLA[1] + (PALMERA[0] - ANCLA[0]) * (TORTUGA[1] - ANCLA[1]) / (TORTUGA[0] - ANCLA[0]))
P = lambda x, y: (x * C, y * C)


def ruido(esc, amp):
    a = rng.normal(0, 1, (H // esc + 2, W // esc + 2)).astype(np.float32)
    return np.asarray(Image.fromarray(a).resize((W, H), Image.BICUBIC)) * amp


def arena():
    base = np.array([222, 200, 158], np.float32)
    n = ruido(2, 5) + ruido(24, 6) + ruido(220, 9)
    a = base + n[..., None]
    yy, xx = np.mgrid[0:H, 0:W]
    orilla = 9.4 * C + 0.22 * C * np.sin(xx / (1.3 * C)) + 0.1 * C * np.sin(xx / (0.37 * C))
    mojada = np.clip((yy - (orilla - 0.8 * C)) / (0.5 * C), 0, 1)[..., None]
    a = a * (1 - mojada) + (np.array([178, 156, 122], np.float32) + n[..., None]) * mojada
    mar = (yy > orilla)[..., None]
    hondo = np.clip((yy - orilla) / (1.5 * C), 0, 1)[..., None]
    agua = np.array([96, 172, 166], np.float32) * (1 - hondo) + np.array([24, 78, 104], np.float32) * hondo + ruido(40, 7)[..., None] + ruido(11, 4)[..., None]
    a = np.where(mar, agua, a)
    espuma = (np.exp(-((yy - orilla) / (0.05 * C)) ** 2) + 0.55 * np.exp(-((yy - orilla - 0.55 * C) / (0.035 * C)) ** 2))[..., None]
    a = a * (1 - np.clip(espuma, 0, 1)) + 245 * np.clip(espuma, 0, 1)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def con_sombra(base, dibuja, dx=.14, dy=.18):
    """Dibuja un objeto en una capa propia y le pone sombra suave."""
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dibuja(ImageDraw.Draw(capa))
    s = Image.new("RGBA", (W, H), (60, 40, 20, 0)); s.putalpha(capa.getchannel("A").point(lambda v: v * 90 // 255))
    s = s.filter(ImageFilter.GaussianBlur(C * .07))
    base.alpha_composite(s, (int(dx * C), int(dy * C))); base.alpha_composite(capa)


def roca(d, x, y, r, tono=(82, 80, 82)):
    pts = [P(x + r * (1 + rng.uniform(-.18, .18)) * math.cos(a), y + r * (1 + rng.uniform(-.18, .18)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 12)[:-1]]
    d.polygon(pts, fill=tono, outline=(24, 20, 22), width=10)
    d.polygon([((px - x * C) * .55 + (x - r * .15) * C, (py - y * C) * .55 + (y - r * .2) * C) for px, py in pts], fill=tuple(min(255, v + 30) for v in tono))
    for _ in range(5):                                              # grietas de tinta
        a, l = rng.uniform(0, 6.28), rng.uniform(.3, .8) * r
        d.line([P(x + l * math.cos(a), y + l * math.sin(a)), P(x + l * .4 * math.cos(a + .5), y + l * .4 * math.sin(a + .5))], fill=(30, 26, 28), width=5)


def ancla(d):
    x, y = ANCLA; hierro, borde = (84, 78, 76), (40, 34, 34)
    def linea(pts, g):
        d.line([P(*p) for p in pts], fill=borde, width=int((g + .08) * C), joint="curve")
        d.line([P(*p) for p in pts], fill=hierro, width=int(g * C), joint="curve")
    linea([(x, y - 1.25), (x, y + .75)], .26)
    linea([(x - .6, y - .75), (x + .6, y - .75)], .2)
    linea([(x - 1.0, y + .15), (x - .72, y + .72), (x, y + .95), (x + .45, y + .85)], .26)
    linea([(x + .85, y + .62), (x + 1.05, y + .2)], .26)            # el trozo roto
    d.ellipse((*P(x - .3, y - 1.75), *P(x + .3, y - 1.15)), outline=borde, width=int(.14 * C))
    d.polygon([P(x - 1.22, y + .32), P(x - 1.02, y - .25), P(x - .7, y + .2)], fill=hierro, outline=borde, width=6)
    for _ in range(14):
        ox, oy = x + rng.uniform(-.08, .08), y + rng.uniform(-1.1, .7)
        d.ellipse((*P(ox - .03, oy - .03), *P(ox + .03, oy + .03)), fill=(150, 84, 44))


def tortuga(d):
    x, y = TORTUGA; piel, borde = (132, 138, 106), (62, 66, 48)
    for px, py in ((-.75, -.55), (.75, -.55), (-.75, .65), (.75, .65)):
        d.ellipse((*P(x + px - .3, y + py - .24), *P(x + px + .3, y + py + .24)), fill=piel, outline=borde, width=6)
    d.ellipse((*P(x - .34, y - 1.45), *P(x + .34, y - .7)), fill=piel, outline=borde, width=7)        # cabeza
    for ex in (-.13, .13):
        d.ellipse((*P(x + ex - .05, y - 1.25), *P(x + ex + .05, y - 1.15)), fill=(30, 30, 20))
    d.ellipse((*P(x - .9, y - .85), *P(x + .9, y + .95)), fill=(118, 112, 96), outline=borde, width=9)
    hexa = [P(x + .42 * math.cos(a), y + .05 + .42 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 7)]
    d.line(hexa, fill=borde, width=7)
    for px, py in hexa[:-1]:
        d.line([(px, py), (px + (px - x * C) * .9, py + (py - (y + .05) * C) * .9)], fill=borde, width=6)


def palmera(d):
    x, y = PALMERA
    d.line([P(x - .75, y + .55), P(x - .45, y + .1), P(x, y - .15)], fill=(96, 68, 40), width=int(.34 * C), joint="curve")
    d.ellipse((*P(x - .95, y + .35), *P(x - .55, y + .75)), fill=(96, 68, 40))
    cx, cy = x, y - .15
    for k, a in enumerate(np.linspace(0, 2 * math.pi, 8)[:-1]):
        a += .25; L = 1.45 + .25 * (k % 2)
        esp = [(cx + L * t * math.cos(a), cy + L * t * math.sin(a) + .35 * t * t) for t in np.linspace(0, 1, 12)]
        lado = lambda s: [P(px - s * .3 * math.sin(math.pi * t) * math.sin(a), py + s * .3 * math.sin(math.pi * t) * math.cos(a)) for (px, py), t in zip(esp, np.linspace(0, 1, 12))]
        d.polygon(lado(1) + lado(-1)[::-1], fill=(62, 128, 62) if k % 2 else (82, 150, 70), outline=(34, 82, 40), width=5)
        d.line([P(*p) for p in esp], fill=(38, 90, 44), width=6)
    for ox, oy in ((-.16, .02), (.14, -.08), (.05, .18)):
        d.ellipse((*P(cx + ox - .14, cy + oy - .14), *P(cx + ox + .14, cy + oy + .14)), fill=(122, 82, 42), outline=(70, 44, 22), width=4)


def detalles(d):
    for _ in range(150):                                            # conchas y piedrecitas
        x, y = rng.uniform(.2, COLS - .2), rng.uniform(.2, 9.2); r = rng.uniform(.03, .09)
        col = [(246, 232, 214), (232, 184, 160), (160, 150, 134), (206, 172, 124)][rng.integers(0, 4)]
        d.ellipse((*P(x - r, y - r * .75), *P(x + r, y + r * .75)), fill=col, outline=(130, 110, 82), width=2)
    for x0, y0, x1, y1 in ((3.5, 3.0, 8.3, 4.6), (14.8, 8.4, 11.2, 6.9)):   # huellas de muchas patas
        for t in np.linspace(0, 1, 16):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            for s in (-.28, .28):
                d.line([P(x - .07, y + s), P(x + .07, y + s + .09)], fill=(150, 126, 90), width=12)


def restos(d):
    """Tablones y un barril arrastrados desde el naufragio."""
    for x, y, L, a in ((1.3, 9.0, 1.7, -.35), (2.2, 9.6, 1.2, .25), (13.0, 8.6, 1.4, .6), (14.2, 2.4, 1.0, -.9)):
        dx, dy, ex, ey = L / 2 * math.cos(a), L / 2 * math.sin(a), -.14 * math.sin(a), .14 * math.cos(a)
        d.polygon([P(x - dx - ex, y - dy - ey), P(x + dx - ex, y + dy - ey), P(x + dx * .8, y + dy * .8), P(x + dx + ex, y + dy + ey), P(x - dx + ex, y - dy + ey)], fill=(134, 92, 56), outline=(36, 22, 14), width=8)
        d.line([P(x - dx * .8, y - dy * .8), P(x + dx * .6, y + dy * .6)], fill=(92, 60, 36), width=5)
    d.ellipse((*P(2.6, 2.6), *P(3.4, 3.4)), fill=(140, 96, 58), outline=(36, 22, 14), width=9)
    d.ellipse((*P(2.76, 2.76), *P(3.24, 3.24)), outline=(70, 66, 66), width=12)
    d.line([P(2.7, 3.0), P(3.3, 3.0)], fill=(36, 22, 14), width=5)


def rosa(d):
    """Rosa de los vientos (el norte, arriba)."""
    x, y = 14.6, 6.9
    d.ellipse((*P(x - .8, y - .8), *P(x + .8, y + .8)), outline=(60, 38, 22), width=7)
    for a in range(8):
        r1 = .95 if a % 2 == 0 else .55
        g = math.radians(a * 45 - 90)
        for s, col in ((-1, (60, 38, 22)), (1, (244, 228, 190))):
            d.polygon([P(x, y), P(x + r1 * math.cos(g), y + r1 * math.sin(g)), P(x + .2 * math.cos(g + s * .8), y + .2 * math.sin(g + s * .8))], fill=col, outline=(60, 38, 22), width=3)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", int(.34 * C))
    for letra, (lx, ly) in zip("NESO", ((0, -1.18), (1.16, 0), (0, 1.18), (-1.16, 0))):
        d.text(P(x + lx, y + ly), letra, font=f, fill=(46, 28, 16), anchor="mm", stroke_width=6, stroke_fill=(244, 228, 190))


def rejilla(base):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    for i in range(1, COLS):
        d.line([(i * C, 0), (i * C, H)], fill=(40, 28, 16, 80), width=4)
    for j in range(1, ROWS):
        d.line([(0, j * C), (W, j * C)], fill=(40, 28, 16, 80), width=4)
    base.alpha_composite(capa)


def escena():
    base = arena().convert("RGBA")
    d = ImageDraw.Draw(base); detalles(d)
    def rocas(d):
        for x, y, r in ((.5, .6, .85), (1.7, .35, .55), (.4, 1.9, .5), (15.4, 9.5, .75), (14.4, 10.2, .55), (15.6, 10.6, .6), (15.5, .7, .6), (5.4, .5, .3), (12.3, 1.3, .25)):
            roca(d, x, y, r)
    for f in (rocas, restos, ancla, tortuga, palmera):
        con_sombra(base, f)
    rejilla(base)
    rosa(ImageDraw.Draw(base))
    return base.convert("RGB")


def solucion(im):
    s = im.copy(); d = ImageDraw.Draw(s)
    for a, b in ((ANCLA, TORTUGA), (PALMERA, (PALMERA[0], 9.5))):
        d.line([P(*a), P(*b)], fill=(200, 30, 30), width=16)
    for k in (1, -1):
        d.line([P(X[0] - .45, X[1] - .45 * k), P(X[0] + .45, X[1] + .45 * k)], fill=(200, 30, 30), width=44)
    return s


if __name__ == "__main__":
    im = escena()
    im.save(DIR / "playa.jpg", quality=88)
    m = im.copy(); m.thumbnail((640, 640), Image.LANCZOS); m.save(DIR / "playa-min.jpg", quality=82)
    solucion(im).resize((W // 2, H // 2), Image.LANCZOS).save(DIR / "playa-solucion.jpg", quality=85)
    mapas_pdf.DIR = DIR
    for papel in mapas_pdf.PAPEL:
        mapas_pdf.hacer("playa", COLS, ROWS, C, papel, im)
