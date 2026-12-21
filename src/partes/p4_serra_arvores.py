# --- SERRA DO NOROESTE (aprovada 16/11/2026): uma cordilheira contínua, em terraços ---
# Ampliada em 16/12/2026 (pedido do Vinicyus: “essa montanha tem que ser bem maior. De altura e largura para
# ambos os lados” e “tem que ser tudo isso ai e entrar um pouco pro mar ainda... E alta...”).
# A área marcada vai da costa, desce colada na muralha oeste, passa ao sul da cidade e segue muito para oeste.
# Contorno exato e alturas: PROPOSTA. A parte antiga (perto da cidade, cavernas, trilha) fica no mesmo lugar.
SERRA_ANTIGA = Polygon([(-640, 575), (MTN_X, 575), (MTN_X, 470), (120, 446), (40, 436), (-10, 425), (-14, 300), (-20, 120),
                 (-40, -40), (-110, -190), (-230, -300), (-420, -310), (-600, -200), (-680, 60), (-700, 350)])
SERRA_EXT = Polygon([(-640, 575), (-780, 575), (-840, 628), (-1050, 640), (-1300, 626), (-1420, 560), (-1480, 300),
                     (-1500, -100), (-1460, -500), (-1340, -820), (-1120, -1040), (-820, -1130), (-520, -1110),
                     (-300, -1020), (-140, -860), (-60, -640), (-24, -420), (-22, -200), (-30, -40), (-40, -40),
                     (-110, -190), (-230, -300), (-420, -310), (-600, -200), (-680, 60), (-700, 350)])
SERRA = unary_union([SERRA_ANTIGA, SERRA_EXT]).buffer(0)
SERRA = Polygon(SERRA.exterior) if SERRA.geom_type == 'Polygon' else max(SERRA.geoms, key=lambda g: g.area)
SERRA_P = prep(SERRA)
# 18/12/2026, pedido do Vinicyus: “a montanha deve entrar um pouco mais para o mar / cortando a praia assim”.
# A face norte avança 45 m para o mar (só a faixa norte, y > 470; o corpo principal, a boca da caverna à beira-mar
# e as entradas não mudam de lugar). O avanço cresce suave a partir de y 470 até 45 m em y 560.
AVANCO_MAR_M = 45.0
def _avanco_norte(y):
    t = min(1.0, max(0.0, (y - 470.0) / 90.0)); t = t*t*(3 - 2*t)
    return AVANCO_MAR_M * t
_faixa_norte = SERRA.intersection(box(-1600, 470, 250, 800))
_aneis = []
for _g in polys(_faixa_norte):
    _aneis.append(Polygon([(_x, _y + _avanco_norte(_y)) for _x, _y in _g.exterior.coords],
                          [[(_x, _y + _avanco_norte(_y)) for _x, _y in _r.coords] for _r in _g.interiors]).buffer(0))
SERRA_BASE = SERRA
_aneis.append(SERRA.intersection(_aneis[0]).buffer(0))   # ligação com o corpo, para não abrir fresta na junção          # contorno antes do avanço de 18/12/2026 (usado pelo relevo, que continua igual ao sul)
SERRA = unary_union([SERRA] + _aneis).buffer(0)
SERRA = Polygon(SERRA.exterior) if SERRA.geom_type == 'Polygon' else max(SERRA.geoms, key=lambda g: g.area)
SERRA_P = prep(SERRA)
SERRA_BASE_P = prep(SERRA_BASE)   # árvores usam o contorno anterior, para não mudar as árvores existentes
print('montanha: face norte avançada', AVANCO_MAR_M, 'm; topo norte em y', round(SERRA.bounds[3], 1))
RIDGE = unary_union([
    LineString([(-80, 520), (-260, 380), (-330, 150), (-300, -80), (-380, -230)]),   # crista antiga
    LineString([(-380, -230), (-540, -480), (-720, -730), (-920, -900)]),             # segue para o sudoeste
    LineString([(-330, 150), (-620, 170), (-930, 110), (-1230, 20)]),                 # braço para oeste
    LineString([(-260, 380), (-560, 430), (-900, 420), (-1220, 340)]),                # braço noroeste (lado do mar)
    LineString([(-300, -80), (-230, -420), (-260, -780)]),                            # espinhaço ao lado da muralha oeste
])
minx, miny, maxx, maxy = SERRA_BASE.bounds   # limites anteriores: os pinheiros existentes não mudam
_SERRA_EXT_ = SERRA_BASE.exterior   # relevo calculado pelo contorno anterior: o corpo da montanha não muda
def serra_h(x, y):
    p = Point(x, y)
    if not SERRA_P.contains(p): return 0.0
    d = _SERRA_EXT_.distance(p)
    base = min(1.0, d/150.0) ** 0.9
    rd = RIDGE.distance(p)
    ridge = math.exp(-(rd*rd)/(2*190*190))
    n = (math.sin(x/53.0) + math.cos(y/47.0) + math.sin((x-y)/71.0) + 0.6*math.cos((x+2*y)/37.0)) / 3.6
    # mais alta longe da cidade (16/12/2026, proposta): 1,0 perto da boca da montanha até ~2,1 no maciço oeste/sudoeste
    dc = math.hypot(x - 60.0, y - 470.0)
    t = min(1.0, max(0.0, (dc - 140.0) / 620.0)); t = t*t*(3 - 2*t)
    K = 1.0 + 1.1*t
    return max(0.0, 110.0 * K * base * (0.30 + 0.70*ridge) * (0.78 + 0.32*n))
