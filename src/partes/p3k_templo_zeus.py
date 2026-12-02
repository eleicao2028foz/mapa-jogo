# --- TEMPLO DE ZEUS (GAM-24, 2/12/2026).
# Pedido do Vinicyus: a área verde a oeste da avenida central, ao sul do
# Templo de Apolo (cúpula dourada) e da antiga muralha sul, ao lado do
# Portão sul, “aqui vai ser o maior templo, o de Zeus… faça.” O recinto
# fica DENTRO do muro (a muralha avança até YS_MURO_ZEUS = −360).
# Local do pedido. Visual e tamanho: PROPOSTA — mais imponente que Hera,
# Ártemis e Apolo. Missão, magias, nível mínimo e NPCs: a definir pelo
# Vinicyus (não inventados). Sem NPC e sem barreira de nível neste mapa.

P = 'templo_zeus'
ZX0, ZY0, ZX1, ZY1 = 8.0, YS_MURO_ZEUS + 8, X_ZEUS_E, -148.0  # 8, -352, 488, -148
CX = 250.0
CY = -250.0

Z_WHITE = '#f8f4ea'
Z_CREAM = '#efe6d2'
Z_STONE = '#d4cbb6'
Z_GOLD = '#d9b343'
Z_GOLD2 = '#c08912'
Z_BLUE = '#1a3d8f'
Z_BLUE2 = '#2a5aaa'
Z_BLUE3 = '#0e2a66'
Z_SKIN = '#f0d5b8'
Z_FIRE = '#e07a28'
Z_WOOD = '#5a3a22'

F(rect(ZX0, ZY0, ZX1, ZY1), 'patio', P)
# jardins laterais
F(rect(ZX0 + 8, ZY0 + 8, 165, ZY1 - 8), 'grama', P)
F(rect(ZX0 + 8, ZY0 + 8, ZX1 - 8, CY - 58), 'grama', P)
F(rect(ZX0 + 8, CY + 58, ZX1 - 8, ZY1 - 8), 'grama', P)

# acesso pela avenida (leste): alameda até o pórtico, ao norte das torres do Portão sul
F(rect(360, CY - 16, NX0, CY + 16), 'caminho', P)
F(rect(X_ZEUS_E, -200, NX0, -132), 'caminho', P)  # ligação à rua norte, evita a torre do portão

def col_zeus(x, y, z0=2.4, h=26.0, r=1.9):
    S(circ(x, y, r + 0.45, 12), z0, z0 + 0.85, Z_CREAM, 'predios', P)
    S(circ(x, y, r, 12), z0 + 0.85, z0 + h, Z_WHITE, 'predios', P)
    # capitel dourado + colar azul
    S(circ(x, y, r + 0.22, 12), z0 + h - 1.1, z0 + h - 0.35, Z_BLUE, 'predios', P)
    S(circ(x, y, r + 0.5, 12), z0 + h - 0.35, z0 + h + 1.05, Z_GOLD, 'predios', P)


def braseiro_z(x, y, z0=0.0):
    S(circ(x, y, 0.85, 8), z0, z0 + 1.8, Z_STONE, 'predios', P)
    S(circ(x, y, 1.3, 8), z0 + 1.8, z0 + 2.25, Z_GOLD, 'predios', P)
    S(circ(x, y, 0.6, 8), z0 + 2.25, z0 + 3.5, Z_FIRE, 'predios', P)
    S(circ(x, y, 0.35, 6), z0 + 3.5, z0 + 4.3, '#ffd34d', 'predios', P)


def fonte_z(x, y, r=5.0):
    S(circ(x, y, r + 0.8, 14), 0, 0.55, Z_STONE, 'predios', P)
    S(circ(x, y, r + 0.35, 14), 0.45, 0.9, Z_GOLD, 'predios', P, holes=[circ(x, y, r - 0.7, 14)])
    F(circ(x, y, r - 0.7, 14), 'agua', P)
    S(circ(x, y, 0.7, 8), 0.2, 1.4, Z_WHITE, 'predios', P)
    S(circ(x, y, 0.35, 8), 1.4, 2.6, Z_GOLD, 'predios', P)
    S(circ(x, y, 0.55, 8), 2.6, 3.0, Z_BLUE, 'predios', P)


