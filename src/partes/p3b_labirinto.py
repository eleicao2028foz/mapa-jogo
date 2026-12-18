# --- LABIRINTO DE DÉDALO (aprovado 16/11/2026; nome definitivo 21/11/2026; traçado = PROPOSTA gerada com semente fixa) ---
from collections import deque
LC = 10.0                                 # tamanho da célula (m)
LX0, LY0 = 592.0, 302.0
LW, LH = 55, 19                           # células (550 m × 190 m)
LX1, LY1 = LX0 + LW*LC, LY0 + LH*LC
def gerar_labirinto(W, H, seed, salas=()):
    """Labirinto perfeito (backtracking iterativo). Retorna conjunto de passagens abertas {((i,j),(i2,j2))}."""
    rnd = random.Random(seed)
    vis = [[False]*H for _ in range(W)]
    abertos = set()
    pilha = [(0, 0)]; vis[0][0] = True
    while pilha:
        i, j = pilha[-1]
        viz = [(i+di, j+dj) for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= i+di < W and 0 <= j+dj < H and not vis[i+di][j+dj]]
        if not viz: pilha.pop(); continue
        n = rnd.choice(viz); vis[n[0]][n[1]] = True
        abertos.add(frozenset(((i, j), n))); pilha.append(n)
    for (i0, j0, i1, j1) in salas:          # salas abertas (centro, chegada de escada)
        for i in range(i0, i1+1):
            for j in range(j0, j1+1):
                if i < i1: abertos.add(frozenset(((i, j), (i+1, j))))
                if j < j1: abertos.add(frozenset(((i, j), (i, j+1))))
    return abertos
def caminho(W, H, abertos, a, b):
    prev = {a: None}; q = deque([a])
    while q:
        c = q.popleft()
        if c == b: break
        i, j = c
        for n in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
            if 0 <= n[0] < W and 0 <= n[1] < H and n not in prev and frozenset((c, n)) in abertos:
                prev[n] = c; q.append(n)
    if b not in prev: return None
    out = [b]
    while prev[out[-1]] is not None: out.append(prev[out[-1]])
    return out[::-1]
def paredes(W, H, abertos, x0, y0, c, entradas):
    """Segmentos de parede (internos + borda), sem as aberturas de entrada [(lado, índice)]."""
    segs = []
    for i in range(W):
        for j in range(H):
            if i+1 < W and frozenset(((i, j), (i+1, j))) not in abertos: segs.append(((x0+(i+1)*c, y0+j*c), (x0+(i+1)*c, y0+(j+1)*c)))
            if j+1 < H and frozenset(((i, j), (i, j+1))) not in abertos: segs.append(((x0+i*c, y0+(j+1)*c), (x0+(i+1)*c, y0+(j+1)*c)))
    for i in range(W):
        if ('s', i) not in entradas: segs.append(((x0+i*c, y0), (x0+(i+1)*c, y0)))
        if ('n', i) not in entradas: segs.append(((x0+i*c, y0+H*c), (x0+(i+1)*c, y0+H*c)))
    for j in range(H):
        if ('w', j) not in entradas: segs.append(((x0, y0+j*c), (x0, y0+(j+1)*c)))
        if ('e', j) not in entradas: segs.append(((x0+W*c, y0+j*c), (x0+W*c, y0+(j+1)*c)))
    return segs
CEN = (25, 7, 29, 11)                     # praça central (5×5 células)
LENT = [('s', 12), ('w', 4)]              # entradas: sul (de frente para o caminho principal) e oeste (perto do trevo)
LAB = gerar_labirinto(LW, LH, 20261116, salas=[CEN])
for lado, k_ in LENT:
    cel = (k_, 0) if lado == 's' else (0, k_)
    p_ = caminho(LW, LH, LAB, cel, (27, 9))
    assert p_, 'labirinto sem solução'
    print('labirinto: entrada', lado, '→ centro em', len(p_), 'células')
