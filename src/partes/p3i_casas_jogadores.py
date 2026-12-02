# Casas dos jogadores (2/12/2026).
# Local APROVADO pelo pedido do Vinicyus: lote sul_le2 (915, -132, 1162, -7),
# a faixa cinza murada ao sul da rua que passa ao sul do Templo de Hera e das
# lojas/jardim (Clóris, Píros, Dríos, Selênia, Águia gigante), entre a
# muralha/torre leste e a borda oeste (caminho 905–915).
# Visual, tamanhos em tiles, quantidade e preços: Proposta.
# Como comprar (plataforma ou NPC): em aberto — nenhum NPC nem plataforma.
# Expansão um pouco ao sul do lote (YS_MURO_LESTE = -210, só neste setor):
# Proposta, sem invadir o que já existia.
# Também no lote sul_h (365, -132, 500, -7), a oeste da avenida central, ao sul
# do prédio das lojas e da Torre de Hermes, junto ao Portão sul (pedido extra
# de 2/12/2026: “e nesse lugar, também coloque casas”). Local aprovado pelo
# pedido; visual Proposta. Não invade o Templo de Apolo (oeste do caminho 355–365).

P_CASAS = 'casas_jogadores'
P_EXT = 'expansao_casas_sul'
P_OESTE = 'casas_avenida_sul'

# ruas internas (também usadas depois para Kerási em p4_serra_arvores)
# ('h'|'v', x0, y0, x1, y1)
CASAS_RUAS = [
    ('v', 905, YS_MURO_LESTE + 8, 915, 8),      # caminho oeste, já desenhado em p3
    ('v', 991, YS_MURO_LESTE + 8, 1003, -7),
    ('v', 1076, YS_MURO_LESTE + 8, 1088, -7),
    ('h', 915, -52, 1162, -42),
    ('h', 915, -97, 1162, -87),
    ('h', 915, -142, 1162, -132),
    ('h', 915, -177, 1162, -167),
    # lote sul_h, oeste da avenida (local aprovado 2/12/2026)
    ('v', 355, -132, 365, 8),          # caminho já existente (Apolo a oeste)
    ('v', 427, -132, 439, -7),
    # (não entra no eixo da avenida/portão: a faixa 500–508 é só calçada visual, abaixo)
    ('h', 365, -52, 500, -42),
    ('h', 365, -97, 500, -87),
]

_RUAS_JA = {
    (905, YS_MURO_LESTE + 8, 915, 8),
    (355, -132, 365, 8),  # em p3 só vai até y=-7; o trecho até 8 já é a rua leste–oeste
}
for o, a, b, c, d in CASAS_RUAS:
    if (a, b, c, d) in _RUAS_JA:
        # o caminho 355–365 existente cobre só y=-132..-7; não redesenhar
        if (a, b, c, d) == (355, -132, 365, 8):
            continue
        continue
    place = P_OESTE if c <= 520 else P_CASAS
    F(rect(a, b, c, d), 'caminho', place)
# caminho 355–365 já existe até y=-7; nada a acrescentar
# calçada visual entre o lote sul_h e a avenida, parando antes da torre do Portão sul
F(rect(500, -120, 508, -7), 'caminho', P_OESTE)

# quarteirões gramados (por cima do lote cinza)
for boxc, place in (
        ((915, -42, 991, -7), P_CASAS),
        ((1003, -42, 1076, -7), P_CASAS),
        ((1088, -42, 1162, -7), P_CASAS),
        ((915, -87, 991, -52), P_CASAS),
        ((1003, -87, 1076, -52), P_CASAS),
        ((1088, -87, 1162, -52), P_CASAS),
        ((915, -132, 991, -97), P_CASAS),
        ((1003, -132, 1076, -97), P_CASAS),
        ((1088, -132, 1162, -97), P_CASAS),
        ((915, -167, 991, -142), P_EXT),
        ((1003, -167, 1076, -142), P_EXT),
        ((1088, -167, 1162, -142), P_EXT),
        ((915, -202, 991, -177), P_EXT),
        ((1003, -202, 1076, -177), P_EXT),
        ((1088, -202, 1162, -177), P_EXT),
        ((365, -42, 427, -7), P_OESTE),
        ((439, -42, 500, -7), P_OESTE),
        ((365, -87, 427, -52), P_OESTE),
        ((439, -87, 500, -52), P_OESTE),
        ((365, -132, 427, -97), P_OESTE),
        ((439, -132, 500, -97), P_OESTE),
):
    F(rect(*boxc), 'grama', place)

