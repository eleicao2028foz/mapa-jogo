# --- CENTRO DE GUERREIROS (ocupação dos quarteirões aprovada 23/11/2026; forma das alas e visual aprovados em 18/12/2026) ---
# Números do salão: definidos por mim a pedido do Vinicyus em 21/11/2026.
# Interior 32 × 26 m; corpo 34 × 28 m; pórtico de 8 m ao norte.
# Núcleo a sudeste do trevo, ao sul do caminho principal. Aprovado 23/11/2026: ocupa o quarteirão
# sul (se) e a metade esquerda do quarteirão grande a leste (le1, até o meio), entre a rua do
# labirinto/caminho principal e a muralha sul. Águia gigante como estátua decorativa no teto (18/12/2026; antes, no 4º andar do núcleo).

CGX0, CGY0, CGX1, CGY1 = 590.0, 194.0, 624.0, 222.0          # corpo externo
CGIX0, CGIY0, CGIX1, CGIY1 = 591.0, 195.0, 623.0, 221.0      # interior (32 × 26)
CGPX0, CGPY0, CGPX1, CGPY1 = 594.0, 222.0, 620.0, 230.0      # pórtico
CG_CX, CG_CY = (CGX0 + CGX1) / 2, (CGY0 + CGY1) / 2
CG_ENT1 = (598.0, 601.0)   # vãos da fachada norte (3 m cada)
CG_ENT2 = (613.0, 616.0)
H1, H1S = 9.0, 9.8         # peitoril do 1º piso / laje
H2, H2S = 18.0, 18.8      # topo das paredes do 2º / laje do 3º
H3, H3S = 27.0, 27.8      # topo das paredes do 3º / laje do teto
WOOD, WOOD2, WOODF = '#3c2414', '#2a1810', '#4a2e18'
STONEP, BALUS = '#e8e0cd', '#d9d0be'
ATR = (599.0, 204.0, 615.0, 214.0)  # átrio (vão no 2º andar)

# piso e platô
S(rect(CGX0-2, CGY0-2, CGX1+2, 235), 0, 0.4, '#d8cfbd', 'predios', 'centro_guerreiros')
F(rect(CGX0-2, 230, CGX1+2, 235), 'patio', 'centro_guerreiros')
F(rect(CGIX0, CGIY0, CGIX1, CGIY1), 'patio', 'salao_gavetas')

# paredes do térreo (vãos só na fachada norte)
def parede_com_vãos(x0, y0, x1, y1, base, top, place, vaos=()):
    segs = [(x0, y0, x1, y1)]
    for a, b in vaos:
        nxt = []
        for sx0, sy0, sx1, sy1 in segs:
            # vão no eixo x, parede horizontal
            if sy0 == sy1 or abs(sy1 - sy0) <= 1.2:
                yy0, yy1 = min(sy0, sy1), max(sy0, sy1)
                if yy0 <= (y0+y1)/2 <= yy1 and not (b <= min(sx0, sx1) or a >= max(sx0, sx1)):
                    lo, hi = min(sx0, sx1), max(sx0, sx1)
                    if lo < a: nxt.append((lo, sy0, a, sy1))
                    if b < hi: nxt.append((b, sy0, hi, sy1))
                    continue
            nxt.append((sx0, sy0, sx1, sy1))
        segs = nxt
    for sx0, sy0, sx1, sy1 in segs:
        S(rect(min(sx0, sx1), min(sy0, sy1), max(sx0, sx1), max(sy0, sy1)), base, top, WALL, 'predios', place)