segL = paredes(LW, LH, LAB, LX0, LY0, LC, set(LENT))
sebe = unary_union([LineString(s_).buffer(1.4, cap_style=3, join_style=2) for s_ in segL])
F(rect(LX0, LY0, LX1, LY1), 'lab-chao', 'labirinto')
SG(sebe, 0, 7.0, '#2d5a2a', 'labirinto', 'labirinto')
SG(sebe.buffer(-0.35), 7.0, 7.9, '#3f7a36', 'labirinto', 'labirinto')
borda = LineString([(LX0, LY0), (LX1, LY0), (LX1, LY1), (LX0, LY1), (LX0, LY0)]).buffer(1.9, cap_style=3, join_style=2)
for lado, k_ in LENT:                     # abre a borda nas entradas
    if lado == 's': borda = borda.difference(box(LX0+k_*LC+1.5, LY0-4, LX0+(k_+1)*LC-1.5, LY0+4))
    else: borda = borda.difference(box(LX0-4, LY0+k_*LC+1.5, LX0+4, LY0+(k_+1)*LC-1.5))
SG(borda, 0, 9.0, '#244d22', 'labirinto', 'labirinto')
# praça central: piso de mármore, fonte e estátua
pcx, pcy = LX0+(CEN[0]+CEN[2]+1)/2*LC, LY0+(CEN[1]+CEN[3]+1)/2*LC
F(Point(pcx, pcy).buffer(22, quad_segs=8).exterior.coords[:-1], 'patio', 'labirinto')
S(circ(pcx, pcy, 10, 16), 0, 1.2, '#e8e0cd', 'labirinto', 'labirinto')
F(circ(pcx, pcy, 8.6, 16), 'agua', 'labirinto')
S(circ(pcx, pcy, 2.4, 10), 0, 4, '#e8e0cd', 'labirinto', 'labirinto')
S(circ(pcx, pcy, 1.5, 10), 4, 9, MARBLE, 'labirinto', 'labirinto')
S(circ(pcx, pcy, 2.0, 10), 9, 10.5, MARBLE, 'labirinto', 'labirinto')
S(circ(pcx, pcy, 1.0, 8), 10.5, 12, MARBLE, 'labirinto', 'labirinto')
for a_ in range(4):
    x_, y_ = pcx+16*math.cos(math.pi/4+a_*math.pi/2), pcy+16*math.sin(math.pi/4+a_*math.pi/2)
    S(circ(x_, y_, 0.5, 6), 0, 3.5, '#a8743a', 'labirinto', 'labirinto'); S(circ(x_, y_, 0.8, 7), 3.5, 5, '#ff8a2a', 'labirinto', 'labirinto')