_CASA_WALL = {
    'peq': ('#f3eee2', '#f6f1e6', '#efe8d8'),
    'med': ('#ebe4d4', '#f0e6d6', '#e8dfcf'),
    'grd': ('#e6dcc8', '#efe6d4', '#e4d7c0'),
}
_CASA_ROOF = {
    'peq': (ROOF, ROOF2, '#c85a32'),
    'med': (ROOF2, '#b24e2c', ROOF),
    'grd': ('#a34b2e', '#b25534', '#8f3f24'),
}
_CASA_H = {'peq': 5.6, 'med': 8.2, 'grd': 10.4}
_WOOD = '#5a3a22'
_WIN = '#2b2620'
_STONE_S = '#a59c8a'


def _lampiao_casa(x, y, place=P_CASAS):
    S(circ(x, y, 0.22, 6), 0, 3.5, '#6d553a', 'predios', place)
    S(circ(x, y, 0.5, 8), 3.5, 3.85, '#8a8171', 'predios', place)
    S(circ(x, y, 0.36, 6), 3.85, 4.5, '#f0c45a', 'predios', place)
    S(circ(x, y, 0.5, 8), 4.5, 4.7, '#8a8171', 'predios', place)


def _cantero(x0, y0, x1, y1, place=P_CASAS):
    S(rect(x0, y0, x1, y1), 0, 0.28, _STONE_S, 'predios', place)
    F(rect(x0 + 0.3, y0 + 0.3, x1 - 0.3, y1 - 0.3), 'grama', place)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for dx, dy in ((-0.7, -0.4), (0.6, 0.35), (0.1, -0.55), (-0.2, 0.5)):
        S(circ(cx + dx, cy + dy, 0.22, 6), 0.28, 0.7, '#c43b4a', 'predios', place)


def _banco_casa(x, y, horiz=True, place=P_CASAS):
    if horiz:
        S(rect(x - 2.2, y - 0.55, x + 2.2, y + 0.55), 0, 0.6, '#efe6d4', 'predios', place)
        S(rect(x - 2.2, y - 0.55, x - 1.8, y + 0.55), 0.6, 1.05, '#cfc6b4', 'predios', place)
        S(rect(x + 1.8, y - 0.55, x + 2.2, y + 0.55), 0.6, 1.05, '#cfc6b4', 'predios', place)
    else:
        S(rect(x - 0.55, y - 2.2, x + 0.55, y + 2.2), 0, 0.6, '#efe6d4', 'predios', place)
        S(rect(x - 0.55, y - 2.2, x + 0.55, y - 1.8), 0.6, 1.05, '#cfc6b4', 'predios', place)
        S(rect(x - 0.55, y + 1.8, x + 0.55, y + 2.2), 0.6, 1.05, '#cfc6b4', 'predios', place)


def _olive_baixa(x, y, place=P_CASAS, seed=1):
    S(circ(x, y, 0.4, 5), 0, 2.0, '#6d553a', 'arvores', place)
    S(blob(x, y, 2.2, 2.0, n=8, j=0.18, seed=seed), 2.0, 4.2, '#7f9156', 'arvores', place)


def _facade_door(x0, y0, x1, y1, door, typ, place):
    w, d = 1.7 if typ != 'grd' else 2.0, 0.4
    h_door = 2.55 if typ == 'peq' else 2.85
    if door == 'n':
        cx = (x0 + x1) / 2
        S(rect(cx - w / 2, y1 - d, cx + w / 2, y1 + 0.12), 0, h_door, _WOOD, 'predios', place)
        S(rect(cx - w / 2 - 0.25, y1, cx + w / 2 + 0.25, y1 + 0.55), 0, 0.28, _STONE_S, 'predios', place)
    elif door == 's':
        cx = (x0 + x1) / 2
        S(rect(cx - w / 2, y0 - 0.12, cx + w / 2, y0 + d), 0, h_door, _WOOD, 'predios', place)
        S(rect(cx - w / 2 - 0.25, y0 - 0.55, cx + w / 2 + 0.25, y0), 0, 0.28, _STONE_S, 'predios', place)
    elif door == 'e':
        cy = (y0 + y1) / 2
        S(rect(x1 - d, cy - w / 2, x1 + 0.12, cy + w / 2), 0, h_door, _WOOD, 'predios', place)
        S(rect(x1, cy - w / 2 - 0.25, x1 + 0.55, cy + w / 2 + 0.25), 0, 0.28, _STONE_S, 'predios', place)
    else:
        cy = (y0 + y1) / 2
        S(rect(x0 - 0.12, cy - w / 2, x0 + d, cy + w / 2), 0, h_door, _WOOD, 'predios', place)
        S(rect(x0 - 0.55, cy - w / 2 - 0.25, x0, cy + w / 2 + 0.25), 0, 0.28, _STONE_S, 'predios', place)


