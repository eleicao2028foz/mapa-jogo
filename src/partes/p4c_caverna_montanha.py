# Interior da caverna na boca da montanha.
# Conceito aprovado em 21/11 e 22/11/2026; o TRAÇADO desenhado é Proposta (não aprovado).
# Formas dos bichos são só ilustrativas (quantidade e grupos pendentes).
# O pequeno salão do Lithobras fica no MEIO da descida; no FUNDO, a Grande Entrada Esculpida.

import math
from shapely.geometry import LineString, box

ROCK = '#5a554c'
ROCK2 = '#6a655c'
STONEC = '#cfc6b4'
STONEC2 = '#b7ae9a'
RELIEF = '#8a8174'
FLOOR0 = '#8a8174'
FLOOR2 = '#6b645c'
FLOOR3 = '#5c564e'
FLOOR4 = '#4e4942'
WALL_H = 7.0

def _ring_xy(geom):
    if geom.is_empty:
        return []
    return list(geom.exterior.coords)[:-1]

def _floor_poly(geom, z0, z1, color, place):
    for g in polys(geom):
        S(_ring_xy(g), z0, z1, color, 'montanha', place)

def _walls_along(geom, z0, z1, color, place, thick=1.6):
    shell = geom.buffer(thick, join_style=2).difference(geom.buffer(0.05))
    for g in polys(shell):
        S(_ring_xy(g), z0, z1, color, 'montanha', place)

def _steps(centerline, width, z_start, z_end, n, color, place):
    line = LineString(centerline)
    Ltot = line.length
    for i in range(n):
        a, b = i / n, (i + 1) / n
        seg = LineString([line.interpolate(a * Ltot), line.interpolate(b * Ltot)]).buffer(width / 2.0, cap_style=2, join_style=2)
        z0 = z_start + (z_end - z_start) * a
        z1 = z0 + 0.45
        _floor_poly(seg, z0, z1, color, place)

# --- boca e corredor até a bifurcação (piso na cota 0) ---
entrada = LineString(CAV_ENTRADA).buffer(5.5, cap_style=2, join_style=2)
fork = CAV_FORK.buffer(0.4)
_floor_poly(entrada.union(fork), 0, 0.45, FLOOR0, 'interior_entrada_montanha')
_walls_along(entrada.union(fork), 0.45, 0.45 + WALL_H, ROCK, 'interior_entrada_montanha', thick=1.8)

# --- caminho que sobe (conteúdo ainda não definido); piso acompanha o relevo ---
sobe = LineString(CAV_SOBE).buffer(4.0, cap_style=2, join_style=2)
z_sobe_fim = max(4.0, (serra_h(*CAV_SOBE[-1]) if 'serra_h' in dir() else 24.0) - 4.0)
_steps(CAV_SOBE, 8.0, 0.2, z_sobe_fim, 10, '#9a8f7e', 'caminho_sobe_montanha')
_walls_along(sobe, 0.2, z_sobe_fim + 5.0, ROCK2, 'caminho_sobe_montanha', thick=1.6)
ex, ey = CAV_SOBE[-1]
S(circ(ex - 1.2, ey + 1.4, 3.2, 8), z_sobe_fim, z_sobe_fim + 5.5, '#6a655c', 'montanha', 'caminho_sobe_montanha')
S(circ(ex + 1.0, ey + 0.6, 2.4, 8), z_sobe_fim, z_sobe_fim + 4.2, '#7a756c', 'montanha', 'caminho_sobe_montanha')

# --- descida até o pequeno salão (meio do caminho) ---
_steps(CAV_DESCE, 8.0, 0.0, -6.0, 12, FLOOR2, 'caminho_desce_montanha')
desce = LineString(CAV_DESCE).buffer(4.0, cap_style=2, join_style=2)
_walls_along(desce, -6.0, 4.0, ROCK, 'caminho_desce_montanha', thick=1.7)

def _lithos(x, y, z, place='caminho_desce_montanha'):
    S(circ(x, y, 1.6, 8), z, z + 1.2, '#8a8478', 'montanha', place)
    S(circ(x, y, 1.3, 8), z + 1.2, z + 2.3, '#9a958c', 'montanha', place)
    S(circ(x, y, 0.8, 8), z + 2.3, z + 2.9, '#7d786e', 'montanha', place)

