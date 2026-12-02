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
# Visual (2/12/2026, Proposta, GAM-23): casas em estilo grego — paredes brancas/caiadas,
# telhado de terracota de pouca inclinação, pátio interno, pórtico com coluninha na
# entrada, portas de madeira, detalhes azuis, vasos e oliveiras.
# Extensão para a esquerda (oeste, pedido “estenda para a esquerda”, Proposta):
# preenche os lotes cinzas sul_art, sul_le e sul_se (entre o sul_le2 e a avenida),
# sem invadir o Templo de Ártemis (ao norte) nem o Templo de Apolo.

P_CASAS = 'casas_jogadores'
P_EXT = 'expansao_casas_sul'
P_OESTE = 'casas_avenida_sul'
P_FAIXA = 'casas_extensao_oeste'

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
    # extensão oeste (Proposta): sul_se, sul_le, sul_art — não invade Ártemis nem Apolo
    ('v', 616, -132, 628, -7),
    ('v', 730, -132, 742, -7),
    ('v', 791, -132, 803, -7),
    ('v', 848, -132, 860, -7),
    ('h', 580, -52, 905, -42),
    ('h', 580, -97, 905, -87),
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
    if c <= 520:
        place = P_OESTE
    elif a < 915:
        place = P_FAIXA
    else:
        place = P_CASAS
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
        # extensão oeste (Proposta)
        ((580, -42, 616, -7), P_FAIXA),
        ((628, -42, 662, -7), P_FAIXA),
        ((580, -87, 616, -52), P_FAIXA),
        ((628, -87, 662, -52), P_FAIXA),
        ((580, -132, 616, -97), P_FAIXA),
        ((628, -132, 662, -97), P_FAIXA),
        ((680, -42, 730, -7), P_FAIXA),
        ((742, -42, 791, -7), P_FAIXA),
        ((680, -87, 730, -52), P_FAIXA),
        ((742, -87, 791, -52), P_FAIXA),
        ((680, -132, 730, -97), P_FAIXA),
        ((742, -132, 791, -97), P_FAIXA),
        ((803, -42, 848, -7), P_FAIXA),
        ((860, -42, 905, -7), P_FAIXA),
        ((803, -87, 848, -52), P_FAIXA),
        ((860, -87, 905, -52), P_FAIXA),
        ((803, -132, 848, -97), P_FAIXA),
        ((860, -132, 905, -97), P_FAIXA),
):
    F(rect(*boxc), 'grama', place)

# paleta grega (visual Proposta, 2/12/2026): paredes caiadas, terracota baixa, azul egeu
_CASA_WALL = {
    'peq': ('#fffef8', '#f8f6f0', '#faf8f3'),
    'med': ('#fffef8', '#f6f4ee', '#fcfbf7'),
    'grd': ('#fffef8', '#f4f2ec', '#faf9f4'),
}
_CASA_ROOF = {
    'peq': ('#c4643c', '#c85a32', '#b25534'),
    'med': ('#b25534', '#c4643c', '#c85a32'),
    'grd': ('#a34b2e', '#b25534', '#c4643c'),
}
_CASA_H = {'peq': 4.9, 'med': 6.5, 'grd': 7.4}
_WOOD = '#5a3a22'
_WIN = '#2b2620'
_STONE_S = '#a59c8a'
_BLUE = '#2a5aaa'
_BLUE2 = '#3d6ec4'
_VASO = '#b25534'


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
        S(rect(x - 2.2, y - 0.55, x + 2.2, y + 0.55), 0, 0.6, '#fffef8', 'predios', place)
        S(rect(x - 2.2, y - 0.55, x - 1.8, y + 0.55), 0.6, 1.05, _BLUE, 'predios', place)
        S(rect(x + 1.8, y - 0.55, x + 2.2, y + 0.55), 0.6, 1.05, _BLUE, 'predios', place)
    else:
        S(rect(x - 0.55, y - 2.2, x + 0.55, y + 2.2), 0, 0.6, '#fffef8', 'predios', place)
        S(rect(x - 0.55, y - 2.2, x + 0.55, y - 1.8), 0.6, 1.05, _BLUE, 'predios', place)
        S(rect(x - 0.55, y + 1.8, x + 0.55, y + 2.2), 0.6, 1.05, _BLUE, 'predios', place)