# baú da Fórmula do Antídoto (aprovado 20/11/2026) — ao sul da fonte, na praça
BAX, BAY = pcx, pcy-16
S(rect(BAX-2.4, BAY-1.8, BAX+2.4, BAY+1.8), 0, 0.3, '#cfc6b4', 'labirinto', 'formula_antidoto')
# baú
S(rect(BAX-1.5, BAY-0.95, BAX+1.5, BAY+0.95), 0.3, 1.6, '#8a5a32', 'labirinto', 'formula_antidoto')
S(rect(BAX-1.6, BAY-1.05, BAX+1.6, BAY+1.05), 1.6, 2.0, '#6e4624', 'labirinto', 'formula_antidoto')
S(rect(BAX-0.35, BAY-0.18, BAX+0.35, BAY+0.18), 2.0, 2.35, GOLD, 'labirinto', 'formula_antidoto')
# Estátua com compartimento secreto (Fórmula da Pedra Astra Reforçada) — aprovado 09/12/2026: mudada do canto sudeste para um beco sem saída no canto noroeste, célula (1, 17).
# O jogador clica na estátua e recebe o pergaminho (1 clique, 1 vez por personagem; aprovado). Estilo/figura: Proposta.
FRX, FRY = LX0 + 1.5*LC, LY0 + 17.5*LC
S(rect(FRX-1.4, FRY-1.4, FRX+1.4, FRY+1.4), 0, 0.5, '#d9d2c3', 'labirinto', 'formula_pedra_astra_reforcada')      # base
S(rect(FRX-1.0, FRY-1.0, FRX+1.0, FRY+1.0), 0.5, 2.6, MARBLE, 'labirinto', 'formula_pedra_astra_reforcada')       # pedestal
S(rect(FRX-1.2, FRY-1.2, FRX+1.2, FRY+1.2), 2.6, 2.9, '#e8e0cd', 'labirinto', 'formula_pedra_astra_reforcada')    # tampo
S(circ(FRX, FRY, 0.55, 8), 2.9, 5.2, MARBLE, 'labirinto', 'formula_pedra_astra_reforcada')                        # corpo da figura
S(circ(FRX, FRY, 0.35, 8), 5.2, 5.9, MARBLE, 'labirinto', 'formula_pedra_astra_reforcada')                        # cabeça
S(rect(FRX+0.3, FRY-0.25, FRX+1.1, FRY+0.25), 4.0, 4.4, '#e9dcb8', 'labirinto', 'formula_pedra_astra_reforcada')  # pergaminho na mão
# compartimento secreto na base do pedestal, face sul (Proposta de visual; aprovado 09/12/2026 que a estátua tem compartimento secreto)
S(rect(FRX-0.45, FRY-1.06, FRX+0.45, FRY-0.98), 0.9, 2.0, '#5a5246', 'labirinto', 'formula_pedra_astra_reforcada')
S(rect(FRX-0.35, FRY-1.1, FRX+0.35, FRY-1.02), 1.0, 1.9, '#8a8171', 'labirinto', 'formula_pedra_astra_reforcada')
S(circ(FRX+0.22, FRY-1.14, 0.07, 6), 1.4, 1.55, GOLD, 'labirinto', 'formula_pedra_astra_reforcada')
# escada para o labirinto subterrâneo (poço com degraus, ao norte da fonte)
LSX, LSY = pcx, pcy+15
F(rect(LSX-6, LSY-4, LSX+6, LSY+5), 'buraco', 'escada_lab')
for i in range(5): S(rect(LSX-6, LSY-4+i*1.8, LSX+6, LSY-2.2+i*1.8), 0, max(0.2, 1.6-i*0.35), '#a39a8a', 'labirinto', 'escada_lab')
# portais das entradas
def portal(x, y, horizontal):
    for d_ in (-6.5, 6.5):
        px_, py_ = (x+d_, y) if horizontal else (x, y+d_)
        S(rect(px_-1.6, py_-1.6, px_+1.6, py_+1.6), 0, 9.5, MARBLE, 'labirinto', 'labirinto')
        S(circ(px_, py_, 0.9, 8), 9.5, 11.2, '#ff8a2a', 'labirinto', 'labirinto')
    S(rect(x-8, y-1.6, x+8, y+1.6) if horizontal else rect(x-1.6, y-8, x+1.6, y+8), 9.5, 10.6, '#d9b343', 'labirinto', 'labirinto')
for lado, k_ in LENT:
    if lado == 's': portal(LX0+(k_+0.5)*LC, LY0, True); F(rect(LX0+k_*LC+2, RY1, LX0+(k_+1)*LC-2, LY0), 'caminho', 'labirinto')
    else: portal(LX0, LY0+(k_+0.5)*LC, False); F(rect(NX1, LY0+k_*LC+2, LX0, LY0+(k_+1)*LC-2), 'caminho', 'labirinto')
