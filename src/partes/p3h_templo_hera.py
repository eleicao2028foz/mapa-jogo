# --- TEMPLO DE HERA (GAM-21, 1/12/2026).
# Lote le2: (915, 8, 1162, 222), a leste do Templo de Ártemis.
# Local: APROVADO (pedido do Vinicyus para criar o templo neste lote).
# Visual: PROPOSTA (templo grego monumental, rainha do Olimpo).
# Missão/provação: APROVADA em 1/12/2026 (definição do Vinicyus, não é proposta).
# Salão com colunas gigantes; estátua de Hera no meio. Dois jogadores próximos (até 1 m)
# clicam na estátua e ganham Impetus (Mago) ou Ictus (Knight/Paladino). 1 ou 3+: fogo pela base.
# A ideia do laser pelo olho foi descartada. Sem NPC nem monstros novos.

# Entradas cerimoniais: sul (rua leste–oeste) e oeste (alameda rumo a Ártemis);
# passagem menor ao norte, para não fechar o recinto.

HX_LOT0, HY_LOT0, HX_LOT1, HY_LOT1 = 915.0, 8.0, 1162.0, 222.0
CX, CY = (HX_LOT0 + HX_LOT1) / 2, (HY_LOT0 + HY_LOT1) / 2  # 1038.5, 115
P = 'templo_hera'

HERA_WHITE = '#f7f1e4'
HERA_CREAM = '#efe4cc'
HERA_STONE = '#d9d0bc'
HERA_GOLD = '#d4a017'
HERA_GOLD2 = '#c08912'
HERA_BLUE = '#1e3a7a'
HERA_BLUE2 = '#2a4d96'
HERA_TEAL = '#1f6b68'
HERA_TEAL2 = '#2f8a76'
HERA_LEAF = '#2d5a32'
HERA_LEAF2 = '#3a7040'
HERA_WOOD = '#5a3a22'
HERA_POME = '#b42a2a'
HERA_SKIN = '#f0d5b8'
HERA_FIRE = '#e07a28'

F(rect(HX_LOT0, HY_LOT0, HX_LOT1, HY_LOT1), 'patio', P)
# jardins laterais (grama)
F(rect(HX_LOT0 + 6, 48, 990, 210), 'grama', P)
F(rect(1087, 48, HX_LOT1 - 6, 210), 'grama', P)
F(rect(990, 196, 1087, 216), 'grama', P)
# alameda oeste até o vão entre Hera e Ártemis
F(rect(905, 104, 1006, 126), 'caminho', P)
# eixo sul (rua → pórtico → espelho d'água)
F(rect(1018, HY_LOT0, 1059, 88), 'caminho', P)


def col_hera(x, y, z0=1.2, h=18.5, r=1.45):
    S(circ(x, y, r + 0.35, 10), z0, z0 + 0.7, HERA_CREAM, 'predios', P)
    S(circ(x, y, r, 10), z0 + 0.7, z0 + h, HERA_WHITE, 'predios', P)
    S(circ(x, y, r + 0.4, 10), z0 + h, z0 + h + 0.9, HERA_GOLD, 'predios', P)


def braseiro(x, y, z0=0.0):
    S(circ(x, y, 0.7, 8), z0, z0 + 1.6, HERA_STONE, 'predios', P)
    S(circ(x, y, 1.15, 8), z0 + 1.6, z0 + 2.0, HERA_GOLD, 'predios', P)
    S(circ(x, y, 0.55, 8), z0 + 2.0, z0 + 3.1, HERA_FIRE, 'predios', P)


def romazeira(x, y, seed=1):
    S(circ(x, y, 0.7, 8), 0, 3.2, HERA_WOOD, 'predios', P)
    S(circ(x, y, 2.6, 10), 3.0, 7.4, HERA_LEAF, 'predios', P)
    S(circ(x, y, 1.8, 10), 6.4, 9.0, HERA_LEAF2, 'predios', P)
    rnd = random.Random(seed)
    for i in range(4):
        ang = rnd.random() * 2 * math.pi
        rr = 0.8 + rnd.random() * 1.2
        S(circ(x + math.cos(ang) * rr, y + math.sin(ang) * rr, 0.28, 6),
          5.4 + rnd.random() * 2.0, 6.0 + rnd.random() * 2.2, HERA_POME, 'predios', P)


