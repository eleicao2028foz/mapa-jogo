# Subida da montanha (conteúdo aprovado 23/11/2026).
# Traçado exato e quantidades de monstros: PROPOSTA (ilustrativo).
# Trilha de superfície a partir da saída da bifurcação; não é túnel.

# 16/12/2026: as trilhas, pedras, árvores e monstros da subida ficam EM CIMA do terraço (topo do degrau),
# e não no meio do volume (antes usava serra_h, que fica abaixo do topo do terraço e escondia a trilha).
_GELO_P = prep(SUBIDA_GELO_CUT)
def _sz(x, y):
    if _GELO_P.contains(Point(x, y)):
        return Z_GELO + 6.12
    lv = serra_level(x, y)
    return float((lv + 1) * STEP) if lv >= 0 else 0.0

def _strip(pts, width, color, place, dz=0.32):
    # pedaços de ~3 m; cada pedaço desce até o degrau mais baixo das suas pontas (fica como um degrau de escada)
    for i in range(len(pts) - 1):
        ax, ay = pts[i]; bx, by = pts[i + 1]
        steps = max(2, int(math.hypot(bx - ax, by - ay) / 3.0) + 1)
        for k in range(steps):
            t0 = k / steps; t1 = (k + 1) / steps
            x0, y0 = ax + (bx - ax) * t0, ay + (by - ay) * t0
            x1, y1 = ax + (bx - ax) * t1, ay + (by - ay) * t1
            z = _sz((x0 + x1) / 2.0, (y0 + y1) / 2.0)
            zb = min(z, _sz(x0, y0), _sz(x1, y1))
            poly = LineString([(x0, y0), (x1, y1)]).buffer(width / 2.0, cap_style=2, join_style=2)
            _floor_poly(poly, zb - 0.12, z + dz, color, place)

def _marco(x, y, cor, place, h=4.2):
    # poste de sinalização da trilha (16/12/2026, proposta visual): poste escuro + bandeira colorida
    z = _sz(x, y)
    S(circ(x, y, 0.35, 6), z, z + h, '#3a2e22', 'montanha', place)
    S(rect(x + 0.3, y - 0.12, x + 2.1, y + 0.12), z + h - 1.3, z + h - 0.2, cor, 'montanha', place)

def _rock(x, y, place, r=1.6, h=1.3, col='#6a655c'):
    z = _sz(x, y)
    S(circ(x, y, r, 7), z, z + h, col, 'montanha', place)
    S(circ(x + r * 0.35, y - r * 0.2, r * 0.55, 6), z, z + h * 0.7, '#7a756c', 'montanha', place)

def _grass(x, y, place, r=1.1, col='#4d6e32'):
    z = _sz(x, y)
    S(circ(x, y, r, 6), z, z + 0.28, col, 'montanha', place)

def _planta(x, y, place, col='#3d6a30'):
    z = _sz(x, y)
    S(circ(x, y, 0.45, 6), z, z + 1.1, '#4a3a22', 'montanha', place)
    S(circ(x, y, 1.15, 7), z + 0.8, z + 2.0, col, 'montanha', place)
    S(circ(x + 0.5, y + 0.3, 0.7, 6), z + 1.5, z + 2.5, '#4a7a38', 'montanha', place)

def _hera(x, y, place='caminho_sobe_montanha'):
    z = _sz(x, y)
    S(circ(x, y, 0.85, 7), z, z + 1.4, '#2f5a28', 'montanha', place)
    S(circ(x, y, 1.35, 8), z + 1.1, z + 2.1, '#3d7a34', 'montanha', place)
    S(circ(x + 0.9, y - 0.3, 0.55, 6), z + 0.3, z + 1.5, '#356a2e', 'montanha', place)
    S(circ(x - 0.7, y + 0.5, 0.5, 6), z + 0.4, z + 1.6, '#2a5824', 'montanha', place)

