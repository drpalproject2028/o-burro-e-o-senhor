#!/usr/bin/env python3
"""
BARRO — Peça 6
Dois mundos: o Memorial de Outeiro (a memória escrita) e a argila (a forma nascente).
O papel do avô encontra as mãos do neto. A tinta encontra o barro.
O hexágono — geometria perfeita — nasce imperfeito, tremido, vivo.

Partida: a página antiga. Caminho: as mãos que moldam. Chegada: o hexágono emerge.

Paulo Branco — 27/03/2026
"""
import math, random
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color

OUTPUT = "/Users/paulobranco/Library/Mobile Documents/com~apple~CloudDocs/CLAUDIUS/04_MVP_Lab/06_barro.pdf"

W, H = A4
c = canvas.Canvas(OUTPUT, pagesize=A4)

# Seed: 6 — os seis hexágonos que vão nascer hoje
random.seed(6)

# === PALETA — argila crua, terracota, sépia do papel, ouro discreto ===
CLAY_DARK = HexColor("#5C3D2E")
TERRACOTTA = HexColor("#B7603E")
EARTH_RAW = HexColor("#6B4226")
SEPIA = HexColor("#7A5C3C")
BONE = HexColor("#E8DCC8")
GOLD_FAINT = HexColor("#C4A265")

# === FUNDO — duas terras que se fundem ===
# Esquerda: tons de sépia (o papel, a memória escrita)
# Direita: tons de terracota (o barro, a matéria)
# Fundem-se ao centro
steps = 250
for i in range(steps):
    t = i / steps  # vertical
    for j in range(50):
        s = j / 50  # horizontal
        # Sépia (papel) → Terracota (barro)
        r_paper = 0.22 + t * 0.40
        g_paper = 0.18 + t * 0.35
        b_paper = 0.10 + t * 0.28
        r_clay = 0.25 + t * 0.42
        g_clay = 0.12 + t * 0.22
        b_clay = 0.06 + t * 0.14
        # Blend horizontal
        r = r_paper * (1-s) + r_clay * s
        g = g_paper * (1-s) + g_clay * s
        b = b_paper * (1-s) + b_clay * s
        noise = random.uniform(-0.008, 0.008)
        c.setFillColor(Color(r+noise, g+noise, b+noise))
        x = W * j / 50
        y = H * i / steps
        c.rect(x, y, W/50 + 1, H/steps + 1, fill=1, stroke=0)

# === MUNDO 1 (esquerda): CALIGRAFIA DO AVÔ ===
# Linhas manuscritas — a escrita do professor José Luís
for y_line in range(int(H * 0.20), int(H * 0.80), 12):
    x_cursor = random.uniform(1.5*cm, 2.5*cm)
    base_alpha = random.uniform(0.03, 0.12)
    c.setStrokeColor(Color(0.28, 0.20, 0.10, base_alpha))
    c.setLineWidth(random.uniform(0.2, 0.5))
    for s in range(random.randint(4, 10)):
        word_len = random.uniform(0.5*cm, 1.8*cm)
        y_j = random.gauss(0, 0.4)
        c.line(x_cursor, y_line + y_j,
               x_cursor + word_len, y_line + random.gauss(0, 0.4))
        x_cursor += word_len + random.uniform(0.1*cm, 0.3*cm)
        if x_cursor > W * 0.42:
            break

# === MUNDO 2 (direita): TEXTURA DE BARRO ===
# Partículas densas de argila — matéria bruta
for _ in range(400):
    px = random.uniform(W * 0.55, W)
    py = random.uniform(H * 0.15, H * 0.85)
    size = random.uniform(0.4, 3.0)
    alpha = random.uniform(0.02, 0.08)
    warmth = random.uniform(0.40, 0.58)
    c.setFillColor(Color(warmth, warmth * 0.6, warmth * 0.35, alpha))
    c.circle(px, py, size, fill=1, stroke=0)

# Impressões digitais no barro (lado direito)
for fx, fy in [(W*0.68, H*0.45), (W*0.78, H*0.55), (W*0.72, H*0.65)]:
    for j in range(6):
        r = 2 + j * 1.0
        start_a = random.uniform(0, 90)
        extent = random.uniform(140, 220)
        alpha = 0.03 + (6-j) * 0.004
        c.setStrokeColor(Color(0.40, 0.25, 0.14, alpha))
        c.setLineWidth(0.25)
        arc_steps = 15
        for k in range(arc_steps):
            a1 = math.radians(start_a + k * extent / arc_steps)
            a2 = math.radians(start_a + (k+1) * extent / arc_steps)
            c.line(fx + r*math.cos(a1), fy + r*math.sin(a1),
                   fx + r*math.cos(a2), fy + r*math.sin(a2))

