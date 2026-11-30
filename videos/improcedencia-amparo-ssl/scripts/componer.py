"""Genera el proyecto HyperFrames (tipo D) desde parteN/trabajo/datos.json.
Basado en 03_Videos/plantillas/hyperframes_explicacion_animada/scripts/componer.py. Cambios para esta serie (sin recortes):
tarjetas con fuente y ponente en el panel superior, ancla "dest" para el destacado, caja de subtitulos de 60 a 930 px
(prompt maestro, seccion 3.2) y nota de fecha de corte en el cierre.
Uso: python -I scripts/componer.py <parte 1-5>
Salida: proyecto/index.html (raiz 1080x1920), proyecto/compositions/bNN.html (un bloque por subcomposicion),
proyecto/compositions/subtitulos.html, proyecto/DESIGN.md y proyecto/portada/index.html.
Movimiento: PROMPT_VIDEOS_EXPLICACION_ANIMADA.md seccion 5.1; paleta y tipografia: prompt maestro seccion 1.
"""
import html, json, os, shutil, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(RAIZ, f"parte{int(sys.argv[1])}")
PR = os.path.join(BASE, "proyecto")
PLANT = os.path.join(RAIZ, "assets")
D = json.load(open(os.path.join(BASE, "trabajo", "datos.json"), encoding="utf-8"))
MAG, AZ, NEG, GR, FON = "#E72A7C", "#91D8F7", "#111111", "#3A3A3A", "#F4F6F8"
H = lambda s: html.escape(str(s))
for sub in ("compositions", "docs", "portada"):
    os.makedirs(os.path.join(PR, sub), exist_ok=True)
for f in ("logo-barra.png", "logo-vertical.png"):
    shutil.copy(os.path.join(PLANT, f), os.path.join(PR, f))
for img in D["docs"]:
    shutil.copy(os.path.join(BASE, "trabajo", "recortes", img), os.path.join(PR, "docs", img))

CSS = f"""
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1920px; overflow:hidden; background:{FON}; }}
#raiz {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Montserrat",sans-serif; background:{FON}; }}
.bar {{ position:absolute; top:120px; left:0; width:1080px; height:100px; background:#fff; border-bottom:6px solid {MAG};
  display:flex; align-items:center; justify-content:space-between; padding:0 50px; z-index:30; }}
.bar span {{ font-weight:700; font-size:30px; color:{NEG}; }}
.panel-doc {{ position:absolute; top:226px; left:0; width:1080px; height:634px; background:#fff; }}
.panel-esc {{ position:absolute; top:1010px; left:0; width:1080px; height:690px; background:{FON}; overflow:hidden; }}
.franja {{ position:absolute; top:860px; left:0; width:1080px; height:150px; background:{NEG}; z-index:20; }}
.pie {{ position:absolute; top:1700px; left:0; width:1080px; height:220px; background:{FON}; z-index:20; }}
.avance {{ position:absolute; top:1692px; left:0; width:1080px; height:8px; background:{MAG}; transform-origin:left center; transform:scaleX(0); z-index:21; }}
.rombo {{ position:absolute; width:120px; height:120px; transform:rotate(45deg); opacity:.10; }}
.barrido {{ position:absolute; left:0; width:1080px; transform:scaleY(0); z-index:19; }}
.bloque {{ position:absolute; left:0; top:0; width:1080px; height:1920px; }}
.zd {{ position:absolute; top:226px; left:0; width:1080px; height:634px; overflow:hidden; }}
.ze {{ position:absolute; top:1010px; left:0; width:1080px; height:682px; overflow:hidden; }}
.tag {{ display:inline-block; white-space:nowrap; flex-shrink:0; background:{MAG}; color:#fff; font-weight:800; font-size:28px; padding:8px 20px; letter-spacing:1.5px; text-transform:uppercase; }}
.fuente {{ font-weight:500; font-size:22px; line-height:1.2; color:{GR}; }}
.cab {{ position:absolute; top:22px; left:50px; right:50px; display:flex; align-items:center; gap:18px; }}
.ventana {{ position:absolute; left:50px; width:980px; overflow:hidden; border:3px solid {AZ}; background:#fff; }}
.zoom {{ position:relative; transform-origin:50% 0%; }}
.zoom img {{ display:block; position:relative; width:974px; mix-blend-mode:multiply; }}
.hl {{ position:absolute; background:{MAG}; opacity:.28; transform:scaleX(0); transform-origin:left center; }}
.firma {{ position:absolute; left:50px; right:50px; bottom:14px; font-weight:500; font-size:24px; line-height:1.25; color:{GR}; }}
.firma b {{ font-weight:700; color:{NEG}; }}
.tarjeta {{ position:absolute; inset:0; padding:40px 70px 150px; display:flex; flex-direction:column; justify-content:center; gap:22px; }}
.tarjeta h1 {{ font-weight:800; font-size:84px; line-height:1.06; color:{NEG}; }}
.tarjeta h1 .w, .tarjeta h2 .w {{ display:inline-block; }}
.tarjeta h2 {{ font-weight:800; font-size:64px; line-height:1.1; color:{MAG}; position:relative; isolation:isolate; align-self:flex-start; }}
.tarjeta h2 .sub {{ position:absolute; left:-6px; right:-6px; bottom:4px; height:24px; background:{AZ}; opacity:.6; z-index:-1; transform:scaleX(0); transform-origin:left center; }}
.lbl {{ position:absolute; top:26px; left:50px; }}
.texto {{ position:absolute; left:50px; width:830px; top:500px; text-align:center; font-weight:800; font-size:48px; line-height:1.12; color:{NEG}; }}
.rot {{ position:absolute; text-align:center; font-weight:700; font-size:30px; line-height:1.15; color:{NEG}; }}
.card {{ position:absolute; background:#fff; box-shadow:0 14px 30px rgba(17,17,17,.12); }}
.card .hd {{ height:64px; }}
.num {{ font-weight:800; color:{NEG}; text-align:center; font-variant-numeric:tabular-nums; }}
.uni {{ font-weight:700; font-size:32px; color:{GR}; text-align:center; }}
.pill {{ position:absolute; background:{MAG}; color:#fff; font-weight:800; font-size:26px; padding:6px 16px; border-radius:30px; white-space:nowrap; }}
.sello {{ position:absolute; border:8px solid {MAG}; color:{MAG}; font-weight:800; font-size:44px; padding:6px 16px; transform:rotate(-12deg); background:rgba(255,255,255,.88); white-space:nowrap; }}
.onda {{ position:absolute; width:40px; height:40px; border:6px solid {MAG}; border-radius:50%; opacity:0; }}
.caja {{ position:absolute; background:#fff; border:5px solid #c9d0d6; display:flex; align-items:center; justify-content:center; text-align:center;
  font-weight:800; font-size:34px; line-height:1.1; color:{NEG}; padding:10px; }}
.subs {{ position:absolute; top:860px; left:0; width:1080px; height:150px; z-index:22; }}
.cap {{ position:absolute; left:60px; width:870px; top:0; height:150px; display:flex; align-items:center; justify-content:center; text-align:center;
  font-weight:700; font-size:46px; line-height:1.18; color:#fff; opacity:0; }}
.cap span {{ display:inline-block; opacity:.45; }}
.cap span.em {{ color:{MAG}; margin:0 .22em; }}
.cierre {{ position:absolute; inset:0; background:#fff; z-index:40; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:44px; padding:120px 80px 220px; }}
.cierre .msg {{ font-weight:800; font-size:88px; line-height:1.08; color:{NEG}; text-align:center; }}
.cierre .msg .w {{ display:inline-block; }}
.cierre .raya {{ width:420px; height:14px; background:{MAG}; }}
.cierre .logo {{ width:600px; }}
.cierre .nota {{ font-weight:500; font-size:30px; color:{GR}; text-align:center; line-height:1.3; }}
.cierre .dom {{ font-weight:700; font-size:48px; color:{NEG}; margin-top:-10px; }}
"""


