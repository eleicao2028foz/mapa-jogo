# --- TEMPLO DE ÁRTEMIS (local, 4 alas e efeitos aprovados 23/11/2026; forma no mapa: Proposta) ---
# Quarteirão: restante livre (metade direita) do quarteirão grande à direita do Centro, junto à muralha sul.
# 4 alas, uma por guia companheiro. Nomes dos Servos aprovados em 26/11/2026: Clóris, Dríos, Selênia e Píros.
# Conteúdo de cada ala e funções futuras dos Servos: em aberto (não inventar).

AX0, AY0, AX1, AY1 = 793.0, 8.0, 905.0, 222.0
F(rect(AX0, AY0, AX1, AY1), 'grama', 'templo_artemis')

WOOD_A, WOOD_B, WOOD_C = '#5a3a22', '#4a2e18', '#6b4a2e'
STONE_A, STONE_B = '#e8e0cd', '#d4cbb8'
CANOPY = ['#1e4d28', '#2a5c32', '#245828', '#174820', '#32683a']
ROPE = '#3c2a18'

# Centro e as 4 alas (N Fada, E Duende, S Coruja, W Salamandra)
TX, TY = 849.0, 128.0
ALAS = {
    'fada':        {'xy': (849.0, 190.0), 'place': 'ala_fada',        'floor': '#e8c4e4', 'accent': '#d48ad4', 'col': '#c8a0d8'},
    'duende':      {'xy': (890.0, 128.0), 'place': 'ala_duende',      'floor': '#c5d4a8', 'accent': '#6a9a3a', 'col': '#7a8f4a'},
    'coruja':      {'xy': (849.0, 64.0),  'place': 'ala_coruja',      'floor': '#d8c9a0', 'accent': '#9ec8e8', 'col': '#c4a15a'},
    'salamandra':  {'xy': (808.0, 128.0), 'place': 'ala_salamandra',  'floor': '#e8b090', 'accent': '#ff8a3a', 'col': '#c45a3a'},
}
Z_PLAT = 23.2


def tronco(x, y, r, h, place='templo_artemis'):
    S(circ(x, y, r * 1.22, 10), 0, 1.8, WOOD_B, 'predios', place)
    S(circ(x, y, r, 10), 0, h * 0.72, WOOD_A, 'predios', place)
    S(circ(x, y, r * 0.82, 10), h * 0.65, h * 0.95, WOOD_C, 'predios', place)
    S(circ(x, y, r * 0.58, 10), h * 0.90, h + 1.2, WOOD_B, 'predios', place)


def copa_lado(x, y, z, r, h=7.0, seed=1, place='templo_artemis'):
    rnd = random.Random(seed)
    for i, (rr, zh, zoff) in enumerate(((r, h, 0), (r * 0.72, h * 0.75, h * 0.45), (r * 0.42, h * 0.5, h * 0.85))):
        ox, oy = rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6)
        S(circ(x + ox, y + oy, rr, 12, rnd.random()), z + zoff, z + zoff + zh, CANOPY[i % len(CANOPY)], 'predios', place)


def ponte_suspensa(x0, y0, x1, y1, z, place='templo_artemis'):
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    if dist < 1:
        return
    n = max(10, int(dist / 1.5))
    ux, uy = dx / dist, dy / dist
    px, py = -uy, ux
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        sag0 = 1.5 * (4 * t0 * (1 - t0))
        sag1 = 1.5 * (4 * t1 * (1 - t1))
        ax, ay, az = x0 + ux * dist * t0, y0 + uy * dist * t0, z - sag0
        bx, by, bz = x0 + ux * dist * t1, y0 + uy * dist * t1, z - sag1
        zlo, zhi = min(az, bz), max(az, bz) + 0.3
        S(rect(min(ax, bx) - 0.55, min(ay, by) - 0.55, max(ax, bx) + 0.55, max(ay, by) + 0.55),
          zlo, zhi, WOOD_C if i % 2 == 0 else WOOD_A, 'predios', place)
        for s in (-1.15, 1.15):
            S(rect(ax + px * s - 0.09, ay + py * s - 0.09, ax + px * s + 0.09, ay + py * s + 0.09),
              zlo + 0.3, zhi + 1.25, ROPE, 'predios', place)