def raio(x, y, z0, facing='e', cor=Z_GOLD, escala=1.0):
    """Zigzag de raio dourado/azul (visual Proposta)."""
    sx = 1 if facing == 'e' else (-1 if facing == 'w' else 0)
    sy = 1 if facing == 'n' else (-1 if facing == 's' else 0)
    if sx == 0 and sy == 0:
        sx = 1
    segs = [(0, 0, 0.9, 0.4), (0.7, 0.15, 1.5, -0.5), (1.3, -0.35, 2.2, 0.35),
            (2.0, 0.2, 2.9, -0.45), (2.7, -0.3, 3.6, 0.15)]
    t = 0.28 * escala
    for x0, y0, x1, y1 in segs:
        ax, ay = x + (x0 * sx - y0 * sy) * escala, y + (x0 * sy + y0 * sx) * escala
        bx, by = x + (x1 * sx - y1 * sy) * escala, y + (x1 * sy + y1 * sx) * escala
        mx, my = (ax + bx) / 2, (ay + by) / 2
        S(rect(min(ax, bx) - t, min(ay, by) - t, max(ax, bx) + t, max(ay, by) + t),
          z0, z0 + 0.55 * escala, cor, 'predios', P)


# --- muro baixo do recinto, com vão leste (avenida) e vão norte (rua de Apolo) ---
WALL_H = 4.2
WX0, WY0, WX1, WY1 = ZX0 + 2.0, ZY0 + 2.0, ZX1 - 2.0, ZY1 - 2.0
WT = 1.8
GATE_E = 40.0
GATE_N = 16.0
# oeste (fechado)
S(rect(WX0, WY0, WX0 + WT, WY1), 0, WALL_H, Z_CREAM, 'predios', P)
S(rect(WX0, WY0, WX0 + WT, WY1), WALL_H, WALL_H + 0.45, Z_GOLD, 'predios', P)
# sul (fechado)
S(rect(WX0, WY0, WX1, WY0 + WT), 0, WALL_H, Z_CREAM, 'predios', P)
S(rect(WX0, WY0, WX1, WY0 + WT), WALL_H, WALL_H + 0.45, Z_GOLD, 'predios', P)
# norte, com vão no eixo da rua
S(rect(WX0, WY1 - WT, CX - GATE_N / 2, WY1), 0, WALL_H, Z_CREAM, 'predios', P)
S(rect(CX + GATE_N / 2, WY1 - WT, WX1, WY1), 0, WALL_H, Z_CREAM, 'predios', P)
S(rect(WX0, WY1 - WT, CX - GATE_N / 2, WY1), WALL_H, WALL_H + 0.45, Z_GOLD, 'predios', P)
S(rect(CX + GATE_N / 2, WY1 - WT, WX1, WY1), WALL_H, WALL_H + 0.45, Z_GOLD, 'predios', P)
# leste, com vão monumental no eixo do templo (acesso pela avenida)
S(rect(WX1 - WT, WY0, WX1, CY - GATE_E / 2), 0, WALL_H, Z_CREAM, 'predios', P)
S(rect(WX1 - WT, CY + GATE_E / 2, WX1, WY1), 0, WALL_H, Z_CREAM, 'predios', P)
S(rect(WX1 - WT, WY0, WX1, CY - GATE_E / 2), WALL_H, WALL_H + 0.45, Z_GOLD, 'predios', P)
S(rect(WX1 - WT, CY + GATE_E / 2, WX1, WY1), WALL_H, WALL_H + 0.45, Z_GOLD, 'predios', P)
for (px, py) in (
        (WX1 - WT / 2, CY - GATE_E / 2), (WX1 - WT / 2, CY + GATE_E / 2),
        (CX - GATE_N / 2, WY1 - WT / 2), (CX + GATE_N / 2, WY1 - WT / 2),
):
    S(rect(px - 1.3, py - 1.3, px + 1.3, py + 1.3), 0, WALL_H + 2.0, Z_WHITE, 'predios', P)
    S(rect(px - 1.5, py - 1.5, px + 1.5, py + 1.5), WALL_H + 2.0, WALL_H + 2.6, Z_GOLD, 'predios', P)

# --- propileu leste (acesso pela avenida) ---
PX0, PX1 = 455.0, 484.0
for y in (CY - 16, CY - 8, CY + 8, CY + 16):
    col_zeus((PX0 + PX1) / 2, y, 0.0, 16.0, r=1.4)
S(rect(PX0, CY - 20, PX1, CY + 20), 16.0, 17.2, Z_GOLD, 'predios', P)
S(rect(PX0, CY - 20, PX1, CY + 20), 17.2, 17.8, Z_BLUE, 'predios', P)
for i, w in enumerate((18, 12, 6, 2.2)):
    S(rect(PX0 + 1, CY - w, PX1 - 1, CY + w), 17.8 + i * 1.2, 17.8 + (i + 1) * 1.2,
      Z_GOLD if i % 2 == 0 else Z_WHITE, 'predios', P)