def lirio(x, y):
    S(circ(x, y, 0.22, 6), 0, 0.9, HERA_LEAF, 'predios', P)
    S(circ(x, y, 0.38, 6), 0.9, 1.25, HERA_WHITE, 'predios', P)


def estatua_decorativa(x, y, rot=0):
    S(rect(x - 1.3, y - 1.3, x + 1.3, y + 1.3), 0, 1.1, HERA_STONE, 'predios', P)
    S(rect(x - 1.05, y - 1.05, x + 1.05, y + 1.05), 1.1, 1.5, HERA_GOLD, 'predios', P)
    S(circ(x, y, 0.85, 8), 1.5, 6.2, HERA_CREAM, 'predios', P)
    S(circ(x, y, 0.7, 8), 6.2, 8.0, HERA_SKIN, 'predios', P)
    S(circ(x, y, 0.85, 8), 8.0, 8.55, HERA_GOLD, 'predios', P)


def pavao(x, y, frente=1):
    # corpo e cauda em leque (decorativo, pedra + azul/ouro)
    S(circ(x, y, 1.05, 8), 0, 2.1, HERA_TEAL, 'predios', P)
    S(circ(x, y + frente * 1.3, 0.45, 8), 1.4, 3.3, HERA_TEAL2, 'predios', P)
    S(circ(x, y + frente * 1.55, 0.28, 6), 3.2, 3.7, HERA_GOLD, 'predios', P)
    for i, dx in enumerate((-2.4, -1.2, 0, 1.2, 2.4)):
        col = HERA_BLUE if i % 2 == 0 else HERA_TEAL
        S(rect(x + dx - 0.35, y - frente * 3.4, x + dx + 0.35, y - frente * 0.4),
          0.3, 3.4 + (0.4 if i == 2 else 0), col, 'predios', P)
        S(circ(x + dx, y - frente * 3.4, 0.32, 6), 3.0, 3.7, HERA_GOLD, 'predios', P)


def fonte(x, y, r=4.2):
    S(circ(x, y, r, 12), 0, 0.7, HERA_STONE, 'predios', P)
    S(circ(x, y, r - 0.7, 12), 0.5, 0.95, HERA_GOLD, 'predios', P)
    F(circ(x, y, r - 1.05, 12), 'agua', P)
    S(circ(x, y, 0.7, 8), 0.7, 3.2, HERA_WHITE, 'predios', P)
    S(circ(x, y, 0.28, 6), 3.2, 5.6, HERA_BLUE2, 'predios', P)