STEP, CELL = 6.0, 9.0
minx, miny, maxx, maxy = SERRA_BASE.bounds   # limites anteriores
H = {}
xs = [minx + CELL*(i+0.5) for i in range(int((maxx-minx)/CELL)+1)]
ys = [miny + CELL*(j+0.5) for j in range(int((maxy-miny)/CELL)+1)]
_ys_avanco = [ys[-1] + CELL*(j+1) for j in range(int((SERRA.bounds[3] + CELL - ys[-1])/CELL) + 1)]   # 18/12/2026: só para a faixa avançada
for x in xs:
    for y in ys:
        h = serra_h(x, y)
        if h > 0: H[(x, y)] = h
H_AVANCO = {}
for x in xs:
    for y in _ys_avanco:
        h = serra_h(x, y)
        if h > 0: H_AVANCO[(x, y)] = h
MAXL = int(max(H.values())/STEP) + 1
# terraço de cima no ponto da parede de gelo (antes fixo em 90 m; agora acompanha a montanha mais alta)
Z_GELO = STEP * math.floor(serra_h(*SUBIDA_PAREDE_GELO) / STEP)
SCOLS = ['#8c9a5a', '#86935a', '#8a8a5a', '#8b7f5c', '#86775a', '#7f7058', '#7a6c58', '#776b5c', '#7d7468', '#8a8278', '#9b958c', '#aea99f',
         '#c2beb5', '#d6d3cc', '#e8e6e1', '#f4f3f0', '#fafaf8', '#ffffff', '#ffffff', '#ffffff']