def _superlithos(x, y, z, place='caminho_desce_montanha'):
    S(circ(x, y, 3.2, 8), z, z + 2.4, '#6f6a62', 'montanha', place)
    S(circ(x, y, 2.6, 8), z + 2.4, z + 4.4, '#8a8478', 'montanha', place)
    S(circ(x, y, 1.5, 8), z + 4.4, z + 5.6, '#9a958c', 'montanha', place)

# Ilustrativos no primeiro trecho (quantidade pendente)
_lithos(140, 459, -2.2)
_lithos(118, 453, -4.0)
_superlithos(108, 458, -5.0)

# --- pequeno salão do Lithobras (NO MEIO da descida, não no fundo) ---
sx0, sy0, sx1, sy1 = CAV_SALAO
salao = box(sx0, sy0, sx1, sy1)
_floor_poly(salao, -6.0, -5.55, FLOOR3, 'salao_pedra_montanha')
_walls_along(salao, -5.55, 3.5, ROCK, 'salao_pedra_montanha', thick=2.0)
S(circ(CAV_SALAO_CX, CAV_SALAO_CY, 4.4, 10), -5.55, -5.15, '#6a6358', 'montanha', 'salao_pedra_montanha')

# Lithobras do salão (ilustrativo): um pouco maior que o Superlithos. Também aparece nos corredores.
bx, by, bz = CAV_SALAO_CX, CAV_SALAO_CY, -5.15
S(circ(bx, by, 4.0, 10), bz, bz + 3.0, '#5e584e', 'montanha', 'lithobras')
S(circ(bx, by, 3.3, 10), bz + 3.0, bz + 5.6, '#7a7368', 'montanha', 'lithobras')
S(circ(bx, by + 0.2, 2.0, 8), bz + 5.6, bz + 7.2, '#8a8478', 'montanha', 'lithobras')
for dx, dy, up in ((-3.8, 2.2, 1.2), (3.8, 2.2, 1.2), (-3.6, -2.4, 0.4), (3.6, -2.4, 0.6)):
    x0, x1 = (bx, bx + dx) if dx > 0 else (bx + dx, bx)
    y0, y1 = (by, by + dy) if dy > 0 else (by + dy, by)
    S(rect(x0, y0, x1, y1), bz + 1.6 + up, bz + 2.5 + up, '#6f6a62', 'montanha', 'lithobras')
    S(circ(bx + dx, by + dy, 0.85, 6), bz + 1.4 + up, bz + 2.8 + up, '#8a8478', 'montanha', 'lithobras')
S(circ(bx + 3.8, by + 2.2, 0.7, 6), bz + 2.8 + 1.2, bz + 4.0 + 1.2, '#9a958c', 'montanha', 'lithobras')

# --- continuação LONGA da descida, depois do salão, até o fundo ---
_steps(CAV_DESCE_FUNDO, 9.0, -6.0, -16.0, 22, FLOOR3, 'caminho_desce_montanha')
desce2 = LineString(CAV_DESCE_FUNDO).buffer(4.5, cap_style=2, join_style=2)
_walls_along(desce2, -16.0, 2.0, ROCK, 'caminho_desce_montanha', thick=1.8)
# Mais Lithos e Superlithos ilustrativos ao longo da descida longa
_lithos(48, 449, -7.2)
_superlithos(18, 453, -8.8)
_lithos(-8, 452, -10.4)
_lithos(-36, 462, -12.0)
_superlithos(-62, 478, -13.6)
_lithos(-88, 476, -14.8)
_superlithos(-100, 484, -15.4)

# --- adro e Grande Entrada Esculpida (nome provisório) no FUNDO ---
Z_F = -16.0
ax0, ay0, ax1, ay1 = CAV_ADRO
_floor_poly(box(ax0, ay0, ax1, ay1), Z_F, Z_F + 0.5, FLOOR4, 'grande_entrada_esculpida')

# Fachada monumental entalhada na rocha, voltada para leste
fx = CAV_PORTAL_X
fy = CAV_PORTAL_Y
# corpo da fachada (dois lados do vão)
S(rect(fx - 3.2, fy - 16.5, fx + 1.2, fy - 5.0), Z_F, Z_F + 14.5, STONEC, 'montanha', 'grande_entrada_esculpida')
S(rect(fx - 3.2, fy + 5.0, fx + 1.2, fy + 16.5), Z_F, Z_F + 14.5, STONEC, 'montanha', 'grande_entrada_esculpida')
# lintel / arquitrave
S(rect(fx - 3.6, fy - 16.5, fx + 1.6, fy + 16.5), Z_F + 14.5, Z_F + 17.2, STONEC2, 'montanha', 'grande_entrada_esculpida')
# frontão baixo
S(rect(fx - 2.4, fy - 10.0, fx + 1.0, fy + 10.0), Z_F + 17.2, Z_F + 19.0, STONEC, 'montanha', 'grande_entrada_esculpida')
# vão da porta (escuro, alto e largo)
S(rect(fx - 0.6, fy - 5.0, fx + 0.8, fy + 5.0), Z_F, Z_F + 14.5, '#2a2723', 'montanha', 'grande_entrada_esculpida')