# raios no frontão do propileu
raio((PX0 + PX1) / 2 + 1.2, CY, 20.2, 'e', Z_GOLD, 1.1)
raio((PX0 + PX1) / 2 + 1.0, CY + 4, 19.4, 'e', Z_BLUE2, 0.7)
raio((PX0 + PX1) / 2 + 1.0, CY - 4, 19.4, 'e', Z_BLUE2, 0.7)

# --- praça e fontes, entre o propileu e a escadaria ---
fonte_z(400, CY - 28, r=5.5)
fonte_z(400, CY + 28, r=5.5)
fonte_z(430, CY, r=4.2)
for y in (CY - 22, CY + 22):
    braseiro_z(375, y)
    braseiro_z(418, y)
    braseiro_z(455, y)

# --- escadaria monumental (leste → estilóbata) ---
for i in range(8):
    inset = i * 0.85
    S(rect(332 + i * 2.15, CY - 28 + inset, 334.4 + i * 2.15, CY + 28 - inset),
      0, 0.38 + i * 0.38, Z_STONE, 'predios', P)

# --- estereóbata / estilóbata (eixo L–O, fachada leste, maior que Hera) ---
# Hera: 64 × 92 m, 6×13 colunas, capitéis a ~21 m. Zeus: 96 × 150 m, 8×17, ~29 m.
SX0, SX1 = 175.0, 325.0   # 150 m no eixo leste–oeste
SY0, SY1 = CY - 48.0, CY + 48.0  # 96 m no eixo norte–sul
# cinco degraus em volta (krepis)
for i, off in enumerate((8.0, 6.2, 4.5, 2.8, 1.3)):
    S(rect(SX0 - off, SY0 - off, SX1 + off, SY1 + off), 0, 0.5 + i * 0.42, Z_STONE, 'predios', P)
S(rect(SX0, SY0, SX1, SY1), 2.1, 2.85, Z_CREAM, 'predios', P)
# faixas azul e ouro no piso
S(rect(SX0 + 2.5, SY0 + 2.5, SX0 + 5.5, SY1 - 2.5), 2.85, 3.05, Z_BLUE, 'predios', P)
S(rect(SX1 - 5.5, SY0 + 2.5, SX1 - 2.5, SY1 - 2.5), 2.85, 3.05, Z_BLUE, 'predios', P)
S(rect(SX0 + 5.5, SY0 + 2.5, SX1 - 5.5, SY0 + 5.0), 2.85, 3.05, Z_GOLD, 'predios', P)
S(rect(SX0 + 5.5, SY1 - 5.0, SX1 - 5.5, SY1 - 2.5), 2.85, 3.05, Z_GOLD, 'predios', P)

# peristilo: 8 colunas nas frentes (leste/oeste), 17 nos lados longos
COLS_Y = [SY0 + 5 + i * ((SY1 - SY0 - 10) / 7) for i in range(8)]
COLS_X = [SX0 + 5 + i * ((SX1 - SX0 - 10) / 16) for i in range(17)]
col_pts = []
for y in COLS_Y:
    col_pts.append((COLS_X[0], y))
    col_pts.append((COLS_X[-1], y))
for x in COLS_X[1:-1]:
    col_pts.append((x, COLS_Y[0]))
    col_pts.append((x, COLS_Y[-1]))
for x, y in col_pts:
    col_zeus(x, y, 2.85, 26.0, r=1.9)

# arquitrave e friso azul sobre o peristilo
S(rect(SX0 + 1.4, SY0 + 1.4, SX1 - 1.4, SY1 - 1.4), 29.7, 31.2, Z_GOLD, 'predios', P)
S(rect(SX0 + 1.4, SY0 + 1.4, SX1 - 1.4, SY1 - 1.4), 31.2, 32.0, Z_BLUE, 'predios', P)

# telhado em duas águas (faixas L–O) + cumeeira
S(rect(SX0 - 2.0, SY0 - 2.0, SX1 + 2.0, SY1 + 2.0), 32.0, 33.0, Z_GOLD2, 'predios', P)
for i, inset in enumerate((8, 16, 24, 32, 40)):
    h0 = 33.0 + i * 1.7
    S(rect(SX0 - 0.8, SY0 + inset, SX1 + 0.8, SY1 - inset), h0, h0 + 1.85,
      Z_WHITE if i % 2 == 0 else Z_CREAM, 'predios', P)
