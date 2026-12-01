# Pátio dos Mineiros (aprovado 23/11/2026). Só cenário, sem NPC e sem função.
# Ocupa o quarteirão vazio em frente ao muro da fenda/encosta (lote nw: 8,345,200,428),
# entre a guarita oeste e a ponte. Traçado e disposição dos objetos: ilustrativos / Proposta.
# Trilhos vêm da mina abandonada, descem pelo caminho entre rochedos, passam AO LADO da
# fenda (vão baixo no muro; a rachadura dos jogadores fica livre) e terminam no pátio.

from shapely.geometry import LineString, box, Point
import math

PLACE = 'patio_mineiros'
CLAY = '#8a6a4e'
STONEP = '#8a8490'
DIRT = '#7a6b54'
DIRT2 = '#6b5d48'
WOODS = WOOD if 'WOOD' in dir() else '#6b4a2b'
WOODS2 = WOOD2 if 'WOOD2' in dir() else '#8a6238'
OREC = ORE if 'ORE' in dir() else '#8a6a3a'
IRONC = IRON if 'IRON' in dir() else '#5c5a56'

PX0_, PY0_, PX1_, PY1_ = 8.0, 345.0, 200.0, 428.0  # lote nw

# piso de terra batida no quarteirão
S(rect(PX0_, PY0_, PX1_, PY1_), 0, 0.28, DIRT, 'predios', PLACE)
F(rect(PX0_, PY0_, PX1_, PY1_), 'patio', PLACE)

# cerca baixa de madeira (aberturas a leste, para a rua, e a sul, para o lote de baixo)
def _cerca_seg(xa, ya, xb, yb):
    lng = math.hypot(xb - xa, yb - ya) or 1
    n = max(2, int(lng / 3.2))
    for i in range(n + 1):
        t = i / n
        x, y = xa + (xb - xa) * t, ya + (yb - ya) * t
        S(circ(x, y, 0.22, 6), 0.28, 1.7, WOODS, 'predios', PLACE)
    # travessas
    for z in (0.7, 1.35):
        S(rect(min(xa, xb) - 0.12, min(ya, yb) - 0.12, max(xa, xb) + 0.12, max(ya, yb) + 0.12),
          z, z + 0.16, WOODS2, 'predios', PLACE)

_cerca_seg(PX0_ + 1, PY0_ + 1, PX1_ - 1, PY0_ + 1)          # sul, inteira
_cerca_seg(PX0_ + 1, PY0_ + 1, PX0_ + 1, PY1_ - 1)          # oeste
_cerca_seg(PX0_ + 1, PY1_ - 1, 155.0, PY1_ - 1)             # norte (canto NE aberto para os trilhos)
_cerca_seg(PX1_ - 1, PY0_ + 1, PX1_ - 1, 375.0)             # leste, com portão para a cidade
_cerca_seg(PX1_ - 1, 395.0, PX1_ - 1, 418.0)                # não fecha o canto NE

# ----- trilhos: da boca, pelo caminho (deslocados para o sul), vão ao lado da fenda, até o pátio -----
# offset ao sul da linha do caminho, para o jogador continuar passando pela fenda
base = LineString(list(reversed(CAMINHO_ROCHEDO)))  # da boca para a cidade
try:
    off = base.parallel_offset(1.25, 'right', join_style=2)
except Exception:
    off = base
if off.is_empty:
    off = base
# pegar o trecho até perto do muro e ligar ao vão dos trilhos
pts = list(off.coords) if off.geom_type == 'LineString' else list(max(off.geoms, key=lambda g: g.length).coords)
# cortar pontos que já passaram do muro para a cidade; religar no vão
cut = []
for x, y in pts:
    if x >= MURO_ENCOSTA_X - 1.6:
        break
    cut.append((x, y))