def _olive_baixa(x, y, place=P_CASAS, seed=1):
    S(circ(x, y, 0.4, 5), 0, 2.0, '#6d553a', 'arvores', place)
    S(blob(x, y, 2.2, 2.0, n=8, j=0.18, seed=seed), 2.0, 4.2, '#7f9156', 'arvores', place)


def _vaso(x, y, place, alto=1.05):
    S(circ(x, y, 0.32, 8), 0, 0.28, _VASO, 'predios', place)
    S(circ(x, y, 0.24, 8), 0.28, alto, _VASO, 'predios', place)
    S(circ(x, y, 0.28, 8), alto, alto + 0.16, _BLUE, 'predios', place)
    S(circ(x, y, 0.18, 6), alto + 0.16, alto + 0.55, '#4f8a3a', 'predios', place)


def _court_box(x0, y0, x1, y1, typ, door):
    """Retângulo do pátio interno, recuado da fachada da porta."""
    if typ == 'peq':
        wx, wy = 2.5, 2.5
    elif typ == 'med':
        wx, wy = 4.0, 4.2
    else:
        wx, wy = 5.6, 5.8
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    # afasta um pouco da porta
    if door == 'n':
        cy -= 0.55 if typ != 'grd' else 0.7
    elif door == 's':
        cy += 0.55 if typ != 'grd' else 0.7
    elif door == 'e':
        cx -= 0.55 if typ != 'grd' else 0.7
    else:
        cx += 0.55 if typ != 'grd' else 0.7
    return cx - wx / 2, cy - wy / 2, cx + wx / 2, cy + wy / 2


def _telhado_baixo(x0, y0, x1, y1, cx0, cy0, cx1, cy1, h, roof, place, typ):
    """Telhado de terracota quase plano, com vazio sobre o pátio e platibanda caiada."""
    hole = [rect(cx0 - 0.12, cy0 - 0.12, cx1 + 0.12, cy1 + 0.12)]
    # platibanda branca
    S(rect(x0 - 0.22, y0 - 0.22, x1 + 0.22, y1 + 0.22), h, h + 0.42, '#fffef8', 'predios', place, holes=hole)
    # filete azul
    S(rect(x0 - 0.18, y0 - 0.18, x1 + 0.18, y1 + 0.18), h + 0.42, h + 0.58, _BLUE, 'predios', place, holes=hole)
    # laje de terracota, pouca inclinação (dois degraus baixos)
    rise = 0.55 if typ == 'peq' else 0.7
    S(rect(x0 + 0.15, y0 + 0.15, x1 - 0.15, y1 - 0.15), h + 0.58, h + 0.58 + rise * 0.55, roof, 'predios', place, holes=hole)
    S(rect(x0 + 0.55, y0 + 0.55, x1 - 0.55, y1 - 0.55), h + 0.58 + rise * 0.55, h + 0.58 + rise, '#b25534' if roof != '#b25534' else '#a34b2e', 'predios', place, holes=hole)