S(rect(SX0 - 0.5, CY - 2.4, SX1 + 0.5, CY + 2.4), 41.5, 42.6, Z_GOLD, 'predios', P)
# acrotérios: raios nos cantos e no cume leste/oeste
for (ax, ay) in ((SX0, SY0), (SX0, SY1), (SX1, SY0), (SX1, SY1)):
    S(circ(ax, ay, 1.1, 8), 32.6, 34.4, Z_GOLD, 'predios', P)
    raio(ax, ay, 34.2, 'n' if ay > CY else 's', Z_BLUE2, 0.7)
raio(SX1 + 1.5, CY, 42.4, 'e', Z_GOLD, 1.4)
raio(SX0 - 1.5, CY, 42.4, 'w', Z_GOLD, 1.4)

# frontão leste (principal), com relevo de raios dourados e azuis
for i, w in enumerate((44, 34, 24, 14, 6, 2.0)):
    S(rect(SX1 - 5.5, CY - w, SX1 + 5.0, CY + w), 32.0 + i * 1.65, 32.0 + (i + 1) * 1.65,
      Z_GOLD if i % 2 == 0 else Z_WHITE, 'predios', P)
# “relevo”: figuras esquemáticas no tímpano + raios
S(circ(SX1 - 0.4, CY, 3.0, 10), 35.6, 38.4, Z_BLUE, 'predios', P)
S(circ(SX1 - 0.4, CY, 1.7, 10), 37.8, 39.4, Z_GOLD, 'predios', P)
raio(SX1 + 0.6, CY, 36.8, 'e', Z_GOLD, 1.3)
raio(SX1 + 0.2, CY + 10, 35.2, 'e', Z_BLUE2, 0.9)
raio(SX1 + 0.2, CY - 10, 35.2, 'e', Z_BLUE2, 0.9)
# frontão oeste
for i, w in enumerate((44, 32, 20, 10, 3)):
    S(rect(SX0 - 5.0, CY - w, SX0 + 5.5, CY + w), 32.0 + i * 1.65, 32.0 + (i + 1) * 1.65,
      Z_GOLD if i % 2 == 0 else Z_WHITE, 'predios', P)
raio(SX0 - 0.8, CY, 36.4, 'w', Z_GOLD, 1.1)

# --- cela (salão), entrada única a leste ---
CX0, CX1 = 190.0, 310.0
CY0, CY1 = CY - 28.0, CY + 28.0
DOOR = 12.0
S(rect(CX0, CY0, CX1, CY1), 2.85, 3.2, Z_CREAM, 'predios', P)
S(rect(CX0 + 2.5, CY0 + 2.5, CX1 - 2.5, CY1 - 2.5), 3.2, 3.35, Z_BLUE, 'predios', P)
WT2 = 2.6
S(rect(CX0, CY0, CX0 + WT2, CY1), 3.2, 28.8, Z_WHITE, 'predios', P)           # parede oeste
S(rect(CX0, CY0, CX1, CY0 + WT2), 3.2, 28.8, Z_WHITE, 'predios', P)           # sul
S(rect(CX0, CY1 - WT2, CX1, CY1), 3.2, 28.8, Z_WHITE, 'predios', P)           # norte
S(rect(CX1 - WT2, CY0, CX1, CY - DOOR / 2), 3.2, 28.8, Z_WHITE, 'predios', P)  # leste, vão
S(rect(CX1 - WT2, CY + DOOR / 2, CX1, CY1), 3.2, 28.8, Z_WHITE, 'predios', P)
S(rect(CX1 - WT2, CY - DOOR / 2 - 1.4, CX1, CY + DOOR / 2 + 1.4), 22.0, 29.4, Z_GOLD, 'predios', P)
# faixas reais internas
S(rect(CX0 + WT2, CY0 + 6, CX0 + WT2 + 0.4, CY1 - 6), 10.0, 12.8, Z_BLUE, 'predios', P)
S(rect(CX1 - WT2 - 0.4, CY0 + 6, CX1 - WT2, CY1 - 6), 10.0, 12.8, Z_BLUE, 'predios', P)

# colunas gigantes internas (duas fileiras, meio livre para o trono)
for y in (CY - 16.0, CY + 16.0):
    for x in (210.0, 245.0, 280.0):
        col_zeus(x, y, 3.35, 24.5, r=1.7)