def _karkinos(x, y, place='caminho_sobe_montanha'):
    z = _sz(x, y)
    S(circ(x, y, 1.35, 8), z, z + 0.75, '#c4472f', 'montanha', place)
    S(circ(x - 1.25, y + 0.15, 0.5, 6), z, z + 0.5, '#b03d28', 'montanha', place)
    S(circ(x + 1.25, y + 0.15, 0.5, 6), z, z + 0.5, '#b03d28', 'montanha', place)
    S(circ(x, y, 0.7, 6), z + 0.75, z + 1.15, '#d0563a', 'montanha', place)

def _arachnidion(x, y, place='caminho_sobe_montanha'):
    z = _sz(x, y)
    S(circ(x, y, 0.75, 8), z, z + 0.55, '#5a3060', 'montanha', place)
    S(circ(x, y, 0.38, 6), z + 0.55, z + 0.9, '#7b3fa0', 'montanha', place)
    for dx, dy in ((-0.9, 0.4), (0.9, 0.4), (-0.9, -0.35), (0.9, -0.35)):
        S(circ(x + dx, y + dy, 0.18, 5), z, z + 0.22, '#4a2850', 'montanha', place)

def _arachnos(x, y, place='mon_Arachnos'):
    z = _sz(x, y)
    S(circ(x, y, 1.4, 8), z, z + 0.95, '#3a1a40', 'montanha', place)
    S(circ(x, y, 0.75, 7), z + 0.95, z + 1.55, '#5a2060', 'montanha', place)
    S(circ(x, y, 0.32, 6), z + 1.55, z + 1.9, '#2a1028', 'montanha', place)
    for dx, dy in ((-1.5, 0.5), (1.5, 0.5), (-1.5, -0.45), (1.5, -0.45), (0, 1.4), (0, -1.35)):
        S(circ(x + dx, y + dy, 0.22, 5), z, z + 0.28, '#2a1028', 'montanha', place)

def _glaux(x, y, place='caminho_vertente_mar'):
    # Coruja Glaux (ilustrativo). Corpo cinzento, ataca de longe.
    z = _sz(x, y)
    S(circ(x, y, 0.95, 8), z, z + 1.35, '#8a8680', 'montanha', place)
    S(circ(x, y, 0.62, 7), z + 1.25, z + 1.85, '#9a9690', 'montanha', place)
    S(circ(x - 0.22, y + 0.12, 0.16, 6), z + 1.72, z + 1.92, '#e8c84a', 'montanha', place)
    S(circ(x + 0.22, y + 0.12, 0.16, 6), z + 1.72, z + 1.92, '#e8c84a', 'montanha', place)
    S(circ(x - 0.38, y + 0.08, 0.18, 5), z + 1.82, z + 2.15, '#7a7670', 'montanha', place)
    S(circ(x + 0.38, y + 0.08, 0.18, 5), z + 1.82, z + 2.15, '#7a7670', 'montanha', place)
    S(circ(x, y + 0.35, 0.22, 5), z + 1.55, z + 1.72, '#6a4a2a', 'montanha', place)


def _megaglaux(x, y, z, place='salao_megaglaux'):
    # Coruja grande, evolução do Glaux (ilustrativo; maior que o Glaux).
    S(circ(x, y, 2.35, 9), z, z + 3.4, '#6e6a64', 'montanha', place)
    S(circ(x, y, 1.55, 8), z + 3.1, z + 4.7, '#8a8680', 'montanha', place)
    S(circ(x, y, 1.15, 8), z + 4.4, z + 5.5, '#9a9690', 'montanha', place)
    S(circ(x - 0.48, y + 0.28, 0.32, 6), z + 5.2, z + 5.55, '#e8c84a', 'montanha', place)
    S(circ(x + 0.48, y + 0.28, 0.32, 6), z + 5.2, z + 5.55, '#e8c84a', 'montanha', place)
    S(circ(x - 0.85, y + 0.15, 0.42, 6), z + 5.35, z + 6.15, '#5a564f', 'montanha', place)
    S(circ(x + 0.85, y + 0.15, 0.42, 6), z + 5.35, z + 6.15, '#5a564f', 'montanha', place)
    S(circ(x, y + 0.7, 0.45, 6), z + 4.7, z + 5.15, '#6a4a2a', 'montanha', place)
    S(circ(x - 2.6, y - 0.2, 1.4, 7), z + 1.6, z + 3.2, '#7a7670', 'montanha', place)
    S(circ(x + 2.6, y - 0.2, 1.4, 7), z + 1.6, z + 3.2, '#7a7670', 'montanha', place)