# muro: 1 m de espessura
# sul, leste, oeste: fechados; norte com duas portas
# sul do núcleo: vão central de 6 m para a ala sul (ampliação 23/11/2026)
S(rect(CGX0, CGY0, 604.0, CGY0+1), 0.4, H1, WALL, 'predios', 'centro_guerreiros')
S(rect(610.0, CGY0, CGX1, CGY0+1), 0.4, H1, WALL, 'predios', 'centro_guerreiros')
S(rect(604.0, CGY0, 610.0, CGY0+1), 5.4, H1, WALL, 'predios', 'centro_guerreiros')  # lintel
S(rect(CGX0, CGY0, CGX0+1, CGY1), 0.4, H1, WALL, 'predios', 'centro_guerreiros')           # oeste
S(rect(CGX1-1, CGY0, CGX1, CGY1), 0.4, H1, WALL, 'predios', 'centro_guerreiros')           # leste
# norte: três trechos entre as portas
S(rect(CGX0, CGY1-1, CG_ENT1[0], CGY1), 0.4, H1, WALL, 'predios', 'centro_guerreiros')
S(rect(CG_ENT1[1], CGY1-1, CG_ENT2[0], CGY1), 0.4, H1, WALL, 'predios', 'centro_guerreiros')
S(rect(CG_ENT2[1], CGY1-1, CGX1, CGY1), 0.4, H1, WALL, 'predios', 'centro_guerreiros')
# lintel sobre as portas
for a, b in (CG_ENT1, CG_ENT2):
    S(rect(a, CGY1-1, b, CGY1), 5.4, H1, WALL, 'predios', 'centro_guerreiros')

# pórtico e degraus
for i in range(4):
    S(rect(CGPX0-1+i*0.4, 230-i*2, CGPX1+1-i*0.4, 230-i*2+2.2), 0, 0.35*(i+1), '#e7dfcc', 'predios', 'centro_guerreiros')
columns_rect(CGPX0, CGPY0, CGPX1, CGPY1, 6.5, 0.9, 0.4, H1, 'centro_guerreiros', sides='n')
S(rect(CGPX0-0.8, CGPY1-0.6, CGPX1+0.8, CGPY1+0.6), H1, H1+0.8, MARBLE, 'predios', 'centro_guerreiros')
# frontão simples do pórtico
for i in range(4):
    f = i/4*0.5
    S(rect(CGPX0+ (CGPX1-CGPX0)*f, CGPY1-0.8, CGPX1- (CGPX1-CGPX0)*f, CGPY1+0.8), H1+0.8+i*0.7, H1+1.5+i*0.7, ROOF if i % 2 == 0 else ROOF2, 'predios', 'centro_guerreiros')

# colunas internas (entrada e corredor central)
for x in (595, 619):
    for y in (218, 208, 198):
        S(circ(x, y, 0.7, 8), 0.4, H1, MARBLE, 'predios', 'salao_gavetas')
# coluna entre as duas portas
S(circ(607, 219.5, 0.75, 8), 0.4, H1, MARBLE, 'predios', 'salao_gavetas')

def tocha(x, y, z=0.4, place='salao_gavetas'):
    S(circ(x, y, 0.35, 6), z, z+3.2, '#a8743a', 'predios', place)
    S(circ(x, y, 0.7, 8), z+3.2, z+3.8, '#a8743a', 'predios', place)
    S(circ(x, y, 0.55, 7), z+3.8, z+4.8, '#ff8a2a', 'predios', place)
    S(circ(x, y, 0.28, 6), z+4.8, z+5.5, '#ffd34d', 'predios', place)

# tochas nos corredores e nas paredes
for x, y in ((593.5, 213), (621.5, 213), (593.5, 203), (621.5, 203),
             (593.5, 218), (621.5, 218), (607, 197), (607, 219.5)):
    tocha(x, y)

# escudos e lanças na parede norte (externa, entre as portas e nas laterais)
def escudo(x, y, z0=3.2, place='centro_guerreiros'):
    S(circ(x, y, 0.7, 8), z0, z0+1.6, '#8a4a22', 'predios', place)
    S(circ(x, y, 0.4, 8), z0+0.3, z0+1.3, '#d9b343', 'predios', place)
def lanca(x, y, z0=2.8, place='centro_guerreiros'):
    S(rect(x-0.08, y-0.08, x+0.08, y+0.08), z0, z0+3.6, '#4b3420', 'predios', place)
    S(circ(x, y, 0.16, 6), z0+3.6, z0+4.2, '#c5b48a', 'predios', place)