def palabras_html(txt, cls="w"):
    return " ".join(f'<span class="{cls}">{H(w)}</span>' for w in txt.split())


# ---------------- panel de documentos ----------------
def doc_html(b, bid, dur):
    d, A = b["doc"], b["anclas"]
    if "img" not in d:  # tarjeta
        dest = f'<h2 id="{bid}-h2"><span class="sub" id="{bid}-sub"></span>{H(d["destacado"])}</h2>' if d.get("destacado") else ""
        pie = ""
        if d.get("fuente"):
            pie = (f'<div class="firma" id="{bid}-firma"><b>{H(d["fuente"])}</b>'
                   + (f'<br>{H(d["firma"])}' if d.get("firma") else "") + '</div>')
        h = f'''<div class="tarjeta"><div><span class="tag" id="{bid}-tag">{H(d["etiqueta"])}</span></div>
<h1 id="{bid}-h1">{palabras_html(d["titulo"])}</h1>{dest}</div>{pie}'''
        primero = bid == "b01"
        js = (f'tl.from("#{bid}-tag",{{x:-70,opacity:0,duration:.35,ease:"expo.out"}},.12);' if not primero else "")
        sel = f"#{bid}-h1 .w" + (":not(:nth-child(-n+2))" if primero else "")
        js += f'tl.from("{sel}",{{y:70,opacity:0,duration:.45,ease:"power4.out",stagger:.085}},{.05 if primero else .25});'
        if dest:
            td = A.get("dest", A.get("izq", 1.3))
            js += (f'tl.from("#{bid}-h2",{{scale:1.25,opacity:0,duration:.5,ease:"back.out(2)",transformOrigin:"0% 50%"}},{max(.3, td - .2):.2f});'
                   f'tl.to("#{bid}-sub",{{scaleX:1,duration:.45,ease:"power2.out"}},{max(.5, td):.2f});')
        if pie:
            js += f'tl.from("#{bid}-firma",{{x:36,opacity:0,duration:.45,ease:"power2.out"}},.7);'
        return h, js
    m = D["docs"][d["img"]]
    s = 974 / m["w"]
    hd = m["h"] * s
    win = 634 - 100 - (100 if d.get("firma") else 24)
    alto = min(win, hd + 6)
    top = 100 + (win - alto) / 2 if hd + 6 < win else 100
    cajas = ""
    hls = []
    for k, r in enumerate(m.get("resaltes", [])):
        for j, c in enumerate(r["cajas"]):
            cajas += f'<div class="hl" id="{bid}-hl{k}-{j}" style="left:{c[0]*s:.0f}px;top:{c[1]*s:.0f}px;width:{(c[2]-c[0])*s:.0f}px;height:{(c[3]-c[1])*s:.0f}px;"></div>'
        hls.append((k, len(r["cajas"]), r["cajas"][0][1] * s))
    firma = f'<div class="firma" id="{bid}-firma"><b>Firmó:</b> {H(d["firma"])}</div>' if d.get("firma") else ""
    h = f'''<div class="cab"><span class="tag" id="{bid}-tag">{H(d["etiqueta"])}</span><span class="fuente" id="{bid}-src">{H(d["fuente"])}</span></div>
<div class="ventana" id="{bid}-win" style="top:{top:.0f}px;height:{alto:.0f}px;"><div id="{bid}-mov" data-layout-allow-overflow><div class="zoom" id="{bid}-zoom">{cajas}
<img src="../docs/{d["img"]}" alt=""></div></div></div>{firma}'''
    js = (f'tl.from("#{bid}-tag",{{x:-70,opacity:0,duration:.32,ease:"expo.out"}},.12);'
          f'tl.from("#{bid}-src",{{opacity:0,duration:.5,ease:"sine.out"}},.3);'
          f'tl.from("#{bid}-win",{{y:46,opacity:0,duration:.5,ease:"power3.out"}},.18);'
          f'tl.fromTo("#{bid}-zoom",{{scale:1}},{{scale:1.03,duration:{max(1, dur - .3):.2f},ease:"sine.inOut"}},.2);')
    if firma:
        js += f'tl.from("#{bid}-firma",{{x:36,opacity:0,duration:.45,ease:"power2.out"}},.55);'
    # desplazamiento al ritmo de la lectura: se detiene en cada resaltado
    maxoff = hd * 1.03 - alto
    t_prev, off_prev = .9, 0
    for k, nlin, ytop in hls:
        ta = A.get(f"hl{k}", .9 + k)
        if maxoff > 4:
            off = max(0, min(maxoff, ytop * 1.03 - alto * .3))
            if abs(off - off_prev) > 2 and ta - .3 > t_prev:
                js += f'tl.to("#{bid}-mov",{{y:{-off:.0f},duration:{ta - .3 - t_prev:.2f},ease:"sine.inOut"}},{t_prev:.2f});'
                t_prev, off_prev = ta - .3, off
            elif abs(off - off_prev) > 2:
                js += f'tl.to("#{bid}-mov",{{y:{-off:.0f},duration:.3,ease:"sine.inOut"}},{max(.2, ta - .35):.2f});'
                t_prev, off_prev = ta, off
        for j in range(nlin):
            js += f'tl.to("#{bid}-hl{k}-{j}",{{scaleX:1,duration:.35,ease:"power2.out"}},{ta + j * .3:.2f});'
        t_prev = max(t_prev, ta + nlin * .3)
    if maxoff > 4 and off_prev < maxoff - 2 and dur - .6 > t_prev:
        js += f'tl.to("#{bid}-mov",{{y:{-maxoff:.0f},duration:{dur - .6 - t_prev:.2f},ease:"sine.inOut"}},{t_prev:.2f});'
    return h, js