def _tree_fixo(x, y, kind='pinheiro', place='vertentes_subida_montanha'):
    z = _sz(x, y)
    if kind == 'pinheiro':
        S(circ(x, y, 0.5, 5), z, z + 3.0, '#5f4732', 'arvores', place)
        for i, rr in enumerate((3.8, 2.9, 1.8)):
            S(circ(x, y, rr, 7), z + 3.0 + i * 2.5, z + 5.5 + i * 2.5, '#2f5130', 'arvores', place)
    else:
        S(circ(x, y, 0.55, 5), z, z + 2.2, '#6d553a', 'arvores', place)
        S(circ(x, y, 2.4, 8), z + 2.2, z + 6.5, '#335f37', 'arvores', place)


# Trilha principal a partir da saída da caverna (o começo já está no corte da bifurcação).
_trilha_superficie = [p for p in SUBIDA_TRILHA if not (p[0] > 128 and p[1] < 516)]
if SUBIDA_TRILHA[2] not in _trilha_superficie:
    _trilha_superficie = SUBIDA_TRILHA[2:]
_strip(_trilha_superficie, 4.4, '#f2dc9a', 'caminho_sobe_montanha', dz=0.42)
# borda escura (para a trilha se destacar dos terraços)
_strip(_trilha_superficie, 7.4, '#4a3a26', 'caminho_sobe_montanha', dz=0.22)
for _i in range(0, len(_trilha_superficie), 2):
    _px, _py = _trilha_superficie[_i]
    _marco(_px + 4.6, _py + 1.0, '#f2c23a', 'caminho_sobe_montanha')

# Pedras ao longo da trilha (proposta / ilustrativo)
for x, y in [(118, 520), (90, 531), (50, 545), (20, 548), (-8, 546),
             (-70, 543), (-115, 540), (-155, 536), (-190, 528),
             (-218, 508), (-232, 478), (-244, 430), (-252, 390)]:
    _rock(x, y, 'caminho_sobe_montanha', r=1.4 + (abs(x) % 7) * 0.08, h=1.1 + (abs(y) % 5) * 0.12)

# Árvores ao longo da trilha (proposta; fora do leito)
for x, y, k in [
    (112, 534, 'pinheiro'), (86, 522, 'cipreste'), (58, 548, 'pinheiro'),
    (28, 530, 'cipreste'), (-8, 530, 'pinheiro'), (-40, 550, 'pinheiro'),
    (-80, 548, 'cipreste'), (-120, 524, 'pinheiro'), (-150, 546, 'pinheiro'),
    (-190, 542, 'cipreste'), (-210, 508, 'pinheiro'), (-240, 445, 'pinheiro'),
    (-262, 360, 'pinheiro'), (-244, 355, 'cipreste'),
]:
    _tree_fixo(x, y, k, 'caminho_sobe_montanha')

# Hera Viva espalhada pelo caminho (proposta / ilustrativo)
for x, y in [(110, 522), (80, 532), (45, 538), (8, 540),
             (-40, 536), (-85, 534), (-125, 532),
             (-170, 528), (-215, 492), (-242, 448)]:
    _hera(x, y)

# Início da subida: alguns Karkinos e Arachnídions (proposta / ilustrativo)
for x, y in [(122, 512), (108, 526), (84, 532)]:
    _karkinos(x, y)
for x, y in [(116, 520), (96, 522), (78, 540)]:
    _arachnidion(x, y)