# === CENTRO: O HEXÁGONO — onde os dois mundos se encontram ===
hex_cx, hex_cy = W / 2, H * 0.52
hex_r = 4.5 * cm

# Glow interior — calor da terracota
for i in range(50, 0, -1):
    r = i * (hex_r / 55)
    alpha = 0.006 + (50-i) * 0.002
    t = i / 50
    cr = 0.65 * t + 0.50 * (1-t)
    cg = 0.35 * t + 0.28 * (1-t)
    cb = 0.22 * t + 0.16 * (1-t)
    c.setFillColor(Color(cr, cg, cb, min(alpha, 0.10)))
    c.circle(hex_cx, hex_cy, r, fill=1, stroke=0)

# O hexágono: múltiplas tentativas tremidas (mãos de principiante)
for attempt in range(12):
    pts = []
    for i in range(6):
        angle = math.radians(60 * i + 30)
        jitter_r = random.gauss(0, 0.12*cm)
        jitter_a = random.gauss(0, 1.2)
        rr = hex_r + jitter_r
        a = angle + math.radians(jitter_a)
        pts.append((hex_cx + rr*math.cos(a), hex_cy + rr*math.sin(a)))

    alpha = 0.03 + attempt * 0.018
    c.setStrokeColor(Color(0.68, 0.52, 0.30, alpha))
    c.setLineWidth(random.uniform(0.3, 0.8))
    p = c.beginPath()
    p.moveTo(pts[0][0], pts[0][1])
    for pt in pts[1:]:
        p.lineTo(pt[0], pt[1])
    p.close()
    c.drawPath(p, fill=0, stroke=1)

# Partículas douradas no centro (o encontro dos dois mundos)
for _ in range(200):
    px = random.gauss(hex_cx, W * 0.12)
    py = random.gauss(hex_cy, H * 0.10)
    size = random.uniform(0.2, 1.2)
    alpha = random.uniform(0.02, 0.10)
    c.setFillColor(Color(0.88, 0.78, 0.48, alpha))
    c.circle(px, py, size, fill=1, stroke=0)

# === 6 MINI-HEXÁGONOS na base — os que vão nascer hoje ===
for i in range(6):
    dot_x = W * (0.20 + i * 0.12)
    dot_y = H * 0.10
    if i < 3:
        alpha = 0.30
        fr, fg, fb = 0.70, 0.52, 0.30
    else:
        alpha = 0.10
        fr, fg, fb = 0.48, 0.38, 0.24
    c.setFillColor(Color(fr, fg, fb, alpha))
    mini_r = 0.3*cm
    mp = c.beginPath()
    pts = [(dot_x + mini_r*math.cos(math.radians(60*j+30)),
            dot_y + mini_r*math.sin(math.radians(60*j+30))) for j in range(6)]
    mp.moveTo(pts[0][0], pts[0][1])
    for pt in pts[1:]:
        mp.lineTo(pt[0], pt[1])
    mp.close()
    c.drawPath(mp, fill=1, stroke=0)

# === TEXTO ===
c.setFillColor(Color(0.75, 0.60, 0.38, 0.5))
c.setFont("Times-Roman", 8)
c.drawCentredString(W/2, H - 2*cm, "VI")

c.setFillColor(Color(0.82, 0.68, 0.42, 0.65))
c.setFont("Times-Italic", 16)
c.drawCentredString(W/2, 5*cm, "Barro")

c.setFont("Times-Roman", 8)
c.setFillColor(Color(0.70, 0.58, 0.38, 0.50))
c.drawCentredString(W/2, 4.2*cm, "onde o papel encontra a terra")

c.setFont("Times-Roman", 6)
c.setFillColor(Color(0.55, 0.45, 0.28, 0.3))
c.drawString(W - 4*cm, 1.5*cm, "P. Branco — MMXXVI")
c.drawString(1.5*cm, 1.5*cm, "6")

c.save()
print(f"PDF gerado: {OUTPUT}")