# ---------------- pictogramas ----------------
JUZGADO = f'''<svg width="240" height="200" viewBox="0 0 220 180"><polygon points="110,8 210,58 10,58" fill="#fff" stroke="{NEG}" stroke-width="6" stroke-linejoin="round"/>
<rect x="10" y="58" width="200" height="12" fill="{MAG}"/><rect x="24" y="78" width="20" height="70" fill="#fff" stroke="{NEG}" stroke-width="5"/>
<rect x="72" y="78" width="20" height="70" fill="#fff" stroke="{NEG}" stroke-width="5"/><rect x="120" y="78" width="20" height="70" fill="#fff" stroke="{NEG}" stroke-width="5"/>
<rect x="168" y="78" width="20" height="70" fill="#fff" stroke="{NEG}" stroke-width="5"/><rect x="4" y="150" width="212" height="22" fill="{NEG}"/></svg>'''


def figura(color):
    c = {"magenta": MAG, "azul": AZ}.get(color, NEG)
    return (f'<svg width="170" height="210" viewBox="0 0 170 210"><circle cx="85" cy="52" r="40" fill="{c}"/>'
            f'<path d="M15 205 Q15 110 85 110 Q155 110 155 205 Z" fill="{c}"/></svg>')


def flecha(bid, x0, x1, y, nombre="fl"):
    largo = x1 - x0
    return (f'<svg style="position:absolute;left:{x0}px;top:{y - 30}px" width="{largo + 10}" height="60" viewBox="0 0 {largo + 10} 60">'
            f'<path id="{bid}-{nombre}" d="M4 30 L{largo - 20} 30" stroke="{NEG}" stroke-width="8" stroke-linecap="round" fill="none" stroke-dasharray="{largo}" stroke-dashoffset="{largo}"/>'
            f'<path id="{bid}-{nombre}p" d="M{largo - 34} 12 L{largo - 4} 30 L{largo - 34} 48" stroke="{NEG}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="0"/></svg>')