# Vertentes que continuam sem saída (proposta / ilustrativo)
for v in SUBIDA_VERTENTES:
    _strip(v, 3.4, '#e9a25a', 'vertentes_subida_montanha', dz=0.4)
    _strip(v, 6.2, '#5a3a20', 'vertentes_subida_montanha', dz=0.2)
    _marco(v[-1][0] + 2.5, v[-1][1], '#d0402a', 'vertentes_subida_montanha')

# Árvores e Arachnos no fim das 6 vertentes, perto das árvores (proposta)
# (árvores, arachnos) por vertente
_vert_detalhe = [
    ([(96, 566), (90, 560), (102, 560)], [(94, 562), (88, 566)]),
    ([(-4, 564), (-10, 560), (0, 558)], [(-6, 562)]),
    ([(-120, 566), (-126, 562), (-114, 560)], [(-118, 564), (-124, 566)]),
    ([(-274, 514), (-280, 508), (-270, 506)], [(-276, 510), (-268, 514)]),
    ([(-294, 396), (-300, 390), (-288, 388)], [(-296, 392), (-290, 398)]),
]
for trees, spiders in _vert_detalhe:
    for i, (x, y) in enumerate(trees):
        _tree_fixo(x, y, 'pinheiro' if i % 2 == 0 else 'cipreste', 'vertentes_subida_montanha')
    for x, y in spiders:
        _arachnos(x, y)

# Caminho da vertente ao mar (aprovado 23/11/2026): contorna a montanha pela beirada alta,
# lado do mar, com o mar bem abaixo. Traçado e quantidades de Glaux: PROPOSTA.
# No fim: entrada de caverna mediana à beira-mar (aprovado). Interior: em aberto (não inventar).
_strip(SUBIDA_CAMINHO_MAR, 3.6, '#9fd3ec', 'caminho_vertente_mar', dz=0.4)
_strip(SUBIDA_CAMINHO_MAR, 6.6, '#24465a', 'caminho_vertente_mar', dz=0.2)
for _px, _py in SUBIDA_CAMINHO_MAR[::2]:
    _marco(_px, _py - 4.4, '#3a8fd0', 'caminho_vertente_mar')
for x, y in [(-200, 550), (-248, 562), (-310, 564), (-380, 562),
             (-450, 558), (-510, 554), (-532, 556)]:
    _rock(x, y, 'caminho_vertente_mar', r=1.3 + (abs(x) % 5) * 0.08, h=1.15 + (abs(y) % 4) * 0.1)
# Glaux espalhadas pelo caminho (proposta / ilustrativo)
for x, y in [(-210, 552), (-260, 556), (-305, 557), (-355, 555),
             (-410, 553), (-470, 550), (-515, 548), (-536, 554)]:
    _glaux(x, y)

# Entrada de caverna mediana, à beira-mar, voltada para o norte (o mar).
# Mediana: menor que a Grande Entrada Esculpida, mas uma boca clara (vão ~8 m × ~8 m).
# A fachada avança um pouco para o mar, para não ficar engolida no terraço.
# A boca dá para o salão dos 3 Megaglaux (aprovado). O restante do interior está em aberto.
_ex, _ey = SUBIDA_ENTRADA_MAR
_ze = 8.2
_floor_poly(SUBIDA_ENTRADA_MAR_CUT, 6.0, _ze, '#6a645a', 'entrada_caverna_mar')
_floor_poly(LineString(SUBIDA_ENTRADA_MAR_RECESSO).buffer(2.8, cap_style=2, join_style=2),
            _ze, _ze + 0.22, '#2a2622', 'entrada_caverna_mar')