LEVELS = []
_NIVEIS_CELULAS_ = []
for L_ in range(MAXL):
    thr = 0.8 if L_ == 0 else L_*STEP
    cells = [box(x-CELL/2, y-CELL/2, x+CELL/2, y+CELL/2) for (x, y), h in H.items() if h >= thr]
    _NIVEIS_CELULAS_.append(cells)
    if not cells: break
    g = unary_union(cells).buffer(6, quad_segs=2).buffer(-6, quad_segs=2)
    if L_ == 0: g = g.union(SERRA_BASE.buffer(-3)).buffer(0)
    g = g.intersection(SERRA_BASE).simplify(1.6)   # 18/12/2026: terraços do corpo como antes; a faixa avançada é desenhada à parte
    g = unary_union([p for p in polys(g) if p.area > 120])
    # Abre o corte da caverna (traçado proposta) em todos os terraços, para o interior ficar visível.
    if 'CAVE_CUT' in globals() and CAVE_CUT is not None:
        g = g.difference(CAVE_CUT).buffer(0)
        pecas = [p for p in polys(g) if p.area > 80]
        g = unary_union(pecas) if pecas else g
    # Só os terraços de cima no recorte da parede de gelo e do altar (evita engolir o gelo).
    if L_ * STEP >= Z_GELO and 'SUBIDA_GELO_CUT' in globals() and SUBIDA_GELO_CUT is not None:
        g = g.difference(SUBIDA_GELO_CUT).buffer(0)
        pecas = [p for p in polys(g) if p.area > 80]
        g = unary_union(pecas) if pecas else g
    if L_ * STEP >= 6 and 'SUBIDA_ENTRADA_MAR_CUT' in globals() and SUBIDA_ENTRADA_MAR_CUT is not None:
        g = g.difference(SUBIDA_ENTRADA_MAR_CUT).buffer(0)
        pecas = [p for p in polys(g) if p.area > 80]
        g = unary_union(pecas) if pecas else g
    # Salão: recorte local (não entra no CAVE_CUT) em todos os terraços a partir de 6 m, para o interior ficar visível no mapa, como as outras cavernas.
    if L_ * STEP >= 6 and 'SUBIDA_SALAO_MAR_CUT' in globals() and SUBIDA_SALAO_MAR_CUT is not None:
        g = g.difference(SUBIDA_SALAO_MAR_CUT).buffer(0)
        pecas = [p for p in polys(g) if p.area > 80]
        g = unary_union(pecas) if pecas else g
    if L_ * STEP >= 6 and 'SUBIDA_ESTATUA_CORUJA_CUT' in globals() and SUBIDA_ESTATUA_CORUJA_CUT is not None:
        g = g.difference(SUBIDA_ESTATUA_CORUJA_CUT).buffer(0)
        pecas = [p for p in polys(g) if p.area > 80]
        g = unary_union(pecas) if pecas else g
    # Caminho entre rochedos (aprovado 23/11/2026; traçado proposta): recorte em todos os terraços
    # para o cânion ficar visível, como as outras cavernas. Não entra no CAVE_CUT.
    if 'CAMINHO_ROCHEDO_CUT' in globals() and CAMINHO_ROCHEDO_CUT is not None:
        g = g.difference(CAMINHO_ROCHEDO_CUT).buffer(0)
        pecas = [p for p in polys(g) if p.area > 80]
        g = unary_union(pecas) if pecas else g
    LEVELS.append(g)
    SG(g, L_*STEP, (L_+1)*STEP, SCOLS[min(len(SCOLS)-1, int(((L_ / MAXL) ** 1.5) * len(SCOLS)))], 'montanha', 'montanha')
# 18/12/2026: relevo da faixa em que a face norte avançou no mar, desenhado à parte para não alterar os terraços do corpo.
_FAIXA_AVANCO = SERRA.difference(SERRA_BASE).buffer(0)
_n_faixa = 0
for L_, cells in enumerate(_NIVEIS_CELULAS_):
    thr = 0.8 if L_ == 0 else L_*STEP
    _c = cells + [box(x-CELL/2, y-CELL/2, x+CELL/2, y+CELL/2) for (x, y), h in H_AVANCO.items() if h >= thr]
    if not _c: break
    g = unary_union(_c).buffer(6, quad_segs=2).buffer(-6, quad_segs=2)
    if L_ == 0: g = g.union(SERRA.buffer(-3)).buffer(0)
    g = g.intersection(_FAIXA_AVANCO.buffer(0.5)).simplify(1.6)
    g = unary_union([p for p in polys(g) if p.area > 20])
    if L_ * STEP >= 6 and 'SUBIDA_ENTRADA_MAR_CUT' in globals() and SUBIDA_ENTRADA_MAR_CUT is not None:
        g = g.difference(SUBIDA_ENTRADA_MAR_CUT).buffer(0)
    if g.is_empty: continue
    SG(g, L_*STEP, (L_+1)*STEP, SCOLS[min(len(SCOLS)-1, int(((L_ / MAXL) ** 1.5) * len(SCOLS)))], 'montanha', 'montanha')
    _n_faixa += 1
print('faixa avançada no mar: níveis', _n_faixa, 'área m²', round(_FAIXA_AVANCO.area), 'limites', tuple(round(v) for v in _FAIXA_AVANCO.bounds))
print('serra níveis', len(LEVELS), 'pico', round(max(H.values()), 1), 'peças nível 0', len(polys(LEVELS[0])))
LEVELS_P = [prep(g) for g in LEVELS]
def serra_level(x, y):
    p = Point(x, y); lv = -1
    for i, gp in enumerate(LEVELS_P):
        if gp.contains(p): lv = i
        else: break
    return lv

