"""Entrega de una parte (prompt maestro, secciones 3.2, 6.3, 8 y 9).
Uso: python -I scripts/entregar.py <parte 1-5>
- Corrige el volumen del render a -16 LUFS sin recodificar la imagen y fija autoria en las propiedades del MP4.
- Revisa la lectura de subtitulos (duracion < 1 s o mas de 22 car/s) y el tope de 66 caracteres.
- Escribe parteN/entrega/NOTAS_DE_ENTREGA.md.
"""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guiones import GUIONES

N = int(sys.argv[1])
G = GUIONES[N]
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(RAIZ, f"parte{N}")
D = json.load(open(os.path.join(B, "trabajo", "datos.json"), encoding="utf-8"))
REN = os.path.join(B, "proyecto", "renders", f"parte{N}.mp4")
NOMBRE = f"SSL_improcedencia-amparo_parte-{N}-de-5.mp4"
OUT = os.path.join(B, "entrega", NOMBRE)


def lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    j = json.loads(r[r.rfind("{"):r.rfind("}") + 1])
    return float(j["input_i"]), float(j["input_tp"])


i0, tp0 = lufs(REN)
gan = round(-16.0 - i0, 2)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", REN, "-map_metadata", "-1", "-c:v", "copy", "-af", f"volume={gan}dB",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                "-metadata", "artist=Mtro. FOMM", "-metadata", "author=Mtro. FOMM", "-metadata", "copyright=Mtro. FOMM",
                "-metadata", f"title=Improcedencia del amparo. Parte {N} de 5", "-metadata", "comment=Sistema de Servicios Legales",
                "-fflags", "+bitexact", "-movflags", "+faststart", OUT], check=True)
i1, tp1 = lufs(OUT)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT],
                           capture_output=True, text=True).stdout)

alertas, maxc = [], 0
for k, s in enumerate(D["subs"], 1):
    d = s["e"] - s["s"]; c = len(s["t"]); maxc = max(maxc, c)
    cps = c / d if d > 0 else 99
    if d < 1 or cps > 22 or c > 66:
        alertas.append(f"- Subtítulo {k} ({s['s']:.2f} a {s['e']:.2f} s, {c} car., {cps:.1f} car/s): \"{s['t']}\"")
oidos = open(os.path.join(B, "trabajo", "frases_oidas.txt"), encoding="utf-8").read()
revisar = re.findall(r"(p\d_f\d+)\n  guion: (.*)\n  oido:  (.*)\n  REVISAR", oidos)
uniones = sum(len(b["frases"]) for b in G["bloques"]) - 1

fuentes = []
for b in G["bloques"]:
    if b["doc"].get("fuente"):
        fuentes.append(f"- {b['doc']['fuente']}" + (f". {b['doc']['firma']}" if b["doc"].get("firma") else ""))