ty, tw = TRILHO_FENDA_Y, TRILHO_FENDA_LARGURA
mx = MURO_ENCOSTA_X
# aproxima o vão (lado da montanha), atravessa, desce pelo lado da cidade e entra no pátio
TRILHO_PATIO = cut + [
    (mx - 3.0, ty),
    (mx - 0.2, ty),
    (mx + 3.2, ty),            # lado da cidade, ao lado da fenda (y=457)
    (204.0, 440.0),            # desce junto ao muro, sem entrar na rua (x >= 210)
    (198.0, 426.0),            # entra no pátio pelo canto NE
    (170.0, 412.0),
    (130.0, 404.0),
    (90.0, 400.0),             # termina junto ao galpão
]
# um desvio curto com carrinhos parados
TRILHO_DESVIO = [
    (170.0, 412.0),
    (165.0, 398.0),
    (150.0, 390.0),
]
_trilhos(TRILHO_PATIO, 0.30, 0.30, PLACE, gauge=1.15, step=1.7)
_trilhos(TRILHO_DESVIO, 0.30, 0.30, PLACE, gauge=1.15, step=1.7)

# carrinhos de minério parados (alguns no desvio, um no fim da linha)
_carrinho(150.0, 390.0, 0.35, 0.4, PLACE, tombado=False, com_minerio=True)
_carrinho(158.0, 395.5, 0.35, 0.35, PLACE, tombado=False, com_minerio=True)
_carrinho(88.5, 399.5, 0.35, 0.05, PLACE, tombado=False, com_minerio=True)
_carrinho(122.0, 407.0, 0.35, -0.3, PLACE, tombado=True, com_minerio=True)

# ----- galpão de descarga de madeira -----
gx0, gy0, gx1, gy1 = 48.0, 382.0, 88.0, 414.0
S(rect(gx0, gy0, gx1, gy1), 0.28, 0.5, '#6a5640', 'predios', PLACE)
# pilares e tesouras; frente leste aberta (descarga)
for x in (gx0 + 1.2, (gx0 + gx1) / 2, gx1 - 1.2):
    for y in (gy0 + 1.2, gy1 - 1.2):
        S(rect(x - 0.35, y - 0.35, x + 0.35, y + 0.35), 0.5, 5.6, WOODS, 'predios', PLACE)
S(rect(gx0, gy0, gx0 + 0.7, gy1), 0.5, 5.6, WOODS2, 'predios', PLACE)   # fundo oeste
S(rect(gx0, gy0, gx1, gy0 + 0.6), 0.5, 5.6, WOODS2, 'predios', PLACE)   # lateral sul
S(rect(gx0, gy1 - 0.6, gx1, gy1), 0.5, 5.6, WOODS2, 'predios', PLACE)   # lateral norte
# telhado de duas águas
for i in range(4):
    inset = i * 2.4
    S(rect(gx0 - 1.2 + inset * 0.15, gy0 - 1.0, gx1 + 1.2 - inset * 0.15, gy1 + 1.0),
      5.6 + i * 0.7, 6.3 + i * 0.7, '#8a4a2e' if i % 2 == 0 else '#7a3f26', 'predios', PLACE)

# montes de argila, pedra e minério junto ao galpão
def _monte(cx, cy, r, h, color):
    S(circ(cx, cy, r, 8), 0.28, 0.28 + h * 0.45, color, 'predios', PLACE)
    S(circ(cx, cy, r * 0.7, 8), 0.28 + h * 0.45, 0.28 + h, color, 'predios', PLACE)

_monte(94.0, 390.0, 3.6, 2.4, CLAY)      # argila
_monte(100.0, 400.0, 3.2, 2.6, STONEP)   # pedra
_monte(96.0, 408.5, 3.0, 2.2, OREC)      # minério
_monte(92.0, 396.5, 1.8, 1.3, CLAY)

# ----- balança grande de pesar minério -----
bx, by = 115.0, 392.0
# plataforma e pratos
S(rect(bx - 4.2, by - 2.4, bx + 4.2, by + 2.4), 0.28, 0.7, WOODS, 'predios', PLACE)
S(circ(bx - 2.4, by, 1.3, 8), 0.7, 0.95, IRONC, 'predios', PLACE)
S(circ(bx + 2.4, by, 1.3, 8), 0.7, 0.95, IRONC, 'predios', PLACE)
S(circ(bx + 2.4, by, 1.0, 8), 0.95, 1.5, OREC, 'predios', PLACE)  # um prato com minério
# pórtico
S(rect(bx - 3.6, by - 0.3, bx - 3.0, by + 0.3), 0.7, 5.4, WOODS2, 'predios', PLACE)
S(rect(bx + 3.0, by - 0.3, bx + 3.6, by + 0.3), 0.7, 5.4, WOODS2, 'predios', PLACE)
S(rect(bx - 4.0, by - 0.25, bx + 4.0, by + 0.25), 5.4, 5.75, WOODS, 'predios', PLACE)
# travessa da balança
S(rect(bx - 3.2, by - 0.12, bx + 3.2, by + 0.12), 4.7, 4.95, IRONC, 'predios', PLACE)
S(rect(bx - 0.2, by - 0.2, bx + 0.2, by + 0.2), 4.95, 5.4, IRONC, 'predios', PLACE)
# correntes / hastes até os pratos
for s in (-2.4, 2.4):
    S(rect(bx + s - 0.06, by - 0.06, bx + s + 0.06, by + 0.06), 0.95, 4.7, IRONC, 'predios', PLACE)