# --- FLORESTA DO LESTE (pedido do Vinicyus em 16/12/2026: “Quero uma floresta bem grande nesse lugar de vermelho ai...
# Mas o personagem poderá andar por ela, entre as arvores. Essa floresta deve ser bem grande, se extender muito para a
# direita e para baixo.”). Área: a leste da muralha leste, da costa (perto do farol) para a direita e para baixo.
# Contorno exato, densidade e nome: PROPOSTA. As árvores ficam desenhadas em p4g_floresta.py.
# 21/12/2026 — estendida até a margem do rio (a leste e ao sul); o recorte exato pela margem do rio é feito em p4g_floresta.py.
FLORESTA = Polygon([(1200, 512), (1900, 514), (2880, 512), (2940, 260), (2940, -300), (2900, -800), (2740, -1160),
                    (2500, -1320), (2050, -1380), (1860, -1420), (1660, -1360), (1390, -980), (1270, -660), (1212, -420), (1200, -240)])
FLORESTA_P = prep(FLORESTA)
# --- árvores ---
blocked = [(mx0-4, my0-4, mx1+4, my1+10), (bx0-12, by0-20, bx1+12, by1+12), (216, 10, 498, 108),  # Torre de Hermes (quarteirão atrás do mercado)
           (PX0-4, RY0-4, 3000, RY1+4), (NX0-4, -3000, NX1+4, 476), (490, 214, 582, 306), (PX0-4, RY1, PX1+4, 480), (PX0-20, 455, PX1+20, 900),
           (-24, YS_MURO_ZEUS-24, 24, YS_MURO_ZEUS+24), (-24, YS_MURO_ZEUS-24, 24, MTN_Y+24), (XE-24, YS_MURO_LESTE-24, XE+24, YS_MURO_LESTE+24), (X_SUL_CASAS-24, YS_MURO_LESTE-24, X_SUL_CASAS+24, YS_MURO_LESTE+24), (X_ZEUS_E-24, YS_MURO_ZEUS-24, X_ZEUS_E+10, YS_MURO_ZEUS+10), (X_ZEUS_E-8, YS_MURO_ZEUS-8, X_ZEUS_E+8, YS_MURO_LESTE-8), (-8, YS_MURO_ZEUS-8, X_ZEUS_E+8, YS_MURO_ZEUS+8), (X_ZEUS_E-8, YS_MURO_LESTE-8, XE+8, YS_MURO_LESTE+8), (XE-24, YN_MURO_E-24, XE+24, YN_MURO_E+24), (LX0-8, LY0-14, LX1+8, LY1+8), (LX0-30, LY0-30, LX0+40, LY0+6), (590, 280, 640, 360), (MTN_X-24, YN_MURO_W-24, MTN_X+24, YN_MURO_W+24), (150, YN_MURO_W-24, 190, YN_MURO_W+24), (-8, YS_MURO_ZEUS-8, 8, MTN_Y+5), (XE-8, YS_MURO-8, XE+8, YN_MURO_E+8),
           (MTN_X-8, YN_MURO_W-8, PX0+12, YN_MURO_W+8), (PX1, YN_MURO-8, X_JOG+8, YN_MURO+8), (X_JOG-8, YN_MURO-8, X_JOG+8, YN_MURO_E+8), (X_JOG-8, YN_MURO_E-8, XE+8, YN_MURO_E+8),
           (400, 455, 500, 610), (1070, 520, 1260, 750), (203, 109, 520, 121),
           (580, 8, 662, 236), (680, 8, 793, 236),  # Centro de Guerreiros ampliado (23/11/2026)
           (793, 8, 905, 236),  # Templo de Ártemis (23/11/2026; forma proposta)
           (8, -132, 355, -7),  # Templo de Apolo (25/11/2026)
           (8, 140, 200, 330),  # Templo (templo comum; 23/11/2026 local, 1/12/2026 deixa de ser Zeus; visual proposta)
           (-210, 418, 196, 535)]  # caverna da boca da montanha (traçado proposta; descida longa + entrada + corredores)
for x, y in SUB: blocked.append((x-8, y-8, x+8, y+8))
for v in LOTES.values(): blocked.append(v)
# o lote das casas e a expansão devem aceitar Kerási nas esquinas (jardins);
# bloqueia só as casas, não o quarteirão inteiro.
if 'sul_le2' in LOTES:
    blocked[:] = [b for b in blocked if b != LOTES['sul_le2']]
