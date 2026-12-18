# Floresta do leste (pedido do Vinicyus em 16/12/2026). Contorno, densidade e nome: PROPOSTA.
# Caminho na floresta: aprovado em 18/12/2026 — nada de caminho reto atravessando; trilha irregular entre as árvores.
# O personagem anda ENTRE as árvores: troncos finos com copa alta e espaço mínimo de ~9 m entre troncos.
FG(FLORESTA, 'floresta-chao', 'floresta')
# 18/12/2026 — aprovado, palavras do Vinicyus: “não existirá um caminho reto ai que atravessa... será todo irregular, será um caminho entre a floresta”.
# A estrada larga e reta que atravessava a floresta saiu; no lugar, uma trilha irregular, estreita e sinuosa, que sai do Portão leste
# e serpenteia entre as árvores até o lado leste da floresta. As trilhas secundárias se ligam a ela de forma orgânica.
import math as _mf
def _suave(pts, passos=14):
    # Catmull-Rom: curva suave passando pelos pontos, sem trechos retos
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
_fx0 = XE + 30                      # fim da estrada reta, logo depois do Portão leste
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
# trilhas secundárias (traçado ilustrativo): cada uma começa e termina na trilha principal por curvas, sem retas
_sec_raw = [
    [(1440, 276), (1436, 350), (1470, 410), (1540, 445), (1620, 430), (1700, 452), (1790, 425), (1840, 355), (1840, 240)],
    [(1660, 300), (1690, 200), (1640, 110), (1605, 10), (1635, -110), (1600, -230), (1645, -350), (1580, -470), (1660, -590), (1790, -720), (1930, -850), (2100, -980)],
    [(2190, 242), (2230, 140), (2265, 40), (2240, -80), (2300, -200), (2335, -330), (2300, -460), (2370, -580), (2420, -650)],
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
# árvores voltam ao antigo leito da estrada reta (a mata fecha onde era a estrada); só a trilha fica livre
_estrada = box(PX0 - 4, RY0 - 6, _fx0, RY1 + 6)
_bloq_f = unary_union([_estrada,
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
while FLORESTA_ARVORES < 6200 and _tries < 120000:
    _tries += 1
    x, y = rnd_f.uniform(fminx, fmaxx), rnd_f.uniform(fminy, fmaxy)
    pt = Point(x, y)
    if not FLORESTA_P.contains(pt) or _bloq_fp.contains(pt) or _trilhas_p.contains(pt): continue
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
print('floresta do leste: árvores', FLORESTA_ARVORES, 'área km²', round(FLORESTA.area / 1e6, 2))
places['floresta'] = {
    'nome': 'Floresta do leste (nome: proposta)', 'status': 'Parcial / com ressalva',
    'onde': 'Fora da cidade, a leste da muralha leste: começa no canto nordeste (perto do farol) e se estende muito para a direita (leste) e para baixo (sul).',
    'oque': 'Pedido do Vinicyus em 16/12/2026: “Quero uma floresta bem grande nesse lugar de vermelho ai... Mas o personagem poderá andar por ela, entre as arvores. Essa floresta deve ser bem grande, se extender muito para a direita e para baixo.” As árvores têm tronco fino e copa alta, com espaço entre os troncos para o personagem andar.',
    'notas': 'Proposta minha (não aprovada): nome “Floresta do leste”, contorno exato, densidade (cerca de 6 mil árvores, ~9 m entre troncos), mistura de árvores de copa larga e pinheiros, e as trilhas secundárias. Aprovado em 18/12/2026, palavras do Vinicyus: “não existirá um caminho reto ai que atravessa... será todo irregular, será um caminho entre a floresta”. Monstros, recursos e missões da floresta: não definidos (não inventei).',
    'mapa': 'Contorno e árvores ilustrativos (Proposta). Aprovado em 18/12/2026: sem estrada reta atravessando a floresta; do Portão leste sai uma trilha irregular, estreita e sinuosa entre as árvores, e as trilhas secundárias se ligam a ela de forma orgânica. As árvores voltaram ao antigo leito da estrada reta.',
}