# plataforma / patamar na frente da boca, à beira-mar
S(rect(_ex - 6.5, _ey + 0.4, _ex + 6.5, _ey + 5.2), _ze - 0.15, _ze + 0.35, '#7a756c', 'montanha', 'entrada_caverna_mar')
S(rect(_ex - 5.8, _ey + 0.6, _ex + 5.8, _ey + 4.6), _ze + 0.3, _ze + 0.48, '#8a8478', 'montanha', 'entrada_caverna_mar')
# ombros de pedra que avançam para o norte (vista do mar)
S(rect(_ex - 6.2, _ey - 2.2, _ex - 2.6, _ey + 3.8), _ze, _ze + 8.6, '#7a756c', 'montanha', 'entrada_caverna_mar')
S(rect(_ex + 2.6, _ey - 2.2, _ex + 6.2, _ey + 3.8), _ze, _ze + 8.6, '#7a756c', 'montanha', 'entrada_caverna_mar')
S(rect(_ex - 6.6, _ey - 2.5, _ex - 2.3, _ey + 4.1), _ze + 7.8, _ze + 9.4, '#8a8478', 'montanha', 'entrada_caverna_mar')
S(rect(_ex + 2.3, _ey - 2.5, _ex + 6.6, _ey + 4.1), _ze + 7.8, _ze + 9.4, '#8a8478', 'montanha', 'entrada_caverna_mar')
# lintel / arco
S(rect(_ex - 6.7, _ey - 2.4, _ex + 6.7, _ey + 4.0), _ze + 8.6, _ze + 10.3, '#8a8478', 'montanha', 'entrada_caverna_mar')
S(rect(_ex - 4.6, _ey - 1.8, _ex + 4.6, _ey + 3.4), _ze + 9.9, _ze + 11.0, '#9a958c', 'montanha', 'entrada_caverna_mar')
# vão da boca (abre para o corredor do salão)
S(rect(_ex - 2.6, _ey - 0.4, _ex + 2.6, _ey + 3.2), _ze + 0.45, _ze + 8.7, '#141210', 'montanha', 'entrada_caverna_mar')
# corredor até o salão (piso; não inventa mais salas)
_floor_poly(LineString(SUBIDA_CORR_SALAO_MAR).buffer(3.2, cap_style=2, join_style=2),
            _ze, _ze + 0.28, '#5c564e', 'salao_megaglaux')
_walls_along(LineString(SUBIDA_CORR_SALAO_MAR).buffer(3.2, cap_style=2, join_style=2),
             _ze + 0.28, _ze + 8.0, '#5a554c', 'salao_megaglaux', thick=1.6)
# rochas de apoio à beira-mar
def _rock_e(x, y, r, h):
    S(circ(x, y, r, 7), _ze, _ze + h, '#6a655c', 'montanha', 'entrada_caverna_mar')
    S(circ(x + r * 0.3, y - r * 0.2, r * 0.55, 6), _ze, _ze + h * 0.7, '#7a756c', 'montanha', 'entrada_caverna_mar')
for x, y, r, h in [(_ex - 7.6, _ey + 4.4, 2.1, 2.4), (_ex + 7.6, _ey + 4.2, 2.0, 2.2),
                   (_ex - 7.2, _ey + 1.2, 1.7, 1.9), (_ex + 7.3, _ey + 1.0, 1.65, 1.8)]:
    _rock_e(x, y, r, h)

# Salão no interior da caverna à beira-mar (aprovado 23/11/2026): 3 Megaglaux.
# Traçado do salão: PROPOSTA. Depois do salão: estátua de coruja no fundo, na parede do fundo (local confirmado).
_sx0, _sy0, _sx1, _sy1 = SUBIDA_SALAO_MAR
_salao = box(_sx0, _sy0, _sx1, _sy1)
_floor_poly(_salao, _ze, _ze + 0.35, '#5c564e', 'salao_megaglaux')
_floor_poly(_salao, _ze + 0.32, _ze + 0.48, '#6a6358', 'salao_megaglaux')
# paredes com vão ao norte, para o corredor da boca entrar no salão
_th, _z0, _z1 = 2.0, _ze + 0.35, _ze + 8.0
S(rect(_sx0, _sy0, _sx0 + _th, _sy1), _z0, _z1, '#5a554c', 'montanha', 'salao_megaglaux')
S(rect(_sx1 - _th, _sy0, _sx1, _sy1), _z0, _z1, '#5a554c', 'montanha', 'salao_megaglaux')
# parede sul do salão com vão para o nicho da estátua (fundo da caverna)
S(rect(_sx0, _sy0, -557.5, _sy0 + _th), _z0, _z1, '#5a554c', 'montanha', 'salao_megaglaux')
S(rect(-550.5, _sy0, _sx1, _sy0 + _th), _z0, _z1, '#5a554c', 'montanha', 'salao_megaglaux')
S(rect(_sx0, _sy1 - _th, -553.2, _sy1), _z0, _z1, '#5a554c', 'montanha', 'salao_megaglaux')
S(rect(-546.8, _sy1 - _th, _sx1, _sy1), _z0, _z1, '#5a554c', 'montanha', 'salao_megaglaux')
# Corte visível no mapa (como as outras cavernas): sem laje de teto fechando o salão.
# 3 Megaglaux (quantidade aprovada; posições no salão: proposta / ilustrativo)
for x, y in [(-556.0, 506.0), (-550.0, 498.0), (-544.0, 506.0)]:
    _megaglaux(x, y, _ze + 0.48)