for x in (592.8, 596.0, 607.0, 618.0, 621.2):
    escudo(x, 222.15)
    lanca(x-0.55, 222.15)
    lanca(x+0.55, 222.15)

# fileiras de estantes (Definido por mim a pedido do Vinicyus em 21/11/2026)
# S1 y=215-216 frente sul; S2 y=210-211 frente norte; S3 y=205-206 frente sul; S4 y=200-201 frente norte
FILEIRAS = [
    (215.0, 's'),  # frente em y=215
    (210.0, 'n'),  # frente em y=211
    (205.0, 's'),
    (200.0, 'n'),
]
for y0, frente in FILEIRAS:
    for i in range(12):
        x0 = 595.0 + i * 2.0
        S(rect(x0 + 0.06, y0, x0 + 1.94, y0 + 1.0), 0.4, 1.65, WOOD, 'predios', 'salao_gavetas')
        S(rect(x0 + 0.94, y0, x0 + 1.06, y0 + 1.0), 0.5, 1.75, WOOD2, 'predios', 'salao_gavetas')
        if frente == 's':
            fy0, fy1 = y0 - 0.10, y0 + 0.06
        else:
            fy0, fy1 = y0 + 0.94, y0 + 1.10
        S(rect(x0 + 0.14, fy0, x0 + 0.90, fy1), 0.55, 1.55, WOODF, 'predios', 'salao_gavetas')
        S(rect(x0 + 1.10, fy0, x0 + 1.86, fy1), 0.55, 1.55, WOODF, 'predios', 'salao_gavetas')
        # plaquinhas numeradas (bronze)
        S(rect(x0 + 0.38, fy0 - 0.02 if frente == 's' else fy0, x0 + 0.66, fy1 + 0.02 if frente == 'n' else fy1), 1.35, 1.52, '#d9b343', 'predios', 'salao_gavetas')
        S(rect(x0 + 1.34, fy0 - 0.02 if frente == 's' else fy0, x0 + 1.62, fy1 + 0.02 if frente == 'n' else fy1), 1.35, 1.52, '#d9b343', 'predios', 'salao_gavetas')

# escada no canto sudoeste (térreo → 2º)
sx0, sy0, sx1, sy1 = 591.4, 195.4, 594.8, 200.6
for i in range(10):
    t = i / 10
    S(rect(sx0, sy0 + i * 0.50, sx1, sy0 + (i + 1) * 0.50 + 0.15), 0.4 + t * (H1S - 0.4), 0.4 + (t + 0.12) * (H1S - 0.4) + 0.2, STONEP, 'predios', 'centro_guerreiros')

# laje do 2º andar com átrio (o museu fica na galeria)
S(rect(CGX0, CGY0, CGX1, CGY1), H1, H1S, STONEP, 'predios', 'museu_armaduras', holes=[rect(*ATR)])
# guarda-corpo do átrio
ax0, ay0, ax1, ay1 = ATR
for (x0, y0, x1, y1) in ((ax0, ay0, ax1, ay0+0.3), (ax0, ay1-0.3, ax1, ay1), (ax0, ay0, ax0+0.3, ay1), (ax1-0.3, ay0, ax1, ay1)):
    S(rect(x0, y0, x1, y1), H1S, H1S+1.1, BALUS, 'predios', 'museu_armaduras')

# paredes do 2º andar
S(rect(CGX0, CGY0, CGX1, CGY0+1), H1S, H2, WALL, 'predios', 'museu_armaduras')
S(rect(CGX0, CGY1-1, CGX1, CGY1), H1S, H2, WALL, 'predios', 'museu_armaduras')
S(rect(CGX0, CGY0, CGX0+1, CGY1), H1S, H2, WALL, 'predios', 'museu_armaduras')
S(rect(CGX1-1, CGY0, CGX1, CGY1), H1S, H2, WALL, 'predios', 'museu_armaduras')
# janelas (vãos com lintel) nas faces leste e oeste
for y in (198.0, 206.0, 214.0):
    for x0, x1 in ((CGX0, CGX0+1), (CGX1-1, CGX1)):
        S(rect(x0, y, x1, y+2.4), H1S+1.6, H1S+3.6, '#1c1a16', 'predios', 'museu_armaduras')