if 'sul_casas_ext' in LOTES:
    blocked[:] = [b for b in blocked if b != LOTES['sul_casas_ext']]
if 'sul_h' in LOTES:
    blocked[:] = [b for b in blocked if b != LOTES['sul_h']]
for _k in ('sul_se', 'sul_le', 'sul_art', 'sul_estab_l'):
    if _k in LOTES:
        blocked[:] = [b for b in blocked if b != LOTES[_k]]
# sul_zeus permanece bloqueado (recinto do templo, como os outros templos)
if 'CASAS' in globals():
    for _typ, x0, y0, x1, y1, _door, _place in CASAS:
        blocked.append((x0 - 1.2, y0 - 1.2, x1 + 1.2, y1 + 1.2))
if 'ESTAB_BLOCOS' in globals():
    for x0, y0, x1, y1 in ESTAB_BLOCOS:
        blocked.append((x0 - 0.8, y0 - 0.8, x1 + 0.8, y1 + 0.8))
def ok(x, y, r):
    for a, b, c, d in blocked:
        if a-r < x < c+r and b-r < y < d+r: return False
    if 'SUBIDA_BLOCK_P' in dir() and SUBIDA_BLOCK_P.intersects(Point(x, y).buffer(r)):
        return False
    return True
def tree(x, y, kind, z=0.0):
    if kind == 'cipreste':
        h = random.uniform(10, 16); r = random.uniform(1.4, 2.0)
        c = random.choice(['#2e5a34', '#335f37', '#29502f'])
        S(circ(x, y, r, 7, random.random()), z, z+h*0.75, c, 'arvores', 'arvore')
        S(circ(x, y, r*0.6, 7), z+h*0.75, z+h, c, 'arvores', 'arvore')
    elif kind == 'pinheiro':
        c = random.choice(['#2f5130', '#36593a', '#2a4a2c'])
        S(circ(x, y, 0.5, 5), z, z+3, '#5f4732', 'arvores', 'arvore')
        for i, rr in enumerate((4.2, 3.2, 2.0)): S(circ(x, y, rr, 7, random.random()), z+3+i*2.6, z+5.6+i*2.6, c, 'arvores', 'arvore')
    elif kind == 'oliveira':
        S(circ(x, y, 0.55, 5), z, z+2.2, '#6d553a', 'arvores', 'arvore')
        r = random.uniform(2.8, 4.2); c = random.choice(['#7f9156', '#8a9a5f', '#73884f'])
        S(blob(x, y, r, r*0.9, n=9, j=0.2, seed=int(x*7+y*3)), z+2.2, z+4.8, c, 'arvores', 'arvore')
        S(blob(x+0.6, y+0.4, r*0.6, r*0.55, n=8, j=0.2, seed=int(x*5+y)), z+4.8, z+6.0, c, 'arvores', 'arvore')
    else:
        S(circ(x, y, 0.5, 5), 0, 2.2, '#6d553a', 'kerasi', 'kerasi')
        S(blob(x, y, 2.8, 2.6, n=9, j=0.15, seed=int(x+y)), 2.2, 5.0, '#4f8a3a', 'kerasi', 'kerasi')
        for dx, dy in ((1.6, 0.8), (-1.4, 1.2), (0.3, -1.7), (-0.9, -1.0), (1.1, -0.6), (0.0, 1.8)): S(circ(x+dx, y+dy, 0.75, 6), 4.6, 5.8, '#e0142a', 'kerasi', 'kerasi')
def tline(pts):
    for x, y in pts:
        if ok(x, y, 1.5) and not SERRA_BASE_P.contains(Point(x, y)): tree(x, y, 'cipreste')
tline([(x, 292) for x in range(270, 500, 14)])
tline([(505, y) for y in range(300, 452, 14)] + [(567, y) for y in range(300, 452, 14)])
tline([(505, y) for y in range(int(YS_MURO_LESTE+12), 226, 14)] + [(567, y) for y in range(int(YS_MURO_LESTE+12), 226, 14)])
tline([(205, y) for y in range(292, 440, 13)] + [(266, y) for y in range(296, 450, 13)])
placed = tries = 0
while placed < 380 and tries < 60000:
    tries += 1
    x, y = random.uniform(10, XE-10), random.uniform(10, 450)
    if ok(x, y, 4) and not SERRA_BASE_P.contains(Point(x, y)): tree(x, y, random.choice(['oliveira', 'oliveira', 'cipreste'])); placed += 1