# Nicho da estátua de coruja (aprovado 23/11/2026): no fundo da caverna, depois do salão,
# na parede do fundo (local confirmado). O nicho no mapa é ilustrativo. Não inventar mais salas.
_ax0, _ay0, _ax1, _ay1 = SUBIDA_ESTATUA_ALC
_nicho = box(_ax0, _ay0, _ax1, _ay1)
_floor_poly(_nicho, _ze, _ze + 0.35, '#5c564e', 'estatua_coruja_mar')
_floor_poly(_nicho, _ze + 0.32, _ze + 0.48, '#6a6358', 'estatua_coruja_mar')
# paredes do nicho (norte é a parede sul do salão, com o vão)
S(rect(_ax0, _ay0, _ax0 + 2.0, _ay1), _ze + 0.35, _ze + 8.0, '#5a554c', 'montanha', 'estatua_coruja_mar')
S(rect(_ax1 - 2.0, _ay0, _ax1, _ay1), _ze + 0.35, _ze + 8.0, '#5a554c', 'montanha', 'estatua_coruja_mar')
S(rect(_ax0, _ay0, _ax1, _ay0 + 2.0), _ze + 0.35, _ze + 8.0, '#5a554c', 'montanha', 'estatua_coruja_mar')
# pedestal e estátua de coruja (pedra; ilustrativo)
_sx, _sy = SUBIDA_ESTATUA_CORUJA
_zs = _ze + 0.48
S(rect(_sx - 1.15, _sy - 1.15, _sx + 1.15, _sy + 1.15), _zs, _zs + 0.85, '#7a756c', 'montanha', 'estatua_coruja_mar')
S(rect(_sx - 0.95, _sy - 0.95, _sx + 0.95, _sy + 0.95), _zs + 0.85, _zs + 1.15, '#8a8478', 'montanha', 'estatua_coruja_mar')
# corpo / cabeça / olhos (estátua de pedra, não um monstro)
S(circ(_sx, _sy, 0.85, 8), _zs + 1.15, _zs + 2.55, '#9a958c', 'montanha', 'estatua_coruja_mar')
S(circ(_sx, _sy, 0.62, 8), _zs + 2.45, _zs + 3.25, '#aea99f', 'montanha', 'estatua_coruja_mar')
S(circ(_sx - 0.22, _sy + 0.12, 0.16, 6), _zs + 3.05, _zs + 3.28, '#e8c84a', 'montanha', 'estatua_coruja_mar')
S(circ(_sx + 0.22, _sy + 0.12, 0.16, 6), _zs + 3.05, _zs + 3.28, '#e8c84a', 'montanha', 'estatua_coruja_mar')
S(circ(_sx - 0.42, _sy + 0.08, 0.20, 6), _zs + 3.18, _zs + 3.55, '#8a8478', 'montanha', 'estatua_coruja_mar')
S(circ(_sx + 0.42, _sy + 0.08, 0.20, 6), _zs + 3.18, _zs + 3.55, '#8a8478', 'montanha', 'estatua_coruja_mar')
S(circ(_sx, _sy + 0.38, 0.20, 5), _zs + 2.70, _zs + 2.92, '#6a4a2a', 'montanha', 'estatua_coruja_mar')