# escada 2º → 3º (continuação no canto sudoeste, rumo ao norte)
for i in range(10):
    t_ = i / 10
    S(rect(sx0, 201.0 + i * 0.50, sx1, 201.0 + (i + 1) * 0.50 + 0.15), H1S + t_ * (H2S - H1S), H1S + (t_ + 0.12) * (H2S - H1S) + 0.2, STONEP, 'predios', 'estatuas_monstros')

# laje do 3º andar com átrio
S(rect(CGX0, CGY0, CGX1, CGY1), H2, H2S, STONEP, 'predios', 'estatuas_monstros', holes=[rect(*ATR)])
for (x0, y0, x1, y1) in ((ax0, ay0, ax1, ay0+0.3), (ax0, ay1-0.3, ax1, ay1), (ax0, ay0, ax0+0.3, ay1), (ax1-0.3, ay0, ax1, ay1)):
    S(rect(x0, y0, x1, y1), H2S, H2S+1.1, BALUS, 'predios', 'estatuas_monstros')

# paredes do 3º andar
S(rect(CGX0, CGY0, CGX1, CGY0+1), H2S, H3, WALL, 'predios', 'estatuas_monstros')
S(rect(CGX0, CGY1-1, CGX1, CGY1), H2S, H3, WALL, 'predios', 'estatuas_monstros')
S(rect(CGX0, CGY0, CGX0+1, CGY1), H2S, H3, WALL, 'predios', 'estatuas_monstros')
S(rect(CGX1-1, CGY0, CGX1, CGY1), H2S, H3, WALL, 'predios', 'estatuas_monstros')
for y in (198.0, 206.0, 214.0):
    for x0, x1 in ((CGX0, CGX0+1), (CGX1-1, CGX1)):
        S(rect(x0, y, x1, y+2.4), H2S+1.6, H2S+3.6, '#1c1a16', 'predios', 'estatuas_monstros')

# laje do teto no topo do 3º andar (acima dela, o telhado)
S(rect(CGX0-0.6, CGY0-0.6, CGX1+0.6, CGY1+0.6), H3, H3S, MARBLE, 'predios', 'centro_guerreiros')
# guarda-corpo baixo na borda do teto
for (x0, y0, x1, y1) in ((CGX0, CGY0, CGX1, CGY0+0.35), (CGX0, CGY1-0.35, CGX1, CGY1), (CGX0, CGY0, CGX0+0.35, CGY1), (CGX1-0.35, CGY0, CGX1, CGY1)):
    S(rect(x0, y0, x1, y1), H3S, H3S+1.0, BALUS, 'predios', 'centro_guerreiros')

# Teto do Centro de Guerreiros (aprovado em 18/12/2026: não existe 4º andar; acima do 3º andar fica apenas o teto).
# Antes (21/11/2026) havia aqui um 4º andar menor e afunilado, com a águia gigante como NPC; foi removido.
# Telhado de duas águas, cumeeira no sentido leste–oeste (forma do teto: Proposta minha, só visual).
_RX0, _RX1 = CGX0-0.6, CGX1+0.6
_RY0, _RY1 = CGY0-0.6, CGY1+0.6
_RCY = (_RY0 + _RY1) / 2
_RZ0, _RZH = H3S, 4.0
_half = (_RY1 - _RY0) / 2
_NS = 12
for i in range(_NS):
    ya = _RY0 + (_RY1 - _RY0) * i / _NS
    yb = _RY0 + (_RY1 - _RY0) * (i + 1) / _NS
    ym = (ya + yb) / 2
    zt = _RZ0 + _RZH * (1 - abs(ym - _RCY) / _half)
    _cor = ROOF if i % 2 == 0 else ROOF2
    S(rect(_RX0, ya, _RX1, yb), _RZ0, max(zt, _RZ0 + 0.05), _cor, 'predios', 'centro_guerreiros')
