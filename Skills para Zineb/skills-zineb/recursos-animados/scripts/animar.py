#!/usr/bin/env python3
"""Recursos animados para vídeos: gráfico, minimal, monigotes y ruta.

Uso:  python3 animar.py receta.json salida.mp4 [--preview]
      --preview  guarda 4 fotogramas PNG junto a la salida en vez de renderizar el vídeo.

La receta es un JSON (ver references/recetas.md). Todo el color y la letra salen de "marca",
así el mismo motor sirve para cualquier marca.
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FORMATOS = {"9:16": (1080, 1920), "4:5": (1080, 1350), "16:9": (1920, 1080), "1:1": (1080, 1080)}
FPS = 30
FUENTES = ["/usr/share/fonts/opentype/inter/Inter-Bold.otf",
           "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]

# ------------------------------------------------------------------ utilidades
def hexrgb(h, a=255):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (a,)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3                      # sale rápido, frena
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x): x = clamp(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def fase(t, a, d): return clamp((t - a) / d) if d > 0 else (1.0 if t >= a else 0.0)

_cache = {}
def fuente(marca, size, cual="titulo"):
    ruta = marca.get("fuente_" + cual) or marca.get("fuente")
    key = (ruta, int(size))
    if key in _cache: return _cache[key]
    for r in ([ruta] if ruta else []) + FUENTES:
        try:
            f = ImageFont.truetype(r, int(size)); _cache[key] = f; return f
        except Exception:
            continue
    f = ImageFont.load_default(); _cache[key] = f; return f

def texto_centrado(d, xy, txt, f, color, ancla="mm"):
    d.text(xy, txt, font=f, fill=color, anchor=ancla)

def partir(d, txt, f, ancho):
    palabras, lineas, cur = txt.split(), [], ""
    for p in palabras:
        prueba = (cur + " " + p).strip()
        if d.textlength(prueba, font=f) <= ancho or not cur: cur = prueba
        else: lineas.append(cur); cur = p
    if cur: lineas.append(cur)
    return lineas

def marca_defecto(m):
    base = {"fondo": "#111111", "fondo2": None, "texto": "#FFFFFF", "suave": "#9CA3AF",
            "acento": "#F5B22A", "acento2": "#5AA9FF"}
    base.update(m or {}); return base

def fondo(W, H, m):
    a = np.array(hexrgb(m["fondo"])[:3], float)
    b = np.array(hexrgb(m["fondo2"] or m["fondo"])[:3], float)
    y = np.linspace(0, 1, H)[:, None, None]
    img = (a * (1 - y) + b * y).astype(np.uint8)
    img = np.repeat(img, W, axis=1)
    return Image.fromarray(img, "RGB").convert("RGBA")

def titulo(d, W, y, txt, m, t, t0=0.0, size=None):
    if not txt: return
    size = size or W * 0.062
    f = fuente(m, size); a = ease(fase(t, t0, 0.5))
    col = hexrgb(m["texto"], int(255 * a))
    for i, l in enumerate(partir(d, txt, f, W * 0.84)):
        d.text((W / 2, y + i * size * 1.18 + (1 - a) * 30), l, font=f, fill=col, anchor="mm")

# ------------------------------------------------------------------ GRÁFICO
def grafico(img, d, W, H, t, R, m):
    datos = R["datos"]                       # [{"etiqueta": "Ene", "valor": 12}, ...]
    tipo = R.get("estilo", "barras")         # barras | linea
    unidad = R.get("unidad", "")
    titulo(d, W, H * 0.13, R.get("titulo", ""), m, t)
    x0, x1 = W * 0.1, W * 0.9; y0, y1 = H * 0.30, H * 0.78
    vmax = max(v["valor"] for v in datos) * 1.15 or 1
    n = len(datos); paso = (x1 - x0) / n
    d.line([(x0, y1), (x1, y1)], fill=hexrgb(m["suave"], 160), width=3)
    fe = fuente(m, W * 0.034, "texto"); fv = fuente(m, W * 0.045)
    dest = R.get("destacar")                 # índice o etiqueta a resaltar
    pts = []
    for i, v in enumerate(datos):
        ti = 0.5 + i * (2.0 / max(n, 1))     # cada barra entra escalonada
        k = ease(fase(t, ti, 0.7))
        cx = x0 + paso * (i + 0.5); h = (y1 - y0) * v["valor"] / vmax * k
        es_dest = dest is not None and (dest == i or dest == v["etiqueta"])
        col = m["acento"] if (es_dest or dest is None) else m["suave"]
        if tipo == "barras":
            bw = paso * 0.62
            if h > 2:
                d.rounded_rectangle([cx - bw / 2, y1 - h, cx + bw / 2, y1], radius=int(bw * 0.12), fill=hexrgb(col))
        pts.append((cx, y1 - h, k))
        d.text((cx, y1 + W * 0.04), str(v["etiqueta"]), font=fe, fill=hexrgb(m["texto"], int(220 * clamp(k * 2))), anchor="mm")
        if k > 0.05:
            val = v["valor"] * k
            entero = float(v["valor"]).is_integer()
            s = (f"{val:,.0f}" if entero or abs(v["valor"]) >= 10 else f"{val:,.1f}")
            s = s.replace(",", "X").replace(".", ",").replace("X", ".") + unidad   # formato español
            d.text((cx, y1 - h - W * 0.045), s, font=fv, fill=hexrgb(m["texto"], int(255 * k)), anchor="mm")
    if tipo == "linea" and len(pts) > 1:
        vis = [(x, y) for x, y, k in pts if k > 0]
        if len(vis) > 1: d.line(vis, fill=hexrgb(m["acento"]), width=int(W * 0.012), joint="curve")
        for x, y, k in pts:
            if k > 0: r = W * 0.016 * back(k); d.ellipse([x - r, y - r, x + r, y + r], fill=hexrgb(m["acento"]))
    if R.get("conclusion"):
        tc = 0.5 + n * 2.0 / max(n, 1) + 0.6
        titulo(d, W, H * 0.90, R["conclusion"], m, t, tc, W * 0.05)

def dur_grafico(R): return R.get("duracion", 4.6)

# ------------------------------------------------------------------ MINIMAL
def minimal(img, d, W, H, t, R, m):
    """Escenas: cada una {texto, forma: puntos|circulo|flecha|check|numero, valor?}. Duración por escena."""
    esc = R["escenas"]; dur = R.get("por_escena", 2.4)
    i = min(int(t // dur), len(esc) - 1); lt = t - i * dur; e = esc[i]
    salida = 1 - ease(fase(lt, dur - 0.35, 0.35)) if i < len(esc) - 1 else 1
    cx, cy = W / 2, H * 0.42; S = min(W, H) * 0.28
    ac = hexrgb(m["acento"], int(255 * salida)); tx = hexrgb(m["texto"], int(255 * salida))
    forma = e.get("forma", "puntos")
    k = ease(fase(lt, 0.1, 0.8))
    if forma == "puntos":                    # puntos que se juntan en un círculo
        rng = np.random.default_rng(i + 3); n = e.get("n", 18)
        for j in range(n):
            ang = 2 * math.pi * j / n; sx, sy = rng.uniform(-1.4, 1.4, 2) * S
            ex, ey = math.cos(ang) * S * 0.8, math.sin(ang) * S * 0.8
            x = cx + sx + (ex - sx) * k; y = cy + sy + (ey - sy) * k; r = W * 0.014
            col = ac if j % 4 else hexrgb(m["acento2"], int(255 * salida))
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    elif forma == "circulo":                 # anillo que se dibuja
        bb = [cx - S * 0.8, cy - S * 0.8, cx + S * 0.8, cy + S * 0.8]
        d.arc(bb, -90, -90 + 360 * k, fill=ac, width=int(W * 0.02))
    elif forma == "flecha":
        L = S * 1.6 * k; d.line([(cx - S * 0.8, cy), (cx - S * 0.8 + L, cy)], fill=ac, width=int(W * 0.022))
        if k > 0.6:
            hx = cx - S * 0.8 + L; a = W * 0.05
            d.polygon([(hx + a * 0.3, cy), (hx - a, cy - a * 0.8), (hx - a, cy + a * 0.8)], fill=ac)
    elif forma == "check":
        p1, p2, p3 = (cx - S * 0.5, cy), (cx - S * 0.12, cy + S * 0.4), (cx + S * 0.6, cy - S * 0.45)
        r = S * 0.95 * back(fase(lt, 0, 0.5)); d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ac, width=int(W * 0.012))
        k1, k2 = fase(lt, 0.3, 0.25), fase(lt, 0.55, 0.35); w = int(W * 0.026)
        d.line([p1, (p1[0] + (p2[0] - p1[0]) * k1, p1[1] + (p2[1] - p1[1]) * k1)], fill=ac, width=w)
        if k2 > 0: d.line([p2, (p2[0] + (p3[0] - p2[0]) * k2, p2[1] + (p3[1] - p2[1]) * k2)], fill=ac, width=w)
    elif forma == "numero":                  # cifra que cuenta hasta su valor
        v = float(e.get("valor", 100)) * ease(fase(lt, 0.1, 1.1))
        s = (f"{v:,.0f}".replace(",", ".")) + e.get("unidad", "")
        d.text((cx, cy), s, font=fuente(m, W * 0.2), fill=ac, anchor="mm")
    f = fuente(m, W * 0.07); ka = ease(fase(lt, 0.25, 0.5))
    for j, l in enumerate(partir(d, e.get("texto", ""), f, W * 0.84)):
        d.text((W / 2, H * 0.72 + j * W * 0.085 + (1 - ka) * 24), l, font=f,
               fill=(tx[0], tx[1], tx[2], int(tx[3] * ka)), anchor="mm")

def dur_minimal(R): return R.get("por_escena", 2.4) * len(R["escenas"])

# ------------------------------------------------------------------ MONIGOTES
def monigote(d, x, y, s, col, t, accion="quieto", w=6):
    """Monigote de palo. (x, y) = pies. s = altura. accion: quieto | anda | salta | brazos | piensa."""
    sw = math.sin(t * 7)
    if accion == "salta": y -= abs(math.sin(t * 5)) * s * 0.18
    cab = s * 0.13; cuello = (x, y - s * 0.74); cadera = (x, y - s * 0.38)
    d.ellipse([x - cab, y - s - cab * 0.2, x + cab, y - s + cab * 1.8], outline=col, width=w)
    d.line([cuello, cadera], fill=col, width=w)
    pa = sw * 0.45 if accion == "anda" else (0.15 if accion != "salta" else 0.35)
    for sg in (1, -1):                       # piernas
        a = pa * sg; d.line([cadera, (x + math.sin(a) * s * 0.38, y)], fill=col, width=w)
    hombro = (x, y - s * 0.70)
    if accion == "brazos":
        for sg in (1, -1): d.line([hombro, (x + sg * s * 0.36, y - s * 0.96 - abs(sw) * s * 0.04)], fill=col, width=w)
    elif accion == "piensa":
        d.line([hombro, (x + s * 0.2, y - s * 0.55)], fill=col, width=w)
        d.line([(x + s * 0.2, y - s * 0.55), (x + s * 0.09, y - s * 0.80)], fill=col, width=w)
        d.line([hombro, (x - s * 0.17, y - s * 0.43)], fill=col, width=w)
    else:
        mov = sw * s * 0.10 if accion == "anda" else 0.0
        for sg in (1, -1): d.line([hombro, (x + sg * s * 0.17 + mov * sg, y - s * 0.43)], fill=col, width=w)

def bocadillo(d, x, y, txt, m, W, k, piensa=False):
    if k <= 0: return
    f = fuente(m, W * 0.042, "texto"); lin = partir(d, txt, f, W * 0.5)
    ancho = max(d.textlength(l, font=f) for l in lin) + W * 0.07; alto = len(lin) * W * 0.055 + W * 0.05
    sc = back(k); bw, bh = ancho * sc, alto * sc
    bx, by = x - bw / 2, y - bh
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=int(W * 0.03), fill=hexrgb(m["texto"]))
    if piensa:
        for i, r in enumerate((W * 0.016, W * 0.011)):
            cx, cy = x - W * 0.03 - i * W * 0.03, y + W * 0.03 + i * W * 0.03
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=hexrgb(m["texto"]))
    else:
        d.polygon([(x - W * 0.03, y - 2), (x + W * 0.01, y - 2), (x - W * 0.05, y + W * 0.045)], fill=hexrgb(m["texto"]))
    if k > 0.6:
        for i, l in enumerate(lin):
            d.text((x, by + W * 0.025 + W * 0.0275 + i * W * 0.055), l, font=f, fill=hexrgb(m["fondo"]), anchor="mm")

def monigotes(img, d, W, H, t, R, m):
    """Escenas: {texto (rótulo), dice (bocadillo), piensa (bool), accion, accion2?, dice2?} con 1 o 2 personajes."""
    esc = R["escenas"]; dur = R.get("por_escena", 3.0)
    i = min(int(t // dur), len(esc) - 1); lt = t - i * dur; e = esc[i]
    suelo = H * 0.74; s = H * 0.26; w = max(4, int(W * 0.009))
    d.line([(W * 0.06, suelo), (W * 0.94, suelo)], fill=hexrgb(m["suave"], 150), width=3)
    dos = "dice2" in e or "accion2" in e
    xs = [W * 0.32, W * 0.68] if dos else [W * 0.5]
    if e.get("accion") == "anda" and not dos:
        xs = [W * 0.2 + W * 0.6 * ease_io(lt / dur)]
    for j, x in enumerate(xs):
        col = hexrgb(m["texto"]) if j == 0 else hexrgb(m["acento2"])
        acc = e.get("accion", "quieto") if j == 0 else e.get("accion2", "quieto")
        monigote(d, x, suelo, s, col, t, acc, w)
        frase = e.get("dice") if j == 0 else e.get("dice2")
        if frase:
            k = ease(fase(lt, 0.3 + j * 0.9, 0.4))
            bocadillo(d, x + (W * 0.06 if j == 0 else -W * 0.06), suelo - s * 1.22, frase, m, W, k, e.get("piensa", False) and j == 0)
    if e.get("texto"):
        f = fuente(m, W * 0.06); k = ease(fase(lt, 0.15, 0.4))
        for j, l in enumerate(partir(d, e["texto"], f, W * 0.86)):
            d.text((W / 2, H * 0.12 + j * W * 0.075 + (1 - k) * 20), l, font=f, fill=hexrgb(m["acento"], int(255 * k)), anchor="mm")

def dur_monigotes(R): return R.get("por_escena", 3.0) * len(R["escenas"])

# ------------------------------------------------------------------ RUTA EN MAPA
def ruta(img, d, W, H, t, R, m):
    """Mapa estilizado (no geográfico): dos o más puntos con nombre y una ruta que se dibuja.
    puntos: [{"nombre": "Málaga", "x": 0.3, "y": 0.6}, ...] en proporción del cuadro (0-1)."""
    rng = np.random.default_rng(7)
    # retícula y manchas de "terreno"
    paso = W / 18                            # trama de puntos, estilo mapa minimalista
    for gx in np.arange(paso / 2, W, paso):
        for gy in np.arange(paso / 2, H, paso):
            r = W * 0.0022; d.ellipse([gx - r, gy - r, gx + r, gy + r], fill=hexrgb(m["suave"], 70))
    P = [(p["x"] * W, p["y"] * H, p["nombre"]) for p in R["puntos"]]
    tramos = len(P) - 1; td = R.get("por_tramo", 2.0); t0 = 0.6
    titulo(d, W, H * 0.09, R.get("titulo", ""), m, t)
    for i in range(tramos):
        (ax, ay, _), (bx, by, _) = P[i], P[i + 1]
        k = ease_io(fase(t, t0 + i * td, td * 0.85))
        mx, my = (ax + bx) / 2, (ay + by) / 2 - math.hypot(bx - ax, by - ay) * 0.25
        pts = []
        for s in np.linspace(0, k, max(2, int(60 * k) + 2)):
            x = (1 - s) ** 2 * ax + 2 * (1 - s) * s * mx + s ** 2 * bx
            y = (1 - s) ** 2 * ay + 2 * (1 - s) * s * my + s ** 2 * by
            pts.append((x, y))
        for j in range(0, len(pts) - 1, 2):    # línea discontinua
            d.line([pts[j], pts[j + 1]], fill=hexrgb(m["acento"]), width=int(W * 0.01))
        if 0 < k < 1:
            x, y = pts[-1]; r = W * 0.018; d.ellipse([x - r, y - r, x + r, y + r], fill=hexrgb(m["texto"]))
    f = fuente(m, W * 0.045)
    for i, (x, y, nom) in enumerate(P):
        k = back(fase(t, 0.2 if i == 0 else t0 + (i - 1) * td + td * 0.8, 0.4))
        if k <= 0: continue
        r = W * 0.03 * k
        d.ellipse([x - r, y - r, x + r, y + r], fill=hexrgb(m["acento"]))
        d.ellipse([x - r * 0.45, y - r * 0.45, x + r * 0.45, y + r * 0.45], fill=hexrgb(m["fondo"]))
        d.text((x, y - W * 0.07), nom, font=f, fill=hexrgb(m["texto"], int(255 * clamp(k))), anchor="mm")
    if R.get("dato"):
        titulo(d, W, H * 0.88, R["dato"], m, t, t0 + tramos * td, W * 0.055)

def dur_ruta(R): return 0.6 + R.get("por_tramo", 2.0) * (len(R["puntos"]) - 1) + 1.6

# ------------------------------------------------------------------ render
MODOS = {"grafico": (grafico, dur_grafico), "minimal": (minimal, dur_minimal),
         "monigotes": (monigotes, dur_monigotes), "ruta": (ruta, dur_ruta)}

def frame(R, m, W, H, t):
    img = fondo(W, H, m); capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    MODOS[R["tipo"]][0](img, d, W, H, t, R, m)
    if R.get("logo") and os.path.isfile(R["logo"]):
        lg = Image.open(R["logo"]).convert("RGBA"); lw = int(W * 0.16); lg = lg.resize((lw, int(lg.height * lw / lg.width)))
        capa.alpha_composite(lg, (int(W * 0.06), int(H - lg.height - W * 0.06)))
    img.alpha_composite(capa); return img.convert("RGB")

def main():
    if len(sys.argv) < 3: print(__doc__); sys.exit(1)
    R = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]
    if R.get("tipo") not in MODOS: sys.exit(f"tipo debe ser uno de {list(MODOS)} (desmontaje y 3D: ver SKILL.md)")
    W, H = FORMATOS.get(R.get("formato", "9:16"), (1080, 1920)); m = marca_defecto(R.get("marca"))
    dur = R.get("duracion_total") or MODOS[R["tipo"]][1](R) + R.get("cola", 0.6)
    n = int(round(dur * FPS))
    if "--preview" in sys.argv:
        base = os.path.splitext(out)[0]
        for q in (0.15, 0.4, 0.7, 0.98):
            frame(R, m, W, H, dur * q).save(f"{base}_prev_{int(q * 100)}.png")
        print("preview ok"); return
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                            "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", out], stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(np.asarray(frame(R, m, W, H, i / FPS)).tobytes())
    enc.stdin.close(); enc.wait()
    print(f"ok {out} · {W}x{H} · {dur:.1f} s")

if __name__ == "__main__":
    main()