# Local verde no alto (paisagem aprovada; conteúdo além disso em aberto)
_cx, _cy, _r = SUBIDA_TOPO
_z_topo = _sz(_cx, _cy)
S(circ(_cx, _cy, _r, 16), _z_topo - 0.2, _z_topo + 0.35, '#4f7a38', 'montanha', 'topo_verde_montanha')
S(circ(_cx + 2.0, _cy - 1.5, _r * 0.62, 14), _z_topo - 0.1, _z_topo + 0.42, '#5a8640', 'montanha', 'topo_verde_montanha')
S(circ(_cx - 3.0, _cy + 2.0, _r * 0.5, 14), _z_topo - 0.1, _z_topo + 0.4, '#456e30', 'montanha', 'topo_verde_montanha')
for x, y in [(_cx - 6, _cy - 4), (_cx + 5, _cy + 3), (_cx - 2, _cy + 7),
             (_cx + 7, _cy - 6), (_cx + 1, _cy - 8), (_cx - 8, _cy + 2)]:
    _grass(x, y, 'topo_verde_montanha', r=1.6)
# algumas plantas (paisagem; não inventar conteúdo)
for x, y in [(_cx - 5, _cy + 4), (_cx + 6, _cy - 3), (_cx + 2, _cy + 6), (_cx - 7, _cy - 5)]:
    _planta(x, y, 'topo_verde_montanha')
_rock(_cx + 8, _cy + 5, 'topo_verde_montanha', r=1.8, h=1.5)
_rock(_cx - 9, _cy - 6, 'topo_verde_montanha', r=1.4, h=1.2)

# Parede de gelo no fim da trilha (aprovada 23/11/2026; posição em relação ao campo verde: PROPOSTA).
# Por enquanto não quebra e não dá passagem; quebrar no futuro é ideia, não pendência.
_wx, _wy = SUBIDA_PAREDE_GELO
# O terraço de cima aqui era 90–96 m; desde 16/12/2026 acompanha a montanha mais alta (Z_GELO).
_zw = Z_GELO + 6.15
ICE, ICE2, ICE3 = '#3f434a', '#5a5f68', '#2b2e33'  # 25/12/2026: a parede passou a ser de ferro (tom de ferro escuro metálico; antes azul-gelo)
# Piso no recorte, para não abrir um poço na montanha.
_floor_poly(SUBIDA_GELO_CUT, Z_GELO, Z_GELO + 6.05, '#e8e6e1', 'parede_gelo_montanha')
_floor_poly(SUBIDA_GELO_CUT, Z_GELO + 5.85, Z_GELO + 6.12, '#eef3f6', 'parede_gelo_montanha')
S(rect(_wx - 5.8, _wy - 1.15, _wx + 5.8, _wy + 1.15), _zw, _zw + 8.0, ICE, 'montanha', 'parede_gelo_montanha')
S(rect(_wx - 5.1, _wy - 0.8, _wx + 5.1, _wy + 0.8), _zw + 0.25, _zw + 7.6, ICE2, 'montanha', 'parede_gelo_montanha')
S(rect(_wx - 6.0, _wy - 1.3, _wx + 6.0, _wy + 1.3), _zw + 7.8, _zw + 8.4, ICE2, 'montanha', 'parede_gelo_montanha')
S(rect(_wx - 5.6, _wy - 0.25, _wx + 5.6, _wy + 0.25), _zw + 2.0, _zw + 2.3, ICE3, 'montanha', 'parede_gelo_montanha')
def _rock_plat(x, y, place, r=1.6, h=1.3, col='#6a655c'):
    z = _zw
    S(circ(x, y, r, 7), z, z + h, col, 'montanha', place)
    S(circ(x + r * 0.35, y - r * 0.2, r * 0.55, 6), z, z + h * 0.7, '#7a756c', 'montanha', place)