def _facade_door(x0, y0, x1, y1, door, typ, place):
    w, d = 1.55 if typ == 'peq' else (1.7 if typ == 'med' else 1.95), 0.38
    h_door = 2.45 if typ == 'peq' else 2.75
    # moldura azul + folha de madeira + degrau de pedra
    if door == 'n':
        cx = (x0 + x1) / 2
        S(rect(cx - w / 2 - 0.16, y1 - d - 0.05, cx + w / 2 + 0.16, y1 + 0.14), 0, h_door + 0.18, _BLUE, 'predios', place)
        S(rect(cx - w / 2, y1 - d, cx + w / 2, y1 + 0.1), 0, h_door, _WOOD, 'predios', place)
        S(rect(cx - w / 2 - 0.25, y1, cx + w / 2 + 0.25, y1 + 0.5), 0, 0.26, _STONE_S, 'predios', place)
    elif door == 's':
        cx = (x0 + x1) / 2
        S(rect(cx - w / 2 - 0.16, y0 - 0.14, cx + w / 2 + 0.16, y0 + d + 0.05), 0, h_door + 0.18, _BLUE, 'predios', place)
        S(rect(cx - w / 2, y0 - 0.1, cx + w / 2, y0 + d), 0, h_door, _WOOD, 'predios', place)
        S(rect(cx - w / 2 - 0.25, y0 - 0.5, cx + w / 2 + 0.25, y0), 0, 0.26, _STONE_S, 'predios', place)
    elif door == 'e':
        cy = (y0 + y1) / 2
        S(rect(x1 - d - 0.05, cy - w / 2 - 0.16, x1 + 0.14, cy + w / 2 + 0.16), 0, h_door + 0.18, _BLUE, 'predios', place)
        S(rect(x1 - d, cy - w / 2, x1 + 0.1, cy + w / 2), 0, h_door, _WOOD, 'predios', place)
        S(rect(x1, cy - w / 2 - 0.25, x1 + 0.5, cy + w / 2 + 0.25), 0, 0.26, _STONE_S, 'predios', place)
    else:
        cy = (y0 + y1) / 2
        S(rect(x0 - 0.14, cy - w / 2 - 0.16, x0 + d + 0.05, cy + w / 2 + 0.16), 0, h_door + 0.18, _BLUE, 'predios', place)
        S(rect(x0 - 0.1, cy - w / 2, x0 + d, cy + w / 2), 0, h_door, _WOOD, 'predios', place)
        S(rect(x0 - 0.5, cy - w / 2 - 0.25, x0, cy + w / 2 + 0.25), 0, 0.26, _STONE_S, 'predios', place)


def _janelas(x0, y0, x1, y1, door, typ, place):
    zw0, zw1 = (1.85, 3.15) if typ == 'peq' else (3.7, 5.15)
    ww, wd = 0.8, 0.16

    def one(cx, cy, face):
        # moldura azul em volta do vão escuro
        if face == 'n':
            S(rect(cx - ww / 2 - 0.12, y1 - wd - 0.04, cx + ww / 2 + 0.12, y1 + 0.08), zw0 - 0.12, zw1 + 0.12, _BLUE, 'predios', place)
            S(rect(cx - ww / 2, y1 - wd, cx + ww / 2, y1 + 0.04), zw0, zw1, _WIN, 'predios', place)
        elif face == 's':
            S(rect(cx - ww / 2 - 0.12, y0 - 0.08, cx + ww / 2 + 0.12, y0 + wd + 0.04), zw0 - 0.12, zw1 + 0.12, _BLUE, 'predios', place)
            S(rect(cx - ww / 2, y0 - 0.04, cx + ww / 2, y0 + wd), zw0, zw1, _WIN, 'predios', place)
        elif face == 'e':
            S(rect(x1 - wd - 0.04, cy - ww / 2 - 0.12, x1 + 0.08, cy + ww / 2 + 0.12), zw0 - 0.12, zw1 + 0.12, _BLUE, 'predios', place)
            S(rect(x1 - wd, cy - ww / 2, x1 + 0.04, cy + ww / 2), zw0, zw1, _WIN, 'predios', place)
        else:
            S(rect(x0 - 0.08, cy - ww / 2 - 0.12, x0 + wd + 0.04, cy + ww / 2 + 0.12), zw0 - 0.12, zw1 + 0.12, _BLUE, 'predios', place)
            S(rect(x0 - 0.04, cy - ww / 2, x0 + wd, cy + ww / 2), zw0, zw1, _WIN, 'predios', place)

    if typ == 'peq':
        if door in ('n', 's'):
            mid = (x0 + x1) / 2
            one(mid - 2.2, 0, door)
            one(mid + 2.2, 0, door)
        else:
            mid = (y0 + y1) / 2
            one(0, mid - 2.2, door)
            one(0, mid + 2.2, door)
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