# --- ÁRVORES DE KERÁSI (aprovado 16/11/2026): pelo menos uma em cada esquina / cruzamento, calculado das ruas ---
RUAS = [('h', PX0, RY0, XE-8, RY1), ('v', NX0, YS_MURO_LESTE+8, NX1, 470), ('v', PX0, RY1, PX1, 476), ('h', 205, 112, 505, 118), ('h', NX0, -7, NX1, 8)]
if 'CASAS_RUAS' in globals():
    RUAS.extend(CASAS_RUAS)
if 'ESTAB_RUAS' in globals():
    RUAS.extend(ESTAB_RUAS)
if 'ZEUS_RUAS' in globals():
    RUAS.extend(ZEUS_RUAS)
for lado_, k_ in LENT:
    if lado_ == 's': RUAS.append(('v', LX0+k_*LC+2, RY1, LX0+(k_+1)*LC-2, LY0))
    else: RUAS.append(('h', NX1, LY0+k_*LC+2, LX0, LY0+(k_+1)*LC-2))
def na_rua(x, y, m=1.5):
    if math.hypot(x-536, y-260) < 44+m: return True
    return any(a-m < x < c+m and b-m < y < d+m for _, a, b, c, d in RUAS)
KER_BLOCK = [bx for bx in blocked if not (bx[0] <= LX0 and bx[2] >= LX1) and tuple(bx) not in ((490, 214, 582, 306), (PX0-4, RY0-4, 3000, RY1+4), (NX0-4, -3000, NX1+4, 476), (PX0-4, RY1, PX1+4, 480))]
def ok_k(x, y):
    if na_rua(x, y) or SERRA_BASE_P.contains(Point(x, y)): return False
    if not dentro_da_muralha(x, y, 6): return False
    if LX0-3 < x < LX1+3 and LY0-3 < y < LY1+3: return False
    return all(not (a-2 < x < c+2 and b-2 < y < d+2) for a, b, c, d in KER_BLOCK)
INTERS = []
for i, (o1, a1, b1, c1, d1) in enumerate(RUAS):
    for o2, a2, b2, c2, d2 in RUAS[i+1:]:
        if o1 == o2: continue
        x0, y0, x1, y1 = max(a1, a2)-0.5, max(b1, b2)-0.5, min(c1, c2)+0.5, min(d1, d2)+0.5
        if x0 <= x1 and y0 <= y1: INTERS.append((x0+0.5, y0+0.5, x1-0.5, y1-0.5))
KERASI = []
def plant(x, y):
    tree(x, y, 'kerasi'); KERASI.append((round(x, 1), round(y, 1)))
for (x0, y0, x1, y1) in INTERS:
    cx_, cy_ = (x0+x1)/2, (y0+y1)/2
    if math.hypot(cx_-536, cy_-260) < 50:   # trevo redondo: esquinas = 4 diagonais fora do círculo
        cands = [(536+r_*math.cos(a), 260+r_*math.sin(a)) for a in (math.pi/4, 3*math.pi/4, 5*math.pi/4, 7*math.pi/4) for r_ in (50, 56, 62)]
        cands = [c for i_, c in enumerate(cands) if ok_k(*c) and not any(math.hypot(c[0]-e[0], c[1]-e[1]) < 10 for e in cands[:i_] if ok_k(*e))]
    else:
        cands = [(x_+sx*5, y_+sy*5) for x_, sx in ((x0, -1), (x1, 1)) for y_, sy in ((y0, -1), (y1, 1))]
    n = 0
    for (x, y) in cands:
        if ok_k(x, y): plant(x, y); n += 1
    rr = 7
    while n == 0 and rr < 30:   # garante ao menos uma
        for a in range(16):
            x, y = cx_+(abs(x1-x0)/2+rr)*math.cos(a*math.pi/8), cy_+(abs(y1-y0)/2+rr)*math.sin(a*math.pi/8)
            if ok_k(x, y): plant(x, y); n += 1; break
        rr += 3
    assert n > 0, ('esquina sem Kerási', x0, y0)
