# Floresta do leste (pedido do Vinicyus em 16/12/2026). Contorno, densidade, trilhas e nome: PROPOSTA.
# O personagem anda ENTRE as árvores: troncos finos com copa alta e espaço mínimo de ~9 m entre troncos.
FG(FLORESTA, 'floresta-chao', 'floresta')
# trilhas de terra dentro da floresta (proposta): ligam a estrada leste ao interior
FLORESTA_TRILHAS = [
    [(1420, 284), (1440, 380), (1520, 450), (1680, 470), (1900, 430), (2150, 470), (2400, 420)],
    [(1700, 236), (1680, 120), (1600, -40), (1640, -260), (1560, -480), (1700, -700), (1900, -880), (2100, -980)],
    [(2200, 236), (2240, 60), (2350, -150), (2300, -400), (2420, -650)],
]
_trilhas_g = unary_union([LineString(t).buffer(3.2, cap_style=1, join_style=1) for t in FLORESTA_TRILHAS]).intersection(FLORESTA)
FG(_trilhas_g, 'trilha', 'floresta')
_trilhas_p = prep(_trilhas_g.buffer(3.0))
_estrada = box(PX0 - 4, RY0 - 6, 3000, RY1 + 6)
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
    'notas': 'Proposta minha (não aprovada): nome “Floresta do leste”, contorno exato, densidade (cerca de 6 mil árvores, ~9 m entre troncos), mistura de árvores de copa larga e pinheiros, e 3 trilhas de terra saindo da estrada leste. Monstros, recursos e missões da floresta: não definidos (não inventei).',
    'mapa': 'Contorno, árvores e trilhas ilustrativos (Proposta). A estrada leste atravessa a floresta sem árvores no leito.',
}