# empenas (triângulos) nas pontas leste e oeste
for _xe, _sgn in ((_RX0, 1), (_RX1 - 0.5, -1)):
    for i in range(_NS):
        ya = _RY0 + (_RY1 - _RY0) * i / _NS
        yb = _RY0 + (_RY1 - _RY0) * (i + 1) / _NS
        ym = (ya + yb) / 2
        zt = _RZ0 + _RZH * (1 - abs(ym - _RCY) / _half)
        S(rect(_xe, ya, _xe + 0.5, yb), _RZ0, max(zt, _RZ0 + 0.05), WALL, 'predios', 'centro_guerreiros')
_roof_z = lambda y: _RZ0 + _RZH * (1 - abs(y - _RCY) / _half)
# plataforma / base da estátua da águia, apoiada na cumeeira
H4 = _roof_z(_RCY) - 0.3
S(rect(CG_CX-4.4, CG_CY-3.4, CG_CX+4.4, CG_CY+3.4), H4, H4+0.55, '#e8e0cd', 'predios', 'aguia_gigante')
S(rect(CG_CX-3.4, CG_CY-2.5, CG_CX+3.4, CG_CY+2.5), H4+0.55, H4+0.85, '#cfc6b4', 'predios', 'aguia_gigante')
# Águia gigante: estátua decorativa de enfeite no teto do Centro de Guerreiros (aprovado em 18/12/2026; não é NPC e não faz viagens).
ex, ey, ez = CG_CX, CG_CY, H4+1.25
# patas
for dx in (-0.55, 0.55):
    S(rect(ex+dx-0.18, ey-0.15, ex+dx+0.18, ey+0.55), ez, ez+1.3, '#c5a35a', 'predios', 'aguia_gigante')
    S(rect(ex+dx-0.35, ey+0.35, ex+dx+0.35, ey+0.7), ez, ez+0.35, '#c5a35a', 'predios', 'aguia_gigante')
# corpo
S(circ(ex, ey-0.2, 1.35, 10), ez+1.2, ez+4.4, '#6b3f1e', 'predios', 'aguia_gigante')
S(circ(ex, ey-0.15, 1.1, 10), ez+3.6, ez+5.6, '#8a5428', 'predios', 'aguia_gigante')
# cauda
S(rect(ex-0.7, ey-2.6, ex+0.7, ey-1.1), ez+1.6, ez+2.8, '#4a2c14', 'predios', 'aguia_gigante')
# asas abertas (leste–oeste)
for side in (-1, 1):
    for k in range(6):
        wx0 = ex + side * (1.1 + k * 1.15)
        wx1 = ex + side * (2.3 + k * 1.15)
        wy0, wy1 = ey - (1.5 - k * 0.12), ey + (1.5 - k * 0.12)
        zb = ez + 2.6 + k * 0.28
        cor = '#5a3216' if k % 2 == 0 else '#7a4a22'
        S(rect(min(wx0, wx1), wy0, max(wx0, wx1), wy1), zb, zb+0.85, cor, 'predios', 'aguia_gigante')
# cabeça voltada para o norte (caminho principal)
S(circ(ex, ey+1.35, 0.85, 10), ez+5.0, ez+6.8, '#e8d9b0', 'predios', 'aguia_gigante')
S(circ(ex, ey+1.45, 0.45, 8), ez+6.5, ez+7.2, '#f1ebdc', 'predios', 'aguia_gigante')
# bico
S(rect(ex-0.18, ey+1.7, ex+0.18, ey+2.7), ez+5.6, ez+6.3, '#d9b343', 'predios', 'aguia_gigante')
# olhos
for dx in (-0.35, 0.35):
    S(circ(ex+dx, ey+1.7, 0.12, 6), ez+6.3, ez+6.55, '#1c1a16', 'predios', 'aguia_gigante')