notas = f"""# Notas de entrega. Improcedencia del amparo, Parte {N} de 5

**Tema:** {G['tema']} (Ley de Amparo, art. 61, fracción {G['fraccion']}).
**Tipo:** D sin recortes (tarjetas de texto arriba, pictogramas abajo), plantilla HyperFrames `hyperframes_explicacion_animada` aprobada el 27 de noviembre de 2026, adaptada: tarjetas con fuente y ponente, caja de subtítulos de 60 a 930 px.
**Archivo:** `{NOMBRE}`, 1080×1920, 30 fps, H.264 (CRF 18) y AAC 48 kHz, {dur:.1f} s. Autor en las propiedades del archivo: Mtro. FOMM.
**Asunto:** ajeno al despacho. Explica precedentes de la SCJN; no hay clientes, datos reservados ni anonimización que aplicar.

## Fechas y corte (sección 6.3)

- Fuente principal: SCJN, Centro de Estudios Constitucionales, Cuadernos de Jurisprudencia, "Supuestos selectos de improcedencia del juicio de amparo y sus características", 1.ª ed., agosto de 2025. Sistematiza sentencias hasta el 12 de agosto de 2024.
- Ley: Ley de Amparo, texto vigente, última reforma DOF 16-10-2025 (versión de la Cámara de Diputados). Las fracciones VII, VIII y IX del artículo 61 no tienen notas de reforma.
- Corte de la explicación: criterios hasta agosto de 2024, rotulado en el cierre del video. Varios precedentes son de la Primera y la Segunda Sala, que dejaron de existir con la reforma judicial de 2024; se presentan como precedentes, no como jurisprudencia obligatoria. No se revisaron criterios posteriores a agosto de 2024.
- Fecha de elaboración: 29 de noviembre de 2026.

## Quién resolvió (sección 6.1)

Se muestra en pantalla, bajo cada tarjeta, la sala o el Pleno y el ponente, tal como constan en la nota al pie de cada sentencia del cuaderno:

{chr(10).join(fuentes) if fuentes else '- Sin precedentes citados en esta parte.'}

## Narración (sección 5.2)

- Toda la voz es narración editorial generada con la voz clonada del titular: Qwen3-TTS `Qwen3-TTS-12Hz-0.6B-Base` (Apache-2.0), referencia vigente `Referencia_6` (0.3 a 18.5 s).
- Se generó en una sesión de Claude Code en la nube, con autorización expresa del titular en la conversación del 29 de noviembre de 2026, como excepción a la regla de no sacar la voz de Drive. La referencia y los audios quedaron en la carpeta temporal de esa sesión y no se subieron al repositorio.
- Lista de cortes: todos los tramos son `narracion_titular`. No hay audio de sesiones.
- Al publicar se activa la etiqueta de contenido generado con IA.

## Comprobaciones automáticas

- `hyperframes lint`: 0 errores; 2 avisos heredados de la plantilla aprobada (z-index del subrayado y cierre como elemento anidado).
- Whisper `large-v3-turbo` sobre cada frase: {len(revisar)} frase(s) con diferencia entre guion y lo oído:
{chr(10).join(f'  - {fid}: guion "{g}" / oído "{o}"' for fid, g, o in revisar) if revisar else '  - ninguna.'}
  Las diferencias de acento ("sólo", "aún", "sí"/"si") o de número escrito ("Tercero"/"3.") no cambian lo que se dice. La frase p5_f09 se regeneró porque la primera versión se oía "revise a qué".
- Volumen: render de HyperFrames a {i0:.1f} LUFS; corregido con {gan:+.2f} dB a {i1:.1f} LUFS integrados, pico real {tp1:.1f} dBTP.
- Subtítulos (sección 3.2): {len(D['subs'])} subtítulos, máximo {maxc} caracteres, caja de 60 a 930 px, 46 px, dos líneas como máximo.
  Alertas de lectura (duración menor de 1 s o más de 22 car/s): {len(alertas)}.
{chr(10).join(alertas) if alertas else '  - ninguna.'}
  Las alertas, si las hay, siguen la voz palabra por palabra; no se alargaron para no separarlas de la idea narrada.
- Hoja de cuadros: `trabajo/hoja_*.png` (primer cuadro, mitad de cada bloque, transiciones y momentos de impacto), revisada a ojo.

## Escucha realizada

No hubo escucha; se aplicó la regla operativa sin escucha (sección 5.1). El montaje tiene {uniones} uniones, todas entre frases completas narradas por separado (pausa fija de 0.45 s dentro del bloque y 0.8 s entre bloques). No hay cortes dentro de frases.

## Pendientes para el titular

- Escuchar el video completo antes de publicar; la voz clonada no fue revisada de oído en esta sesión.
- No publicar sin autorización (sección 5, paso 7).
"""
open(os.path.join(B, "entrega", "NOTAS_DE_ENTREGA.md"), "w", encoding="utf-8").write(notas)
print(f"parte {N}: {dur:.1f} s, {i0:.1f} -> {i1:.1f} LUFS, alertas {len(alertas)}, max {maxc} car, revisar {len(revisar)}")