def _janelas(x0, y0, x1, y1, door, typ, place):
    zw0, zw1 = (2.15, 3.45) if typ == 'peq' else (4.7, 6.3)
    ww, wd = 0.85, 0.18

    def one(cx, cy, face):
        if face == 'n':
            S(rect(cx - ww / 2, y1 - wd, cx + ww / 2, y1 + 0.05), zw0, zw1, _WIN, 'predios', place)
        elif face == 's':
            S(rect(cx - ww / 2, y0 - 0.05, cx + ww / 2, y0 + wd), zw0, zw1, _WIN, 'predios', place)
        elif face == 'e':
            S(rect(x1 - wd, cy - ww / 2, x1 + 0.05, cy + ww / 2), zw0, zw1, _WIN, 'predios', place)
        else:
            S(rect(x0 - 0.05, cy - ww / 2, x0 + wd, cy + ww / 2), zw0, zw1, _WIN, 'predios', place)

    if typ == 'peq':
        if door in ('n', 's'):
            mid = (x0 + x1) / 2
            one(mid - 2.15, 0, door)
            one(mid + 2.15, 0, door)
        else:
            mid = (y0 + y1) / 2
            one(0, mid - 2.15, door)
            one(0, mid + 2.15, door)
    else:
        if door in ('n', 's'):
            mid = (x0 + x1) / 2
            span = min(4.2, (x1 - x0) / 2 - 1.4)
            one(mid - span, 0, door)
            one(mid + span, 0, door)
            if typ == 'grd':
                one(mid, 0, door)
        else:
            mid = (y0 + y1) / 2
            span = min(4.2, (y1 - y0) / 2 - 1.4)
            one(0, mid - span, door)
            one(0, mid + span, door)
        z0, z1 = 1.9, 3.2
        if door in ('n', 's'):
            S(rect(x0 - 0.05, (y0 + y1) / 2 - 0.4, x0 + 0.16, (y0 + y1) / 2 + 0.4), z0, z1, _WIN, 'predios', place)
        else:
            S(rect((x0 + x1) / 2 - 0.4, y1 - 0.16, (x0 + x1) / 2 + 0.4, y1 + 0.05), z0, z1, _WIN, 'predios', place)


def _chamine(x0, y0, x1, y1, typ, door, h, place, roof_col):
    if door == 'n':
        cx, cy = x0 + (x1 - x0) * 0.72, y0 + 1.3
    elif door == 's':
        cx, cy = x0 + (x1 - x0) * 0.28, y1 - 1.3
    elif door == 'e':
        cx, cy = x0 + 1.3, y0 + (y1 - y0) * 0.7
    else:
        cx, cy = x1 - 1.3, y0 + (y1 - y0) * 0.3
    top = h + (4.2 if typ == 'grd' else 3.2)
    S(rect(cx - 0.55, cy - 0.55, cx + 0.55, cy + 0.55), h - 0.2, top, '#cfc6b4', 'predios', place)
    S(rect(cx - 0.7, cy - 0.7, cx + 0.7, cy + 0.7), top, top + 0.35, roof_col, 'predios', place)