# Colunas à frente da fachada (duas de cada lado do vão)
def _coluna(cx, cy, z0, h, r=1.05):
    S(circ(cx, cy, r + 0.25, 10), z0, z0 + 0.7, STONEC2, 'montanha', 'grande_entrada_esculpida')
    S(circ(cx, cy, r, 10), z0 + 0.7, z0 + h - 0.8, STONEC, 'montanha', 'grande_entrada_esculpida')
    S(circ(cx, cy, r + 0.3, 10), z0 + h - 0.8, z0 + h, STONEC2, 'montanha', 'grande_entrada_esculpida')

for i, oy in enumerate((-14.0, -9.0, 9.0, 14.0)):
    _coluna(fx + 3.2, fy + oy, Z_F, 15.2)

# Relevos entalhados na rocha (faixas e painéis abstratos — sem cena definida)
for oy, zh, zw in ((-13.0, 4.0, 2.2), (-13.0, 8.5, 2.2), (11.0, 4.0, 2.2), (11.0, 8.5, 2.2)):
    S(rect(fx + 1.15, fy + oy, fx + 1.45, fy + oy + zw), Z_F + zh, Z_F + zh + 2.4, RELIEF, 'montanha', 'grande_entrada_esculpida')
# friso no lintel (sulcos horizontais)
for k, dz in enumerate((0.4, 1.2, 2.0)):
    S(rect(fx + 1.5, fy - 15.5, fx + 1.7, fy + 15.5), Z_F + 14.6 + dz, Z_F + 14.95 + dz, RELIEF, 'montanha', 'grande_entrada_esculpida')
# medalhões circulares simples nas ombreiras
S(circ(fx + 0.9, fy - 10.5, 1.1, 10), Z_F + 10.2, Z_F + 12.4, RELIEF, 'montanha', 'grande_entrada_esculpida')
S(circ(fx + 0.9, fy + 10.5, 1.1, 10), Z_F + 10.2, Z_F + 12.4, RELIEF, 'montanha', 'grande_entrada_esculpida')

# --- espaço interno grande (vazio: o que existe lá e para onde leva são pendentes) ---
cx0, cy0, cx1, cy1 = CAV_CAMARA
camara = box(cx0, cy0, cx1, cy1)
_floor_poly(camara, Z_F, Z_F + 0.5, FLOOR4, 'grande_entrada_esculpida')
_walls_along(camara, Z_F + 0.5, Z_F + 16.0, ROCK, 'grande_entrada_esculpida', thick=2.4)
# pilastras nas paredes (só estrutura, sem móveis nem NPCs)
for y in range(int(cy0) + 6, int(cy1) - 5, 8):
    S(rect(cx0 + 1.2, y - 0.7, cx0 + 2.4, y + 0.7), Z_F + 0.5, Z_F + 14.0, STONEC2, 'montanha', 'grande_entrada_esculpida')
    S(rect(cx1 - 2.4, y - 0.7, cx1 - 1.2, y + 0.7), Z_F + 0.5, Z_F + 14.0, STONEC2, 'montanha', 'grande_entrada_esculpida')
for x in range(int(cx0) + 10, int(cx1) - 8, 10):
    S(rect(x - 0.7, cy0 + 1.2, x + 0.7, cy0 + 2.4), Z_F + 0.5, Z_F + 14.0, STONEC2, 'montanha', 'grande_entrada_esculpida')
    S(rect(x - 0.7, cy1 - 2.4, x + 0.7, cy1 - 1.2), Z_F + 0.5, Z_F + 14.0, STONEC2, 'montanha', 'grande_entrada_esculpida')


WOOD = '#6b4a2b'
WOOD2 = '#8a6238'
RAIL = '#3f3c38'
ORE = '#8a6a3a'
IRON = '#5c5a56'