# tochas e colunas do 3º andar
for x, y in ((593.2, 197.5), (621.8, 197.5), (593.2, 218.5), (621.8, 218.5)):
    tocha(x, y, z=H2S, place='estatuas_monstros')
for x, y in ((ax0-0.4, ay0-0.4), (ax1+0.4, ay0-0.4), (ax0-0.4, ay1+0.4), (ax1+0.4, ay1+0.4)):
    S(circ(x, y, 0.55, 8), H2S, H3, MARBLE, 'predios', 'estatuas_monstros')

# estátuas genéricas (conteúdo futuro; forma ilustrativa, sem monstro definido)
def estatua(x, y, h=2.8):
    S(rect(x-0.85, y-0.85, x+0.85, y+0.85), H2S, H2S+0.7, '#cfc6b4', 'predios', 'estatuas_monstros')
    S(circ(x, y, 0.48, 8), H2S+0.7, H2S+0.7+h*0.62, '#9a958c', 'predios', 'estatuas_monstros')
    S(circ(x, y, 0.36, 8), H2S+0.7+h*0.62, H2S+0.7+h, '#a59c8a', 'predios', 'estatuas_monstros')
    S(rect(x-0.4, y-0.12, x+0.4, y+0.12), H2S+0.15, H2S+0.35, '#c5a35a', 'predios', 'estatuas_monstros')
for x, h in ((601.0, 2.6), (607.0, 3.1), (613.0, 2.8)):
    estatua(x, 197.6, h)
    estatua(x, 218.4, h + 0.2)
for y, h in ((207.0, 2.9), (211.0, 2.5)):
    estatua(593.6, y, h)
    estatua(621.4, y, h + 0.15)

# tochas no 2º andar (galeria do museu)
for x, y in ((593.2, 197.5), (621.8, 197.5), (593.2, 218.5), (621.8, 218.5)):
    tocha(x, y, z=H1S, place='museu_armaduras')

# pedestais vazios com plaquinha (conteúdo futuro; forma ilustrativa, sem item definido)
def pedestal(x, y):
    S(rect(x-0.7, y-0.7, x+0.7, y+0.7), H1S, H1S+0.9, MARBLE, 'predios', 'museu_armaduras')
    S(rect(x-0.55, y-0.55, x+0.55, y+0.55), H1S+0.9, H1S+1.05, '#d9b343', 'predios', 'museu_armaduras')
    S(rect(x-0.35, y-0.12, x+0.35, y+0.12), H1S+0.15, H1S+0.35, '#c5a35a', 'predios', 'museu_armaduras')  # plaquinha
# galeria sul, norte, leste e oeste (em volta do átrio, sem invadir o vão)
for x in (601.0, 607.0, 613.0):
    pedestal(x, 197.6)   # sul
    pedestal(x, 218.4)   # norte
for y in (207.0, 211.0):
    pedestal(593.6, y)   # oeste
    pedestal(621.4, y)   # leste

# colunas do 2º andar nos cantos do átrio
for x, y in ((ax0-0.4, ay0-0.4), (ax1+0.4, ay0-0.4), (ax0-0.4, ay1+0.4), (ax1+0.4, ay1+0.4)):
    S(circ(x, y, 0.55, 8), H1S, H2, MARBLE, 'predios', 'museu_armaduras')


# --- Ampliação 23/11/2026 (aprovada): quarteirão sul + metade esquerda do quarteirão leste ---
# Área aprovada (mínimo): lote se (580, 8, 662, 186) e a esquerda de le1 até o meio (~793),
# entre a rua do labirinto / caminho principal (norte) e a muralha sul.
# Águia gigante: estátua decorativa no teto (18/12/2026; antes, no 4º andar afunilado do núcleo). Forma das alas e visual
# aprovados em 18/12/2026 (“por enquanto sim”); o interior do acréscimo continua sem salas novas (não inventei salas, usos nem conteúdo novo).

