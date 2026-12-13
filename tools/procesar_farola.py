"""Recorta los personajes de «La Última Farola», crea los retratos y prepara escenas y portada.
Uso: tools/.venv/bin/python tools/procesar_farola.py [personajes|escenas]"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
ORI = RAIZ / "_originales/farola"
DIR = RAIZ / "public/aventuras/la-ultima-farola"
# nombre: (imagen elegida, retrato: lado como fracción del alto; None = figura entera;
# (cx, cy, lado) = caja de la cara, para las arpías, cuyas alas quedan más altas que la cabeza)
PJ = {"velina": ("velina-s13", .36), "graznilda": ("graznilda-s61", (.47, .37, .30)), "chirra": ("chirra-s81", (.55, .31, .31)), "pluma": ("pluma-s61", (.45, .23, .36)),
      "pinzarrota": ("pinzarrota-s61", None), "candelilla": ("candelilla-s63", None), "cirio-mayor": ("cirio-mayor-s12", None),
      "marinero-niebla": ("marinero-niebla-s2", .34), "marela": ("marela-s1", .30), "ortiga": ("ortiga-s2", .32), "bruno": ("bruno-s2", .32),
      "lino": ("lino-s1", .34), "tomas": ("tomas-s2", .32)}
ESC = {"colina": "colina-s11", "puerto": "puerto-s2", "naufragio": "naufragio-s34", "playa": "playa-s21"}


def llama_por_cara(im):
    """Velina no tiene cara: en su lugar arde una llama tranquila (se pinta sobre el rostro detectado)."""
    cx, cy, w, h = 265, 132, 50, 62          # el rostro en velina-s13 (512 × 768)
    im = im.convert("RGBA")
    def capa(forma, color, difumina):
        c = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(c).polygon(forma, fill=color)
        return c.filter(ImageFilter.GaussianBlur(difumina))
    def gota(rx, arriba, abajo):
        t = np.linspace(0, 2 * np.pi, 90)
        ys = np.where(np.cos(t) < 0, np.cos(t) * abajo, np.cos(t) * arriba)
        return [(cx + rx * np.sin(k) * (1 - .55 * max(0, -v / arriba)), cy + v) for k, v in zip(t, -ys)]
    sombra = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sombra).ellipse((cx - 27, cy - 42, cx + 27, cy + 36), fill=(38, 22, 60, 255))
    im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(2.5)))
    im.alpha_composite(capa(gota(w * .7, h * .9, h * .65), (255, 190, 60, 130), w * .22))
    im.alpha_composite(capa(gota(w * .55, h * .95, h * .55), (255, 170, 40, 255), 2.0))
    im.alpha_composite(capa(gota(w * .36, h * .65, h * .48), (255, 224, 110, 255), 2.0))
    im.alpha_composite(capa(gota(w * .17, h * .32, h * .36), (255, 252, 230, 255), 2.0))
    return im


def personajes():
    from rembg import remove, new_session
    ses = new_session("isnet-general-use")
    alas = new_session("isnet-anime")   # the default model erases the harpies' dark wings
    sal = DIR / "personajes"; sal.mkdir(parents=True, exist_ok=True)
    for n, (f, lado_f) in PJ.items():
        im = Image.open(ORI / f"{f}.png").convert("RGB")
        if n == "velina":
            im = llama_por_cara(im).convert("RGB")
        a = np.array(remove(im, session=alas if n in ("graznilda", "chirra", "pluma") else ses, post_process_mask=True))
        _, lab, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 128).astype(np.uint8))
        grande = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
        cerca = cv2.dilate((lab == grande).astype(np.uint8), np.ones((15, 15), np.uint8))
        a[..., 3] = np.where(cerca > 0, a[..., 3], 0)
        fig = Image.fromarray(a)
        if n == "marinero-niebla":                                  # de niebla: azulado, pálido y algo transparente
            b = np.array(fig).astype(np.float32)
            gris = b[..., :3].mean(axis=2, keepdims=True)
            b[..., :3] = np.clip(gris * np.array([.75, .95, 1.05]) + np.array([60, 75, 85]), 0, 255)
            b[..., 3] *= np.linspace(.92, .55, b.shape[0])[:, None]
            fig = Image.fromarray(b.astype(np.uint8))
        ys, xs = np.nonzero(np.array(fig)[..., 3] > 10)
        fig = fig.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
        if n == "graznilda":   # patch of background (and a tiny bird) left between wing and head
            z = [(125, 160), (235, 185), (365, 310), (325, 350), (290, 385), (255, 395), (270, 450), (300, 505), (250, 535), (190, 470), (165, 360), (130, 250)]
            alfa = fig.getchannel("A"); ImageDraw.Draw(alfa).polygon([(102 + x / 3, 82 + y / 3) for x, y in z], fill=0); fig.putalpha(alfa)
        fig.save(sal / f"{n}.png", optimize=True)
        al = np.array(fig)[..., 3] > 10; h, w = al.shape
        if isinstance(lado_f, tuple):
            cx, cy, f_lado = lado_f
            lado = int(f_lado * h); x0, y0 = int(cx * w) - lado // 2, int(cy * h) - lado // 2
        elif lado_f:
            lado = int(lado_f * h); top = al[: max(1, int(lado * .9))]
            x0, y0 = int(np.mean(np.nonzero(top)[1])) - lado // 2, 0
        else:
            lado = int(max(h, w) * 1.04); x0, y0 = (w - lado) // 2, (h - lado) // 2
        yy = np.linspace(0, 1, lado)[:, None, None]
        fondo = np.broadcast_to((np.array([38, 44, 82]) * (1 - yy) + np.array([20, 22, 40]) * yy).astype(np.uint8), (lado, lado, 3)).copy()
        r = Image.fromarray(fondo).convert("RGBA")
        liz = Image.new("RGBA", (lado, lado), (0, 0, 0, 0)); liz.paste(fig, (-x0, -y0)); r.alpha_composite(liz)
        r.convert("RGB").resize((512, 512), Image.LANCZOS).save(sal / f"{n}-retrato.jpg", quality=88)
        print(n, fig.size, flush=True)


def escenas():
    sal = DIR / "img"; sal.mkdir(parents=True, exist_ok=True)
    for n, f in ESC.items():
        im = Image.open(ORI / f"{f}.png").convert("RGB").resize((1536, 864), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
        im.save(sal / f"{n}.jpg", quality=87)
        m = im.copy(); m.thumbnail((640, 640), Image.LANCZOS); m.save(sal / f"{n}-min.jpg", quality=82)
    Image.open(sal / "colina.jpg").resize((1200, 675), Image.LANCZOS).save(DIR / "portada.jpg", quality=86)


if __name__ == "__main__":
    que = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if que in ("personajes", "todo"):
        personajes()
    if que in ("escenas", "todo"):
        escenas()