def contador(sel, n, t, dur=1.1):
    return (f'tl.set("{sel}",{{opacity:0}},0);tl.set("{sel}",{{opacity:1}},{t:.2f});'
            f'tl.fromTo("{sel}",{{innerText:0}},{{innerText:{n},snap:{{innerText:1}},duration:{dur},ease:"power2.out"}},{t:.2f});'
            f'tl.fromTo("{sel}",{{scale:1}},{{scale:1.08,duration:.14,ease:"power2.out",yoyo:true,repeat:1}},{t + dur:.2f});')


def esc_html(b, bid, dur):
    e, A = b["esc"], b["anclas"]
    a = lambda k, dflt: A.get(k, dflt)
    h = f'<div class="lbl"><span class="tag" id="{bid}-elbl">{H(e["etiqueta"])}</span></div>'
    js = "" if bid == "b01" else f'tl.from("#{bid}-elbl",{{x:-60,opacity:0,duration:.3,ease:"expo.out"}},.15);'
    txt = e.get("texto")
    tp = e["tipo"]
    if tp == "resolucion":
        neg = e["sello"] in ("NEGADO", "SOBRESEÍDO", "INFUNDADA", "DESECHADA")
        h += (f'<div id="{bid}-juz" style="position:absolute;left:80px;top:170px">{JUZGADO}'
              f'<div class="rot" style="left:-20px;width:280px;top:210px">{H(e["organo"])}</div></div>'
              f'<div class="card" id="{bid}-pap" style="left:420px;top:110px;width:320px;height:390px;border-top:14px solid {AZ};padding:26px">'
              f'<div style="font-weight:800;font-size:32px;color:{NEG}">{H(e["documento"])}</div>'
              + "".join(f'<div style="height:12px;background:#dfe4e8;border-radius:6px;margin-top:20px;width:{w}%"></div>' for w in (100, 82, 100, 64, 90, 70))
              + f'<div class="onda" id="{bid}-onda" style="left:140px;top:200px"></div><div class="sello" data-layout-allow-overflow id="{bid}-sello" style="left:18px;top:170px">{H(e["sello"])}</div></div>')
        ts = a("sello", 1.2)
        js += (f'tl.from("#{bid}-juz",{{scale:.7,opacity:0,duration:.5,ease:"back.out(1.4)",transformOrigin:"50% 100%"}},.25);'
               f'tl.from("#{bid}-pap",{{y:130,rotation:5,opacity:0,duration:.55,ease:"power3.out"}},.5);')
        if neg:
            js += f'tl.from("#{bid}-sello",{{scale:1.6,opacity:0,duration:.35,ease:"power3.out"}},{ts:.2f});'
        else:
            js += (f'tl.from("#{bid}-sello",{{scale:2.6,opacity:0,duration:.28,ease:"power4.in"}},{ts - .28:.2f});'
                   f'tl.fromTo("#{bid}-onda",{{scale:.5,opacity:.8}},{{scale:9,opacity:0,duration:.6,ease:"expo.out"}},{ts:.2f});'
                   f'tl.fromTo("#{bid}-pap",{{x:0}},{{x:6,duration:.05,ease:"none",yoyo:true,repeat:3}},{ts:.2f});')
    elif tp == "plazo":
        col = AZ if e.get("icono") == "reloj" else MAG
        h += (f'<div class="card" id="{bid}-cal" style="left:285px;top:105px;width:360px;height:340px">'
              f'<div class="hd" style="background:{col};position:relative">'
              f'<div style="position:absolute;left:80px;top:-18px;width:16px;height:44px;border-radius:8px;background:{NEG}"></div>'
              f'<div style="position:absolute;right:80px;top:-18px;width:16px;height:44px;border-radius:8px;background:{NEG}"></div></div>'
              f'<div class="num" id="{bid}-num" style="font-size:190px;line-height:270px">{e["n"]}</div></div>'
              f'<div class="uni" id="{bid}-uni" style="position:absolute;left:50px;width:830px;top:462px">{H(e["unidad"])}</div>')
        if e.get("icono") == "reloj":
            h += (f'<svg id="{bid}-rel" style="position:absolute;left:600px;top:70px" width="110" height="110" viewBox="0 0 110 110">'
                  f'<circle cx="55" cy="55" r="48" fill="#fff" stroke="{AZ}" stroke-width="8"/>'
                  f'<line id="{bid}-agu" x1="55" y1="55" x2="55" y2="20" stroke="{NEG}" stroke-width="7" stroke-linecap="round"/></svg>')
        tc = a("cuenta", 1.0)
        js += (f'tl.from("#{bid}-cal",{{y:90,scale:.85,opacity:0,duration:.5,ease:"back.out(1.5)"}},.3);'
               f'tl.from("#{bid}-uni",{{opacity:0,y:20,duration:.4,ease:"power2.out"}},{tc + .2:.2f});' + contador(f"#{bid}-num", e["n"], tc))
        if e.get("icono") == "reloj":
            js += (f'tl.from("#{bid}-rel",{{scale:0,duration:.4,ease:"back.out(2)"}},.6);'
                   f'tl.to("#{bid}-agu",{{rotation:720,svgOrigin:"55 55",duration:{max(1.5, dur - 1.2):.2f},ease:"power1.inOut"}},.8);')
    elif tp == "plazo_vs":
        for lado, x, col in (("izq", 75, AZ), ("der", 505, MAG)):
            c = e[lado]
            h += (f'<div id="{bid}-{lado}" style="position:absolute;left:{x}px;top:95px;width:350px">'
                  f'<div class="rot" style="position:relative;width:350px;margin-bottom:14px">{H(c["rotulo"])}</div>'
                  f'<div class="card" style="position:relative;width:350px;height:300px"><div class="hd" style="background:{col}"></div>'
                  f'<div class="num" id="{bid}-{lado}n" style="font-size:150px;line-height:200px">{c["n"]}</div>'
                  f'<div class="uni" style="margin-top:-24px">{H(c["unidad"])}</div></div></div>')
        h += f'<div id="{bid}-vs" style="position:absolute;left:428px;top:270px;width:70px;height:70px;border-radius:50%;background:{NEG};color:#fff;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center">vs</div>'
        ti, td = a("izq", .8), a("der", 2.5)
        js += (f'tl.from("#{bid}-izq",{{x:-120,opacity:0,duration:.45,ease:"expo.out"}},.05);' + contador(f"#{bid}-izqn", e["izq"]["n"], max(.2, ti - .3), .9)
               + f'tl.from("#{bid}-vs",{{scale:0,duration:.35,ease:"back.out(2.5)"}},{max(.6, td - .9):.2f});'
               f'tl.from("#{bid}-der",{{x:140,opacity:0,duration:.45,ease:"power3.out"}},{max(.8, td - .6):.2f});' + contador(f"#{bid}-dern", e["der"]["n"], td, 1.3))
    elif tp == "actores":
        xs = [110, 590]
        for i, ac in enumerate(e["actores"]):
            h += (f'<div id="{bid}-a{i}" style="position:absolute;left:{xs[i]}px;top:150px;width:220px;text-align:center">{figura(ac["color"])}'
                  f'<div class="rot" style="position:relative;width:260px;margin-left:-20px;margin-top:10px">{H(ac["rol"])}</div></div>')
            if ac.get("marca"):
                h += f'<div class="pill" id="{bid}-m{i}" style="left:{xs[i] + 20}px;top:96px">{H(ac["marca"])}</div>'
        if e.get("accion"):
            h += flecha(bid, 330, 590, 270) + f'<div class="rot" id="{bid}-acc" style="left:300px;width:330px;top:150px;font-size:28px;color:{MAG}">{H(e["accion"])}</div>'
        js += (f'tl.from("#{bid}-a0",{{x:-90,opacity:0,duration:.45,ease:"power3.out"}},{max(.25, a("a0", .4) - .25):.2f});'
               f'tl.from("#{bid}-a1",{{scale:.6,opacity:0,duration:.45,ease:"back.out(1.6)",transformOrigin:"50% 100%"}},{max(.6, a("a1", 1.4) - .25):.2f});')
        for i, ac in enumerate(e["actores"]):
            if ac.get("marca"):
                js += f'tl.from("#{bid}-m{i}",{{y:-30,scale:.5,opacity:0,duration:.35,ease:"back.out(2.2)"}},{a("m" + str(i), 1.5 + i):.2f});'
        if e.get("accion"):
            tf = a("flecha", 1.0)
            js += (f'tl.to("#{bid}-fl",{{strokeDashoffset:0,duration:.5,ease:"power2.inOut"}},{tf:.2f});'
                   f'tl.to("#{bid}-flp",{{opacity:1,duration:.15}},{tf + .45:.2f});'
                   f'tl.from("#{bid}-acc",{{y:20,opacity:0,duration:.4,ease:"sine.out"}},{tf + .1:.2f});')
    elif tp == "balanza":
        h += (f'<svg id="{bid}-bal" style="position:absolute;left:85px;top:95px" width="760" height="300" viewBox="0 0 760 300">'
              f'<rect x="372" y="70" width="16" height="200" fill="{NEG}"/><rect x="300" y="262" width="160" height="18" rx="6" fill="{NEG}"/>'
              f'<circle cx="380" cy="70" r="16" fill="{MAG}"/>'
              f'<g id="{bid}-viga"><rect x="70" y="64" width="620" height="12" rx="6" fill="{NEG}"/></g></svg>')
        for lado, x, col in (("pi", 85 + 20, AZ), ("pd", 85 + 580, MAG)):
            h += (f'<div id="{bid}-{lado}" style="position:absolute;left:{x}px;top:{95 + 70}px;width:120px;height:150px">'
                  f'<div style="position:absolute;left:58px;top:0;width:4px;height:90px;background:{NEG}"></div>'
                  f'<div style="position:absolute;left:0;top:90px;width:120px;height:26px;border-radius:0 0 60px 60px;background:{NEG}"></div>'
                  f'<div id="{bid}-{lado}w" style="position:absolute;left:30px;top:52px;width:60px;height:40px;background:{col}"></div></div>')
        h += (f'<div class="rot" id="{bid}-li" style="left:20px;width:320px;top:420px;font-size:29px">{H(e["izquierda"])}</div>'
              f'<div class="rot" id="{bid}-ld" style="left:560px;width:320px;top:420px;font-size:29px">{H(e["derecha"])}</div>')
        inc = e.get("inclinacion", 0)
        ang, dy = 5.5 * inc, 30 * inc
        tg = a("gira", 3)
        js += (f'tl.from("#{bid}-bal",{{y:60,opacity:0,duration:.5,ease:"power3.out"}},.25);'
               f'tl.from(["#{bid}-pi","#{bid}-pd"],{{opacity:0,duration:.4,ease:"sine.out"}},.45);'
               f'tl.from("#{bid}-piw",{{y:-220,opacity:0,duration:.45,ease:"power2.in"}},{a("izq", 1):.2f});'
               f'tl.from("#{bid}-li",{{x:-40,opacity:0,duration:.4,ease:"power3.out"}},{a("izq", 1):.2f});'
               f'tl.from("#{bid}-pdw",{{y:-220,opacity:0,duration:.45,ease:"power2.in"}},{a("der", 2):.2f});'
               f'tl.from("#{bid}-ld",{{x:40,opacity:0,duration:.4,ease:"power3.out"}},{a("der", 2):.2f});'
               f'tl.to("#{bid}-viga",{{rotation:{ang},svgOrigin:"380 70",duration:.9,ease:"power3.inOut"}},{tg:.2f});'
               f'tl.to(["#{bid}-pi","#{bid}-li"],{{y:{-dy},duration:.9,ease:"power3.inOut"}},{tg:.2f});'
               f'tl.to(["#{bid}-pd","#{bid}-ld"],{{y:{dy},duration:.9,ease:"power3.inOut"}},{tg:.2f});')
    elif tp == "firmeza":
        h += (f'<div id="{bid}-cand" style="position:absolute;left:325px;top:80px;width:280px;height:400px">'
              f'<svg id="{bid}-arco" style="position:absolute;left:0;top:0" width="280" height="240" viewBox="0 0 280 240">'
              f'<path d="M70 230 L70 110 A70 70 0 0 1 210 110 L210 230" stroke="{NEG}" stroke-width="30" fill="none"/></svg>'
              f'<div style="position:absolute;left:0;top:170px;width:280px;height:220px;background:{MAG};border-radius:18px"></div>'
              f'<div style="position:absolute;left:122px;top:240px;width:36px;height:70px;border-radius:18px;background:{NEG}"></div>'
              f'<div class="onda" id="{bid}-onda" style="left:120px;top:260px;border-color:{AZ}"></div></div>')
        tc = a("cierra", 1.5)
        js += (f'tl.from("#{bid}-cand",{{y:80,opacity:0,duration:.5,ease:"power3.out"}},.25);'
               f'tl.fromTo("#{bid}-arco",{{y:-70}},{{y:0,duration:.2,ease:"power4.in"}},{tc - .2:.2f});'
               f'tl.fromTo("#{bid}-onda",{{scale:.5,opacity:.9}},{{scale:9,opacity:0,duration:.6,ease:"expo.out"}},{tc:.2f});')
    elif tp == "instancias":
        h += (f'<div class="caja" id="{bid}-p0" style="left:60px;top:160px;width:300px;height:150px">{H(e["pasos"][0])}</div>'
              f'<div class="caja" id="{bid}-p1" style="left:560px;top:160px;width:320px;height:150px">{H(e["pasos"][1])}</div>'
              + flecha(bid, 370, 552, 235) +
              f'<div class="rot" id="{bid}-acc" style="left:330px;width:260px;top:90px;font-size:26px;color:{MAG}">{H(e["flecha"])}</div>'
              f'<div class="pill" id="{bid}-est" style="left:600px;top:338px">{H(e["estado"])}</div>')
        tp1 = a("p1", 2)
        js += (f'tl.from("#{bid}-p0",{{x:-100,opacity:0,duration:.45,ease:"expo.out"}},{max(.25, a("p0", .5) - .2):.2f});'
               f'tl.to("#{bid}-fl",{{strokeDashoffset:0,duration:.5,ease:"power2.inOut"}},{a("flecha", 1.5):.2f});'
               f'tl.to("#{bid}-flp",{{opacity:1,duration:.15}},{a("flecha", 1.5) + .45:.2f});'
               f'tl.from("#{bid}-acc",{{y:20,opacity:0,duration:.4,ease:"sine.out"}},{a("flecha", 1.5) + .1:.2f});'
               f'tl.from("#{bid}-p1",{{scale:.7,opacity:0,duration:.5,ease:"back.out(1.5)"}},{tp1:.2f});'
               f'tl.to("#{bid}-p1",{{borderColor:"{MAG}",duration:.4,ease:"power2.out"}},{tp1 + .4:.2f});'
               f'tl.from("#{bid}-est",{{scale:.4,opacity:0,duration:.4,ease:"back.out(2)"}},{a("estado", 3):.2f});')
    if txt:
        h += f'<div class="texto" id="{bid}-txt">{H(txt)}</div>'
        js += f'tl.from("#{bid}-txt",{{y:40,opacity:0,duration:.45,ease:"back.out(1.4)"}},{a("texto", 1.6):.2f});'
    return h, js


