"""Serie "Improcedencia del amparo", tipo D sin recortes (tarjetas arriba, pictogramas abajo). Basado en
03_Videos/plantillas/hyperframes_explicacion_animada/scripts/montaje.py, sin cambios en pausas, mezcla ni subtitulos,
salvo la ruta de la voz y los guiones (scripts/guiones.py).
Uso: python -I scripts/montaje.py <parte 1-5> <carpeta con las frases narradas p{N}_fKK.wav>
Pausas fijas entre frases completas (0.45 s) y entre bloques (0.8 s); sin compresion.
Salida: parteN/trabajo/mezcla_cruda.wav, parteN/trabajo/datos.json, parteN/entrega/subtitulos.srt y lista_de_cortes.csv.
"""
import csv, difflib, json, os, re, sys
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guiones import GUIONES

N = int(sys.argv[1])
VOZ = sys.argv[2]
G = GUIONES[N]
BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), f"parte{N}")
T, E = os.path.join(BASE, "trabajo"), os.path.join(BASE, "entrega")
os.makedirs(T, exist_ok=True)
os.makedirs(E, exist_ok=True)
SR = 48000
PAUSA_FRASE, PAUSA_BLOQUE, INICIO, CIERRE = 0.45, 0.8, 0.4, 4.0
ASR = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
GUION = G["bloques"]
ENFASIS = G["enfasis"]
frases = []
for b in GUION:
    b["n"] = len(b["frases"])
    for f in b["frases"]:
        frases.append(dict(id=f"p{N}_f{len(frases):02d}", t=f))
norm = lambda w: re.sub(r"[^\wáéíóúñü]", "", w.lower())


def voz(fid):
    x, sr = sf.read(os.path.join(VOZ, fid + ".wav"), dtype="float32")
    if x.ndim > 1: x = x.mean(axis=1)
    h = int(0.02 * sr)
    rms = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)])
    v = np.where(rms > 0.03)[0]
    cola = np.where(rms > 0.0056)[0]  # fin real de la voz (-45 dB)
    x = x[max(0, v[0] * h - int(0.12 * sr)):min(len(x), (cola[-1] + 1) * h + int(0.15 * sr))]
    return np.interp(np.arange(int(len(x) * SR / sr)) / SR, np.arange(len(x)) / sr, x).astype(np.float32)


def trozos(txt, maxc=66):
    res, cur = [], ""
    for w in txt.split():
        if cur and len(cur) + 1 + len(w) > maxc:
            res.append(cur); cur = ""
        cur = (cur + " " + w).strip()
        if (w[-1] in ".?;" and len(cur) >= 30) or (w[-1] in ",:" and len(cur) >= 38):
            res.append(cur); cur = ""
    if cur:
        if res and len(cur) < 18 and len(res[-1]) + len(cur) + 1 <= maxc + 2: res[-1] += " " + cur
        else: res.append(cur)
    if len(res) > 1 and len(res[-1]) < 28 and res[-2][-1] not in ".?!":
        a_, b_ = res[-2].split(), res[-1].split()
        while len(a_) > 1 and len(" ".join(b_)) < len(" ".join(a_)) - 8 and len(" ".join([a_[-1]] + b_)) <= maxc:
            b_.insert(0, a_.pop())
        res[-2], res[-1] = " ".join(a_), " ".join(b_)
    return res


def palabras(x, txt):
    """Inicio de cada palabra del guion (s, relativo a la frase) con las marcas de Whisper; interpola las que no casan."""
    d = len(x) / SR
    x16 = np.interp(np.arange(int(len(x) * 16000 / SR)) / 16000, np.arange(len(x)) / SR, x).astype(np.float32)
    ws = [w for sg in ASR.transcribe(x16, language="es", word_timestamps=True, beam_size=5)[0] for w in sg.words]
    esperado, oido = [norm(w) for w in txt.split()], [norm(w.word) for w in ws]
    mapa = {}
    for blk in difflib.SequenceMatcher(None, esperado, oido).get_matching_blocks():
        for q in range(blk.size): mapa[blk.a + q] = blk.b + q
    n = len(esperado)
    t = [ws[mapa[i]].start if i in mapa else None for i in range(n)]
    conocidos = [i for i in range(n) if t[i] is not None]
    for i in range(n):
        if t[i] is None:
            a = max([k for k in conocidos if k < i], default=None); b = min([k for k in conocidos if k > i], default=None)
            ta = t[a] if a is not None else 0.1; tb = t[b] if b is not None else d - 0.2
            ia = a if a is not None else -1; ib = b if b is not None else n
            t[i] = ta + (tb - ta) * (i - ia) / (ib - ia)
    return [round(max(0.0, v), 3) for v in t], " ".join(w.word.strip() for w in ws), len(conocidos) / max(1, n)