def escada_espiral(cx, cy, r, z0, z1, turns=3.2, place='templo_artemis'):
    n = int(turns * 18)
    a_start = math.pi / 2
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        a0 = a_start + t0 * turns * 2 * math.pi
        a1 = a_start + t1 * turns * 2 * math.pi
        za = z0 + (z1 - z0) * t0
        mid = (a0 + a1) / 2
        rm, rM = r + 0.15, r + 2.15
        pts = [
            (cx + math.cos(a0) * rm, cy + math.sin(a0) * rm),
            (cx + math.cos(a0) * rM, cy + math.sin(a0) * rM),
            (cx + math.cos(a1) * rM, cy + math.sin(a1) * rM),
            (cx + math.cos(a1) * rm, cy + math.sin(a1) * rm),
        ]
        S(pts, za, za + 0.4, STONE_A if i % 2 == 0 else WOOD_C, 'predios', place)
        S(circ(cx + math.cos(mid) * (rM + 0.15), cy + math.sin(mid) * (rM + 0.15), 0.16, 6),
          za, za + 1.25, STONE_B, 'predios', place)


def ala_plataforma(x, y, floor, accent, col, place):
    """Plataforma aberta com cor da ala; pergolado leve para os efeitos ficarem visíveis."""
    S(circ(x, y, 9.2, 12), Z_PLAT, Z_PLAT + 0.55, STONE_A, 'predios', place)
    S(circ(x, y, 8.5, 12), Z_PLAT + 0.55, Z_PLAT + 0.95, floor, 'predios', place)
    # borda da cor da ala
    S(circ(x, y, 9.0, 12), Z_PLAT + 0.95, Z_PLAT + 1.25, accent, 'predios', place,
      holes=[circ(x, y, 8.2, 12)])
    # colunas coloridas e travessas abertas (não fecha o teto)
    posts = []
    for ang in (0.4, 1.2, 2.0, 2.8, 3.6, 4.4, 5.2, 6.0):
        px, py = x + math.cos(ang) * 7.1, y + math.sin(ang) * 7.1
        posts.append((px, py))
        S(circ(px, py, 0.42, 8), Z_PLAT + 1.25, Z_PLAT + 7.4, col, 'predios', place)
        S(circ(px, py, 0.55, 8), Z_PLAT + 7.4, Z_PLAT + 7.8, STONE_A, 'predios', place)
    # vigas leves entre postes vizinhos
    for i, (px, py) in enumerate(posts):
        qx, qy = posts[(i + 1) % len(posts)]
        S(rect(min(px, qx) - 0.18, min(py, qy) - 0.18, max(px, qx) + 0.18, max(py, qy) + 0.18),
          Z_PLAT + 7.5, Z_PLAT + 7.95, WOOD_C, 'predios', place)


def servo_artemis(x, y, z, accent, place):
    """Figura ilustrativa do Servo de Ártemis (Clóris, Dríos, Selênia ou Píros, conforme a ala)."""
    robe, pele = '#f1ebdc', '#e8d5c0'
    S(circ(x, y, 0.7, 8), z, z + 0.2, STONE_B, 'predios', place)
    S(rect(x - 0.38, y - 0.28, x + 0.38, y + 0.28), z + 0.2, z + 1.35, robe, 'predios', place)
    S(rect(x - 0.55, y - 0.35, x + 0.55, y + 0.35), z + 1.35, z + 2.55, robe, 'predios', place)
    # faixa na cor da ala (detalhe leve, não inventa cargo)
    S(rect(x - 0.58, y - 0.16, x + 0.58, y + 0.16), z + 1.85, z + 2.15, accent, 'predios', place)
    S(circ(x, y + 0.02, 0.32, 8), z + 2.55, z + 3.25, pele, 'predios', place)


# --- bosque: tronco central + 4 alas + algumas árvores de preenchimento ---
tronco(TX, TY, 5.4, 30.0, 'templo_artemis')
for j, ang in enumerate((0.5, 1.7, 3.0, 4.3, 5.6)):
    copa_lado(TX + math.cos(ang) * 12.5, TY + math.sin(ang) * 12.5, 16.5, 5.2, 6.5, seed=30 + j)