def _porche(x0, y0, x1, y1, door, place):
    if door == 'n':
        cx, yb = (x0 + x1) / 2, y1
        S(rect(cx - 2.4, yb, cx + 2.4, yb + 1.8), 2.7, 3.0, '#efe6d4', 'predios', place)
        S(circ(cx - 1.7, yb + 1.15, 0.28, 6), 0, 2.7, MARBLE, 'predios', place)
        S(circ(cx + 1.7, yb + 1.15, 0.28, 6), 0, 2.7, MARBLE, 'predios', place)
    elif door == 's':
        cx, yb = (x0 + x1) / 2, y0
        S(rect(cx - 2.4, yb - 1.8, cx + 2.4, yb), 2.7, 3.0, '#efe6d4', 'predios', place)
        S(circ(cx - 1.7, yb - 1.15, 0.28, 6), 0, 2.7, MARBLE, 'predios', place)
        S(circ(cx + 1.7, yb - 1.15, 0.28, 6), 0, 2.7, MARBLE, 'predios', place)
    elif door == 'e':
        cy, xb = (y0 + y1) / 2, x1
        S(rect(xb, cy - 2.4, xb + 1.8, cy + 2.4), 2.7, 3.0, '#efe6d4', 'predios', place)
        S(circ(xb + 1.15, cy - 1.7, 0.28, 6), 0, 2.7, MARBLE, 'predios', place)
        S(circ(xb + 1.15, cy + 1.7, 0.28, 6), 0, 2.7, MARBLE, 'predios', place)
    else:
        cy, xb = (y0 + y1) / 2, x0
        S(rect(xb - 1.8, cy - 2.4, xb, cy + 2.4), 2.7, 3.0, '#efe6d4', 'predios', place)
        S(circ(xb - 1.15, cy - 1.7, 0.28, 6), 0, 2.7, MARBLE, 'predios', place)
        S(circ(xb - 1.15, cy + 1.7, 0.28, 6), 0, 2.7, MARBLE, 'predios', place)


def _patio_grande(x0, y0, x1, y1, door, place):
    if door == 'n':
        by = y0 - 4.5
        S(rect(x0 - 1.0, by, x1 + 1.0, by + 0.45), 0, 1.15, _STONE_S, 'predios', place)
        S(rect(x0 - 1.0, by, x0 - 0.55, y0), 0, 1.15, _STONE_S, 'predios', place)
        S(rect(x1 + 0.55, by, x1 + 1.0, y0), 0, 1.15, _STONE_S, 'predios', place)
    elif door == 's':
        by = y1 + 4.05
        S(rect(x0 - 1.0, by, x1 + 1.0, by + 0.45), 0, 1.15, _STONE_S, 'predios', place)
        S(rect(x0 - 1.0, y1, x0 - 0.55, by + 0.45), 0, 1.15, _STONE_S, 'predios', place)
        S(rect(x1 + 0.55, y1, x1 + 1.0, by + 0.45), 0, 1.15, _STONE_S, 'predios', place)
    elif door == 'e':
        bx = x0 - 4.5
        S(rect(bx, y0 - 1.0, bx + 0.45, y1 + 1.0), 0, 1.15, _STONE_S, 'predios', place)
        S(rect(bx, y0 - 1.0, x0, y0 - 0.55), 0, 1.15, _STONE_S, 'predios', place)
        S(rect(bx, y1 + 0.55, x0, y1 + 1.0), 0, 1.15, _STONE_S, 'predios', place)
    else:
        bx = x1 + 4.05
        S(rect(bx, y0 - 1.0, bx + 0.45, y1 + 1.0), 0, 1.15, _STONE_S, 'predios', place)
        S(rect(x1, y0 - 1.0, bx + 0.45, y0 - 0.55), 0, 1.15, _STONE_S, 'predios', place)
        S(rect(x1, y1 + 0.55, bx + 0.45, y1 + 1.0), 0, 1.15, _STONE_S, 'predios', place)


def casa_jogador(x0, y0, x1, y1, typ, door, place=P_CASAS, i=0):
    wall = _CASA_WALL[typ][i % 3]
    roof = _CASA_ROOF[typ][i % 3]
    h = _CASA_H[typ]
    S(rect(x0 - 0.35, y0 - 0.35, x1 + 0.35, y1 + 0.35), 0, 0.32, '#cfc6b4', 'predios', place)
    S(rect(x0, y0, x1, y1), 0.32, h, wall, 'predios', place)
    axis = 'x' if door in ('n', 's') else 'y'
    rise = 3.1 if typ == 'peq' else (3.8 if typ == 'med' else 4.4)
    gable(x0, y0, x1, y1, h, place, roof, rise=rise, axis=axis)
    _facade_door(x0, y0, x1, y1, door, typ, place)
    _janelas(x0, y0, x1, y1, door, typ, place)
    if typ != 'peq' or i % 2 == 0:
        _chamine(x0, y0, x1, y1, typ, door, h, place, roof)
    if typ == 'grd':
        _porche(x0, y0, x1, y1, door, place)
        _patio_grande(x0, y0, x1, y1, door, place)


