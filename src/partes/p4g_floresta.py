# Floresta do leste (pedido do Vinicyus em 16/12/2026). Contorno, densidade e nome: PROPOSTA.
# Caminho na floresta: aprovado em 18/12/2026 — nada de caminho reto atravessando; trilha irregular entre as árvores.
# 21/12/2026 — aprovado: estender a floresta até a margem do rio (leste e sul, sem faixa de grama) + três aldeias de goblins iguais para caça (ocas + plataformas suspensas nas árvores).
import math as _mf
import numpy as _npf

# Recorte exato pela margem do rio (mesma geometria de p4r_lago_rio.py) para a mata ir até a beira da margem sem invadir a água.
def _cr_fl(P, n=30):
    P = [P[0]] + list(P) + [P[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = [_npf.array(q, float) for q in P[i-1:i+3]]
        for t in _npf.linspace(0, 1, n, endpoint=False):
            t2, t3 = t*t, t*t*t
            out.append(tuple(0.5*((2*p1) + (-p0+p2)*t + (2*p0-5*p1+4*p2-p3)*t2 + (-p0+3*p1-3*p2+p3)*t3)))
    out.append(tuple(map(float, P[-2])))
    return out

_RIO_PTS_FL = [(300, -2110), (470, -2110), (560, -2105), (760, -2060), (1000, -1980), (1250, -1880), (1450, -1790),
               (1650, -1660), (1800, -1470), (1900, -1340), (2050, -1290), (2250, -1265), (2450, -1240), (2620, -1140),
               (2760, -960), (2840, -720), (2860, -450), (2840, -180), (2870, 80), (2840, 330), (2800, 600)]
_RIO_C_FL = LineString(_cr_fl(_RIO_PTS_FL)).simplify(1.5)
def _rio_margem_poly(extra=8.0):
    L = _RIO_C_FL.length
    ss = _npf.linspace(0, L, 500)
    left, right = [], []
    for s_ in ss:
        p = _RIO_C_FL.interpolate(float(s_))
        p2 = _RIO_C_FL.interpolate(min(L, float(s_) + 2)); p1 = _RIO_C_FL.interpolate(max(0, float(s_) - 2))
        dx, dy = p2.x - p1.x, p2.y - p1.y; n = (dx*dx + dy*dy) ** 0.5
        nx, ny = -dy / n, dx / n
        d_foz = L - float(s_)
        w = 50 + 6*_npf.sin(float(s_)/420.0)
        if d_foz < 420: w = w + 35*(1 - d_foz/420.0)**1.3
        w = float(w) + extra
        left.append((p.x + nx*w, p.y + ny*w)); right.append((p.x - nx*w, p.y - ny*w))
    return Polygon(left + right[::-1]).buffer(0)

_MARGEM_RIO_FL = _rio_margem_poly(8.0)
_fl_clip = FLORESTA.difference(_MARGEM_RIO_FL.buffer(0.5)).buffer(0)
FLORESTA = max(polys(_fl_clip), key=lambda g: g.area)
FLORESTA_P = prep(FLORESTA)
_RIO_ARV_BLQ = prep(_MARGEM_RIO_FL.buffer(6.0))

FG(FLORESTA, 'floresta-chao', 'floresta')

def _suave(pts, passos=14):
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
        for k in range(passos):
            t = k / passos; t2 = t*t; t3 = t2*t
            x = 0.5*((2*p1[0]) + (-p0[0]+p2[0])*t + (2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2 + (-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3)
            y = 0.5*((2*p1[1]) + (-p0[1]+p2[1])*t + (2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2 + (-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)
            out.append((x, y))
    out.append(tuple(pts[-1]))
    return out

_fx0 = XE + 30
TRILHA_PRINCIPAL = _suave([
    (_fx0, 260), (1262, 252), (1320, 292), (1385, 314), (1440, 276), (1490, 232), (1555, 214),
    (1615, 250), (1660, 300), (1725, 322), (1790, 286), (1840, 240), (1905, 222), (1965, 262),
    (2010, 312), (2075, 326), (2135, 290), (2190, 242), (2255, 226), (2315, 262), (2365, 306),
    (2430, 318), (2495, 280), (2555, 240), (2620, 232), (2685, 262),
])
_L_PRINC = LineString(TRILHA_PRINCIPAL)
def _perto_trilha(p):
    q = _L_PRINC.interpolate(_L_PRINC.project(Point(p)))
    return (q.x, q.y)

# Centros das três aldeias de goblins iguais (21/12/2026): duas no fim das trilhas do sul e uma no fim leste da trilha principal norte
ALDEIA_GOBLIN_OESTE = (2060, -950)
ALDEIA_GOBLIN_LESTE = (2450, -670)
# 3ª aldeia de goblins (21/12/2026, pedido do Vinicyus: “ali também faça uma aldeia”), no fim leste da trilha principal norte, canto nordeste
ALDEIA_GOBLIN_NORDESTE = (2685, 262)

_sec_raw = [
    [(1440, 276), (1436, 350), (1470, 410), (1540, 445), (1620, 430), (1700, 452), (1790, 425), (1840, 355), (1840, 240)],
    [(1660, 300), (1690, 200), (1640, 110), (1605, 10), (1635, -110), (1600, -230), (1645, -350), (1580, -470), (1660, -590), (1790, -720), (1930, -850), ALDEIA_GOBLIN_OESTE],
    [(2190, 242), (2230, 140), (2265, 40), (2240, -80), (2300, -200), (2335, -330), (2300, -460), (2370, -580), ALDEIA_GOBLIN_LESTE],
]
FLORESTA_TRILHAS = []
for _t in _sec_raw:
    _pts = [_perto_trilha(_t[0])] + _t[1:]
    if _t is _sec_raw[0]:
        _pts = _pts[:-1] + [_perto_trilha(_t[-1])]
    FLORESTA_TRILHAS.append(_suave(_pts))

_trilha_princ_g = _L_PRINC.buffer(3.6, cap_style=1, join_style=1)
_trilhas_g = unary_union([_trilha_princ_g] + [LineString(t).buffer(2.6, cap_style=1, join_style=1) for t in FLORESTA_TRILHAS]).intersection(FLORESTA.union(box(_fx0 - 2, RY0, 3000, RY1)))
FG(_trilhas_g, 'trilha', 'floresta')
_trilhas_p = prep(_trilhas_g.buffer(2.6))

# Bloqueia árvores aleatórias da floresta nas duas clareiras + anel das plataformas das aldeias
_aldeias_blq = unary_union([Point(*ALDEIA_GOBLIN_OESTE).buffer(78), Point(*ALDEIA_GOBLIN_LESTE).buffer(78), Point(*ALDEIA_GOBLIN_NORDESTE).buffer(78)])
_estrada = box(PX0 - 4, RY0 - 6, _fx0, RY1 + 6)
_bloq_f = unary_union([_estrada, _aldeias_blq,
                       Point(XE, YN_MURO_E).buffer(40), Point(XE, YS_MURO_LESTE).buffer(40),
                       box(1060, 500, 1270, 760)]).buffer(0)
_bloq_fp = prep(_bloq_f)

rnd_f = random.Random(1612)
_grid = {}
CELL_F = 9.0
def _livre(x, y, d=9.0):
    gx, gy = int(x // CELL_F), int(y // CELL_F)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            for (a, b) in _grid.get((gx + i, gy + j), ()):
                if (a - x) ** 2 + (b - y) ** 2 < d * d: return False
    return True

fminx, fminy, fmaxx, fmaxy = FLORESTA.bounds
FLORESTA_ARVORES = 0
_tries = 0
while FLORESTA_ARVORES < 7600 and _tries < 155000:
    _tries += 1
    x, y = rnd_f.uniform(fminx, fmaxx), rnd_f.uniform(fminy, fmaxy)
    pt = Point(x, y)
    if not FLORESTA_P.contains(pt) or _RIO_ARV_BLQ.contains(pt) or _bloq_fp.contains(pt) or _trilhas_p.contains(pt): continue
    if not _livre(x, y): continue
    _grid.setdefault((int(x // CELL_F), int(y // CELL_F)), []).append((x, y))
    k = rnd_f.random()
    if k < 0.5:   # carvalho / árvore de copa larga
        h = rnd_f.uniform(9, 14); r = rnd_f.uniform(3.0, 4.2)
        c = rnd_f.choice(['#2f5a2a', '#36652f', '#2a5226', '#3d6e34'])
        S(rect(x - 0.45, y - 0.45, x + 0.45, y + 0.45), 0, h * 0.42, '#5a4430', 'arvores', 'floresta')
        S(circ(x, y, r, 6, rnd_f.random()), h * 0.38, h, c, 'arvores', 'floresta')
    else:         # pinheiro alto
        h = rnd_f.uniform(12, 18); r = rnd_f.uniform(2.2, 3.0)
        c = rnd_f.choice(['#1f4a2a', '#24532e', '#2b5a32'])
        S(rect(x - 0.4, y - 0.4, x + 0.4, y + 0.4), 0, h * 0.35, '#4f3a28', 'arvores', 'floresta')
        S(circ(x, y, r, 5, rnd_f.random()), h * 0.3, h, c, 'arvores', 'floresta')
    FLORESTA_ARVORES += 1

# --- DUAS ALDEIAS DE GOBLINS IGUAIS (21/12/2026) ---
# Estilo ocas (cabanas rústicas circulares/cônicas de madeira e palha no chão) + fogueira/estacas centrais
# + plataformas suspensas penduradas nas árvores ao redor com passarelas entre os troncos.
def _desenhar_oca(ox, oy, raio, alt_parede, alt_teto, ang_porta, place_key):
    # Parede circular de madeira rústica
    S(circ(ox, oy, raio, 12), 0, alt_parede, '#7a5230', 'predios', place_key)
    # Abertura escura da porta voltada para o centro da aldeia
    px = ox + math.cos(ang_porta) * (raio - 0.3)
    py = oy + math.sin(ang_porta) * (raio - 0.3)
    S(circ(px, py, 1.35, 6, ang_porta), 0, alt_parede * 0.85, '#2b1b10', 'predios', place_key)
    # Telhado cônico de palha em 6 degraus concêntricos
    tons = ['#c8a04d', '#b58a38', '#d4b060', '#a97e30', '#c9a350', '#9e7428']
    passos = 6
    for k in range(passos):
        f0 = k / passos
        f1 = (k + 1) / passos
        rk = (raio + 1.1) * (1.0 - f0 * 0.86)
        b0 = alt_parede - 0.2 + (alt_teto - alt_parede) * f0
        b1 = alt_parede - 0.2 + (alt_teto - alt_parede) * f1 + 0.15
        S(circ(ox, oy, max(0.7, rk), 12), b0, b1, tons[k], 'predios', place_key)
    # Mastro/ponta de madeira no topo da oca
    S(circ(ox, oy, 0.42, 6), alt_teto - 0.3, alt_teto + 1.3, '#4f331c', 'predios', place_key)

def _desenhar_aldeia_goblins(cx, cy, place_key, seed):
    # 1. Clareira de terra batida
    clareira = Polygon(blob(cx, cy, 62, 58, n=22, j=0.07, seed=seed)).buffer(0)
    FG(clareira, 'trilha', place_key)
    # Círculo central de terra pisoteada (zona do Goblin Guerreiro)
    S(circ(cx, cy, 17.5, 16), 0, 0.12, '#b6996b', 'predios', place_key)

    # 2. Fogueira central + anel de pedras + estacas/totens rústicos
    S(circ(cx, cy, 4.4, 12), 0, 0.85, '#6e675e', 'predios', place_key)
    S(circ(cx, cy, 3.0, 10), 0.15, 1.35, '#472f1d', 'predios', place_key)
    S(circ(cx, cy, 2.0, 8), 0.85, 2.6, '#e36319', 'efeito', place_key)
    S(circ(cx, cy, 1.1, 8), 1.4, 3.8, '#ffbe33', 'efeito', place_key)
    for i in range(6):
        ang = i * math.pi / 3.0 + 0.25
        tx, ty = cx + math.cos(ang) * 11.5, cy + math.sin(ang) * 11.5
        S(circ(tx, ty, 0.55, 6), 0, 4.4, '#593a22', 'predios', place_key)
        S(circ(tx, ty, 1.05, 6), 3.4, 4.2, '#b8a98f', 'predios', place_key)  # escudo/troféu no topo

    # 3. Ocas (8 cabanas circulares/cônicas de madeira e palha — 2 maiores mais perto do centro, 6 no anel)
    ocas_cfg = [
        (24.0, 0.35, 7.6, 2.8, 9.2),
        (24.0, 3.50, 7.6, 2.8, 9.2),
        (39.0, 1.05, 6.2, 2.5, 7.6),
        (40.0, 1.95, 6.0, 2.5, 7.4),
        (38.0, 2.75, 6.2, 2.5, 7.6),
        (39.0, 4.20, 6.2, 2.5, 7.6),
        (40.0, 5.10, 6.0, 2.5, 7.4),
        (38.0, 5.85, 6.2, 2.5, 7.6),
    ]
    for dist, ang, raio, hp, ht in ocas_cfg:
        ox, oy = cx + math.cos(ang) * dist, cy + math.sin(ang) * dist
        _desenhar_oca(ox, oy, raio, hp, ht, ang + math.pi, place_key)

    # 4. Anel externo de 10 árvores altas com plataformas suspensas presas nos troncos + passarelas entre árvores
    plat_pts = []
    n_plat = 10
    for i in range(n_plat):
        ang = i * 2 * math.pi / n_plat + 0.15
        dist = 58.0 if i % 2 == 0 else 63.0
        tx, ty = cx + math.cos(ang) * dist, cy + math.sin(ang) * dist
        plat_pts.append((tx, ty, ang))
        # Tronco grosso e alto
        S(circ(tx, ty, 1.4, 8), 0, 13.5, '#523925', 'arvores', place_key)
        # Mãos-francesas / escoras de madeira sob a plataforma
        S(circ(tx, ty, 2.6, 8), 3.9, 5.2, '#634224', 'predios', place_key)
        # Plataforma suspensa de madeira (5,2..5,9 m)
        S(circ(tx, ty, 4.6, 8, ang), 5.2, 5.95, '#996c3e', 'predios', place_key)
        # Postes de guarda-corpo na borda da plataforma
        for j in range(6):
            pa = j * math.pi / 3.0 + ang
            px, py = tx + math.cos(pa) * 4.0, ty + math.sin(pa) * 4.0
            S(circ(px, py, 0.32, 6), 5.95, 7.2, '#6b4726', 'predios', place_key)
        # Copa alta bem acima da plataforma (11,5..18,5 m) para a plataforma ficar visível
        S(circ(tx, ty, 5.4, 8, i * 0.4), 11.5, 18.5, '#2b5827' if i % 2 == 0 else '#34662d', 'arvores', place_key)

    # Passarelas / pontes suspensas ligando árvores adjacentes no anel
    for i in range(n_plat):
        x1, y1, _ = plat_pts[i]
        x2, y2, _ = plat_pts[(i + 1) % n_plat]
        seg = LineString([(x1, y1), (x2, y2)])
        SG(seg.buffer(1.15, cap_style=2), 5.3, 5.85, '#ab7c4b', 'ponte', place_key)
        # Corda/guarda-corpo fino nas bordas
        dx, dy = x2 - x1, y2 - y1
        ln = max(1.0, math.hypot(dx, dy))
        nx, ny = -dy / ln * 1.15, dx / ln * 1.15
        for side in (-1, 1):
            rail = LineString([(x1 + nx*side, y1 + ny*side), (x2 + nx*side, y2 + ny*side)])
            SG(rail.buffer(0.18, cap_style=2), 5.85, 6.75, '#6e4a28', 'ponte', place_key)

    # 3 escadas/rampas rústicas ligando o chão a plataformas selecionadas (acesso para os goblins/jogadores)
    for idx in (0, 3, 7):
        tx, ty, ang = plat_pts[idx]
        # Rampa entrando um pouco para o lado da clareira
        in_x, in_y = tx - math.cos(ang) * 9.5, ty - math.sin(ang) * 9.5
        for st in range(5):
            f0, f1 = st / 5.0, (st + 1) / 5.0
            sx0 = in_x + (tx - in_x) * f0; sy0 = in_y + (ty - in_y) * f0
            sx1 = in_x + (tx - in_x) * f1; sy1 = in_y + (ty - in_y) * f1
            SG(LineString([(sx0, sy0), (sx1, sy1)]).buffer(0.95, cap_style=2), f0 * 5.2, f1 * 5.2 + 0.35, '#8a5f35', 'predios', place_key)

_desenhar_aldeia_goblins(*ALDEIA_GOBLIN_OESTE, 'aldeia_goblins_oeste', seed=2101)
_desenhar_aldeia_goblins(*ALDEIA_GOBLIN_LESTE, 'aldeia_goblins_leste', seed=2102)
_desenhar_aldeia_goblins(*ALDEIA_GOBLIN_NORDESTE, 'aldeia_goblins_nordeste', seed=2103)

print('floresta do leste: árvores', FLORESTA_ARVORES, 'área km²', round(FLORESTA.area / 1e6, 2),
      'dist_rio', round(_MARGEM_RIO_FL.distance(FLORESTA), 2))

places['floresta'] = {
    'nome': 'Floresta do leste (nome: proposta)', 'status': 'Parcial / com ressalva',
    'onde': 'Fora da cidade, a leste da muralha leste: começa no canto nordeste (perto do farol) e se estende até a margem do rio (a leste e ao sul).',
    'oque': 'Pedido do Vinicyus em 16/12/2026: floresta bem grande onde o personagem anda entre as árvores (troncos finos, copa alta, espaço entre os troncos). Aprovado em 18/12/2026: trilha irregular e sinuosa entre as árvores (sem estrada reta). Aprovado em 21/12/2026: estendida até a margem do rio (leste e sul); abriga Urso Dry (Rank E), matilhas de Lobo Skiakos (Rank F) além de três aldeias de goblins iguais para caça: duas no sul da floresta e uma no canto nordeste, no fim leste da trilha principal norte (3ª aldeia aprovada em 21/12/2026).',
    'notas': 'Proposta minha (não aprovada): nome “Floresta do leste”, densidade exata e traçado fino das trilhas. Recursos e missões da floresta ainda não definidos.',
    'mapa': 'Mata estendida até a beira da margem do rio (sem faixa de grama vazia e sem árvores na água), com duas aldeias de goblins no fim das trilhas do sul e a terceira no fim leste da trilha principal norte (canto nordeste).',
}
places['aldeia_goblins_oeste'] = {
    'nome': 'Três Aldeias de Goblins (Floresta do leste) — Aldeia Oeste', 'status': 'Parcial / com ressalva',
    'onde': 'Sul da Floresta do leste, no fim da trilha secundária oeste (2060, −950).',
    'oque': 'Aprovado em 21/12/2026: uma das três aldeias de goblins iguais para caça. Estilo ocas (cabanas rústicas circulares/cônicas de madeira e palha, clareira de terra batida e fogueira central) + plataformas suspensas nas árvores ao redor com passarelas. Monstros: Goblin Lanceiro e Goblin Fundeiro ao redor e nas plataformas suspensas; Goblin Guerreiro (Rank E) mais ao centro.',
    'notas': 'Nomes próprios das aldeias (se houver), loot do Goblin Guerreiro e quantidades exatas de monstros: A definir / Proposta.',
    'mapa': 'Visual ilustrativo (Proposta baseada no estilo aprovado pelo Vinicyus em 21/12/2026): 8 ocas cônicas, fogueira e totens no centro, 10 árvores com plataformas suspensas e passarelas elevadas.',
}
places['aldeia_goblins_leste'] = {
    'nome': 'Três Aldeias de Goblins (Floresta do leste) — Aldeia Leste', 'status': 'Parcial / com ressalva',
    'onde': 'Sul da Floresta do leste, no fim da trilha secundária leste (2450, −670).',
    'oque': 'Aprovado em 21/12/2026: segunda das três aldeias de goblins iguais para caça. Estilo ocas (cabanas rústicas circulares/cônicas de madeira e palha, clareira de terra batida e fogueira central) + plataformas suspensas nas árvores ao redor com passarelas. Monstros: Goblin Lanceiro e Goblin Fundeiro ao redor e nas plataformas suspensas; Goblin Guerreiro (Rank E) mais ao centro.',
    'notas': 'Nomes próprios das aldeias (se houver), loot do Goblin Guerreiro e quantidades exatas de monstros: A definir / Proposta.',
    'mapa': 'Visual ilustrativo (Proposta baseada no estilo aprovado pelo Vinicyus em 21/12/2026): 8 ocas cônicas, fogueira e totens no centro, 10 árvores com plataformas suspensas e passarelas elevadas.',
}
places['aldeia_goblins_nordeste'] = {
    'nome': 'Três Aldeias de Goblins (Floresta do leste) — Aldeia Nordeste', 'status': 'Parcial / com ressalva',
    'onde': 'Canto nordeste da Floresta do leste, no fim leste da trilha principal norte (2685, 262), perto da 2ª torre de vigia.',
    'oque': 'Aprovado em 21/12/2026 (palavras do Vinicyus: “ali também faça uma aldeia”): terceira das três aldeias de goblins iguais para caça, igual às duas do sul. Estilo ocas (cabanas rústicas circulares/cônicas de madeira e palha, clareira de terra batida e fogueira central) + plataformas suspensas nas árvores ao redor com passarelas. Monstros: Goblin Lanceiro e Goblin Fundeiro ao redor e nas plataformas suspensas; Goblin Guerreiro (Rank E) mais ao centro.',
    'notas': 'Nomes próprios das aldeias (se houver), loot do Goblin Guerreiro e quantidades exatas de monstros: A definir / Proposta. Posição exata no fim da trilha norte: Proposta a partir da marcação do Vinicyus.',
    'mapa': 'Mesmo modelo das outras duas aldeias: 8 ocas cônicas, fogueira e totens no centro, 10 árvores com plataformas suspensas e passarelas elevadas; ligada à trilha principal norte.',
}