FILL = [(832, 210, 3.4, 28), (866, 210, 3.3, 27), (832, 46, 3.4, 28), (866, 46, 3.3, 27),
        (792, 148, 3.2, 26), (792, 108, 3.1, 25), (906, 148, 3.2, 26), (906, 108, 3.1, 25)]
# preenchimento só dentro do lote
for i, (x, y, r, h) in enumerate(FILL):
    if not (AX0 + 4 <= x <= AX1 - 4 and AY0 + 4 <= y <= AY1 - 4):
        continue
    tronco(x, y, r, h, 'templo_artemis')
    for j, ang in enumerate((0.4, 2.2, 4.0)):
        copa_lado(x + math.cos(ang) * (r + 5.0), y + math.sin(ang) * (r + 5.0), 25.5, 5.8, 7.0, seed=40 + i * 3 + j)

for key, a in ALAS.items():
    x, y = a['xy']
    tronco(x, y, 4.6, 28.0, a['place'])
    # copas só do lado de fora da plataforma (raio 9.2), miolo aberto para ver efeitos
    for j, ang in enumerate((0.3, 1.4, 2.5, 3.6, 4.7, 5.8)):
        copa_lado(x + math.cos(ang) * 14.5, y + math.sin(ang) * 14.5, 28.5, 4.6, 6.2, seed=50 + j, place=a['place'])
    ala_plataforma(x, y, a['floor'], a['accent'], a['col'], a['place'])
    # servo um pouco deslocado do centro da plataforma
    servo_artemis(x + 1.8, y - 1.2, Z_PLAT + 0.95, a['accent'], a['place'])

# plataforma central aberta + estátua
S(circ(TX, TY, 10.5, 14), Z_PLAT, Z_PLAT + 0.6, STONE_A, 'predios', 'templo_artemis')
S(circ(TX, TY, 9.6, 14), Z_PLAT + 0.6, Z_PLAT + 1.0, '#f1ebdc', 'predios', 'templo_artemis')
escada_espiral(TX, TY, 5.4, 0.2, Z_PLAT, turns=3.2)
S(circ(TX, TY + 10.8, 3.6, 10), 0, 0.5, STONE_B, 'predios', 'templo_artemis')
F(circ(TX, TY + 10.8, 3.6, 10), 'patio', 'templo_artemis')

# pontes só do centro para cada ala
for a in ALAS.values():
    ponte_suspensa(TX, TY, a['xy'][0], a['xy'][1], Z_PLAT + 0.95)

# estátua de Ártemis com arco, no centro
SX, SY, SZ = TX, TY, Z_PLAT + 1.0
S(circ(SX, SY, 1.25, 10), SZ, SZ + 0.5, STONE_B, 'predios', 'templo_artemis')
S(rect(SX - 0.48, SY - 0.36, SX + 0.48, SY + 0.36), SZ + 0.5, SZ + 2.5, '#f1ebdc', 'predios', 'templo_artemis')
S(rect(SX - 0.72, SY - 0.42, SX + 0.72, SY + 0.42), SZ + 2.5, SZ + 4.5, '#f6f1e6', 'predios', 'templo_artemis')
S(circ(SX, SY + 0.05, 0.44, 8), SZ + 4.5, SZ + 5.5, '#f1ebdc', 'predios', 'templo_artemis')
S(rect(SX + 0.62, SY - 0.18, SX + 1.75, SY + 0.18), SZ + 3.4, SZ + 3.8, '#f1ebdc', 'predios', 'templo_artemis')
for ox, oz in ((1.75, 2.75), (2.25, 3.3), (2.45, 3.9), (2.25, 4.5), (1.75, 5.05)):
    S(circ(SX + ox, SY, 0.13, 6), SZ + oz, SZ + oz + 0.55, '#c5a35a', 'predios', 'templo_artemis')
S(rect(SX + 1.66, SY - 0.05, SX + 1.84, SY + 0.05), SZ + 2.85, SZ + 5.4, '#d9c39a', 'predios', 'templo_artemis')
S(rect(SX - 1.4, SY - 0.16, SX - 0.55, SY + 0.16), SZ + 3.45, SZ + 3.8, '#f1ebdc', 'predios', 'templo_artemis')

# ========== efeitos visuais APROVADOS (23/11/2026) ==========
rnd_fx = random.Random(23)