def perto(x, y, d=9): return any(math.hypot(x-a, y-b) < d for a, b in KERASI)
def plant_near(cx_, cy_, r0=5, r1=40):
    rr = r0
    while rr <= r1:
        for a in range(16):
            x, y = cx_+rr*math.cos(a*math.pi/8), cy_+rr*math.sin(a*math.pi/8)
            if ok_k(x, y) and not perto(x, y, 6): plant(x, y); return True
        rr += 3
    return False
# pontas de rua e portões (todos)
PONTAS = []
for o, a, b, c, d in RUAS:
    PONTAS += [(a, (b+d)/2), (c, (b+d)/2)] if o == 'h' else [((a+c)/2, b), ((a+c)/2, d)]
GATES = [((NX0+NX1)/2, YS_MURO_LESTE+20), (XE, (RY0+RY1)/2), ((PX0+PX1)/2, YN_MURO-20), ((NX0+NX1)/2, YN_MURO-20)]
for (x, y) in PONTAS + GATES:
    if not dentro_da_muralha(x, y, 6):
        continue
    assert plant_near(x, y, 6, 50), ('ponta/portão sem Kerási', x, y)
# ao longo das ruas, a cada ~30 m, lados alternados
for o, a, b, c, d in RUAS:
    L_ = (c-a) if o == 'h' else (d-b)
    for k_ in range(int(L_ // 30) + 1):
        s = (a if o == 'h' else b) + 15 + k_*30
        side = 1 if k_ % 2 == 0 else -1
        for sd in (side, -side):
            x, y = (s, ((d if sd > 0 else b) + sd*5)) if o == 'h' else (((c if sd > 0 else a) + sd*5), s)
            if ok_k(x, y) and not perto(x, y): plant(x, y); break
# praças e áreas verdes: grupinhos espalhados (oeste, centro, leste, praia/píer)
random.seed(1611)
for (cx_, cy_) in [(536, 260), (300, 470), (250, 500), (640, 300), (760, 300), (880, 300), (1060, 300), (1120, 120), (700, 400), (950, 420), (450, 470), (150, 470), (230, 200), (600, 30), (1000, 30), (380, 200)]:
    n = 0
    for _ in range(40):
        if n >= 3: break
        x, y = cx_+random.uniform(-14, 14), cy_+random.uniform(-14, 14)
        if (cx_, cy_) == (536, 260) and math.hypot(x-536, y-260) < 10: continue   # 17/12/2026: centro livre para o Phótios
        if (ok_k(x, y) or (cx_, cy_) == (536, 260) and math.hypot(x-536, y-260) < 13) and not perto(x, y, 7): plant(x, y); n += 1
KER_GATES = GATES
print('Kerási: esquinas', len(INTERS), 'árvores', len(KERASI))
placed = tries = 0
while placed < 4300 and tries < 300000:
    tries += 1
    x, y = random.uniform(-650, XE+700), random.uniform(-600, 515)
    if -14 < x < XE+14 and YS_MURO-14 < y < 566: continue
    if X_ZEUS_E-14 < x < XE+14 and YS_MURO_LESTE-14 < y <= YS_MURO+14: continue
    if -14 < x < X_ZEUS_E+14 and YS_MURO_ZEUS-14 < y <= YS_MURO+14: continue
    if not ok(x, y, 4) or SERRA_BASE_P.contains(Point(x, y)) or FLORESTA_P.contains(Point(x, y)): continue
    if (math.sin(x/70)+math.cos(y/55)+math.sin((x+y)/90)) < -0.2 and random.random() < 0.75: continue
    tree(x, y, 'oliveira' if random.random() < 0.55 else 'cipreste'); placed += 1
# pinheiros nas encostas da serra (em cima do terraço)
placed = tries = 0
while placed < 700 and tries < 60000:
    tries += 1
    x, y = random.uniform(minx, maxx), random.uniform(miny, maxy)
    if x > -18 and y < 440: continue
    if not SERRA_BASE_P.contains(Point(x, y)): continue   # 18/12/2026: sem pinheiros novos na faixa em que a montanha avançou no mar
    lv = serra_level(x, y)
    if lv < 0 or lv > 8: continue
    if serra_level(x+5, y) != lv or serra_level(x-5, y) != lv or serra_level(x, y+5) != lv or serra_level(x, y-5) != lv: continue
    tree(x, y, 'pinheiro' if lv >= 2 else random.choice(['pinheiro', 'oliveira']), z=(lv+1)*STEP); placed += 1