def _lithobras(x, y, z, place='lithobras', s=1.0):
    # um pouco maior que o Superlithos; s < 1 nos corredores estreitos (ainda maior que Superlithos em s=0.85)
    S(circ(x, y, 4.0 * s, 10), z, z + 3.0 * s, '#5e584e', 'montanha', place)
    S(circ(x, y, 3.3 * s, 10), z + 3.0 * s, z + 5.6 * s, '#7a7368', 'montanha', place)
    S(circ(x, y + 0.2 * s, 2.0 * s, 8), z + 5.6 * s, z + 7.2 * s, '#8a8478', 'montanha', place)
    for dx, dy, up in ((-3.8, 2.2, 1.2), (3.8, 2.2, 1.2), (-3.6, -2.4, 0.4), (3.6, -2.4, 0.6)):
        x0, x1 = (x, x + dx * s) if dx > 0 else (x + dx * s, x)
        y0, y1 = (y, y + dy * s) if dy > 0 else (y + dy * s, y)
        S(rect(x0, y0, x1, y1), z + (1.6 + up) * s, z + (2.5 + up) * s, '#6f6a62', 'montanha', place)
        S(circ(x + dx * s, y + dy * s, 0.85 * s, 6), z + (1.4 + up) * s, z + (2.8 + up) * s, '#8a8478', 'montanha', place)

def _heading(line, d):
    Ltot = line.length
    p1 = line.interpolate(max(0, min(Ltot, d)))
    p2 = line.interpolate(max(0, min(Ltot, d + 0.4)))
    dx, dy = p2.x - p1.x, p2.y - p1.y
    if dx == 0 and dy == 0:
        p0 = line.interpolate(max(0, d - 0.4))
        dx, dy = p1.x - p0.x, p1.y - p0.y
    return math.atan2(dy, dx), p1

def _box_at(x, y, ang, length, width, z0, z1, color, place):
    ca, sa = math.cos(ang), math.sin(ang)
    # rectangle centered at (x,y), length along heading, width perpendicular
    hx, hy = ca * length / 2, sa * length / 2
    wx, wy = -sa * width / 2, ca * width / 2
    pts = [
        (x - hx - wx, y - hy - wy),
        (x + hx - wx, y + hy - wy),
        (x + hx + wx, y + hy + wy),
        (x - hx + wx, y - hy + wy),
    ]
    S(pts, z0, z1, color, 'montanha', place)

def _trilhos(centerline, z0, z1, place, gauge=1.15, step=1.8):
    line = LineString(centerline)
    Ltot = line.length
    n = max(2, int(Ltot / step))
    for i in range(n + 1):
        d = i * Ltot / n
        ang, p = _heading(line, d)
        z = z0 + (z1 - z0) * (d / Ltot) + 0.08
        _box_at(p.x, p.y, ang + math.pi / 2, 1.7, 0.28, z, z + 0.12, WOOD, place)
    nseg = max(4, int(Ltot / 3))
    for i in range(nseg):
        a, b = i / nseg, (i + 1) / nseg
        d0, d1 = a * Ltot, b * Ltot
        mid = (d0 + d1) / 2
        ang, p = _heading(line, mid)
        z = z0 + (z1 - z0) * (mid / Ltot) + 0.18
        length = (d1 - d0) + 0.15
        for side in (-gauge / 2, gauge / 2):
            ox, oy = -math.sin(ang) * side, math.cos(ang) * side
            _box_at(p.x + ox, p.y + oy, ang, length, 0.16, z, z + 0.14, RAIL, place)

def _carrinho(x, y, z, ang, place, tombado=False, com_minerio=True):
    if tombado:
        # deitado de lado
        _box_at(x, y, ang, 2.4, 1.5, z, z + 1.15, WOOD2, place)
        _box_at(x, y, ang, 2.0, 1.1, z + 1.15, z + 1.45, WOOD, place)
        if com_minerio:
            S(circ(x + 0.2, y + 0.15, 0.55, 6), z + 1.2, z + 1.85, ORE, 'montanha', place)
            S(circ(x - 0.25, y - 0.1, 0.4, 6), z + 1.15, z + 1.65, '#7a5a2e', 'montanha', place)
    else:
        _box_at(x, y, ang, 2.2, 1.3, z, z + 0.35, WOOD, place)
        _box_at(x, y, ang, 2.0, 1.15, z + 0.35, z + 1.15, WOOD2, place)
        # rodas
        for s1, s2 in ((-0.7, -0.7), (-0.7, 0.7), (0.7, -0.7), (0.7, 0.7)):
            ox = math.cos(ang) * s1 - math.sin(ang) * s2 * 0.55
            oy = math.sin(ang) * s1 + math.cos(ang) * s2 * 0.55
            S(circ(x + ox, y + oy, 0.28, 6), z, z + 0.5, IRON, 'montanha', place)
        if com_minerio:
            S(circ(x, y, 0.55, 6), z + 1.05, z + 1.7, ORE, 'montanha', place)
            S(circ(x + 0.25, y - 0.1, 0.35, 6), z + 1.1, z + 1.5, '#7a5a2e', 'montanha', place)