# --- muro baixo do recinto, com vãos sul, oeste e norte ---
WALL_H = 3.6
WX0, WY0, WX1, WY1 = HX_LOT0 + 1.5, HY_LOT0 + 1.2, HX_LOT1 - 1.5, HY_LOT1 - 1.5
WT = 1.6
GATE_S = 32.0  # vão sul (fachada principal, largo para os degraus)
GATE_W = 12.0  # vão oeste (alameda)
GATE_N = 10.0  # vão norte (circulação)
# leste (fechado)
S(rect(WX1 - WT, WY0, WX1, WY1), 0, WALL_H, HERA_CREAM, 'predios', P)
S(rect(WX1 - WT, WY0, WX1, WY1), WALL_H, WALL_H + 0.4, HERA_GOLD, 'predios', P)
# oeste, com vão
S(rect(WX0, WY0, WX0 + WT, CY - GATE_W / 2), 0, WALL_H, HERA_CREAM, 'predios', P)
S(rect(WX0, CY + GATE_W / 2, WX0 + WT, WY1), 0, WALL_H, HERA_CREAM, 'predios', P)
S(rect(WX0, WY0, WX0 + WT, CY - GATE_W / 2), WALL_H, WALL_H + 0.4, HERA_GOLD, 'predios', P)
S(rect(WX0, CY + GATE_W / 2, WX0 + WT, WY1), WALL_H, WALL_H + 0.4, HERA_GOLD, 'predios', P)
# sul, com vão central
S(rect(WX0, WY0, CX - GATE_S / 2, WY0 + WT), 0, WALL_H, HERA_CREAM, 'predios', P)
S(rect(CX + GATE_S / 2, WY0, WX1, WY0 + WT), 0, WALL_H, HERA_CREAM, 'predios', P)
S(rect(WX0, WY0, CX - GATE_S / 2, WY0 + WT), WALL_H, WALL_H + 0.4, HERA_GOLD, 'predios', P)
S(rect(CX + GATE_S / 2, WY0, WX1, WY0 + WT), WALL_H, WALL_H + 0.4, HERA_GOLD, 'predios', P)
# norte, com vão
S(rect(WX0, WY1 - WT, CX - GATE_N / 2, WY1), 0, WALL_H, HERA_CREAM, 'predios', P)
S(rect(CX + GATE_N / 2, WY1 - WT, WX1, WY1), 0, WALL_H, HERA_CREAM, 'predios', P)
S(rect(WX0, WY1 - WT, CX - GATE_N / 2, WY1), WALL_H, WALL_H + 0.4, HERA_GOLD, 'predios', P)
S(rect(CX + GATE_N / 2, WY1 - WT, WX1, WY1), WALL_H, WALL_H + 0.4, HERA_GOLD, 'predios', P)
# pilastras dos vãos
for (px, py) in (
        (CX - GATE_S / 2, WY0 + WT / 2), (CX + GATE_S / 2, WY0 + WT / 2),
        (WX0 + WT / 2, CY - GATE_W / 2), (WX0 + WT / 2, CY + GATE_W / 2),
        (CX - GATE_N / 2, WY1 - WT / 2), (CX + GATE_N / 2, WY1 - WT / 2),
):
    S(rect(px - 1.1, py - 1.1, px + 1.1, py + 1.1), 0, WALL_H + 1.6, HERA_WHITE, 'predios', P)
    S(rect(px - 1.3, py - 1.3, px + 1.3, py + 1.3), WALL_H + 1.6, WALL_H + 2.1, HERA_GOLD, 'predios', P)

# --- pórtico de entrada sul ---
PY0, PY1 = 10.0, 28.0
for x in (CX - 18, CX - 9, CX + 9, CX + 18):
    col_hera(x, 20.5, 0.0, 12.5, r=1.25)
# arquitrave e frontão do pórtico
S(rect(CX - 22, 16.5, CX + 22, 24.5), 12.5, 13.6, HERA_GOLD, 'predios', P)
S(rect(CX - 22, 16.5, CX + 22, 24.5), 13.6, 14.2, HERA_BLUE, 'predios', P)
for i, w in enumerate((20, 14, 8, 3.5)):
    S(rect(CX - w, 16.8, CX + w, 24.2), 14.2 + i * 1.15, 14.2 + (i + 1) * 1.15,
      HERA_GOLD if i % 2 == 0 else HERA_WHITE, 'predios', P)
# degraus largos da rua sul
for i in range(5):
    inset = i * 0.7
    S(rect(CX - 14 + inset, 8.2 + i * 1.55, CX + 14 - inset, 9.6 + i * 1.55),
      0, 0.35 + i * 0.32, HERA_STONE, 'predios', P)

# --- espelho d'água e fontes, entre o pórtico e o templo ---
POOL_Y0, POOL_Y1 = 42.0, 82.0
POOL_OUT = rect(CX - 22, POOL_Y0 - 1.2, CX + 22, POOL_Y1 + 1.2)
POOL_GOLD = rect(CX - 21.3, POOL_Y0 - 0.5, CX + 21.3, POOL_Y1 + 0.5)
POOL_IN = rect(CX - 20.0, POOL_Y0 + 0.7, CX + 20.0, POOL_Y1 - 0.7)
S(POOL_OUT, 0, 0.55, HERA_STONE, 'predios', P, holes=[POOL_IN])
S(POOL_GOLD, 0.45, 0.95, HERA_GOLD, 'predios', P, holes=[POOL_IN])
F(POOL_IN, 'agua', P)
# ilha baixa no espelho (passável pelas margens; a água é rasa/ilustrativa)
S(circ(CX, (POOL_Y0 + POOL_Y1) / 2, 2.4, 10), 0.2, 0.9, HERA_WHITE, 'predios', P)
S(circ(CX, (POOL_Y0 + POOL_Y1) / 2, 1.1, 8), 0.9, 1.5, HERA_GOLD, 'predios', P)
fonte(CX - 32, 62, r=3.6)
fonte(CX + 32, 62, r=3.6)
for x in (CX - 22, CX + 22):
    braseiro(x, 36.5)
    braseiro(x, 86.5)