def polen_fada(cx, cy):
    cores = ('#f4b8e8', '#e890d0', '#fff0fc', '#d48ad4', '#f0c4ec')
    # nuvem de brilhos / pólen luminoso rosa-lilás em várias alturas
    for i in range(70):
        ang = rnd_fx.random() * 2 * math.pi
        rad = rnd_fx.uniform(0.6, 7.6)
        x = cx + math.cos(ang) * rad
        y = cy + math.sin(ang) * rad
        z = Z_PLAT + 1.2 + rnd_fx.uniform(0.2, 8.5)
        r = rnd_fx.uniform(0.28, 0.62)
        S(circ(x, y, r, 6), z, z + rnd_fx.uniform(0.25, 0.7), cores[i % 5], 'efeito', 'ala_fada')
    # alguns brilhos um pouco maiores
    for i in range(10):
        ang = i / 10 * 2 * math.pi
        x, y = cx + math.cos(ang) * 4.2, cy + math.sin(ang) * 4.2
        S(circ(x, y, 1.05, 8), Z_PLAT + 2.6 + (i % 3) * 1.8, Z_PLAT + 3.4 + (i % 3) * 1.8, '#f8d8f0', 'efeito', 'ala_fada')


def cogumelos_e_folhas_duende(cx, cy):
    # cogumelos luminosos verdes no chão da plataforma
    spots = [(2.4, 2.0, 0.55), (-2.8, 1.6, 0.7), (3.2, -2.4, 0.5), (-1.8, -3.0, 0.65),
             (0.6, 3.4, 0.48), (-3.6, -0.4, 0.58), (4.0, 0.8, 0.45), (1.2, -3.6, 0.52),
             (-0.8, 1.2, 0.4), (2.8, -0.6, 0.5)]
    for i, (ox, oy, cr) in enumerate(spots):
        x, y = cx + ox, cy + oy
        S(circ(x, y, cr * 0.28, 6), Z_PLAT + 0.95, Z_PLAT + 1.15 + cr * 1.3, '#f0e6c8', 'predios', 'ala_duende')
        S(circ(x, y, cr, 8), Z_PLAT + 1.15 + cr * 1.1, Z_PLAT + 1.15 + cr * 1.1 + 0.45, '#4cde7a', 'efeito', 'ala_duende')
        S(circ(x, y, cr * 0.55, 8), Z_PLAT + 1.15 + cr * 1.1 + 0.35, Z_PLAT + 1.15 + cr * 1.1 + 0.7, '#7cff9a', 'efeito', 'ala_duende')
    # folhas caindo (losangos verdes em várias alturas)
    folha = ('#7cb342', '#c4d84a', '#9ccc65', '#558b2f')
    for i in range(40):
        ang = rnd_fx.random() * 2 * math.pi
        rad = rnd_fx.uniform(0.5, 7.2)
        x = cx + math.cos(ang) * rad
        y = cy + math.sin(ang) * rad
        z = Z_PLAT + 1.5 + rnd_fx.uniform(0.3, 9.0)
        w, h = rnd_fx.uniform(0.5, 1.0), rnd_fx.uniform(0.16, 0.32)
        S(rect(x - w, y - h, x + w, y + h), z, z + 0.18, folha[i % 4], 'efeito', 'ala_duende')


def lua_e_penas_coruja(cx, cy):
    # luz de lua azulada: anéis e um fuste claro acima da ala
    for i, (rr, zb, zh, c) in enumerate((
        (8.4, 1.1, 0.35, '#c8e4f8'),
        (6.5, 3.2, 0.3, '#b4daf0'),
        (5.0, 5.0, 0.3, '#9ec8e8'),
        (3.6, 6.8, 0.3, '#d8eef8'),
        (2.2, 8.4, 0.35, '#eef8fc'),
    )):
        S(circ(cx, cy, rr, 12), Z_PLAT + zb, Z_PLAT + zb + zh, c, 'efeito', 'ala_coruja')
    # fuste vertical bem claro (luz)
    S(circ(cx, cy, 2.2, 10), Z_PLAT + 1.6, Z_PLAT + 11.5, '#c8e4f8', 'efeito', 'ala_coruja')
    # penas flutuando
    for i in range(28):
        ang = rnd_fx.random() * 2 * math.pi
        rad = rnd_fx.uniform(1.0, 7.4)
        x = cx + math.cos(ang) * rad
        y = cy + math.sin(ang) * rad
        z = Z_PLAT + 1.6 + rnd_fx.uniform(0.4, 8.0)
        w, h = rnd_fx.uniform(0.6, 1.15), rnd_fx.uniform(0.14, 0.28)
        cor = '#f4efe4' if i % 2 == 0 else '#dcd4c4'
        S(rect(x - w, y - h, x + w, y + h), z, z + 0.16, cor, 'efeito', 'ala_coruja')