CASAS = []


def _add(typ, x0, y0, x1, y1, door, place=P_CASAS):
    CASAS.append((typ, round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2), door, place))


# ===== lote sul_le2 (local aprovado) =====
# C1-N (915–991, -42..-7): 4+4 pequenas, 8×10
for x in (920, 934, 948, 962):
    _add('peq', x, -17, x + 8, -7, 'n')
for x in (924, 938, 952, 966):
    _add('peq', x, -42, x + 8, -32, 's')

# C2-N (1003–1076, -42..-7): 3+3 médias, 12×14
for x in (1008, 1026, 1044):
    _add('med', x, -21, x + 12, -7, 'n')
for x in (1012, 1030, 1048):
    _add('med', x, -42, x + 12, -28, 's')

# C3-N (1088–1162, -42..-7): 2 grandes 16×18 voltadas para a rua norte
_add('grd', 1096, -25, 1112, -7, 'n')
_add('grd', 1130, -25, 1146, -7, 'n')

# C1-M (915–991, -87..-52): 3+3 médias
for x in (920, 938, 956):
    _add('med', x, -66, x + 12, -52, 'n')
for x in (924, 942, 960):
    _add('med', x, -87, x + 12, -73, 's')

# C2-M: praça (sem casas)

# C3-M (1088–1162, -87..-52): 2 grandes 18 (fundo) × 16 (frente) para a rua oeste
_add('grd', 1088, -86, 1106, -70, 'w')
_add('grd', 1088, -68, 1106, -52, 'w')

# C1-S (915–991, -132..-97): 4+4 pequenas
for x in (920, 934, 948, 962):
    _add('peq', x, -107, x + 8, -97, 'n')
for x in (924, 938, 952, 966):
    _add('peq', x, -132, x + 8, -122, 's')

# C2-S (1003–1076, -132..-97): 2 grandes voltadas para o norte
_add('grd', 1010, -115, 1026, -97, 'n')
_add('grd', 1044, -115, 1060, -97, 'n')

# C3-S (1088–1162, -132..-97): 3+3 médias
for x in (1094, 1112, 1130):
    _add('med', x, -111, x + 12, -97, 'n')
for x in (1098, 1116, 1134):
    _add('med', x, -132, x + 12, -118, 's')

# ===== expansão sul (Proposta) — uma fileira por quarteirão, porta para o norte =====
# C1-EN (915–991, -167..-142): 4 pequenas
for x in (920, 934, 948, 962):
    _add('peq', x, -152, x + 8, -142, 'n', P_EXT)

# C2-EN (1003–1076, -167..-142): 3 médias
for x in (1008, 1026, 1044):
    _add('med', x, -156, x + 12, -142, 'n', P_EXT)

# C3-EN (1088–1162, -167..-142): 2 grandes
_add('grd', 1096, -160, 1112, -142, 'n', P_EXT)
_add('grd', 1130, -160, 1146, -142, 'n', P_EXT)

# C1-ES (915–991, -202..-177): 3 médias
for x in (920, 938, 956):
    _add('med', x, -191, x + 12, -177, 'n', P_EXT)

# C2-ES (1003–1076, -202..-177): 4 pequenas
for x in (1008, 1022, 1036, 1050):
    _add('peq', x, -187, x + 8, -177, 'n', P_EXT)

# C3-ES (1088–1162, -202..-177): 4 pequenas
for x in (1094, 1108, 1122, 1136):
    _add('peq', x, -187, x + 8, -177, 'n', P_EXT)


# ===== lote sul_h, oeste da avenida (local aprovado 2/12/2026) =====
# C1-N (365–427, -42..-7): 3+3 pequenas
for x in (368, 382, 396):
    _add('peq', x, -17, x + 8, -7, 'n', P_OESTE)
for x in (370, 384, 398):
    _add('peq', x, -42, x + 8, -32, 's', P_OESTE)

# C2-N (439–500, -42..-7): 2 grandes voltadas para a rua das lojas
_add('grd', 446, -25, 462, -7, 'n', P_OESTE)
_add('grd', 476, -25, 492, -7, 'n', P_OESTE)