def _chamine(x0, y0, x1, y1, typ, door, h, place, roof_col, cx0, cy0, cx1, cy1):
    # no canto do telhado, fora do pátio
    if door == 'n':
        cx, cy = x0 + 1.15, y0 + 1.15
    elif door == 's':
        cx, cy = x1 - 1.15, y1 - 1.15
    elif door == 'e':
        cx, cy = x0 + 1.15, y1 - 1.15
    else:
        cx, cy = x1 - 1.15, y0 + 1.15
    if cx0 - 0.4 < cx < cx1 + 0.4 and cy0 - 0.4 < cy < cy1 + 0.4:
        cx, cy = x0 + 1.15, y0 + 1.15
    top = h + 1.35
    S(rect(cx - 0.42, cy - 0.42, cx + 0.42, cy + 0.42), h - 0.1, top, '#fffef8', 'predios', place)
    S(rect(cx - 0.52, cy - 0.52, cx + 0.52, cy + 0.52), top, top + 0.28, roof_col, 'predios', place)


def _porche(x0, y0, x1, y1, door, typ, place):
    """Pórtico com pequenas colunas brancas em todas as casas."""
    half = 1.45 if typ == 'peq' else (1.95 if typ == 'med' else 2.4)
    depth = 1.25 if typ == 'peq' else 1.7
    r = 0.22 if typ == 'peq' else 0.28
    zh = 2.55 if typ == 'peq' else 2.85
    if door == 'n':
        cx, yb = (x0 + x1) / 2, y1
        S(circ(cx - half + 0.25, yb + depth * 0.62, r, 8), 0, zh, '#fffef8', 'predios', place)
        S(circ(cx + half - 0.25, yb + depth * 0.62, r, 8), 0, zh, '#fffef8', 'predios', place)
        S(circ(cx - half + 0.25, yb + depth * 0.62, r + 0.06, 8), zh - 0.22, zh, _BLUE, 'predios', place)
        S(circ(cx + half - 0.25, yb + depth * 0.62, r + 0.06, 8), zh - 0.22, zh, _BLUE, 'predios', place)
        S(rect(cx - half, yb, cx + half, yb + depth), zh, zh + 0.28, '#fffef8', 'predios', place)
        S(rect(cx - half, yb, cx + half, yb + depth), zh + 0.28, zh + 0.42, _BLUE, 'predios', place)
    elif door == 's':
        cx, yb = (x0 + x1) / 2, y0
        S(circ(cx - half + 0.25, yb - depth * 0.62, r, 8), 0, zh, '#fffef8', 'predios', place)
        S(circ(cx + half - 0.25, yb - depth * 0.62, r, 8), 0, zh, '#fffef8', 'predios', place)
        S(circ(cx - half + 0.25, yb - depth * 0.62, r + 0.06, 8), zh - 0.22, zh, _BLUE, 'predios', place)
        S(circ(cx + half - 0.25, yb - depth * 0.62, r + 0.06, 8), zh - 0.22, zh, _BLUE, 'predios', place)
        S(rect(cx - half, yb - depth, cx + half, yb), zh, zh + 0.28, '#fffef8', 'predios', place)
        S(rect(cx - half, yb - depth, cx + half, yb), zh + 0.28, zh + 0.42, _BLUE, 'predios', place)
    elif door == 'e':
        cy, xb = (y0 + y1) / 2, x1
        S(circ(xb + depth * 0.62, cy - half + 0.25, r, 8), 0, zh, '#fffef8', 'predios', place)
        S(circ(xb + depth * 0.62, cy + half - 0.25, r, 8), 0, zh, '#fffef8', 'predios', place)
        S(circ(xb + depth * 0.62, cy - half + 0.25, r + 0.06, 8), zh - 0.22, zh, _BLUE, 'predios', place)
        S(circ(xb + depth * 0.62, cy + half - 0.25, r + 0.06, 8), zh - 0.22, zh, _BLUE, 'predios', place)
        S(rect(xb, cy - half, xb + depth, cy + half), zh, zh + 0.28, '#fffef8', 'predios', place)
        S(rect(xb, cy - half, xb + depth, cy + half), zh + 0.28, zh + 0.42, _BLUE, 'predios', place)
    else:
        cy, xb = (y0 + y1) / 2, x0
        S(circ(xb - depth * 0.62, cy - half + 0.25, r, 8), 0, zh, '#fffef8', 'predios', place)
        S(circ(xb - depth * 0.62, cy + half - 0.25, r, 8), 0, zh, '#fffef8', 'predios', place)
        S(circ(xb - depth * 0.62, cy - half + 0.25, r + 0.06, 8), zh - 0.22, zh, _BLUE, 'predios', place)
        S(circ(xb - depth * 0.62, cy + half - 0.25, r + 0.06, 8), zh - 0.22, zh, _BLUE, 'predios', place)
        S(rect(xb - depth, cy - half, xb, cy + half), zh, zh + 0.28, '#fffef8', 'predios', place)
        S(rect(xb - depth, cy - half, xb, cy + half), zh + 0.28, zh + 0.42, _BLUE, 'predios', place)