# --- estereóbata / estilóbata do templo (eixo N–S, fachada sul) ---
SX0, SX1 = CX - 32, CX + 32
SY0, SY1 = 96.0, 188.0
# três degraus em volta (krepis)
for i, off in enumerate((4.8, 3.0, 1.4)):
    S(rect(SX0 - off, SY0 - off, SX1 + off, SY1 + off), 0, 0.45 + i * 0.4, HERA_STONE, 'predios', P)
S(rect(SX0, SY0, SX1, SY1), 1.2, 1.85, HERA_CREAM, 'predios', P)
# faixa azul-real no piso da plataforma
S(rect(SX0 + 2, SY0 + 2, SX1 - 2, SY0 + 4.2), 1.85, 2.05, HERA_BLUE, 'predios', P)
S(rect(SX0 + 2, SY1 - 4.2, SX1 - 2, SY1 - 2), 1.85, 2.05, HERA_BLUE, 'predios', P)

# peristilo: 6 colunas nas frentes (sul/norte), 13 nos lados longos
COLS_X = [SX0 + 4 + i * ((SX1 - SX0 - 8) / 5) for i in range(6)]
COLS_Y = [SY0 + 4 + i * ((SY1 - SY0 - 8) / 12) for i in range(13)]
col_pts = []
for x in COLS_X:
    col_pts.append((x, COLS_Y[0]))
    col_pts.append((x, COLS_Y[-1]))
for y in COLS_Y[1:-1]:
    col_pts.append((COLS_X[0], y))
    col_pts.append((COLS_X[-1], y))
for x, y in col_pts:
    col_hera(x, y, 1.85, 19.0, r=1.5)

# arquitrave contínuo sobre o peristilo
S(rect(SX0 + 1.2, SY0 + 1.2, SX1 - 1.2, SY1 - 1.2), 21.6, 22.8, HERA_GOLD, 'predios', P)
S(rect(SX0 + 1.2, SY0 + 1.2, SX1 - 1.2, SY1 - 1.2), 22.8, 23.4, HERA_BLUE, 'predios', P)

# telhado em duas águas (faixas N–S) + frontões sul e norte
S(rect(SX0 - 1.5, SY0 - 1.5, SX1 + 1.5, SY1 + 1.5), 23.4, 24.2, HERA_GOLD2, 'predios', P)
for i, inset in enumerate((6, 13, 20, 26)):
    h0 = 24.2 + i * 1.55
    S(rect(SX0 + inset, SY0 - 0.6, SX1 - inset, SY1 + 0.6), h0, h0 + 1.7,
      HERA_WHITE if i % 2 == 0 else HERA_CREAM, 'predios', P)
# cumeeira dourada
S(rect(CX - 2.2, SY0 - 0.4, CX + 2.2, SY1 + 0.4), 30.3, 31.2, HERA_GOLD, 'predios', P)
# frontão sul (escadaria de faixas + disco)
for i, w in enumerate((30, 22, 14, 7, 2.5)):
    S(rect(CX - w, SY0 - 3.8, CX + w, SY0 + 5.5), 23.4 + i * 1.45, 23.4 + (i + 1) * 1.45,
      HERA_GOLD if i % 2 == 0 else HERA_WHITE, 'predios', P)