def _ala_centro(x0, y0, x1, y1, place='centro_guerreiros', portas_n=(), portas_s=(), portas_w=(), portas_e=()):
    S(rect(x0-1.6, y0-1.6, x1+1.6, y1+1.6), 0, 0.4, '#d8cfbd', 'predios', place)
    F(rect(x0+1.2, y0+1.2, x1-1.2, y1-1.2), 'patio', place)
    def _muro(xa, ya, xb, yb, z0, z1, plc, vaos):
        # parede de 1 m; vaos = lista de (a, b) no eixo longo
        horiz = abs(yb - ya) <= 1.2
        segs = [(xa, ya, xb, yb)]
        for a, b in vaos:
            nxt = []
            for sx0, sy0, sx1, sy1 in segs:
                if horiz:
                    lo, hi = min(sx0, sx1), max(sx0, sx1)
                    if not (b <= lo or a >= hi):
                        if lo < a: nxt.append((lo, sy0, a, sy1))
                        if b < hi: nxt.append((b, sy0, hi, sy1))
                        continue
                else:
                    lo, hi = min(sy0, sy1), max(sy0, sy1)
                    if not (b <= lo or a >= hi):
                        if lo < a: nxt.append((sx0, lo, sx1, a))
                        if b < hi: nxt.append((sx0, b, sx1, hi))
                        continue
                nxt.append((sx0, sy0, sx1, sy1))
            segs = nxt
        for sx0, sy0, sx1, sy1 in segs:
            S(rect(min(sx0, sx1), min(sy0, sy1), max(sx0, sx1), max(sy0, sy1)), z0, z1, WALL, 'predios', plc)
        for a, b in vaos:
            if horiz:
                S(rect(a, min(ya, yb), b, max(ya, yb)), z0+5.0, z1, WALL, 'predios', plc)
            else:
                S(rect(min(xa, xb), a, max(xa, xb), b), z0+5.0, z1, WALL, 'predios', plc)
    andares = [
        (0.4, H1, 'centro_guerreiros', True),
        (H1S, H2, 'museu_armaduras', False),
        (H2S, H3, 'estatuas_monstros', False),
    ]
    for z0, z1, plc, chao in andares:
        _muro(x0, y1-1, x1, y1, z0, z1, plc, portas_n if chao else ())
        _muro(x0, y0, x1, y0+1, z0, z1, plc, portas_s if chao else ())
        _muro(x0, y0, x0+1, y1, z0, z1, plc, portas_w if chao else ())
        _muro(x1-1, y0, x1, y1, z0, z1, plc, portas_e if chao else ())
    S(rect(x0, y0, x1, y1), H1, H1S, STONEP, 'predios', 'museu_armaduras')
    S(rect(x0, y0, x1, y1), H2, H2S, STONEP, 'predios', 'estatuas_monstros')
    S(rect(x0-0.5, y0-0.5, x1+0.5, y1+0.5), H3, H3S, MARBLE, 'predios', 'centro_guerreiros')
    for (xa, ya, xb, yb) in ((x0, y0, x1, y0+0.35), (x0, y1-0.35, x1, y1), (x0, y0, x0+0.35, y1), (x1-0.35, y0, x1, y1)):
        S(rect(xa, ya, xb, yb), H3S, H3S+1.0, BALUS, 'predios', 'centro_guerreiros')
    # colunas internas ilustrativas (sem inventar salas)
    xs, ys = [], []
    x = x0 + 8
    while x < x1 - 8:
        xs.append(x); x += 16
    y = y0 + 8
    while y < y1 - 8:
        ys.append(y); y += 16
    for xi in xs:
        for yi in ys:
            S(circ(xi, yi, 0.7, 8), 0.4, H1, MARBLE, 'predios', 'salao_gavetas')
            S(circ(xi, yi, 0.55, 8), H1S, H2, MARBLE, 'predios', 'museu_armaduras')
            S(circ(xi, yi, 0.55, 8), H2S, H3, MARBLE, 'predios', 'estatuas_monstros')
    # janelas ilustrativas
    for z in (2.5, H1S+2.5, H2S+2.5):
        x = x0 + 10
        while x < x1 - 10:
            S(rect(x, y1-0.85, x+5, y1-0.15), z, z+4.0, '#1c1a16', 'predios', place)
            S(rect(x, y0+0.15, x+5, y0+0.85), z, z+4.0, '#1c1a16', 'predios', place)
            x += 14

