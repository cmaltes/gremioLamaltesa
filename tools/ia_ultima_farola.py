"""Genera los personajes y escenas de «La Última Farola» con SD1.5 + IP-Adapter (mismo estilo que la primera aventura).
Carga el modelo una sola vez. Uso: tools/.venv-ia/bin/python tools/ia_ultima_farola.py [nombre ...]
Salida: _originales/farola/<nombre>-s<semilla>.png (las que ya existen se saltan)."""
import sys, torch
from pathlib import Path
from PIL import Image
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler
from transformers import CLIPVisionModelWithProjection

RAIZ = Path(__file__).resolve().parent.parent
REF = RAIZ / "public/aventuras/la-feria-del-misterio"
SAL = RAIZ / "_originales/farola"; SAL.mkdir(parents=True, exist_ok=True)
P = "full body character, warm detailed digital painting, storybook style, standing, facing viewer, feet visible, plain light grey background"
E = "warm detailed digital painting, storybook illustration for children, wide view, no people"
# nombre: (prompt, referencia de estilo, semillas)
PERSONAJES = {
    "velina": ("tall graceful mysterious woman wrapped in many floating translucent golden and violet veils, her face is a single calm candle flame, " + P, "alarico", (1, 2)),
    "graznilda": ("comical harpy, woman with large grey feathered wings for arms and eagle talons, big yellow eyes, necklace of spoons and buttons, singing proudly, " + P, "glitch", (1, 2, 3)),
    "chirra": ("young harpy bird girl, brown feathered wings for arms, bird legs with talons, messy feather hair, cheeky grin, " + P, "zash", (4, 5)),
    "pluma": ("plump harpy bird woman, blue-white feathered wings, bird legs with talons, surprised face, " + P, "zash", (7, 8)),
    "pinzarrota": ("giant old grumpy crab monster, one huge claw, red orange barnacle covered shell, eyes on stalks, front view, whole creature, storybook digital painting, plain light grey background", "oso-lechuza", (1, 2, 3)),
    "candelilla": ("tiny cute mischievous candle goblin made of melting white wax, burning wick flame on its head, big eyes, " + P, "glitch", (1, 2)),
    "cirio-mayor": ("huge wax golem shaped like a giant melting candle with thick dripping wax arms, flame on top, grumpy face, " + P, "oso-lechuza", (1, 2)),
    "marinero-niebla": ("friendly ghost sailor made of pale blue sea mist, sailor cap, striped shirt, translucent, " + P, "fliflas", (1, 2)),
    "marela": ("old fisherwoman, white hair in a bun, sturdy, apron, fishing net on shoulder, loud cheerful, " + P, "fliflas", (1, 2)),
    "ortiga": ("middle aged village apothecary woman, green dress, round glasses, holding a potion bottle, herbs in pockets, " + P, "mizzen", (1, 2)),
    "bruno": ("big cheerful blacksmith man, bushy beard, leather apron, holding a hammer, " + P, "gart", (1, 2)),
    "lino": ("small fisher village boy, ten years old, striped shirt, rolled up trousers, barefoot, curious smile, " + P, "aerion", (1, 2)),
    "tomas": ("very old lighthouse keeper man, long white beard, blue wool coat, cap, holding a brass lantern, " + P, "alarico", (1, 2)),
}
ESCENAS = {
    "colina": ("night hilltop, a single tall black iron street lamp glowing golden, circle of seven white candles on the grass, stars, " + E, "noria-gart", (1, 2)),
    "puerto": ("small fishing village harbour at sunset, white houses with blue doors, fishing nets, colorful boats, wooden pier, " + E, "noria-gart", (1, 2)),
    "naufragio": ("old wooden shipwreck tilted on black rocks by the sea at dawn, tall mast with a huge bird nest on top, " + E, "carrusel-zash", (1, 2)),
    "playa": ("grey sand beach, huge broken iron anchor stuck in the sand, crooked palm tree, round rock like a turtle, calm sea, " + E, "carrusel-zash", (1, 2)),
}
NEG = "close-up, bust, cropped, cut off, out of frame, 3d render, photo, anime, text, watermark, signature, frame, border, blurry, lowres, deformed hands, extra limbs, ugly, scary gore, nude"

enc = CLIPVisionModelWithProjection.from_pretrained("h94/IP-Adapter", subfolder="models/image_encoder", torch_dtype=torch.float32)
pipe = StableDiffusionPipeline.from_pretrained("Lykon/dreamshaper-8", torch_dtype=torch.float32, image_encoder=enc, safety_checker=None)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config, use_karras_sigmas=True, algorithm_type="dpmsolver++", final_sigmas_type="sigma_min")
pipe.load_ip_adapter("h94/IP-Adapter", subfolder="models", weight_name="ip-adapter_sd15.safetensors")
pipe.enable_sequential_cpu_offload(); pipe.vae.enable_slicing()