# C1-M (365–427, -87..-52): 2+2 médias
for x in (370, 396):
    _add('med', x, -66, x + 12, -52, 'n', P_OESTE)
for x in (374, 400):
    _add('med', x, -87, x + 12, -73, 's', P_OESTE)

# C2-M: pracinha (sem casas) — abaixo

# C1-S (365–427, -132..-97): 3+3 pequenas
for x in (368, 382, 396):
    _add('peq', x, -107, x + 8, -97, 'n', P_OESTE)
for x in (370, 384, 398):
    _add('peq', x, -132, x + 8, -122, 's', P_OESTE)

# C2-S (439–500, -132..-97): 2+2 médias
for x in (446, 470):
    _add('med', x, -111, x + 12, -97, 'n', P_OESTE)
for x in (450, 474):
    _add('med', x, -132, x + 12, -118, 's', P_OESTE)

# conferir sobreposição grosseira
for i, a in enumerate(CASAS):
    ax0, ay0, ax1, ay1 = a[1], a[2], a[3], a[4]
    assert ax0 < ax1 and ay0 < ay1, a
    for b in CASAS[i + 1:]:
        bx0, by0, bx1, by1 = b[1], b[2], b[3], b[4]
        if ax0 < bx1 and ax1 > bx0 and ay0 < by1 and ay1 > by0:
            raise SystemExit(f'casas sobrepostas: {a} x {b}')

for i, (typ, x0, y0, x1, y1, door, place) in enumerate(CASAS):
    casa_jogador(x0, y0, x1, y1, typ, door, place=place, i=i)
    # canteirinho no jardim da frente, ao lado da porta
    if typ == 'peq' and door in ('n', 's'):
        fy = (y1 + 1.1, y1 + 2.5) if door == 'n' else (y0 - 2.5, y0 - 1.1)
        _cantero(x0 + 0.4, fy[0], x0 + 2.2, fy[1], place)
    elif typ != 'grd' and door in ('n', 's') and i % 2 == 0:
        fy = (y1 + 1.2, y1 + 2.8) if door == 'n' else (y0 - 2.8, y0 - 1.2)
        _cantero(x0 + 0.6, fy[0], x0 + 3.0, fy[1], place)

# --- praça central do bairro (C2-M, visual Proposta) ---
# fonte baixa + bancos + canteiros + oliveiras
FX, FY = 1039.5, -69.5
S(circ(FX, FY, 5.4, 12), 0, 0.45, _STONE_S, 'predios', P_CASAS)
S(circ(FX, FY, 4.4, 12), 0.45, 0.7, '#d9b343', 'predios', P_CASAS)
F(circ(FX, FY, 3.6, 12), 'agua', P_CASAS)
S(circ(FX, FY, 0.7, 8), 0.5, 1.6, MARBLE, 'predios', P_CASAS)
S(circ(FX, FY, 0.9, 8), 1.6, 1.9, '#d9b343', 'predios', P_CASAS)
for ang, r in ((0.4, 10.5), (1.5, 10.2), (2.6, 10.6), (3.7, 10.3), (4.8, 10.5), (5.9, 10.2)):
    _banco_casa(FX + r * math.cos(ang), FY + r * math.sin(ang), horiz=abs(math.cos(ang)) < 0.7)
for x0, y0, x1, y1 in (
        (1008, -84, 1022, -80), (1056, -84, 1070, -80),
        (1008, -58, 1022, -54), (1056, -58, 1070, -54),
):
    _cantero(x0, y0, x1, y1)
for i, (x, y) in enumerate(((1012, -70), (1066, -70), (1039.5, -82), (1039.5, -56))):
    _olive_baixa(x, y, seed=40 + i)
for x, y in ((1007, -53), (1072, -53), (1007, -86), (1072, -86)):
    _lampiao_casa(x, y)