def _vasos_entrada(x0, y0, x1, y1, door, typ, place):
    off = 1.7 if typ == 'peq' else 2.3
    d = 1.05 if typ == 'peq' else 1.35
    if door == 'n':
        cx, yb = (x0 + x1) / 2, y1
        _vaso(cx - off, yb + d, place)
        _vaso(cx + off, yb + d, place)
    elif door == 's':
        cx, yb = (x0 + x1) / 2, y0
        _vaso(cx - off, yb - d, place)
        _vaso(cx + off, yb - d, place)
    elif door == 'e':
        cy, xb = (y0 + y1) / 2, x1
        _vaso(xb + d, cy - off, place)
        _vaso(xb + d, cy + off, place)
    else:
        cy, xb = (y0 + y1) / 2, x0
        _vaso(xb - d, cy - off, place)
        _vaso(xb - d, cy + off, place)


def casa_jogador(x0, y0, x1, y1, typ, door, place=P_CASAS, i=0):
    wall = _CASA_WALL[typ][i % 3]
    roof = _CASA_ROOF[typ][i % 3]
    h = _CASA_H[typ]
    cx0, cy0, cx1, cy1 = _court_box(x0, y0, x1, y1, typ, door)
    hole = [rect(cx0, cy0, cx1, cy1)]
    # platô + corpo caiado com pátio interno vazado
    S(rect(x0 - 0.3, y0 - 0.3, x1 + 0.3, y1 + 0.3), 0, 0.3, '#e8e0d0', 'predios', place)
    S(rect(x0, y0, x1, y1), 0.3, h, wall, 'predios', place, holes=hole)
    # piso do pátio
    S(rect(cx0, cy0, cx1, cy1), 0, 0.28, '#e8e0d0', 'predios', place)
    if typ == 'grd':
        F(rect(cx0 + 0.9, cy0 + 0.9, cx1 - 0.9, cy1 - 0.9), 'agua', place)
        S(circ((cx0 + cx1) / 2, (cy0 + cy1) / 2, 0.45, 8), 0.28, 0.9, '#fffef8', 'predios', place)
        # coluninhas no pátio das grandes
        for px, py in ((cx0 + 0.45, cy0 + 0.45), (cx1 - 0.45, cy0 + 0.45), (cx0 + 0.45, cy1 - 0.45), (cx1 - 0.45, cy1 - 0.45)):
            S(circ(px, py, 0.18, 6), 0.28, 2.4, '#fffef8', 'predios', place)
    elif typ == 'med':
        F(rect(cx0 + 0.7, cy0 + 0.7, cx1 - 0.7, cy1 - 0.7), 'grama', place)
        _olive_baixa((cx0 + cx1) / 2, (cy0 + cy1) / 2, place=place, seed=int(x0 + y0) % 80)
    else:
        _vaso((cx0 + cx1) / 2, (cy0 + cy1) / 2, place, alto=0.9)
    # filete azul na base da parede
    S(rect(x0, y0, x1, y1), 0.3, 0.52, _BLUE, 'predios', place, holes=hole)
    _telhado_baixo(x0, y0, x1, y1, cx0, cy0, cx1, cy1, h, roof, place, typ)
    _facade_door(x0, y0, x1, y1, door, typ, place)
    _janelas(x0, y0, x1, y1, door, typ, place)
    _porche(x0, y0, x1, y1, door, typ, place)
    _vasos_entrada(x0, y0, x1, y1, door, typ, place)
    if typ != 'peq' or i % 2 == 0:
        _chamine(x0, y0, x1, y1, typ, door, h, place, roof, cx0, cy0, cx1, cy1)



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