# ---------------- bloques ----------------
bloques_root = ""
for i, b in enumerate(D["bloques"]):
    bid = f"b{i + 1:02d}"
    dur = round(b["e"] - b["s"], 3)
    dh, dj = doc_html(b, bid, dur)
    eh, ej = esc_html(b, bid, dur)
    comp = f'''<template id="{bid}-template">
<div data-composition-id="{bid}" data-width="1080" data-height="1920" class="bloque">
<div class="zd">{dh}</div>
<div class="ze">{eh}</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<script>
(function(){{
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{dj}
{ej}
window.__timelines["{bid}"] = tl;
}})();
</script>
</div>
</template>
'''
    open(os.path.join(PR, "compositions", bid + ".html"), "w", encoding="utf-8").write(comp)
    bloques_root += (f'<div id="el-{bid}" class="bloque" data-composition-id="{bid}" data-composition-src="compositions/{bid}.html" '
                     f'data-start="{b["s"]}" data-duration="{dur}" data-track-index="2"></div>\n')

# ---------------- subtitulos ----------------
caps, cjs = "", ""
for i, s in enumerate(D["subs"]):
    caps += f'<div class="cap" id="c{i}"><div>' + " ".join(
        f'<span class="{"em" if p.get("e") else ""}">{H(p["w"])}</span>' for p in s["p"]) + "</div></div>"
    cjs += f'tl.set("#c{i}",{{opacity:1}},{s["s"]});tl.set("#c{i}",{{opacity:0}},{s["e"]});'
    for j, p in enumerate(s["p"]):
        cjs += (f'tl.to("#c{i} span:nth-child({j + 1})",{{opacity:1,{"scale:1.06," if p.get("e") else ""}duration:.12,ease:"power2.out"}},{p["s"]});')