S(circ(CX, SY0 + 0.8, 2.4, 10), 26.8, 29.4, HERA_BLUE, 'predios', P)
S(circ(CX, SY0 + 0.8, 1.3, 10), 29.0, 30.4, HERA_GOLD, 'predios', P)
# frontão norte (mais simples)
for i, w in enumerate((30, 20, 10, 3)):
    S(rect(CX - w, SY1 - 5.5, CX + w, SY1 + 3.8), 23.4 + i * 1.45, 23.4 + (i + 1) * 1.45,
      HERA_GOLD if i % 2 == 0 else HERA_WHITE, 'predios', P)

# --- cela (salão central), entrada única ao sul ---
CX0, CX1 = CX - 18, CX + 18
CY0, CY1 = 112.0, 176.0
DOOR = 8.0
# piso interno um pouco elevado, faixa azul
S(rect(CX0, CY0, CX1, CY1), 1.85, 2.15, HERA_CREAM, 'predios', P)
S(rect(CX0 + 2, CY0 + 2, CX1 - 2, CY1 - 2), 2.15, 2.28, HERA_BLUE, 'predios', P)
# paredes (vão só no sul)
WT2 = 2.2
S(rect(CX0, CY0, CX0 + WT2, CY1), 2.15, 20.6, HERA_WHITE, 'predios', P)
S(rect(CX1 - WT2, CY0, CX1, CY1), 2.15, 20.6, HERA_WHITE, 'predios', P)
S(rect(CX0, CY1 - WT2, CX1, CY1), 2.15, 20.6, HERA_WHITE, 'predios', P)
S(rect(CX0, CY0, CX - DOOR / 2, CY0 + WT2), 2.15, 20.6, HERA_WHITE, 'predios', P)
S(rect(CX + DOOR / 2, CY0, CX1, CY0 + WT2), 2.15, 20.6, HERA_WHITE, 'predios', P)
# lintel dourado da porta
S(rect(CX - DOOR / 2 - 1.2, CY0, CX + DOOR / 2 + 1.2, CY0 + WT2), 16.4, 21.0, HERA_GOLD, 'predios', P)
# faixas reais nas paredes internas (baixas, só decoração)
S(rect(CX0 + WT2, CY0 + 8, CX0 + WT2 + 0.35, CY1 - 4), 8.0, 10.2, HERA_BLUE, 'predios', P)
S(rect(CX1 - WT2 - 0.35, CY0 + 8, CX1 - WT2, CY1 - 4), 8.0, 10.2, HERA_BLUE, 'predios', P)

# colunas gigantes internas do salão (duas fileiras, deixando o meio livre para a estátua)
for x in (CX - 11.5, CX + 11.5):
    for y in (122.0, 166.0):
        col_hera(x, y, 2.28, 18.8, r=1.55)

# --- estátua monumental de Hera sentada no trono, NO MEIO do salão (definição dele) ---
TX, TY = CX, 144.0
# degrau do plinto
S(rect(TX - 9, TY - 6.5, TX + 9, TY + 6.2), 2.28, 3.1, HERA_STONE, 'predios', P)
S(rect(TX - 8.2, TY - 5.7, TX + 8.2, TY + 5.4), 3.1, 3.5, HERA_GOLD, 'predios', P)
# trono
S(rect(TX - 5.6, TY - 2.4, TX + 5.6, TY + 4.4), 3.5, 5.0, HERA_GOLD2, 'predios', P)
S(rect(TX - 6.0, TY + 1.6, TX + 6.0, TY + 4.8), 5.0, 11.4, HERA_GOLD, 'predios', P)  # encosto
S(rect(TX - 6.2, TY + 1.6, TX + 6.2, TY + 4.8), 11.4, 12.0, HERA_BLUE, 'predios', P)
S(rect(TX - 6.0, TY - 2.4, TX - 4.4, TY + 1.8), 5.0, 7.6, HERA_GOLD, 'predios', P)  # braços
S(rect(TX + 4.4, TY - 2.4, TX + 6.0, TY + 1.8), 5.0, 7.6, HERA_GOLD, 'predios', P)
# corpo sentado (manto azul-real) e colo
S(rect(TX - 3.3, TY - 2.0, TX + 3.3, TY + 2.0), 5.0, 9.4, HERA_BLUE, 'predios', P)
S(rect(TX - 2.4, TY - 2.6, TX + 2.4, TY + 1.2), 9.4, 12.6, HERA_BLUE2, 'predios', P)
# cabeça e coroa
S(circ(TX, TY - 0.2, 1.7, 10), 12.4, 15.6, HERA_SKIN, 'predios', P)
S(circ(TX, TY - 0.2, 2.05, 10), 15.4, 16.3, HERA_GOLD, 'predios', P)
S(rect(TX - 0.25, TY - 0.45, TX + 0.25, TY + 0.05), 16.3, 17.6, HERA_GOLD, 'predios', P)
# pavões de pedra flanqueando o trono
pavao(TX - 11.5, TY - 0.5, frente=1)
pavao(TX + 11.5, TY - 0.5, frente=1)
# braseiros do salão
braseiro(CX - 14, 120, z0=2.28)
braseiro(CX + 14, 120, z0=2.28)
braseiro(CX - 14, 168, z0=2.28)
braseiro(CX + 14, 168, z0=2.28)
# lançadores de fogo pela BASE da estátua (visual da rajada aprovada; NÃO é laser pelo olho)
for ang in (0.4, 1.2, 2.0, 2.8, 3.6, 4.4, 5.2, 6.0):
    lx, ly = TX + math.cos(ang) * 8.6, TY + math.sin(ang) * 6.4
    S(circ(lx, ly, 0.55, 8), 3.5, 4.3, HERA_GOLD, 'predios', P)
    S(circ(lx, ly, 0.35, 6), 4.3, 5.4, HERA_FIRE, 'predios', P)