def _escora(x, y, z, ang, place, h=5.4):
    # dois postes + travessa (proposta)
    for side in (-1.7, 1.7):
        ox, oy = -math.sin(ang) * side, math.cos(ang) * side
        S(circ(x + ox, y + oy, 0.22, 6), z, z + h, WOOD, 'montanha', place)
    _box_at(x, y, ang + math.pi / 2, 3.6, 0.28, z + h - 0.15, z + h + 0.2, WOOD2, place)

def _picareta(x, y, z, place):
    # cabo e cabeça caídos no chão (proposta)
    S(rect(x - 0.08, y - 0.9, x + 0.08, y + 0.9), z, z + 0.12, WOOD, 'montanha', place)
    S(rect(x - 0.45, y + 0.7, x + 0.45, y + 1.05), z, z + 0.22, IRON, 'montanha', place)

# --- trilhos da boca até o salão (aprovado; traçado Proposta) ---
_trilhos(CAV_TRILHO, 0.45, -5.55, 'trilhos_mina')
# carrinhos abandonados
_carrinho(178, 479.2, 0.55, 0.0, 'trilhos_mina', tombado=False, com_minerio=True)
_carrinho(162, 476.4, 0.55, 2.4, 'trilhos_mina', tombado=True, com_minerio=True)
_carrinho(141, 463.5, -2.0, -0.6, 'trilhos_mina', tombado=False, com_minerio=True)
_carrinho(118, 454.8, -3.9, 0.15, 'trilhos_mina', tombado=True, com_minerio=False)
_carrinho(100, 457.2, -5.4, 0.05, 'trilhos_mina', tombado=True, com_minerio=True)
# escoras de madeira (proposta) ao longo do caminho
_line_t = LineString(CAV_TRILHO)
for frac in (0.12, 0.28, 0.44, 0.60, 0.76, 0.90):
    d = frac * _line_t.length
    ang, pt = _heading(_line_t, d)
    z = 0.45 + (-5.55 - 0.45) * frac
    _escora(pt.x, pt.y, z + 0.2, ang, 'trilhos_mina')
# picareta caída perto da entrada do salão (proposta)
_picareta(94.5, 453.6, -5.45, 'trilhos_mina')

# --- corredores de escavação (2 ou 3; traçado Proposta). No fim do mais profundo: monólito + porta inquebrável. Não inventar o que há atrás da porta. ---
Z_C = -6.0
for path, tag in ((CAV_CORR_N, 'N'), (CAV_CORR_S, 'S'), (CAV_CORR_NW, 'NW')):
    corr = LineString(path).buffer(3.1, cap_style=2, join_style=2)
    _floor_poly(corr, Z_C, Z_C + 0.45, FLOOR3, 'corredores_mina_lithobras')
    _walls_along(corr, Z_C + 0.45, 2.8, ROCK, 'corredores_mina_lithobras', thick=1.5)
    _trilhos(path, Z_C + 0.45, Z_C + 0.45, 'corredores_mina_lithobras')
    # um carrinho parado em cada corredor
    mid = LineString(path).interpolate(LineString(path).length * 0.55)
    ang, _ = _heading(LineString(path), LineString(path).length * 0.55)
    _carrinho(mid.x, mid.y, Z_C + 0.55, ang, 'corredores_mina_lithobras', tombado=(tag != 'N'), com_minerio=True)

# Cerca de 20 monstros nos corredores (Proposta ilustrativa): 8 Lithobras e 12 Superlithos.
# Não colocar esses bichos na descida principal até a entrada esculpida.
_lb_pts = [
    # norte (3)
    (88, 474), (91, 490), (85, 504),
    # sul (2)
    (83, 442), (68, 432),
    # noroeste (3)
    (70, 466), (52, 484), (39, 496),
]
_sl_pts = [
    # norte (4)
    (90, 468), (93, 481), (88, 497), (84, 508),
    # sul (4)
    (86, 446), (76, 437), (64, 431), (60, 428.5),
    # noroeste (4)
    (64, 472), (56, 476), (46, 490), (34, 498),
]
for (x, y) in _lb_pts:
    _lithobras(x, y, Z_C + 0.5, place='corredores_mina_lithobras', s=0.78)