def lienzo(ruta, w, h):
    """Referencia de estilo sobre gris liso, del tamaño de salida."""
    r = Image.open(ruta).convert("RGBA"); r.thumbnail((w - 40, h - 40))
    l = Image.new("RGB", (w, h), (200, 200, 205)); l.paste(r, ((w - r.width) // 2, h - r.height - 15), r); return l


# Segunda tanda: cuando la referencia pesa demasiado (salían elfos y osos lechuza), casi sin referencia y prompt más concreto.
C = "warm detailed digital painting, storybook style, plain light grey background"
AJUSTES = {
    "velina": ("a robed figure made of floating violet and gold veils, no human face, head is one large candle flame, mysterious, full body, " + C, (11, 12, 13)),
    "candelilla": ("a tiny living candle creature, body is a short white wax candle with dripping wax, two big eyes and a smile, small wax arms and legs, flame on its head, " + C, (11, 12, 13)),
    "cirio-mayor": ("a giant living candle monster, huge thick column of melting cream wax, thick dripping wax arms, angry eyes, big flame on top, " + C, (11, 12, 13)),
    "pinzarrota": ("a giant red crab, front view, two big pincers, eyes on stalks, barnacles on its shell, crab legs, cartoon grumpy, whole animal, " + C, (11, 12, 13)),
    "graznilda": ("harpy from greek myth, old lady head and torso, grey feathered bird wings instead of arms, bird body and yellow eagle talons, necklace of spoons, singing with open mouth, full body, " + C, (11, 12)),
    "chirra": ("harpy creature, girl face, brown bird wings instead of arms, feathered bird body, large yellow bird talons, messy feathers, full body, " + C, (11, 12)),
    "pluma": ("chubby harpy creature, woman face, blue and white bird wings instead of arms, round feathered bird body, bird talons, full body, " + C, (11, 12)),
    "colina": ("one tall black iron lamp post with golden light on a grassy hilltop at night, seven small white candles in a circle on the grass, starry sky, " + E, (11, 12)),
    "naufragio": ("abandoned shipwreck skeleton on a reef, broken rotten wooden hull with exposed ribs, one snapped mast, no sails, seaweed and barnacles, low tide, " + E, (31, 32, 33, 34)),
    "playa": ("close view of a huge rusty iron anchor stuck in the sand of an empty beach, one bent palm tree, a round boulder, calm sea, " + E, (21, 22, 23, 24)),
}
# Tercera tanda (revisión de Fernando): cangrejo nada humanoide, Pluma con aspecto de arpía, candelillas que den guerra.
AJUSTES["pinzarrota"] = ("giant crab, broad orange brown carapace with barnacles, two huge pincers in front, front view, detailed digital painting, plain light grey background", (61, 62, 63, 64, 65, 66))
AJUSTES["pluma"] = ("ugly old harpy bird monster, body fully covered in ragged brown feathers up to the neck, wrinkled witch face, hooked nose, evil grin, big wings, bird claws, dark storybook illustration, full body, " + C, (61, 62, 63, 64, 65, 66))
AJUSTES["candelilla"] = ("evil living candle, cylinder of melting white wax with an angry face, sharp teeth, two thin wax arms, big flame on top, storybook illustration, " + C, (61, 62, 63, 64, 65, 66))
# Lo que se excluye además, por personaje
FUERA = {"pinzarrota": "spider, insect, humanoid, standing upright, face, mouth, ",
         "pluma": "bikini, cleavage, breasts, bare skin, naked, sexy, young woman, beautiful, ",
         "candelilla": "demon, dragon, horns, fur, black body, cute, "}

# Cuarta tanda: las tres hermanas a juego (receta de la Pluma buena), con cara de codiciosas
ARPIA = "ugly old harpy bird monster, body covered in ragged {} feathers, wrinkled witch face, hooked nose, greedy sly grin, squinting eyes, big open wings, bird claws, dark storybook illustration, full body, "
AJUSTES["graznilda"] = (ARPIA.format("grey") + C, (61, 63, 64, 81, 82, 83))
AJUSTES["chirra"] = (ARPIA.format("reddish brown") + C, (61, 63, 64, 81, 82, 83))
AJUSTES["pluma"] = (ARPIA.format("black") + C, (81, 82, 83, 84, 85, 86))
FUERA["graznilda"] = FUERA["chirra"] = FUERA["pluma"] = "bikini, cleavage, breasts, bare skin, naked, sexy, young woman, beautiful, friendly smile, "

for g in (ESCENAS, PERSONAJES):
    for n in list(g):
        if n in AJUSTES:
            g[n] = (AJUSTES[n][0], g[n][1], AJUSTES[n][1])

pedidos = sys.argv[1:]
for grupo, w, h, esc, neg in ((ESCENAS, 768, 432, 0.3, NEG + ", people, person"), (PERSONAJES, 512, 768, 0.4, NEG + ", photo background, ground, shadow")):
    for nombre, (prompt, ref, semillas) in grupo.items():
        if pedidos and nombre not in pedidos:
            continue
        imagen_ref = Image.open(REF / f"img/{ref}.jpg").convert("RGB") if grupo is ESCENAS else lienzo(REF / f"personajes/{ref}.png", w, h)
        pipe.set_ip_adapter_scale(0.0 if nombre in ("naufragio", "playa", "pinzarrota", "graznilda", "chirra", "pluma", "candelilla") else 0.12 if nombre in AJUSTES else esc)
        for s in semillas:
            out = SAL / f"{nombre}-s{s}.png"
            if out.exists():
                continue
            pipe(prompt=prompt, negative_prompt=FUERA.get(nombre, "") + neg, ip_adapter_image=imagen_ref, width=w, height=h, num_inference_steps=26, guidance_scale=6.5,
                 generator=torch.Generator("cpu").manual_seed(s)).images[0].save(out)
            print("OK", out.name, flush=True)
print("FIN", flush=True)