# ----- pequeno forno de fundição com fumaça -----
fx, fy_ = 70.0, 370.0
S(circ(fx, fy_, 2.6, 10), 0.28, 3.4, '#5a463c', 'predios', PLACE)
S(circ(fx, fy_, 2.2, 10), 3.4, 4.6, '#4a3a32', 'predios', PLACE)
S(circ(fx, fy_, 1.1, 8), 4.6, 7.2, '#4a3a32', 'predios', PLACE)   # chaminé
S(circ(fx, fy_, 1.3, 8), 7.2, 7.6, '#3a2e28', 'predios', PLACE)
# boca do forno
S(rect(fx + 1.6, fy_ - 0.7, fx + 2.7, fy_ + 0.7), 0.7, 2.2, '#1c1410', 'predios', PLACE)
S(rect(fx + 1.7, fy_ - 0.45, fx + 2.4, fy_ + 0.45), 0.85, 1.9, '#c45a18', 'predios', PLACE)  # brasa
# fumaça (ilustrativa)
for i, (dx, dy, r, z0, z1, col) in enumerate((
    (0.3, 0.2, 1.1, 7.6, 9.4, '#9a9690'),
    (1.2, 0.6, 1.5, 9.0, 11.4, '#b5b1aa'),
    (2.4, 1.1, 1.9, 10.8, 13.6, '#cfcbc4'),
    (3.8, 1.6, 2.2, 12.8, 16.0, '#e2ded8'),
)):
    S(circ(fx + dx, fy_ + dy, r, 8), z0, z1, col, 'predios', PLACE)

# ----- caixotes, picaretas encostadas e lampiões -----
def _caixote(x, y, ang=0.0, sx=1.3, sy=1.0, h=0.9):
    _box_at(x, y, ang, sx, sy, 0.28, 0.28 + h, WOODS2, PLACE)

_caixote(100.0, 384.0, 0.2)
_caixote(103.4, 385.2, -0.3, 1.1, 0.9, 0.7)
_caixote(101.5, 387.0, 0.1, 1.2, 1.0, 1.15)
_caixote(86.0, 376.0, 0.4)
_caixote(132.0, 398.0, -0.2, 1.4, 1.1, 0.85)
# um caixote empilhado
_caixote(103.0, 385.0, 0.05, 1.0, 0.85, 0.55)
S(rect(102.5, 384.5, 103.6, 385.6), 0.28 + 0.7, 0.28 + 1.4, WOODS, 'predios', PLACE)

# picaretas encostadas no galpão e num caixote
_picareta(88.6, 380.5, 0.3, PLACE)
_picareta(89.4, 378.8, 0.3, PLACE)
_picareta(100.8, 383.2, 0.3, PLACE)

# lampiões em postes
def _lampiao(x, y):
    S(circ(x, y, 0.18, 6), 0.28, 3.4, WOODS, 'predios', PLACE)
    S(circ(x, y, 0.45, 8), 3.4, 3.7, IRONC, 'predios', PLACE)
    S(circ(x, y, 0.38, 8), 3.7, 4.25, '#f0c45a', 'predios', PLACE)
    S(circ(x, y, 0.5, 8), 4.25, 4.45, IRONC, 'predios', PLACE)

for lx, ly in ((44.0, 378.0), (90.0, 418.0), (140.0, 386.0), (190.0, 400.0), (60.0, 350.0), (175.0, 360.0)):
    _lampiao(lx, ly)

print('pátio dos mineiros: trilhos ao lado da fenda (vão em y=', ty, ', h=', TRILHO_FENDA_H,
      'm); pátio no lote nw', (PX0_, PY0_, PX1_, PY1_))
