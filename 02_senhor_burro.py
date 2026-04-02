#!/usr/bin/env python3
"""
O SENHOR E O BURRO — Peça 2
O divino e o terreno. O mestre e o aprendiz.
A humildade como veículo da graça.
"""
import math, random
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color

OUTPUT = "/Users/paulobranco/Library/Mobile Documents/com~apple~CloudDocs/CLAUDIUS/04_MVP_Lab/02_senhor_burro.pdf"
W, H = A4
c = canvas.Canvas(OUTPUT, pagesize=A4)
random.seed(78)  # 78 cartas do tarot

# === PALETA — terra, pedra do Porto, granito, ouro discreto ===
GRANITE = HexColor("#6B6B6B")
WARM_STONE = HexColor("#B5A992")
EARTH = HexColor("#8B7355")
DEEP = HexColor("#2C2416")
SKY = HexColor("#D4C5A9")

# === FUNDO — gradiente: terra escura (base) a céu claro (topo) ===
steps = 200
for i in range(steps):
    t = i / steps
    r = 0.17 + t * 0.66
    g = 0.14 + t * 0.63
    b = 0.09 + t * 0.55
    c.setFillColor(Color(r, g, b))
    y = H * i / steps
    c.rect(0, y, W, H/steps + 1, fill=1, stroke=0)

# === CAMINHO — linha horizontal que divide o quadro (o caminho percorrido juntos) ===
path_y = H * 0.35
c.setStrokeColor(Color(0.7, 0.6, 0.45, 0.3))
c.setLineWidth(1.5)
# Caminho irregular, como pedras de calçada portuguesa
for x in range(0, int(W), 3):
    jitter = random.gauss(0, 1.5)
    c.line(x, path_y + jitter, x + 3, path_y + random.gauss(0, 1.5))

# === DUAS FIGURAS — abstractas, verticais ===
# Figura maior (O Senhor) — à esquerda, mais alta, luminosa
lord_x = W * 0.38
lord_y = path_y + 20
c.setStrokeColor(Color(0.85, 0.75, 0.50, 0.15))
for i in range(120):
    t = i / 120
    h = 180 * (1 - t * 0.3)
    w = 25 + math.sin(t * math.pi) * 35
    alpha = 0.02 + (1 - t) * 0.04
    c.setStrokeColor(Color(0.90, 0.80, 0.55, alpha))
    c.setLineWidth(0.3)
    c.ellipse(lord_x - w/2, lord_y + h * t, lord_x + w/2, lord_y + h * t + 3)

# Auréola subtil
c.setStrokeColor(Color(0.95, 0.85, 0.55, 0.08))
for r in range(15, 45, 2):
    c.circle(lord_x, lord_y + 175, r, fill=0, stroke=1)

# Figura menor (O Burro) — à direita, mais baixa, terrena
burro_x = W * 0.58
burro_y = path_y + 10
for i in range(80):
    t = i / 80
    h = 100 * (1 - t * 0.3)
    w = 30 + math.sin(t * math.pi) * 40
    alpha = 0.02 + (1 - t) * 0.03
    c.setStrokeColor(Color(0.55, 0.45, 0.30, alpha))
    c.setLineWidth(0.4)
    c.ellipse(burro_x - w/2, burro_y + h * t, burro_x + w/2, burro_y + h * t + 3)

# === PARTÍCULAS — poeira do caminho, entre as duas figuras ===
for _ in range(200):
    px = random.gauss((lord_x + burro_x)/2, W * 0.15)
    py = random.gauss(path_y + 60, H * 0.15)
    size = random.uniform(0.2, 1.2)
    alpha = random.uniform(0.03, 0.12)
    c.setFillColor(Color(0.75, 0.65, 0.45, alpha))
    c.circle(px, py, size, fill=1, stroke=0)

# === CONEXÃO — linha finíssima entre as duas figuras (o laço) ===
c.setStrokeColor(Color(0.85, 0.75, 0.50, 0.10))
c.setLineWidth(0.3)
for i in range(20):
    y_off = random.gauss(0, 2)
    c.line(lord_x + 15, lord_y + 50 + y_off, burro_x - 15, burro_y + 40 + y_off)

# === TEXTO ===
c.setFillColor(Color(0.85, 0.75, 0.50, 0.6))
c.setFont("Times-Italic", 16)
c.drawCentredString(W/2, 4.5*cm, "O Senhor e o Burro")

c.setFont("Times-Roman", 8)
c.setFillColor(Color(0.75, 0.65, 0.45, 0.5))
c.drawCentredString(W/2, 3.5*cm, "o divino caminha ao lado do terreno")

c.setFont("Times-Roman", 6)
c.setFillColor(Color(0.6, 0.5, 0.35, 0.3))
c.drawString(W - 4*cm, 1.5*cm, "P. Branco — MMXXVI")
c.drawString(1.5*cm, 1.5*cm, "2/5")

c.save()
print(f"PDF gerado: {OUTPUT}")