# ===== extensão oeste (Proposta, 2/12/2026): sul_se, sul_le, sul_art =====
# Não invade Ártemis (ao norte da rua y=-7) nem Apolo (a oeste de 355).
# --- sul_se (580–662) ---
for x in (584, 598):
    _add('peq', x, -17, x + 8, -7, 'n', P_FAIXA)
for x in (586, 600):
    _add('peq', x, -42, x + 8, -32, 's', P_FAIXA)
for x in (632, 648):
    _add('med', x, -21, x + 12, -7, 'n', P_FAIXA)
for x in (632, 646):
    _add('peq', x, -66, x + 8, -52, 'n', P_FAIXA)
for x in (634, 648):
    _add('peq', x, -87, x + 8, -73, 's', P_FAIXA)
for x in (584, 598):
    _add('peq', x, -107, x + 8, -97, 'n', P_FAIXA)
for x in (586, 600):
    _add('peq', x, -132, x + 8, -122, 's', P_FAIXA)
for x in (632, 648):
    _add('med', x, -111, x + 12, -97, 'n', P_FAIXA)

# --- sul_le (680–793) ---
for x in (684, 698, 712):
    _add('peq', x, -17, x + 8, -7, 'n', P_FAIXA)
for x in (686, 700, 714):
    _add('peq', x, -42, x + 8, -32, 's', P_FAIXA)
_add('grd', 748, -25, 764, -7, 'n', P_FAIXA)
_add('grd', 770, -25, 786, -7, 'n', P_FAIXA)
for x in (686, 708):
    _add('med', x, -66, x + 12, -52, 'n', P_FAIXA)
for x in (688, 710):
    _add('med', x, -87, x + 12, -73, 's', P_FAIXA)
for x in (746, 760, 774):
    _add('peq', x, -66, x + 8, -52, 'n', P_FAIXA)
for x in (748, 762, 776):
    _add('peq', x, -87, x + 8, -73, 's', P_FAIXA)
for x in (684, 698, 712):
    _add('peq', x, -107, x + 8, -97, 'n', P_FAIXA)
for x in (686, 700, 714):
    _add('peq', x, -132, x + 8, -122, 's', P_FAIXA)
for x in (748, 766):
    _add('med', x, -111, x + 12, -97, 'n', P_FAIXA)
for x in (750, 768):
    _add('med', x, -132, x + 12, -118, 's', P_FAIXA)

# --- sul_art (793–905), imediatamente a oeste do sul_le2 ---
for x in (807, 821, 835):
    _add('peq', x, -17, x + 8, -7, 'n', P_FAIXA)
for x in (809, 823, 837):
    _add('peq', x, -42, x + 8, -32, 's', P_FAIXA)
_add('grd', 866, -25, 882, -7, 'n', P_FAIXA)
_add('grd', 888, -25, 904, -7, 'n', P_FAIXA)
for x in (808, 826):
    _add('med', x, -66, x + 12, -52, 'n', P_FAIXA)
for x in (810, 828):
    _add('med', x, -87, x + 12, -73, 's', P_FAIXA)
for x in (864, 878, 892):
    _add('peq', x, -66, x + 8, -52, 'n', P_FAIXA)
for x in (866, 880, 894):
    _add('peq', x, -87, x + 8, -73, 's', P_FAIXA)
for x in (807, 821, 835):
    _add('peq', x, -107, x + 8, -97, 'n', P_FAIXA)
for x in (809, 823, 837):
    _add('peq', x, -132, x + 8, -122, 's', P_FAIXA)
for x in (866, 884):
    _add('med', x, -111, x + 12, -97, 'n', P_FAIXA)