for x, y, r, h in [
    (_wx - 6.4, _wy - 2.2, 1.7, 1.8), (_wx + 6.2, _wy - 1.8, 1.6, 1.6),
    (_wx - 6.8, _wy + 2.0, 1.5, 1.5), (_wx + 6.6, _wy + 2.3, 1.8, 2.0),
    (_wx - 3.2, _wy - 2.6, 1.3, 1.3), (_wx + 3.0, _wy - 2.5, 1.4, 1.4),
    (_wx - 2.4, _wy + 2.5, 1.2, 1.2), (_wx + 2.2, _wy + 2.7, 1.35, 1.5),
    (_wx, _wy - 3.0, 1.5, 1.6),
]:
    _rock_plat(x, y, 'parede_gelo_montanha', r=r, h=h)

# Altar de pedra coberto de neve ao lado da parede (aprovado 23/11/2026; não é baú).
_ax, _ay = SUBIDA_ALTAR
_za = Z_GELO + 6.15
S(rect(_ax - 1.3, _ay - 1.0, _ax + 1.3, _ay + 1.0), _za, _za + 0.95, '#7a756c', 'montanha', 'altar_neve_montanha')
S(rect(_ax - 1.75, _ay - 1.3, _ax + 1.75, _ay + 1.3), _za + 0.95, _za + 1.38, '#8a8478', 'montanha', 'altar_neve_montanha')
S(rect(_ax - 1.9, _ay - 1.42, _ax + 1.9, _ay + 1.42), _za + 1.34, _za + 1.64, '#f3f7fb', 'montanha', 'altar_neve_montanha')
S(circ(_ax - 0.45, _ay + 0.2, 0.72, 8), _za + 1.52, _za + 1.88, '#ffffff', 'montanha', 'altar_neve_montanha')
S(circ(_ax + 0.55, _ay - 0.18, 0.58, 8), _za + 1.52, _za + 1.80, '#eef4f8', 'montanha', 'altar_neve_montanha')
_rock_plat(_ax + 2.6, _ay - 1.8, 'altar_neve_montanha', r=1.1, h=1.1)
_rock_plat(_ax - 2.4, _ay + 1.7, 'altar_neve_montanha', r=1.0, h=1.0)

print('subida da montanha: trilha', round(LineString(SUBIDA_TRILHA).length, 1),
      'm, 5 vertentes sem saída + caminho ao mar', len(SUBIDA_CAMINHO_MAR), 'pts, topo verde em', SUBIDA_TOPO[:2], 'h', round(_z_topo, 1),
      'parede de gelo', SUBIDA_PAREDE_GELO, 'altar', SUBIDA_ALTAR,
      'entrada beira-mar', SUBIDA_ENTRADA_MAR, 'salão megaglaux', (SUBIDA_SALAO_MAR_CX, SUBIDA_SALAO_MAR_CY), 'estátua coruja', SUBIDA_ESTATUA_CORUJA)
# Como os caminhos da montanha estão feitos no mapa (16/12/2026, pedido: “Eu precisava que deixasse mais claro os caminhos nas montanhas”)
_COMO = ('Como está feito no mapa (16/12/2026): a montanha é desenhada em terraços de 6 m. Cada caminho é uma faixa colorida colocada EM CIMA do terraço '
         '(antes ficava no meio do volume e sumia); onde passa de um terraço para outro, a faixa vira um degrau. ① Trilha da subida: amarela com borda escura e postes '
         'com bandeira amarela, da saída da bifurcação até a parede de gelo e o altar no topo. ② Vertentes sem saída: laranja, com poste vermelho no fim. '
         '③ Caminho ao mar: azul, com postes azuis, até a caverna à beira-mar. As cavernas (bifurcação, descida longa, salão) e o caminho entre rochedos são cortes '
         'abertos nos terraços, para ver o interior. Traçados: Proposta.')
for _k in ('caminho_sobe_montanha', 'vertentes_subida_montanha', 'caminho_vertente_mar', 'montanha'):
    if _k in places:
        places[_k]['mapa'] = (str(places[_k].get('mapa', '')) + ' ' + _COMO).strip()