# --- grande estátua de Zeus no trono, no fundo oeste da cela, voltada a leste ---
TX, TY = 205.0, CY
# plinto (maior que o de Hera)
S(rect(TX - 12, TY - 9.0, TX + 10, TY + 9.0), 3.35, 4.4, Z_STONE, 'predios', P)
S(rect(TX - 11, TY - 8.2, TX + 9.0, TY + 8.2), 4.4, 4.95, Z_GOLD, 'predios', P)
# trono
S(rect(TX - 8.0, TY - 5.4, TX + 5.5, TY + 5.4), 4.95, 6.6, Z_GOLD2, 'predios', P)
S(rect(TX - 8.6, TY - 5.8, TX - 3.2, TY + 5.8), 6.6, 16.4, Z_GOLD, 'predios', P)  # encosto (oeste)
S(rect(TX - 8.8, TY - 5.8, TX - 3.0, TY + 5.8), 16.4, 17.2, Z_BLUE, 'predios', P)
S(rect(TX - 7.0, TY - 5.4, TX + 1.0, TY - 3.6), 6.6, 10.4, Z_GOLD, 'predios', P)  # braços
S(rect(TX - 7.0, TY + 3.6, TX + 1.0, TY + 5.4), 6.6, 10.4, Z_GOLD, 'predios', P)
# corpo sentado (manto azul-tempestade)
S(rect(TX - 5.0, TY - 3.6, TX + 3.2, TY + 3.6), 6.6, 13.2, Z_BLUE, 'predios', P)
S(rect(TX - 3.6, TY - 2.8, TX + 4.0, TY + 2.8), 13.2, 17.6, Z_BLUE2, 'predios', P)
# cabeça e coroa
S(circ(TX + 0.6, TY, 2.15, 12), 17.2, 21.4, Z_SKIN, 'predios', P)
S(circ(TX + 0.6, TY, 2.55, 12), 21.1, 22.2, Z_GOLD, 'predios', P)
S(rect(TX + 0.35, TY - 0.3, TX + 0.85, TY + 0.3), 22.2, 24.0, Z_GOLD, 'predios', P)
# raio na mão direita (lado sul, estendido a leste)
S(rect(TX + 3.0, TY - 5.0, TX + 5.2, TY - 3.4), 11.0, 13.2, Z_SKIN, 'predios', P)
raio(TX + 5.0, TY - 4.2, 12.4, 'e', Z_GOLD, 1.6)
raio(TX + 5.2, TY - 4.6, 13.0, 'e', Z_BLUE2, 1.1)
# águia de pedra ao lado do trono (só visual)
S(rect(TX - 2.0, TY + 7.2, TX + 3.0, TY + 10.4), 4.95, 6.0, Z_STONE, 'predios', P)
S(circ(TX + 0.4, TY + 8.8, 1.5, 8), 6.0, 9.6, Z_CREAM, 'predios', P)
S(circ(TX + 0.4, TY + 8.8, 1.1, 8), 9.4, 11.2, Z_STONE, 'predios', P)
S(rect(TX + 1.2, TY + 8.4, TX + 5.4, TY + 9.2), 8.4, 9.0, Z_CREAM, 'predios', P)  # asa

# braseiros no salão
braseiro_z(TX + 14, TY - 18, z0=3.35)
braseiro_z(TX + 14, TY + 18, z0=3.35)
braseiro_z(300, TY - 18, z0=3.35)
braseiro_z(300, TY + 18, z0=3.35)

# oliveiras no bosque oeste e nas laterais da praça
def _oliv(x, y, seed=1):
    S(circ(x, y, 0.55, 6), 0, 2.2, Z_WOOD, 'arvores', P)
    S(blob(x, y, 2.6, 2.3, n=8, j=0.18, seed=seed), 2.2, 5.0, '#7f9156', 'arvores', P)

for i, x in enumerate(range(24, 150, 18)):
    for j, y in enumerate((CY - 70, CY - 82, CY + 70, CY + 82)):
        if 28 < x < 160:
            _oliv(x + (j % 2) * 5, y, seed=20 + i * 5 + j)
for x, y in ((370, CY - 48), (370, CY + 48), (410, CY - 48), (410, CY + 48),
             (165, CY - 70), (165, CY + 70), (40, CY), (70, CY - 30), (70, CY + 30)):
    _oliv(x, y, seed=int(x + y) % 97)
for (x, y) in ((375, CY - 14), (375, CY + 14), (455, CY - 22), (455, CY + 22)):
    S(circ(x, y, 0.32, 8), 0, 0.28, '#b25534', 'predios', P)
    S(circ(x, y, 0.24, 8), 0.28, 1.1, '#b25534', 'predios', P)
    S(circ(x, y, 0.28, 8), 1.1, 1.26, Z_BLUE, 'predios', P)

print('templo de zeus: recinto', ZX0, ZY0, ZX1, ZY1, 'estilóbata 150×96, colunas 8×17 (visual Proposta; missão a definir)')