t, fi, pistas, subs, bloques, filas, oidos = INICIO, 0, [], [], [], [], []
for bi, bl in enumerate(GUION):
    if bi: t += PAUSA_FRASE if bl.get("pausa") == "frase" else PAUSA_BLOQUE
    v0 = t
    s0 = 0.0 if bi == 0 else round(v0 - 0.35, 3)
    marcas = []
    for j in range(bl["n"]):
        if j: t += PAUSA_FRASE
        f = frases[fi]; fi += 1
        x = voz(f["id"])
        tp, oido, cob = palabras(x, f["t"])
        oidos.append((f["id"], f["t"], oido, cob))
        ws = f["t"].split()
        marcas.append([(w, round(t + tp[k], 3)) for k, w in enumerate(ws)])
        d = len(x) / SR
        k = 0
        for s_ in trozos(f["t"]):
            nw = len(s_.split())
            grupo = [dict(w=w, s=round(t + tp[k + q], 3)) for q, w in enumerate(s_.split())]
            emf = 0
            for g in grupo:
                if norm(g["w"]) in ENFASIS and emf < 2: g["e"] = 1; emf += 1
            subs.append(dict(s=round(max(t, grupo[0]["s"] - 0.08), 3), e=None, t=s_, p=grupo))
            k += nw
        subs[-1]["e"] = round(t + d, 3)
        pistas.append((t, x)); t += d
    anclas = {}
    for nombre, (fj, palabra) in bl["anclas"].items():
        hits = [tm for w, tm in marcas[fj] if norm(w) == norm(palabra)]
        assert hits, f"bloque {bi + 1}: ancla '{palabra}' no esta en la frase {fj}"
        anclas[nombre] = round(hits[0] - s0, 3)
    bloques.append(dict(s=s0, e=None, voz=round(v0 - s0, 3), doc=bl["doc"], esc=bl["esc"], anclas=anclas, transicion=bl["transicion"]))
    filas.append([bi + 1, round(v0, 2), round(t, 2), "narracion_titular", "tarjeta: " + bl["doc"]["titulo"],
                  bl["doc"].get("fuente", ""), bl["esc"]["tipo"], bl["motivo"]])
fin = round(t + 0.9, 3)
for i in range(len(bloques)):
    bloques[i]["e"] = bloques[i + 1]["s"] if i + 1 < len(bloques) else fin
for i, s in enumerate(subs):
    if s["e"] is None: s["e"] = subs[i + 1]["s"]
for a, b in zip(subs, subs[1:]):
    if 0 < b["s"] - a["e"] < 0.5: a["e"] = b["s"]
DUR = round(fin + CIERRE, 3)

# mezcla: voz + transiciones suaves (0.07) + fondo de acordes muy bajo (0.035), igual que la plantilla
n = int((DUR + 0.2) * SR)
mez = np.zeros(n, np.float32)
for t0, x in pistas:
    i = int(t0 * SR); mez[i:i + len(x)] += x
rng = np.random.default_rng(1)
for b in bloques[1:]:
    m = int(0.7 * SR); r = rng.standard_normal(m).astype(np.float32)
    kk = np.linspace(90, 30, m).astype(int); c = np.cumsum(np.concatenate([[0], r])); w = np.zeros(m, np.float32)
    for q in range(m):
        z = max(0, q - kk[q]); w[q] = (c[q + 1] - c[z]) / (q + 1 - z)
    w *= np.sin(np.linspace(0, np.pi, m)) ** 2; w = w / np.abs(w).max() * 0.07
    i = int((b["s"] - 0.25) * SR); mez[i:i + m] += w
tt = np.arange(n) / SR
fondo = np.zeros(n, np.float32)
for ci, ac in enumerate([[146.83, 220.0, 293.66, 369.99], [130.81, 196.0, 261.63, 329.63]] * int(DUR // 16 + 2)):
    a0 = ci * 8.0
    if a0 > DUR: break
    msk = (tt >= a0) & (tt < a0 + 10); u = tt[msk] - a0
    env = np.minimum(1, u / 2) * np.minimum(1, np.maximum(0, (10 - u) / 2))
    for fr in ac: fondo[msk] += ((np.sin(2 * np.pi * fr * u) + 0.3 * np.sin(4 * np.pi * fr * u)) * env * 0.25).astype(np.float32)
fondo *= np.minimum(1, np.minimum(tt / 2, (DUR + 0.2 - tt) / 2)).astype(np.float32)
mez += fondo / np.abs(fondo).max() * 0.035
sf.write(os.path.join(T, "mezcla_cruda.wav"), mez / max(1, np.abs(mez).max() / 0.95), SR)

datos = dict(parte=N, duracion=DUR, fin=fin, audio="mezcla.wav", docs={}, bloques=bloques, subs=subs,
             cierre=dict(s=fin, titulo=G["cierre"]["titulo"], nota=G["cierre"]["nota"], subtitulo="sslabogados.com"),
             portada=G["portada"])
json.dump(datos, open(os.path.join(T, "datos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def srt(x):
    h, r = divmod(x, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)):03d}".replace(",1000", ",999")


with open(os.path.join(E, "subtitulos.srt"), "w", encoding="utf-8") as f:
    for i, s in enumerate(subs, 1): f.write(f"{i}\n{srt(s['s'])} --> {srt(s['e'])}\n{s['t']}\n\n")
with open(os.path.join(E, "lista_de_cortes.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["n", "final_inicio_s", "final_fin_s", "tipo_audio", "documento", "fuente", "escena", "motivo"])
    w.writerows(filas)
    w.writerow([len(filas) + 1, fin, DUR, "sin_voz", "cierre", "", "cierre", "Cierre de marca de 4 s, sin voz: mensaje, logo y dominio fijos hasta el final"])
with open(os.path.join(T, "frases_oidas.txt"), "w", encoding="utf-8") as f:
    for fid, txt, o, cob in oidos:
        ok = [norm(w) for w in txt.split()] == [norm(w) for w in o.split()]
        f.write(f"{fid}\n  guion: {txt}\n  oido:  {o}\n  {'OK' if ok else 'REVISAR'}  (palabras con marca: {cob:.0%})\n")
print(f"parte {N}: duracion {DUR} s, voz hasta {fin} s, {len(subs)} subtitulos, {len(bloques)} bloques, max sub {max(len(s['t']) for s in subs)} car")
print("REVISAR:", sum(1 for _, txt, o, _ in oidos if [norm(w) for w in txt.split()] != [norm(w) for w in o.split()]))