open(os.path.join(PR, "compositions", "subtitulos.html"), "w", encoding="utf-8").write(f'''<template id="subtitulos-template">
<div data-composition-id="subtitulos" data-width="1080" data-height="1920" class="bloque">
<div class="subs">{caps}</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<script>
(function(){{
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{cjs}
window.__timelines["subtitulos"] = tl;
}})();
</script>
</div>
</template>
''')

# ---------------- raiz: transiciones, avance, ambiente, cierre ----------------
FIN, DUR = D["fin"], D["duracion"]
rjs = f'tl.to("#avance",{{scaleX:1,duration:{FIN},ease:"none"}},0);'
for k, (x, y, col, dx) in enumerate([(60, 1200, AZ, 80), (860, 1420, MAG, -70), (420, 1600, AZ, 60)]):
    rjs += f'tl.to("#rombo{k}",{{x:{dx},rotation:{45 + 20 * (1 if dx > 0 else -1)},duration:{FIN:.2f},ease:"sine.inOut"}},0);'
for b in D["bloques"][1:]:
    T0 = b["s"]
    tema = b["transicion"] == "tema"
    for el, col in (("#barr-doc", MAG if tema else "#ffffff"), ("#barr-esc", MAG if tema else FON)):
        rjs += (f'tl.set("{el}",{{transformOrigin:"50% 0%",backgroundColor:"{col}",borderBottomColor:"{MAG}"}},{T0 - .26:.3f});'
                f'tl.fromTo("{el}",{{scaleY:0}},{{scaleY:1,duration:.22,ease:"power4.in",immediateRender:false}},{T0 - .22:.3f});'
                f'tl.set("{el}",{{transformOrigin:"50% 100%"}},{T0:.3f});'
                f'tl.to("{el}",{{scaleY:0,duration:{.34 if tema else .28},ease:"power4.out"}},{T0 + .02:.3f});')
