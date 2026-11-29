"""Hojas de cuadros para revision (seccion 8 del prompt tipo D): primer cuadro, 1 s, mitad de cada bloque,
mitad de cada transicion y cada momento de impacto (sello, candado, contador).
Uso: python -I scripts/hoja.py <video.mp4> <prefijo_salida> <parte 1-5>
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), f"parte{int(sys.argv[3])}")
D = json.load(open(os.path.join(BASE, "trabajo", "datos.json"), encoding="utf-8"))
video, pref = sys.argv[1], sys.argv[2]
marcas = [(0.0, "primer cuadro"), (1.0, "1 s")]
for i, b in enumerate(D["bloques"]):
    marcas.append(((b["s"] + b["e"]) / 2, f"b{i+1:02d} mitad"))
    for k in ("sello", "cierra", "cuenta", "gira", "der"):
        if k in b["anclas"]:
            marcas.append((b["s"] + b["anclas"][k] + .5, f"b{i+1:02d} {k}"))
    if i:
        marcas.append((b["s"] - .05, f"b{i+1:02d} transicion"))
marcas.append((D["fin"] + 2.0, "cierre"))
marcas.sort()
tmp = os.path.join(BASE, "trabajo", "_cuadros")
os.makedirs(tmp, exist_ok=True)
ims = []
for k, (t, nombre) in enumerate(marcas):
    f = os.path.join(tmp, f"{k:03d}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1", "-vf", "scale=360:640", f], check=True)
    im = Image.open(f).convert("RGB")
    ImageDraw.Draw(im).rectangle([0, 0, 360, 26], fill="black")
    ImageDraw.Draw(im).text((6, 6), f"{t:6.2f}s {nombre}", fill="yellow")
    ims.append(im)
por = 8
for h in range(0, len(ims), por * 2):
    grupo = ims[h:h + por * 2]
    hoja = Image.new("RGB", (360 * por, 640 * ((len(grupo) + por - 1) // por)), "gray")
    for j, im in enumerate(grupo):
        hoja.paste(im, ((j % por) * 360, (j // por) * 640))
    hoja.save(f"{pref}_{h // (por * 2) + 1}.png")
print(len(ims), "cuadros")