# oliveiras e canteiros soltos nos jardins dos fundos / cantos dos quarteirões
for i, (x, y, place) in enumerate((
        (976, -24, P_CASAS), (980, -70, P_CASAS), (976, -114, P_CASAS),
        (1066, -24, P_CASAS), (1152, -34, P_CASAS), (1152, -70, P_CASAS),
        (1152, -114, P_CASAS), (1066, -124, P_CASAS),
        (976, -155, P_EXT), (1066, -155, P_EXT), (1152, -155, P_EXT),
        (976, -196, P_EXT), (1066, -196, P_EXT), (1152, -196, P_EXT),
        (410, -24, P_OESTE), (410, -70, P_OESTE), (410, -114, P_OESTE),
        (488, -24, P_OESTE), (488, -114, P_OESTE),
)):
    _olive_baixa(x, y, place=place, seed=80 + i)

# pracinha do lote sul_h (C2-M), visual Proposta
OXC, OYC = 469.5, -69.5
S(circ(OXC, OYC, 4.4, 12), 0, 0.45, _STONE_S, 'predios', P_OESTE)
S(circ(OXC, OYC, 3.5, 12), 0.45, 0.7, '#d9b343', 'predios', P_OESTE)
F(circ(OXC, OYC, 2.8, 12), 'agua', P_OESTE)
S(circ(OXC, OYC, 0.55, 8), 0.5, 1.4, MARBLE, 'predios', P_OESTE)
for ang, r in ((0.5, 8.2), (2.1, 8.0), (3.7, 8.2), (5.3, 8.0)):
    _banco_casa(OXC + r * math.cos(ang), OYC + r * math.sin(ang), horiz=abs(math.cos(ang)) < 0.7, place=P_OESTE)
for boxc in ((443, -84, 455, -80), (483, -84, 495, -80), (443, -58, 455, -54), (483, -58, 495, -54)):
    _cantero(*boxc, place=P_OESTE)
for x, y in ((443, -53), (496, -53), (443, -86), (496, -86)):
    _lampiao_casa(x, y, P_OESTE)

# lampiões ao longo das ruas (dois lados, ~20 m)
_lamp_pts = []
for o, a, b, c, d in CASAS_RUAS:
    if o == 'h':
        y0, y1 = b, d
        for x in range(int(a) + 8, int(c) - 6, 20):
            _lamp_pts.append((x + 0.5, y0 + 1.1, P_OESTE if a < 600 else (P_CASAS if y0 > -150 else P_EXT)))
            _lamp_pts.append((x + 10.5, y1 - 1.1, P_OESTE if a < 600 else (P_CASAS if y0 > -150 else P_EXT)))
    else:
        x0, x1 = a, c
        y_lo, y_hi = b, d
        for y in range(int(y_lo) + 8, int(y_hi) - 6, 20):
            pl = P_OESTE if x0 < 600 else (P_CASAS if y > -150 else P_EXT)
            _lamp_pts.append((x0 + 1.1, y + 0.5, pl))
            _lamp_pts.append((x1 - 1.1, y + 10.5, pl))
# também na rua norte dos dois bairros (já existente, y=-7..8)
for x in range(923, 1155, 20):
    _lamp_pts.append((x, -6.0, P_CASAS))
    _lamp_pts.append((x + 10, 6.5, P_CASAS))
for x in range(373, 500, 20):
    _lamp_pts.append((x, -6.0, P_OESTE))
    _lamp_pts.append((x + 10, 6.5, P_OESTE))

_seen = set()
for x, y, place in _lamp_pts:
    key = (round(x, 1), round(y, 1))
    if key in _seen:
        continue
    _seen.add(key)
    # não plantar lampião em cima de uma casa
    if any(c[1] - 0.6 < x < c[3] + 0.6 and c[2] - 0.6 < y < c[4] + 0.6 for c in CASAS):
        continue
    _lampiao_casa(x, y, place)

_n = {'peq': 0, 'med': 0, 'grd': 0}
_n_ext = {'peq': 0, 'med': 0, 'grd': 0}
_n_oe = {'peq': 0, 'med': 0, 'grd': 0}
for typ, *_, place in CASAS:
    _n[typ] += 1
    if place == P_EXT:
        _n_ext[typ] += 1
    if place == P_OESTE:
        _n_oe[typ] += 1
print(
    'casas dos jogadores: total', len(CASAS),
    'pequenas', _n['peq'], 'médias', _n['med'], 'grandes', _n['grd'],
    '(expansão leste proposta:', _n_ext['peq'], _n_ext['med'], _n_ext['grd'],
    '; lote sul_h / oeste da avenida:', _n_oe['peq'], _n_oe['med'], _n_oe['grd'], ')'
)