for x in (868, 886):
    _add('med', x, -132, x + 12, -118, 's', P_FAIXA)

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
        (596, -24, P_FAIXA), (650, -70, P_FAIXA), (596, -114, P_FAIXA),
        (700, -24, P_FAIXA), (700, -114, P_FAIXA), (760, -70, P_FAIXA),
        (820, -24, P_FAIXA), (820, -114, P_FAIXA), (880, -70, P_FAIXA),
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

# pracinha da extensão (sul_se, quarteirão oeste do meio)
SXC, SYC = 598.0, -69.5
S(circ(SXC, SYC, 4.2, 12), 0, 0.45, _STONE_S, 'predios', P_FAIXA)
S(circ(SXC, SYC, 3.3, 12), 0.45, 0.7, _BLUE, 'predios', P_FAIXA)
F(circ(SXC, SYC, 2.6, 12), 'agua', P_FAIXA)
S(circ(SXC, SYC, 0.5, 8), 0.5, 1.35, '#fffef8', 'predios', P_FAIXA)
for ang, r in ((0.6, 7.6), (2.2, 7.4), (3.8, 7.6), (5.4, 7.4)):
    _banco_casa(SXC + r * math.cos(ang), SYC + r * math.sin(ang), horiz=abs(math.cos(ang)) < 0.7, place=P_FAIXA)
for boxc in ((584, -84, 594, -80), (584, -58, 594, -54)):
    _cantero(*boxc, place=P_FAIXA)
for x, y in ((584, -53), (612, -53), (584, -86), (612, -86)):
    _lampiao_casa(x, y, P_FAIXA)

def _pl_casa(x, y):
    if x < 520:
        return P_OESTE
    if x < 915:
        return P_FAIXA
    return P_CASAS if y > -150 else P_EXT

# lampiões ao longo das ruas (dois lados, ~20 m)
_lamp_pts = []
for o, a, b, c, d in CASAS_RUAS:
    if o == 'h':
        y0, y1 = b, d
        for x in range(int(a) + 8, int(c) - 6, 20):
            _lamp_pts.append((x + 0.5, y0 + 1.1, _pl_casa(a, y0)))
            _lamp_pts.append((x + 10.5, y1 - 1.1, _pl_casa(a, y0)))
    else:
        x0, x1 = a, c
        y_lo, y_hi = b, d
        for y in range(int(y_lo) + 8, int(y_hi) - 6, 20):
            pl = _pl_casa(x0, y)
            _lamp_pts.append((x0 + 1.1, y + 0.5, pl))
            _lamp_pts.append((x1 - 1.1, y + 10.5, pl))
# também na rua norte dos bairros (já existente, y=-7..8)
for x in range(923, 1155, 20):
    _lamp_pts.append((x, -6.0, P_CASAS))
    _lamp_pts.append((x + 10, 6.5, P_CASAS))
for x in range(373, 500, 20):
    _lamp_pts.append((x, -6.0, P_OESTE))
    _lamp_pts.append((x + 10, 6.5, P_OESTE))
for x in range(585, 900, 20):
    _lamp_pts.append((x, -6.0, P_FAIXA))
    _lamp_pts.append((x + 10, 6.5, P_FAIXA))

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
_n_fx = {'peq': 0, 'med': 0, 'grd': 0}
for typ, *_, place in CASAS:
    _n[typ] += 1
    if place == P_EXT:
        _n_ext[typ] += 1
    if place == P_OESTE:
        _n_oe[typ] += 1
    if place == P_FAIXA:
        _n_fx[typ] += 1
print(
    'casas dos jogadores: total', len(CASAS),
    'pequenas', _n['peq'], 'médias', _n['med'], 'grandes', _n['grd'],
    '(expansão sul leste proposta:', _n_ext['peq'], _n_ext['med'], _n_ext['grd'],
    '; sul_h:', _n_oe['peq'], _n_oe['med'], _n_oe['grd'],
    '; extensão oeste proposta:', _n_fx['peq'], _n_fx['med'], _n_fx['grd'], ')'
)