# Ala sul: quarteirão pequeno logo abaixo da Águia (lote se)
SX0, SY0, SX1, SY1 = 584.0, 12.0, 658.0, 190.0
_ala_centro(SX0, SY0, SX1, SY1, portas_n=((604.0, 610.0),), portas_e=((108.0, 124.0),))
# conector núcleo ↔ ala sul (vão de ~8 m)
S(rect(602.0, 188.0, 612.0, 196.0), 0, 0.4, '#d8cfbd', 'predios', 'centro_guerreiros')
S(rect(602.0, 188.0, 603.0, 196.0), 0.4, H1, WALL, 'predios', 'centro_guerreiros')
S(rect(611.0, 188.0, 612.0, 196.0), 0.4, H1, WALL, 'predios', 'centro_guerreiros')
S(rect(602.0, 188.0, 612.0, 196.0), H1, H1S, STONEP, 'predios', 'centro_guerreiros')
S(rect(602.0, 188.0, 612.0, 196.0), H1S, H2, WALL, 'predios', 'museu_armaduras')
S(rect(602.0, 188.0, 612.0, 196.0), H2, H2S, STONEP, 'predios', 'museu_armaduras')
S(rect(602.0, 188.0, 612.0, 196.0), H2S, H3, WALL, 'predios', 'estatuas_monstros')
S(rect(602.0, 188.0, 612.0, 196.0), H3, H3S, MARBLE, 'predios', 'centro_guerreiros')

# Ala leste: metade esquerda do quarteirão grande, até mais ou menos o meio (793)
EX0, EY0, EX1, EY1 = 684.0, 12.0, 789.0, 218.0
_ala_centro(EX0, EY0, EX1, EY1, portas_n=((728.0, 736.0), (748.0, 756.0)), portas_w=((108.0, 124.0),))
# pórtico da ala leste, de frente para o caminho principal / rua do labirinto
for i in range(4):
    S(rect(724-1+i*0.35, 218+i*2.0, 760+1-i*0.35, 218+i*2.0+2.2), 0, 0.32*(i+1), '#e7dfcc', 'predios', 'centro_guerreiros')
columns_rect(724, 218, 760, 230, 7.5, 0.9, 0.4, H1, 'centro_guerreiros', sides='n')
S(rect(724, 229.4, 760, 231.0), H1, H1+0.8, MARBLE, 'predios', 'centro_guerreiros')
F(rect(720, 218, 764, 234), 'patio', 'centro_guerreiros')

# rua entre as duas alas (662..680) permanece; passagem pavimentada e um corredor alto ilustrativo
F(rect(658, 12, 684, 218), 'caminho', 'centro_guerreiros')
# corredor de ligação no nível do térreo (não fecha a rua: vão central ao rés do chão, lintel acima)
S(rect(658, 108, 684, 124), 5.4, H1, WALL, 'predios', 'centro_guerreiros')  # lintel
S(rect(658, 108, 684, 109.2), 0.4, H1, WALL, 'predios', 'centro_guerreiros')
S(rect(658, 122.8, 684, 124), 0.4, H1, WALL, 'predios', 'centro_guerreiros')
S(rect(658, 108, 684, 124), H1, H3S, '#efe6d4', 'predios', 'centro_guerreiros')
S(rect(658, 108, 684, 124), H3, H3S, MARBLE, 'predios', 'centro_guerreiros')