# zona do Arachnídion (aranhas "de grama") — contorno tracejado do labirinto
F(rect(LX0-3, LY0-3, LX1+3, LY1+3), 'zona-sup', 'mon_Arachnídion', color='#7b3fa0')
# --- LABIRINTO SUBTERRÂNEO (aparece no andar −1, sem botão próprio; pedido do Vinicyus em 16/12/2026): traçado proposta ---
UC = 14.0; UW, UH = 39, 13
UX0, UY0 = LX0, LY0
ui, uj = int((LSX-UX0)//UC), int((LSY-UY0)//UC)
LABU = gerar_labirinto(UW, UH, 1611, salas=[(ui-1, uj-1, ui+1, uj+1)])
segU = paredes(UW, UH, LABU, UX0, UY0, UC, set())
paredeU = unary_union([LineString(s_).buffer(2.0, cap_style=3, join_style=2) for s_ in segU])
F(rect(UX0, UY0, UX0+UW*UC, UY0+UH*UC), 'sub-piso', 'labirinto_sub', a=-1)
SG(paredeU, 0, 6.5, '#5f574c', 'sub-paredes', 'labirinto_sub', a=-1)
SG(paredeU.buffer(-0.6), 6.5, 7.0, '#4a433b', 'sub-paredes', 'labirinto_sub', a=-1)
for i in range(5): SG(box(LSX-6, LSY-4+i*1.8, LSX+6, LSY-2.2+i*1.8), 0, 0.4*(5-i), '#a39a8a', 'sub-escadas', 'escada_lab', a=-1)
# Parte com água + ponte estreita (aprovado 23/11/2026; posições: Proposta).
# Corredor vertical em i=22, j=5..9; água dos dois lados; passagem estreita no eixo do corredor.
AGUA_X0, AGUA_Y0, AGUA_X1, AGUA_Y1 = 880.0, 372.0, 934.0, 442.0
PONTE_X0, PONTE_X1 = 905.2, 908.8
PONTE_Y0, PONTE_Y1 = 376.0, 438.0
F(rect(AGUA_X0, AGUA_Y0, AGUA_X1, AGUA_Y1), 'sub-agua', 'agua_lab_sub', a=-1)
# margens
S(rect(AGUA_X0, AGUA_Y0, AGUA_X0+8, AGUA_Y1), 0, 0.45, '#6a5a44', 'sub-paredes', 'agua_lab_sub', a=-1)
S(rect(AGUA_X1-8, AGUA_Y0, AGUA_X1, AGUA_Y1), 0, 0.45, '#6a5a44', 'sub-paredes', 'agua_lab_sub', a=-1)
S(rect(AGUA_X0, AGUA_Y0, AGUA_X1, AGUA_Y0+3), 0, 0.45, '#6a5a44', 'sub-paredes', 'agua_lab_sub', a=-1)
S(rect(AGUA_X0, AGUA_Y1-3, AGUA_X1, AGUA_Y1), 0, 0.45, '#6a5a44', 'sub-paredes', 'agua_lab_sub', a=-1)
# ponte / passagem estreita sobre a água
S(rect(PONTE_X0, PONTE_Y0, PONTE_X1, PONTE_Y1), 0.15, 0.85, '#8a7350', 'sub-escadas', 'ponte_lab_sub', a=-1)
S(rect(PONTE_X0-0.25, PONTE_Y0, PONTE_X0, PONTE_Y1), 0.85, 1.45, '#6e5a3c', 'sub-escadas', 'ponte_lab_sub', a=-1)
S(rect(PONTE_X1, PONTE_Y0, PONTE_X1+0.25, PONTE_Y1), 0.85, 1.45, '#6e5a3c', 'sub-escadas', 'ponte_lab_sub', a=-1)
# pilares da ponte
for yb in (380.0, 396.0, 412.0, 428.0):
    S(rect(PONTE_X0-0.6, yb-0.5, PONTE_X1+0.6, yb+0.5), 0, 0.85, '#5a4a34', 'sub-paredes', 'ponte_lab_sub', a=-1)
p_ = caminho(UW, UH, LABU, (ui, uj), (0, 0)); print('labirinto subterrâneo: escada → canto em', len(p_), 'células')

# 6ª missão de Atos (aprovado 23/11/2026): Raiz de Dédalo no labirinto subterrâneo.
# Aprovado: respawn em pelo menos 5 lugares, a cada 10 minutos.
# Proposta (não aprovada): estas 5 posições no mapa, espalhadas e alcançáveis a partir da escada.
def raiz_dedalo(x, y, place='raiz_dedalo'):
    S(circ(x, y, 1.8, 8), 0, 0.35, '#3a2a18', 'sub-escadas', place, a=-1)
    S(circ(x, y, 0.7, 8), 0, 2.4, '#6b3f1f', 'sub-escadas', place, a=-1)
    S(rect(x+0.3, y-0.25, x+1.6, y+0.25), 1.4, 2.0, '#7a4a24', 'sub-escadas', place, a=-1)
    S(rect(x-1.3, y-0.2, x-0.2, y+0.2), 0.8, 1.5, '#5c3418', 'sub-escadas', place, a=-1)
    S(circ(x+0.2, y+0.15, 1.1, 8), 2.2, 2.9, '#d7e8a8', 'sub-escadas', place, a=-1)
    S(circ(x+0.2, y+0.15, 0.45, 6), 2.9, 3.5, '#f3f6c8', 'sub-escadas', place, a=-1)
RAIZ_SPAWNS = [(669.0, 337.0), (669.0, 463.0), (865.0, 323.0), (1075.0, 337.0), (1075.0, 463.0)]
for (rx, ry) in RAIZ_SPAWNS:
    raiz_dedalo(rx, ry)

# --- Conteúdo aprovado do labirinto do subsolo (23/11/2026); posições: Proposta ---
# Quantidades ilustrativas (regra geral: definidas depois). Sem Polýpous e sem baú.
def _m_z(poly_fn, *a, **k):
    k.setdefault('a', -4)
    return poly_fn(*a, **k)

def crab_sub(x, y, r, col, place):
    S(circ(x, y, r, 8), 0, r * 0.55, col, 'sub-escadas', place, a=-1)
    S(circ(x - r * 0.9, y + 0.1, r * 0.35, 6), 0, r * 0.38, col, 'sub-escadas', place, a=-1)
    S(circ(x + r * 0.9, y + 0.1, r * 0.35, 6), 0, r * 0.38, col, 'sub-escadas', place, a=-1)
    S(circ(x, y, r * 0.5, 6), r * 0.5, r * 0.85, col, 'sub-escadas', place, a=-1)

def aranha_sub(x, y, r, col, place):
    S(circ(x, y, r, 8), 0, r * 0.7, col, 'sub-escadas', place, a=-1)
    S(circ(x, y, r * 0.5, 6), r * 0.65, r * 1.15, col, 'sub-escadas', place, a=-1)
    for dx, dy in ((-1.1, 0.45), (1.1, 0.45), (-1.1, -0.4), (1.1, -0.4)):
        S(circ(x + dx * r, y + dy * r, r * 0.18, 5), 0, 0.25, col, 'sub-escadas', place, a=-1)

def echinus_sub(x, y, place='mon_Echînos'):
    S(circ(x, y, 0.95, 9), 0, 0.85, '#c9a070', 'sub-escadas', place, a=-1)
    for k in range(8):
        ang = k * 3.1416 / 4
        S(circ(x + 1.05 * math.cos(ang), y + 1.05 * math.sin(ang), 0.18, 5), 0.3, 1.55, '#e8d0a0', 'sub-escadas', place, a=-1)
    S(circ(x, y, 0.4, 6), 0.8, 1.15, '#a87840', 'sub-escadas', place, a=-1)

def hera_parede(x, y, place='mon_Hera Viva'):
    # planta nas paredes (um pouco acima do chão)
    S(circ(x, y, 0.55, 7), 1.6, 3.0, '#2f5a28', 'sub-paredes', place, a=-1)
    S(circ(x, y, 0.95, 8), 2.6, 3.8, '#3d7a34', 'sub-paredes', place, a=-1)
    S(circ(x + 0.5, y - 0.25, 0.4, 6), 2.0, 3.3, '#356a2e', 'sub-paredes', place, a=-1)
    S(circ(x - 0.4, y + 0.35, 0.35, 6), 1.8, 3.1, '#2a5824', 'sub-paredes', place, a=-1)

def laco_fixo(x, y, place='laco_cipo_fixo'):
    S(circ(x, y, 1.15, 10), 0, 0.18, '#3a5a28', 'sub-escadas', place, a=-1)
    S(circ(x, y, 0.85, 10), 0.18, 0.42, '#4a7a34', 'sub-escadas', place, a=-1)
    S(circ(x, y, 0.55, 8), 0.42, 0.7, '#2f5a28', 'sub-escadas', place, a=-1)

# Echînos nas margens da água (atacam de longe quem cruza a ponte)
ECHINOS_SUB = [(888.0, 390.0), (888.0, 414.0), (888.0, 430.0), (926.0, 386.0), (926.0, 408.0), (926.0, 426.0)]
for x, y in ECHINOS_SUB:
    echinus_sub(x, y)

# Aranhas e caranguejos espalhados (ilustrativo; fora da água e da escada)
ARACHNIDION_SUB = [(627.0, 393.0), (711.0, 337.0), (739.0, 463.0), (795.0, 379.0)]
ARACHNOS_SUB = [(1019.0, 351.0), (1131.0, 337.0), (991.0, 463.0), (1131.0, 463.0)]
KARKINION_SUB = [(599.0, 337.0), (739.0, 407.0)]
KARKINOS_SUB = [(669.0, 393.0), (865.0, 477.0)]
KARKIOS_SUB = [(949.0, 323.0), (1075.0, 393.0)]
KARKOCHLOS_SUB = [(627.0, 463.0), (1019.0, 463.0)]
for x, y in ARACHNIDION_SUB:
    aranha_sub(x, y, 0.75, '#5a3060', 'mon_Arachnídion')
for x, y in ARACHNOS_SUB:
    aranha_sub(x, y, 1.35, '#3a1a40', 'mon_Arachnos')
for x, y in KARKINION_SUB:
    crab_sub(x, y, 0.95, '#d9a070', 'mon_Karkínion')
for x, y in KARKINOS_SUB:
    crab_sub(x, y, 1.3, '#c4472f', 'mon_Karkinos')
for x, y in KARKIOS_SUB:
    crab_sub(x, y, 1.35, '#3f7fd0', 'mon_Karkíos')
for x, y in KARKOCHLOS_SUB:
    crab_sub(x, y, 1.55, '#8a6240', 'mon_Karkóchlos')
    S(circ(x, y, 1.05, 8), 0.7, 1.35, '#6a4a30', 'sub-escadas', 'mon_Karkóchlos', a=-1)

# Hera Viva nas paredes (para ligar ao labirinto de cima); posições Proposta
HERA_PAREDES_SUB = [
    (620.0, 350.0), (700.0, 420.0), (760.0, 340.0), (820.0, 450.0),
    (860.0, 360.0), (980.0, 330.0), (1040.0, 420.0), (1100.0, 360.0),
    (640.0, 450.0), (780.0, 470.0), (960.0, 470.0), (1120.0, 450.0),
]
for x, y in HERA_PAREDES_SUB:
    hera_parede(x, y)

# Laços de Cipó fixos espalhados pela caverna (prendem só o jogador); quantidade aprovada em 18/12/2026: 15 a 20; posições e quantidade desenhada: Proposta
LACOS_FIXOS_SUB = [
    (640.0, 370.0), (720.0, 400.0), (800.0, 340.0), (850.0, 450.0),
    (940.0, 360.0), (1000.0, 420.0), (1080.0, 350.0), (1120.0, 430.0),
    (680.0, 450.0), (980.0, 390.0),
]
for x, y in LACOS_FIXOS_SUB:
    laco_fixo(x, y)