# --- alameda oeste com estátuas decorativas (sem nome / não são NPC) ---
for i, y in enumerate((108.5, 115.0, 121.5)):
    estatua_decorativa(932, y)
    estatua_decorativa(958, y)
for x in (940, 972):
    braseiro(x, 107)
    braseiro(x, 123)

# --- jardim melhorado (visual aprovado em 18/12/2026): caminhos, canteiros, mesinhas, bancos, flores, lanternas ---
# caminhos laterais e ao norte (não atravessam o templo)
F(rect(968, 40, 984, 210), 'caminho', P)
F(rect(1093, 40, 1109, 210), 'caminho', P)
F(rect(968, 188, 1109, 200), 'caminho', P)
F(rect(1006, 28, 1071, 40), 'caminho', P)

def canteiro(x0, y0, x1, y1):
    S(rect(x0, y0, x1, y1), 0, 0.32, HERA_STONE, 'predios', P)
    F(rect(x0 + 0.45, y0 + 0.45, x1 - 0.45, y1 - 0.45), 'grama', P)

def mesinha(x, y):
    S(circ(x, y, 0.7, 8), 0, 0.55, HERA_STONE, 'predios', P)
    S(circ(x, y, 1.45, 8), 0.55, 0.85, HERA_WHITE, 'predios', P)
    S(circ(x, y, 1.55, 8), 0.85, 1.0, HERA_GOLD, 'predios', P)

def banco(x, y, horiz=True):
    if horiz:
        S(rect(x - 3.5, y - 0.7, x + 3.5, y + 0.7), 0, 0.7, HERA_WHITE, 'predios', P)
        S(rect(x - 3.5, y - 0.7, x - 2.9, y + 0.7), 0.7, 1.15, HERA_GOLD, 'predios', P)
        S(rect(x + 2.9, y - 0.7, x + 3.5, y + 0.7), 0.7, 1.15, HERA_GOLD, 'predios', P)
    else:
        S(rect(x - 0.7, y - 3.5, x + 0.7, y + 3.5), 0, 0.7, HERA_WHITE, 'predios', P)
        S(rect(x - 0.7, y - 3.5, x + 0.7, y - 2.9), 0.7, 1.15, HERA_GOLD, 'predios', P)
        S(rect(x - 0.7, y + 2.9, x + 0.7, y + 3.5), 0.7, 1.15, HERA_GOLD, 'predios', P)

def lanterna(x, y):
    S(circ(x, y, 0.28, 6), 0, 2.5, HERA_STONE, 'predios', P)
    S(circ(x, y, 0.22, 6), 2.5, 2.85, HERA_GOLD, 'predios', P)
    S(circ(x, y, 0.5, 8), 2.85, 3.15, HERA_GOLD, 'predios', P)
    S(circ(x, y, 0.32, 6), 3.15, 4.0, HERA_FIRE, 'predios', P)

