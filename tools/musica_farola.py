"""Música de fondo en bucle de «La Última Farola» (5 min por escena), con los instrumentos de musica_ambiente.py.
Uso: tools/.venv/bin/python tools/musica_farola.py [colina|velas|puerto|barco|playa|cangrejo|todas]"""
import sys, tempfile
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import musica_ambiente as m

m.T = T = 300
m.N = m.SR * T
m.SALIDA = m.RAIZ / "public/aventuras/la-ultima-farola/musica"
m.TMP = Path(tempfile.mkdtemp())
hz = m.hz


def olas(bus, vol, periodo, seed):
    """Oleaje: ruido grave cuya intensidad sube y baja cada `periodo` segundos."""
    t = np.arange(m.N) / m.SR
    k = round(T / periodo)
    mod = (0.15 + 0.85 * (0.5 - 0.5 * np.cos(2 * np.pi * k * t / T)) ** 2).astype(np.float32)
    m.poner_ruido(bus, (80, 2500), vol, mod, pend=-0.8, seed=seed)


def gaviota():
    out = np.zeros(int(1.8 * m.SR))
    for k in range(int(np.random.randint(2, 4))):
        t = m.tt(0.32)
        f = 1500 - 500 * (t / 0.32) + 250 * np.sin(np.pi * t / 0.32)
        ph = 2 * np.pi * np.cumsum(f) / m.SR
        s = (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * np.sin(np.pi * t / 0.32) ** .8
        i = int(k * .42 * m.SR); out[i:i + len(s)] += s
    return out * 0.14


def crujido(rng):
    d = rng.uniform(.8, 1.8); t = m.tt(d)
    f = rng.uniform(70, 130) * (1 + .5 * t / d)
    ph = 2 * np.pi * np.cumsum(f) / m.SR
    s = sum(np.sin(ph * h) / h ** .5 for h in range(2, 14))
    s *= (np.sin(2 * np.pi * rng.uniform(14, 26) * t) > .2) * np.sin(np.pi * t / d)
    return s * 0.07


def azar(bus, rng, veces, sonido, vol):
    for _ in range(veces):
        bus.add(rng.uniform(0, T), sonido(), vol, rng.uniform(-.9, .9))


def compases(bpm, pulsos=4):
    beat = 60 / bpm
    n = int(round(T / (pulsos * beat)))
    return T / n / pulsos, T / n, n          # pulso, compás y nº de compases ajustados al bucle


def colina():
    rng = np.random.default_rng(1); np.random.seed(1); bus = m.Bus()
    beat, bar, n = compases(56)
    prog = [([57, 60, 64], 33), ([53, 57, 60], 29), ([55, 59, 62], 31), ([52, 55, 59], 28)]
    for b in range(n):
        ac, bj = prog[(b // 2) % 4]
        if b % 2 == 0:
            for x in ac:
                bus.add(b * bar, m.pad(hz(x), 2 * bar + 1, 1.5, 2, 4), 0.09, rng.uniform(-.6, .6))
        for k in (0, 1.5, 3):
            if rng.random() < .55:
                bus.add(b * bar + k * beat, m.cajita(hz(int(rng.choice(ac)) + 24), 2.6), 0.14, rng.uniform(-.6, .6))
    azar(bus, rng, 22, lambda: m.buho_ul(float(rng.choice([300, 360]))), .4)
    azar(bus, rng, 30, lambda: m.grillo(rng.uniform(6, 14), rng.uniform(4000, 4600)), .12)
    m.reverb(bus, tau=3.0, mezcla=0.4); m.exportar(bus, "colina")


def velas():
    """Pelea contra las candelillas: saltarina y traviesa, no da miedo."""
    rng = np.random.default_rng(2); np.random.seed(2); bus = m.Bus()
    beat, bar, n = compases(118)
    prog = [([62, 65, 69], 38), ([62, 65, 69], 38), ([60, 64, 67], 36), ([57, 61, 64], 33)]
    esc = [74, 76, 77, 79, 81, 82, 85, 86]
    idx = 3
    for b in range(n):
        ac, bj = prog[b % 4]; t0 = b * bar
        for k in range(4):
            bus.add(t0 + k * beat, m.pluck(hz(bj + 12 + (7 if k % 2 else 0)), .4), .4, -.2)
            bus.add(t0 + (k + .5) * beat, m.pluck(hz(int(rng.choice(ac))), .3), .16, .3)
            if rng.random() < .65:
                idx = int(np.clip(idx + rng.integers(-2, 3), 0, len(esc) - 1))
                bus.add(t0 + k * beat, m.cajita(hz(esc[idx]), .9), .2, .2)
        if (b // 8) % 2:
            bus.add(t0, m.bombo(), .45, 0); bus.add(t0 + 2 * beat, m.caja(), .3, .2)
        if b % 8 == 0:
            bus.add(t0, m.tremolo(hz(ac[0]), 2 * bar), .07, -.4)
    azar(bus, rng, 25, lambda: m.risa(float(rng.uniform(480, 640)), 4, .12), .35)
    m.reverb(bus, tau=1.3, mezcla=0.22); m.exportar(bus, "velas")


def puerto():
    rng = np.random.default_rng(3); np.random.seed(3); bus = m.Bus()
    beat, bar, n = compases(84, 3)
    prog = [([62, 66, 69], 38), ([62, 67, 71], 43), ([61, 64, 69], 45), ([62, 66, 69], 38)]
    esc = [74, 76, 78, 79, 81, 83, 85, 86]
    idx = 2
    for b in range(n):
        ac, bj = prog[(b // 2) % 4]; t0 = b * bar
        bus.add(t0, m.bajo(hz(bj), .8), .4, -.2)
        for k in (1, 2):
            for x in ac:
                bus.add(t0 + k * beat, m.acordeon(hz(x), beat * .7), .09, rng.uniform(-.4, .4))
        if (b // 8) % 3 != 2:
            for k, d in ((0, 2), (2, 1)):
                idx = int(np.clip(idx + rng.integers(-2, 3), 0, len(esc) - 1))
                bus.add(t0 + k * beat, m.flauta(hz(esc[idx]), d * beat * .95), .22, .25)
    olas(bus, .035, 9, 31)
    azar(bus, rng, 28, gaviota, .55)
    m.reverb(bus, tau=1.6, mezcla=0.25); m.exportar(bus, "puerto")


def barco():
    rng = np.random.default_rng(4); np.random.seed(4); bus = m.Bus()
    beat, bar, n = compases(60)
    prog = [([50, 53, 57], 26), ([49, 53, 56], 25), ([50, 53, 57], 26), ([48, 51, 57], 24)]
    for b in range(n):
        ac, bj = prog[(b // 2) % 4]; t0 = b * bar
        if b % 2 == 0:
            for x in ac:
                bus.add(t0, m.pad(hz(x), 2 * bar + 1, 1.5, 2, 5), .1, rng.uniform(-.6, .6))
            bus.add(t0, m.bajo(hz(bj), 3), .25, 0)
        if b % 4 == 1:
            tn = t0
            for x in rng.choice([74, 77, 79, 80, 81], 3):
                bus.add(tn, m.flauta(hz(int(x)), 1.6 * beat), .14, -.3); tn += 1.4 * beat
        if b % 8 == 5:
            bus.add(t0, m.campanilla(hz(62), 4), .12, .5)
    olas(bus, .05, 7, 41)
    azar(bus, rng, 70, lambda: crujido(rng), .8)
    azar(bus, rng, 18, gaviota, .3)
    m.reverb(bus, tau=2.6, mezcla=0.35); m.exportar(bus, "barco")


def playa():
    rng = np.random.default_rng(5); np.random.seed(5); bus = m.Bus()
    beat, bar, n = compases(76)
    prog = [([60, 64, 67], 36), ([57, 60, 64], 33), ([53, 57, 60], 29), ([55, 59, 62], 31)]
    for b in range(n):
        ac, bj = prog[(b // 2) % 4]; t0 = b * bar
        if b % 2 == 0:
            for x in ac:
                bus.add(t0, m.pad(hz(x), 2 * bar + 1, 1.2, 1.8, 3), .07, rng.uniform(-.6, .6))
        bus.add(t0, m.bajo(hz(bj + 12), 1.2), .2, 0)
        for k, x in enumerate((ac[0], ac[1], ac[2], ac[1])):
            bus.add(t0 + k * beat + .5 * beat, m.pluck(hz(x + 12), 1.0), .16, .3 if k % 2 else -.3)
    olas(bus, .06, 10, 51)
    azar(bus, rng, 20, gaviota, .4)
    m.reverb(bus, tau=2.0, mezcla=0.3); m.exportar(bus, "playa")


def cangrejo():
    """Pinzarrota despierta: tensión cómica, pasos pesados y pinzas."""
    rng = np.random.default_rng(6); np.random.seed(6); bus = m.Bus()
    beat, bar, n = compases(104)
    riff = [38, 38, 41, 38, 44, 43, 41, 37]
    for b in range(n):
        t0 = b * bar
        for k in range(8):
            bus.add(t0 + k * beat / 2, m.pluck(hz(riff[k] + (12 if (b // 4) % 2 else 0)), .35, 8, 5), .42, -.15)
        bus.add(t0, m.timbal(), .7, 0); bus.add(t0 + 2 * beat, m.timbal(.8, 90, 45), .5, 0)
        for k in (1, 3):
            bus.add(t0 + k * beat, m.tablilla(.09, 700), .45, .4); bus.add(t0 + (k + .25) * beat, m.tablilla(.07, 900), .35, -.4)
        if b % 2 == 1 and (b // 8) % 2:
            for x in (50, 53, 56):
                bus.add(t0 + 2 * beat, m.trompeta(hz(x), beat * 1.4), .1, .2)
    olas(bus, .03, 8, 61)
    m.reverb(bus, tau=1.5, mezcla=0.22); m.exportar(bus, "cangrejo")


if __name__ == "__main__":
    que = sys.argv[1] if len(sys.argv) > 1 else "todas"
    for f in (colina, velas, puerto, barco, playa, cangrejo):
        if que in (f.__name__, "todas"):
            f()