for (x, y) in _sl_pts:
    _superlithos(x, y, Z_C + 0.5, place='corredores_mina_lithobras')


# --- fim do corredor mais profundo (proposta): monólito + porta inquebrável de metal ---
# Aprovado: monólito de pedra esculpida com fenda no centro; porta inquebrável de metal; clique no monólito dá a Clava Rópalon (uma vez por personagem).
# Não há baú nesta quest. A porta fica fechada por enquanto e não tem nada atrás; não abre (ideia futura, não pendência).
# O chão visível no corte da serra é o plano 0 (extrusão negativa some no mapa); por isso o fim da quest fica em z=0.
from shapely.geometry import box as _box
Z_FIM = 0.0
fx0, fy0, fx1, fy1 = CAV_FIM_QUEST
fim = _box(fx0, fy0, fx1, fy1)
_floor_poly(fim, Z_FIM, Z_FIM + 0.45, FLOOR3, 'monolito_montanha')
_walls_along(fim, Z_FIM + 0.45, 5.5, ROCK, 'porta_inquebravel_montanha', thick=1.8)

# Porta inquebrável de metal (fachada no fundo, voltada para quem chega pelo corredor)
px, py, pz = CAV_PORTA_X, CAV_PORTA_Y, Z_FIM + 0.45
METAL = '#3a3d42'
METAL2 = '#2a2c30'
METAL3 = '#5c6168'
# folha e marco
S(rect(px - 0.6, py - 4.2, px + 0.7, py + 4.2), pz, pz + 5.2, METAL, 'montanha', 'porta_inquebravel_montanha')
S(rect(px - 0.75, py - 4.4, px + 0.85, py - 3.9), pz, pz + 5.3, METAL3, 'montanha', 'porta_inquebravel_montanha')
S(rect(px - 0.75, py + 3.9, px + 0.85, py + 4.4), pz, pz + 5.3, METAL3, 'montanha', 'porta_inquebravel_montanha')
S(rect(px - 0.75, py - 4.4, px + 0.85, py + 4.4), pz + 5.05, pz + 5.45, METAL2, 'montanha', 'porta_inquebravel_montanha')
# reforços e rebites (só aparência; a porta não abre)
for oy in (-2.6, 0.0, 2.6):
    S(rect(px + 0.55, py + oy - 0.12, px + 0.78, py + oy + 0.12), pz + 0.6, pz + 4.7, METAL2, 'montanha', 'porta_inquebravel_montanha')
for oy, oz in ((-3.2, 1.2), (-3.2, 3.8), (3.2, 1.2), (3.2, 3.8), (0.0, 2.5)):
    S(circ(px + 0.72, py + oy, 0.16, 6), pz + oz, pz + oz + 0.22, METAL3, 'montanha', 'porta_inquebravel_montanha')

# Monólito de pedra esculpida, alto, com fenda vertical no centro (não é baú)
mx, my, mz = CAV_MONOLITO_X, CAV_MONOLITO_Y, Z_FIM + 0.45
STONE_M = '#8a8174'
STONE_M2 = '#6f6a62'
STONE_M3 = '#9a9184'
# base
S(rect(mx - 1.15, my - 0.95, mx + 1.15, my + 0.95), mz, mz + 0.45, STONE_M2, 'montanha', 'monolito_montanha')
# corpo alto esculpido (ligeiramente escalonado)
S(rect(mx - 0.85, my - 0.62, mx + 0.85, my + 0.62), mz + 0.45, mz + 4.15, STONE_M, 'montanha', 'monolito_montanha')
S(rect(mx - 0.95, my - 0.70, mx + 0.95, my + 0.70), mz + 4.15, mz + 4.45, STONE_M3, 'montanha', 'monolito_montanha')
# faixas entalhadas (aparência esculpida, sem cena definida)
for zh in (1.15, 2.35, 3.45):
    S(rect(mx - 0.88, my - 0.64, mx - 0.78, my + 0.64), mz + zh, mz + zh + 0.18, STONE_M2, 'montanha', 'monolito_montanha')
# fenda vertical no centro (escura, no meio da face voltada para quem chega — sudeste)
S(rect(mx + 0.72, my - 0.10, mx + 0.88, my + 0.10), mz + 0.95, mz + 3.85, '#1a1816', 'montanha', 'monolito_montanha')