for i, (x, y) in enumerate((
        (960, 50), (972, 70), (960, 200), (980, 208),
        (1116, 50), (1104, 70), (1116, 200), (1096, 208),
        (1000, 204), (1077, 204),
)):
    romazeira(x, y, seed=20 + i)

# canteiros
for boxc in (
        (938, 40, 962, 62), (938, 168, 962, 190),
        (1135, 40, 1155, 62), (1135, 168, 1155, 190),
        (1010, 202, 1068, 214),
):
    canteiro(*boxc)

# mais flores (lírios e romãs baixas nos canteiros e beiras)
for x, y in (
        (994, 50), (1004, 54), (1080, 50), (1070, 54),
        (994, 88), (1080, 88), (948, 150), (1128, 150),
        (946, 46), (954, 50), (946, 56),
        (1140, 46), (1148, 50), (1140, 56),
        (946, 174), (954, 178), (946, 184),
        (1140, 174), (1148, 178), (1140, 184),
        (1018, 206), (1030, 210), (1042, 206), (1054, 210), (1064, 206),
        (976, 48), (976, 90), (1101, 48), (1101, 90),
        (976, 130), (1101, 130), (976, 170), (1101, 170),
):
    lirio(x, y)

pavao(970, 175, frente=-1)
pavao(1108, 175, frente=-1)

# bancos + mesinhas (grupos de jardim)
for x, y in ((980, 150), (1097, 150), (980, 55), (1097, 55), (1038.5, 205)):
    banco(x, y, horiz=True)
    mesinha(x + (6.5 if x < 1040 else -6.5), y)
banco(948, 130, horiz=False)
banco(1128, 130, horiz=False)
mesinha(948, 138)
mesinha(1128, 138)

# lanternas ao longo dos caminhos e da alameda
for x, y in (
        (968, 45), (984, 45), (968, 85), (984, 85), (968, 125), (984, 125),
        (968, 165), (984, 165), (968, 205), (984, 205),
        (1093, 45), (1109, 45), (1093, 85), (1109, 85), (1093, 125), (1109, 125),
        (1093, 165), (1109, 165), (1093, 205), (1109, 205),
        (1012, 34), (1064, 34),
        (940, 100), (972, 100),
):
    lanterna(x, y)

# --- barreiras de nível nos vãos (entrada; nível 10 aprovado em 18/12/2026) ---
# sul
S(rect(CX - GATE_S / 2 + 1.2, WY0 + 0.15, CX + GATE_S / 2 - 1.2, WY0 + WT - 0.15), 0, 7.5, '#5b4cff', 'predios', 'entrada_templo_hera')
S(rect(CX - GATE_S / 2 + 1.2, WY0 + 0.15, CX + GATE_S / 2 - 1.2, WY0 + WT - 0.15), 7.5, 8.1, HERA_GOLD, 'predios', 'entrada_templo_hera')
# oeste
S(rect(WX0 + 0.15, CY - GATE_W / 2 + 1.0, WX0 + WT - 0.15, CY + GATE_W / 2 - 1.0), 0, 7.5, '#5b4cff', 'predios', 'entrada_templo_hera')
S(rect(WX0 + 0.15, CY - GATE_W / 2 + 1.0, WX0 + WT - 0.15, CY + GATE_W / 2 - 1.0), 7.5, 8.1, HERA_GOLD, 'predios', 'entrada_templo_hera')
# norte (vão de circulação, mesma regra)
S(rect(CX - GATE_N / 2 + 1.0, WY1 - WT + 0.15, CX + GATE_N / 2 - 1.0, WY1 - 0.15), 0, 7.5, '#5b4cff', 'predios', 'entrada_templo_hera')
S(rect(CX - GATE_N / 2 + 1.0, WY1 - WT + 0.15, CX + GATE_N / 2 - 1.0, WY1 - 0.15), 7.5, 8.1, HERA_GOLD, 'predios', 'entrada_templo_hera')