def brasas_salamandra(cx, cy):
    # brilho laranja quente no piso e em halos
    S(circ(cx, cy, 7.6, 12), Z_PLAT + 1.05, Z_PLAT + 1.45, '#ff8a3a', 'efeito', 'ala_salamandra')
    S(circ(cx, cy, 5.0, 12), Z_PLAT + 1.45, Z_PLAT + 1.85, '#ffb060', 'efeito', 'ala_salamandra')
    # brasas subindo (colunas de fagulhas)
    cores = ('#ff6a20', '#ffd24a', '#ff4020', '#ff9a40', '#ffe080')
    for i in range(55):
        ang = rnd_fx.random() * 2 * math.pi
        rad = rnd_fx.uniform(0.3, 6.8)
        x = cx + math.cos(ang) * rad
        y = cy + math.sin(ang) * rad
        # mais alto = brasa que já subiu
        z = Z_PLAT + 1.3 + rnd_fx.uniform(0.2, 9.5)
        r = rnd_fx.uniform(0.22, 0.48)
        S(circ(x, y, r, 6), z, z + rnd_fx.uniform(0.25, 0.65), cores[i % 5], 'efeito', 'ala_salamandra')


polen_fada(*ALAS['fada']['xy'])
cogumelos_e_folhas_duende(*ALAS['duende']['xy'])
lua_e_penas_coruja(*ALAS['coruja']['xy'])
brasas_salamandra(*ALAS['salamandra']['xy'])

# ========== 24/11/2026 APROVADO: arquitetura envolta em árvores e prédios (mesclado) ==========
# Pavilhões de pedra com colunas e telhados entre o centro e as alas; árvores crescem por dentro
# deles (entre colunas) e as copas passam por cima dos telhados. Forma exata: Proposta.
def pavilhao_bosque(x0, y0, x1, y1, place, seed):
    S(rect(x0, y0, x1, y1), 0, 0.8, STONE_B, 'predios', place)
    columns_rect(x0 + 1.5, y0 + 1.5, x1 - 1.5, y1 - 1.5, 4.5, 0.55, 0.8, 9.0, place)
    S(rect(x0 + 0.5, y0 + 0.5, x1 - 0.5, y1 - 0.5), 9.0, 9.9, STONE_A, 'predios', place)
    gable(x0, y0, x1, y1, 9.9, place, color='#7a5a3a', steps=4, rise=3.6)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    tronco(cx, cy, 1.4, 21.0, place)                 # árvore crescendo dentro do pavilhão
    copa_lado(cx, cy, 15.5, 6.8, 6.5, seed=seed, place=place)   # copa sobre o telhado
    for k, (dx, dy) in enumerate(((x0 + 1.5, y0 + 1.5), (x1 - 1.5, y1 - 1.5))):
        tronco(dx, dy, 0.6, 12.0, place)             # árvores finas entre as colunas
        copa_lado(dx, dy, 11.0, 3.4, 4.0, seed=seed + 7 + k, place=place)

PAVS = [  # entre o centro e cada ala, sem cobrir as plataformas das alas (raio ~9)
    (820, 150, 836, 172, 'templo_artemis'), (862, 150, 878, 172, 'templo_artemis'),
    (820, 84, 836, 106, 'templo_artemis'), (862, 84, 878, 106, 'templo_artemis'),
    (800, 20, 826, 40, 'ala_coruja'), (872, 20, 898, 40, 'ala_coruja'),
    (800, 200, 826, 216, 'ala_fada'), (872, 200, 898, 216, 'ala_fada'),
]
for i, (x0, y0, x1, y1, pl) in enumerate(PAVS):
    pavilhao_bosque(x0, y0, x1, y1, pl, 300 + i * 11)