C = D["cierre"]
# cierre: todo completo antes de 1.5 s y fijo hasta el ultimo cuadro (sin salida)
rjs += (f'tl.from("#cierre",{{opacity:0,duration:.4,ease:"sine.inOut"}},{FIN:.3f});'
        f'tl.from("#cierre .msg .w",{{y:50,opacity:0,duration:.4,ease:"power3.out",stagger:.05}},{FIN + .15:.3f});'
        f'tl.fromTo("#cierre .raya",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"expo.out"}},{FIN + .6:.3f});'
        f'tl.from("#cierre .logo",{{y:40,opacity:0,duration:.5,ease:"power2.out"}},{FIN + .7:.3f});'
        f'tl.from("#cierre .dom",{{y:20,opacity:0,duration:.4,ease:"back.out(1.6)"}},{FIN + 1.0:.3f});'
        f'tl.from("#cierre .nota",{{opacity:0,duration:.4,ease:"sine.out"}},{FIN + 1.1:.3f});')
index = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="raiz" data-composition-id="video" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<div class="panel-doc"></div>
<div class="panel-esc"><div class="rombo" id="rombo0" style="left:60px;top:190px;background:{AZ}"></div>
<div class="rombo" id="rombo1" style="left:860px;top:410px;background:{MAG}"></div><div class="rombo" id="rombo2" style="left:420px;top:590px;background:{AZ}"></div></div>
{bloques_root}
<div class="barrido" id="barr-doc" style="top:226px;height:634px;border-bottom:8px solid {MAG}"></div>
<div class="barrido" id="barr-esc" style="top:1010px;height:682px;border-bottom:8px solid {MAG}"></div>
<div class="franja"></div>
<div id="el-subs" class="bloque" data-composition-id="subtitulos" data-composition-src="compositions/subtitulos.html" data-start="0" data-duration="{FIN}" data-track-index="3"></div>
<div class="bar"><img src="logo-barra.png" width="387" height="80" alt=""><span>sslabogados.com</span></div>
<div class="avance" id="avance"></div>
<div class="pie"></div>
<div class="cierre clip" id="cierre" data-start="{FIN}" data-duration="{round(DUR - FIN, 3)}" data-track-index="4">
<div class="msg">{palabras_html(C["titulo"])}</div><div class="raya"></div><img class="logo" src="logo-vertical.png" alt=""><div class="dom">{H(C["subtitulo"])}</div><div class="nota">{H(C.get("nota", ""))}</div></div>
<audio id="voz" data-start="0" data-duration="{DUR}" data-track-index="0" src="mezcla.wav" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{rjs}
window.__timelines["video"] = tl;
</script>
</body></html>
'''
open(os.path.join(PR, "index.html"), "w", encoding="utf-8").write(index)

DESIGN = f"""# DESIGN.md (SSL, tipo D)

## Style Prompt
Explicación jurídica para personas: documentos reales arriba y pictogramas planos abajo. Movimiento vivo pero serio,
sin efectos de victoria. Reglas completas en el prompt maestro (sección 1 y 4.1) y en PROMPT_VIDEOS_EXPLICACION_ANIMADA.md (sección 5.1).

## Colors
- {MAG} magenta: acento principal (etiquetas, barras, sellos, énfasis)
- {AZ} azul cielo: acento secundario (filetes, subrayados)
- {NEG} negro: titulares y franja de subtítulos
- {GR} gris: cuerpo de texto
- {FON} gris muy claro y blanco: fondos

## Typography
Montserrat 500, 700 y 800.

## What NOT to Do
- Paletas, fuentes o estilos propios de HyperFrames.
- Confeti, brillos, glitch, VHS, aberración cromática, destellos, partículas, ecualizadores.
- Parpadeos de más de 3 por segundo; temblor de sello de más de 6 px.
- Texto gigante translúcido en el panel de documentos.
- Destapar o volver translúcida una máscara.
"""
open(os.path.join(PR, "DESIGN.md"), "w", encoding="utf-8").write(DESIGN)

# ---------------- portada ----------------
P = D["portada"]
shutil.copy(os.path.join(PLANT, "logo-barra.png"), os.path.join(PR, "portada", "logo-barra.png"))
shutil.copy(os.path.join(PLANT, "logo-vertical.png"), os.path.join(PR, "portada", "logo-vertical.png"))
open(os.path.join(PR, "portada", "index.html"), "w", encoding="utf-8").write(f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}
.port {{ position:absolute; left:0; top:226px; width:1080px; height:1474px; padding:120px 80px; display:flex; flex-direction:column; gap:40px; background:#fff; }}
.port h1 {{ font-weight:800; font-size:110px; line-height:1.04; color:{NEG}; }}
.port h2 {{ font-weight:800; font-size:78px; white-space:nowrap; line-height:1.05; color:{MAG}; position:relative; isolation:isolate; align-self:flex-start; }}
.port h2 i {{ position:absolute; left:-8px; right:-8px; bottom:6px; height:30px; background:{AZ}; opacity:.6; z-index:-1; }}
.port p {{ font-weight:700; font-size:46px; color:{GR}; line-height:1.2; }}
.port .raya {{ width:300px; height:14px; background:{MAG}; }}
</style></head>
<body><div id="raiz" data-composition-id="portada" data-start="0" data-duration="1" data-width="1080" data-height="1920">
<div class="bar"><img src="logo-barra.png" width="387" height="80" alt=""><span>sslabogados.com</span></div>
<div class="port"><div><span class="tag" style="font-size:40px;padding:12px 28px">{H(P["etiqueta"])}</span></div>
<h1>{H(P["titulo"])}</h1><h2 style="font-size:{78 if len(P["destacado"]) <= 18 else 64}px"><i></i>{H(P["destacado"])}</h2><div class="raya"></div><p>{H(P["subtitulo"])}</p>
<img src="logo-vertical.png" width="440" alt="" style="margin-top:auto;align-self:flex-start"></div>
</div>
<script>window.__timelines = window.__timelines || {{}}; const tl = gsap.timeline({{ paused: true }}); tl.set("#raiz",{{opacity:1}},0); window.__timelines["portada"] = tl;</script>
</body></html>''')
print("proyecto generado:", len(D["bloques"]), "bloques,", len(D["subs"]), "subtitulos, duracion", DUR)
