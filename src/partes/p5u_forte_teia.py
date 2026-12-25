# 21/12/2026 — aprovado pelo Vinicyus: grande forte circular de madeira no coração da Floresta do leste (círculo marrom
# desenhado por ele entre as duas trilhas secundárias que descem para as aldeias do sul), com 2 portões (oeste e leste)
# ligados às trilhas, Goblin Lanceiro, Goblin Fundeiro e Goblin Guerreiro espalhados (sem Goblin Arqueiro) e um buraco grande
# no centro que desce ao subsolo −1: rede de túneis no subsolo −1 (desde 21/12/2026 em estilo PENTAGRAMA, porque os goblins mexiam com magia ali; antes teia de aranha),
# com os mesmos goblins e 1 descida para a Caverna do Portão do Submundo (−2), com Goblin Mago e Goblin Zumbi. Posição exata, medidas, traçado e visual: Proposta minha.
import math as _mft
from shapely.geometry import Point as _PTF, LineString as _LSF
from shapely.ops import unary_union as _uuf

FORTE_C = (2010.0, -330.0)
FORTE_R = 125.0          # raio externo da paliçada
FORTE_ESP = 4.5          # espessura da paliçada
BURACO_R = 20.0          # buraco grande no centro
_fx, _fy = FORTE_C

# --- trilhas de ligação dos portões às trilhas secundárias ---
_oeste_tr = min((LineString(t) for t in FLORESTA_TRILHAS), key=lambda L: L.distance(_PTF(_fx - FORTE_R, _fy)))
_leste_tr = min((LineString(t) for t in FLORESTA_TRILHAS if LineString(t) is not _oeste_tr), key=lambda L: L.distance(_PTF(_fx + FORTE_R, _fy)))
_gw = (_fx - FORTE_R + FORTE_ESP / 2, _fy)
_ge = (_fx + FORTE_R - FORTE_ESP / 2, _fy)
def _perto(L, p):
    q = L.interpolate(L.project(_PTF(*p))); return (q.x, q.y)
_pw = _perto(_oeste_tr, _gw); _pe = _perto(_leste_tr, _ge)
LIG_OESTE = _LSF([_pw, (_gw[0] - 10, _fy), _gw])
LIG_LESTE = _LSF([_ge, (_ge[0] + 10, _fy), _pe])
_lig_g = _uuf([LIG_OESTE.buffer(2.6, cap_style=1), LIG_LESTE.buffer(2.6, cap_style=1)])
FG(_lig_g, 'trilha', 'forte_madeira_goblins')

# --- limpa árvores da floresta no forte e nas ligações ---
_limpa = _uuf([_PTF(_fx, _fy).buffer(FORTE_R + 9), _lig_g.buffer(4.5)])
_keep = []; _rem = 0
for _s in solids:
    if _s['properties'].get('k') == 'arvores' and _s['properties'].get('p') == 'floresta':
        _c = _s['geometry']['coordinates'][0]
        _cx = sum((c[0] / MX) + OX for c in _c[:-1]) / (len(_c) - 1); _cy = sum((c[1] / MY) + OY for c in _c[:-1]) / (len(_c) - 1)
        if _limpa.contains(_PTF(_cx, _cy)):
            _rem += 1; continue
    _keep.append(_s)
solids[:] = _keep

# --- pátio de terra batida ---
FG(_PTF(_fx, _fy).buffer(FORTE_R + 1.5, 64), 'trilha', 'forte_madeira_goblins')
SG(_PTF(_fx, _fy).buffer(FORTE_R - FORTE_ESP, 64).difference(_PTF(_fx, _fy).buffer(BURACO_R + 3.0, 40)), 0, 0.1, '#a98a5c', 'predios', 'forte_madeira_goblins')

# --- paliçada circular de troncos reforçados, com 2 portões (oeste e leste) ---
_GATE_HALF = 8.0   # meia largura do vão do portão (m)
_n_logs = 150
_gate_ang = math.asin(_GATE_HALF / FORTE_R)
for k in range(_n_logs):
    a = 2 * math.pi * k / _n_logs
    d0 = abs(((a + math.pi) % (2 * math.pi)) - math.pi)          # distância angular ao leste
    d1 = abs(((a) % (2 * math.pi)) - math.pi)                    # distância angular ao oeste
    if d0 < _gate_ang or d1 < _gate_ang:
        continue
    lx, ly = _fx + math.cos(a) * FORTE_R, _fy + math.sin(a) * FORTE_R
    h = 8.2 + (0.7 if k % 2 == 0 else 0.0)
    S(circ(lx, ly, 2.45, 7, a), 0, h, '#6b4726' if k % 3 else '#5e3d20', 'muros', 'forte_madeira_goblins')
    S(circ(lx, ly, 1.5, 7, a), h, h + 1.6, '#7a5330' if k % 3 else '#6b4726', 'muros', 'forte_madeira_goblins')
# cintas horizontais de reforço (dois anéis), interrompidas nos portões
for z0, z1 in ((2.6, 3.2), (5.8, 6.4)):
    for a0, a1 in ((_gate_ang, math.pi - _gate_ang), (math.pi + _gate_ang, 2 * math.pi - _gate_ang)):
        pts_o = [(_fx + math.cos(a0 + (a1 - a0) * i / 60) * (FORTE_R + 2.3), _fy + math.sin(a0 + (a1 - a0) * i / 60) * (FORTE_R + 2.3)) for i in range(61)]
        SG(_LSF(pts_o).buffer(0.45, cap_style=2), z0, z1, '#4f331c', 'muros', 'forte_madeira_goblins')

def _portao(gx, sinal):
    # duas torres-poste altas de tronco nas laterais do vão + travessa superior com pontas
    for side in (-1, 1):
        px, py = gx, _fy + side * (_GATE_HALF + 2.2)
        S(circ(px, py, 2.6, 8), 0, 12.0, '#52361f', 'muros', 'forte_madeira_goblins')
        S(circ(px, py, 1.6, 8), 12.0, 13.6, '#6b4726', 'muros', 'forte_madeira_goblins')
        S(circ(px, py, 0.7, 6), 13.6, 14.8, '#e8741f', 'efeito', 'forte_madeira_goblins')
    SG(_LSF([(gx, _fy - _GATE_HALF - 3.2), (gx, _fy + _GATE_HALF + 3.2)]).buffer(1.2, cap_style=2), 9.4, 10.8, '#6b4726', 'muros', 'forte_madeira_goblins')
    # portas de madeira abertas para fora
    for side in (-1, 1):
        hx, hy = gx, _fy + side * _GATE_HALF
        ex, ey = gx + sinal * 6.0, _fy + side * (_GATE_HALF + 1.2)
        SG(_LSF([(hx, hy), (ex, ey)]).buffer(0.45, cap_style=2), 0, 6.2, '#8a5a30', 'muros', 'forte_madeira_goblins')
_portao(_fx - FORTE_R, -1)
_portao(_fx + FORTE_R, +1)

# --- buraco grande no centro, com borda/madeiramento rústico ---
F(circ(_fx, _fy, BURACO_R, 40), 'buraco', 'forte_madeira_goblins')
SG(_PTF(_fx, _fy).buffer(BURACO_R + 3.0, 40).difference(_PTF(_fx, _fy).buffer(BURACO_R, 40)), 0, 1.1, '#6b4726', 'muros', 'forte_madeira_goblins')
for k in range(28):
    a = 2 * math.pi * k / 28
    px, py = _fx + math.cos(a) * (BURACO_R + 2.6), _fy + math.sin(a) * (BURACO_R + 2.6)
    S(circ(px, py, 0.55, 6), 1.1, 2.6 + (0.4 if k % 2 else 0), '#52361f', 'muros', 'forte_madeira_goblins')
# escada rústica descendo pela borda sul do buraco
for i in range(6):
    yy = _fy - BURACO_R + 1.0 + i * 2.2
    SG(_LSF([(_fx - 3.0, yy), (_fx + 3.0, yy)]).buffer(0.7, cap_style=2), 0, 0.3, '#8a5f35', 'predios', 'forte_madeira_goblins')

# --- goblins ilustrativos na superfície (Lanceiro, Fundeiro, Guerreiro; sem Arqueiro) ---
def _gob_sup(x, y, tipo):
    if tipo == 'L':
        S(circ(x, y, 0.6, 6), 0.1, 1.3, '#3d6b3a', 'predios', 'mon_goblins_forte'); S(circ(x, y, 0.36, 6), 1.3, 1.75, '#4a7a42', 'predios', 'mon_goblins_forte')
        S(rect(x + 0.35, y - 0.08, x + 1.9, y + 0.08), 0.9, 1.1, '#c8c0a8', 'predios', 'mon_goblins_forte')
    elif tipo == 'F':
        S(circ(x, y, 0.55, 6), 0.1, 1.2, '#4a5a38', 'predios', 'mon_goblins_forte'); S(circ(x, y, 0.34, 6), 1.2, 1.6, '#5a6a42', 'predios', 'mon_goblins_forte')
        S(circ(x + 0.6, y, 0.2, 5), 0.8, 1.15, '#8a8278', 'predios', 'mon_goblins_forte')
    else:
        S(circ(x, y, 0.85, 6), 0.1, 1.7, '#35602f', 'predios', 'mon_goblins_forte'); S(circ(x, y, 0.5, 6), 1.7, 2.3, '#44743a', 'predios', 'mon_goblins_forte')
        S(circ(x - 0.9, y, 0.75, 6), 0.5, 1.6, '#7a5330', 'predios', 'mon_goblins_forte')
_rnd_ft = random.Random(2112)
_sup_pos = []
for i in range(22):
    a = 2 * math.pi * i / 22 + _rnd_ft.uniform(-0.1, 0.1)
    rr = _rnd_ft.uniform(42, 104)
    _sup_pos.append((_fx + math.cos(a) * rr, _fy + math.sin(a) * rr, ['L', 'F', 'G', 'L', 'F'][i % 5]))
for x, y, t in _sup_pos:
    if math.hypot(x - _fx, y - _fy) > BURACO_R + 8:
        _gob_sup(x, y, t)
# fogueiras e estacas rústicas no pátio
for a_deg in (50, 130, 230, 310):
    a = math.radians(a_deg)
    cx_, cy_ = _fx + math.cos(a) * 70, _fy + math.sin(a) * 70
    S(circ(cx_, cy_, 3.2, 10), 0.1, 0.7, '#6e675e', 'predios', 'forte_madeira_goblins')
    S(circ(cx_, cy_, 1.6, 8), 0.5, 2.2, '#e36319', 'efeito', 'forte_madeira_goblins')

# ================= SUBSOLO −1: túneis em estilo PENTAGRAMA =================
# 21/12/2026 — aprovado pelo Vinicyus: os túneis do subsolo −1 sob o forte passam do estilo teia de aranha para o estilo
# PENTAGRAMA (anel externo + estrela de 5 pontas inscrita), porque os goblins estavam mexendo com magia ali. No −2, mais
# abaixo, haverá futuramente um Goblin Mago (ainda não criado; a elaborar depois). Medidas e visual: Proposta minha.
AF = -1
PENTA_R = 116.0          # raio do anel externo (onde ficam as 5 pontas da estrela)
PENTA_LARG = 4.0         # meia largura dos corredores
SALA_R = 26.0            # sala central
_vk = [math.radians(90 + 72 * k) for k in range(5)]          # pontas: norte, noroeste, sudoeste, sudeste, nordeste
_V = [(_fx + math.cos(a) * PENTA_R, _fy + math.sin(a) * PENTA_R) for a in _vk]
_partes = [_PTF(_fx, _fy).buffer(SALA_R, 40)]
# anel externo
_partes.append(_PTF(_fx, _fy).buffer(PENTA_R + 3.6, 128).difference(_PTF(_fx, _fy).buffer(PENTA_R - 3.6, 128)))
# estrela de 5 pontas: cada ponta ligada à ponta seguinte + 2 (as 5 cordas se cruzam e formam o pentágono interno)
_cordas = []
for k in range(5):
    _cordas.append((_V[k], _V[(k + 2) % 5]))
    _partes.append(_LSF([_V[k], _V[(k + 2) % 5]]).buffer(PENTA_LARG, cap_style=1))
for x, y in _V:   # câmaras nas 5 pontas
    _partes.append(_PTF(x, y).buffer(9.0, 20))
# vértices do pentágono interno = cruzamentos das cordas
_PI = []
for k in range(5):
    g = _LSF(_cordas[k]).intersection(_LSF(_cordas[(k + 1) % 5]))
    if g.geom_type == 'Point':
        _PI.append((g.x, g.y))
# sala central conectada ao pentágono interno: corredores curtos do centro até os 5 vértices internos
for x, y in _PI:
    _partes.append(_LSF([(_fx, _fy), (x, y)]).buffer(3.6, cap_style=1))
# descida para o −2: câmara na ponta sudeste do pentagrama (desce para a Caverna do Portão do Submundo, −2)
DESC2 = _V[3]
_partes.append(_PTF(*DESC2).buffer(11.0, 24))
PENTA = _uuf(_partes).buffer(0)
TEIA = PENTA   # nome antigo mantido por compatibilidade
_paredes_teia = PENTA.buffer(3.4, join_style=1).difference(PENTA)
FG(PENTA, 'sub-piso', 'tuneis_teia_goblins', a=AF)
SG(_paredes_teia, 0, 6.5, '#5a4a38', 'sub-paredes', 'tuneis_teia_goblins', a=AF)
SG(_paredes_teia.buffer(-1.0).intersection(_paredes_teia), 6.5, 7.0, '#463a2c', 'sub-paredes', 'tuneis_teia_goblins', a=AF)
# escoras de madeira nas 5 pontas e marcas mágicas (discos arroxeados) nos vértices do pentágono interno
for x, y in _V:
    for side in (-1, 1):
        px = x + side * 8.0 * (1 if abs(x - _fx) < 1 else 0.7); py = y + side * 8.0 * (0 if abs(x - _fx) < 1 else 0.7)
        if PENTA.contains(_PTF(px, py)):
            continue
        S(circ(px, py, 0.5, 6), 0, 6.3, '#5e3d20', 'sub-paredes', 'tuneis_teia_goblins', a=AF)
for x, y in _PI:
    S(circ(x, y, 0.9, 8), 0, 0.25, '#6d4fa3', 'sub-paredes', 'tuneis_teia_goblins', a=AF)
# subida central de volta à superfície (escada sob o buraco)
for i in range(6):
    yy = _fy - 14 + i * 2.2
    SG(_LSF([(_fx - 3.2, yy), (_fx + 3.2, yy)]).buffer(0.8, cap_style=2), 0, 0.35 * (i + 1), '#8f8677' if i % 2 == 0 else '#7f7669', 'sub-escadas', 'teia_subida_forte', a=AF)
SL('Escada ↑ para o forte de madeira (superfície)', _fx, _fy + 4, 'teia_subida_forte', AF, 'buraco central do forte')
# descida para o −2
FG(_PTF(*DESC2).buffer(5.0, 16), 'sub-poco', 'teia_descida_m2', a=AF)
for i in range(5):
    SG(_LSF([(DESC2[0] - 3.5, DESC2[1] - 4 + i * 1.8), (DESC2[0] + 3.5, DESC2[1] - 4 + i * 1.8)]).buffer(0.7, cap_style=2), 0, max(0.2, 2.2 - i * 0.42), '#7f7669', 'sub-escadas', 'teia_descida_m2', a=AF)
SL('Descida ↓ para a Caverna do Portão do Submundo (−2)', DESC2[0], DESC2[1] - 12, 'teia_descida_m2', AF, 'ponta sudeste do pentagrama')
SL('Túneis em Pentagrama (subsolo −1)', _fx, _fy - SALA_R - 6, 'tuneis_teia_goblins', AF, 'sob o forte de madeira · goblins mexendo com magia · Goblin Lanceiro, Fundeiro e Guerreiro')
# goblins ilustrativos no subsolo (Lanceiro, Fundeiro, Guerreiro; sem Arqueiro)
def _gob_sub(x, y, tipo):
    pl = 'mon_goblins_teia'
    if tipo == 'L':
        S(circ(x, y, 0.55, 6), 0, 1.15, '#3d6b3a', 'sub-paredes', pl, a=AF); S(circ(x, y, 0.34, 6), 1.15, 1.58, '#4a7a42', 'sub-paredes', pl, a=AF)
        S(rect(x + 0.35, y - 0.07, x + 1.85, y + 0.07), 0.85, 1.02, '#c8c0a8', 'sub-paredes', pl, a=AF)
    elif tipo == 'F':
        S(circ(x, y, 0.50, 6), 0, 1.05, '#4a5a38', 'sub-paredes', pl, a=AF); S(circ(x, y, 0.32, 6), 1.05, 1.45, '#5a6a42', 'sub-paredes', pl, a=AF)
        S(circ(x + 0.55, y, 0.18, 5), 0.7, 1.05, '#8a8278', 'sub-paredes', pl, a=AF)
    else:
        S(circ(x, y, 0.8, 6), 0, 1.55, '#35602f', 'sub-paredes', pl, a=AF); S(circ(x, y, 0.48, 6), 1.55, 2.1, '#44743a', 'sub-paredes', pl, a=AF)
_cnt = 0
_tipos = ['L', 'F', 'G']
for k in range(5):
    # pontas (menos a da descida)
    if k != 3:
        x, y = _V[k]; _gob_sub(x + 3.0, y, _tipos[k % 3]); _cnt += 1
    # anel externo: meio de cada arco entre pontas
    am = math.radians(90 + 72 * k + 36)
    _gob_sub(_fx + math.cos(am) * PENTA_R, _fy + math.sin(am) * PENTA_R, _tipos[(k + 1) % 3]); _cnt += 1
    # cordas da estrela: pontos a 1/4 e 3/4 de cada corda
    (x0, y0), (x1, y1) = _cordas[k]
    for t in (0.22, 0.78):
        _gob_sub(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, _tipos[(k + 2) % 3]); _cnt += 1
    # pentágono interno: meio de cada lado
    (xa, ya), (xb, yb) = _PI[k], _PI[(k + 1) % 5]
    _gob_sub((xa + xb) / 2, (ya + yb) / 2, _tipos[k % 3]); _cnt += 1
for a in (0.6, 2.6, 4.2):
    _gob_sub(_fx + math.cos(a) * 19, _fy + math.sin(a) * 19, 'G'); _cnt += 1

print('forte de madeira: centro', FORTE_C, 'raio', FORTE_R, 'portoes', (round(_gw[0]), round(_gw[1])), (round(_ge[0]), round(_ge[1])),
      'ligacoes', (round(_pw[0]), round(_pw[1])), (round(_pe[0]), round(_pe[1])), 'arvores removidas', _rem,
      'pentagrama: pontas', [(round(x), round(y)) for x, y in _V], 'vertices internos', len(_PI),
      'descida -2', (round(DESC2[0]), round(DESC2[1])), 'goblins pentagrama', _cnt, 'trilha oeste?', _oeste_tr.centroid.x < _fx)

places['forte_madeira_goblins'] = {
    'nome': 'Forte de Madeira dos Goblins (superfície)', 'status': 'Parcial / com ressalva',
    'onde': f'Coração da Floresta do leste, entre as duas trilhas secundárias que descem para as aldeias do sul (centro em {round(_fx)}, {round(_fy)}).',
    'oque': 'Aprovado em 21/12/2026: grande forte circular de muro de madeira (paliçada alta de troncos reforçados), com 2 portões de madeira (oeste e leste) ligados às trilhas dos dois lados. Dentro ficam espalhados Goblin Lanceiro, Goblin Fundeiro e Goblin Guerreiro (sem Goblin Arqueiro). No meio há um buraco grande que dá para o subsolo −1 (túneis em estilo pentagrama).',
    'notas': 'Local marcado pelo Vinicyus com um círculo marrom no mapa 3D. “o globin arqueiro” não fica aqui (“espalhado esses goblins ai... menos o arqueiro”). Posição exata, medidas, ligações e visual: Proposta minha. Quantidades de goblins: A definir.',
    'mapa': 'Visual Proposta: paliçada circular de troncos com pontas, cintas de reforço, 2 portões com torres-poste e tochas, pátio de terra batida com fogueiras e buraco central escuro com borda de madeira e escada.',
}
places['tuneis_teia_goblins'] = {
    'nome': 'Túneis em Pentagrama (subsolo −1, sob o forte de madeira)', 'status': 'Parcial / com ressalva',
    'onde': f'Andar −1 do subsolo, sob o Forte de Madeira dos Goblins (centro em {round(_fx)}, {round(_fy)}), descendo pelo buraco central do forte.',
    'oque': 'Aprovado em 21/12/2026: no subsolo −1, túneis em estilo pentagrama (anel externo + estrela de 5 pontas inscrita, cujas cordas formam o pentágono interno), porque os goblins estavam mexendo com magia ali (antes: teia de aranha). Goblin Lanceiro, Goblin Fundeiro e Goblin Guerreiro espalhados (sem Goblin Arqueiro). Há 1 descida para o −2, na ponta sudeste, que leva à Caverna do Portão do Submundo (subsolo −2), aprovada em 21/12/2026, com Goblins Magos e vários Goblins Zumbis.',
    'notas': 'Traçado (sala central sob o buraco ligada ao pentágono interno, anel externo e estrela de 5 pontas), medidas, posição da descida para o −2 (ponta sudeste) e visual: Proposta minha. Desde 21/12/2026 o −2 já foi elaborado (Caverna do Portão do Submundo).',
    'mapa': 'Vista no andar −1: sala central sob o buraco com escada de volta à superfície, ligada ao pentágono interno; anel externo e estrela de 5 pontas formando o pentagrama; descida para a Caverna do Portão do Submundo (−2) na ponta sudeste.',
}
places['teia_subida_forte'] = {
    'nome': 'Escada ↑ dos túneis em pentagrama para o forte (superfície)', 'status': 'Parcial / com ressalva',
    'onde': 'Sala central dos túneis em pentagrama (andar −1), sob o buraco central do forte.',
    'oque': 'Sobe pelo buraco central do Forte de Madeira dos Goblins até a superfície.', 'notas': 'Visual: Proposta.', 'mapa': 'Escada rústica na sala central.',
}
places['teia_descida_m2'] = {
    'nome': 'Descida ↓ para a Caverna do Portão do Submundo (−2) (túneis em estilo pentagrama)', 'status': 'Parcial / com ressalva',
    'onde': f'Ponta sudeste dos túneis em pentagrama (andar −1), em ({round(DESC2[0])}, {round(DESC2[1])}).',
    'oque': 'Aprovado em 21/12/2026: há mais uma descida (para o −2). Desde 21/12/2026 o −2 é a Caverna do Portão do Submundo, com Goblins Magos e vários Goblins Zumbis.', 'notas': 'Desce para a Caverna do Portão do Submundo (−2). Posição: Proposta.', 'mapa': 'Poço escuro com degraus numa câmara na ponta sudeste do pentagrama.',
}

# ================= SUBSOLO −2: Caverna do Portão do Submundo =================
# 21/12/2026 — aprovado pelo Vinicyus: no −2, abaixo do pentagrama, “um local, bem sinistro, como se eles tivessem aberto
# um portão para o submundo”, “no estilo caverna com um rio estranho”, “como se tivessem almas ali”; “esse rio vai ser
# razo, então o jogador vai andar em cima dele”. Monstros: Goblins Magos e vários Goblins Zumbis (ressuscitados).
# Forma, dimensões, posição, traçado do rio e visual: Proposta minha.
from shapely.geometry import Polygon as _PG2
AF2 = -2
_ex, _ey = DESC2                      # escada ↑ alinhada com a descida do −1 (ponta sudeste do pentagrama)
_ux, _uy = _ex - _fx, _ey - _fy
_ul = math.hypot(_ux, _uy); _ux, _uy = _ux / _ul, _uy / _ul      # eixo da entrada para o fundo (para fora do pentagrama)
_vx, _vy = -_uy, _ux                                            # eixo transversal
def _P2(s, t=0.0):
    return (_ex + _ux * s + _vx * t, _ey + _uy * s + _vy * t)
_rnd2 = random.Random(2122)
_perfil = [(-16, 0), (-12, 20), (0, 30), (18, 40), (40, 50), (70, 58), (100, 60), (130, 56), (155, 48), (172, 34), (184, 14), (187, 0)]
_cont = []
for s_, w_ in _perfil:
    _cont.append((s_, w_))
for s_, w_ in reversed(_perfil[1:-1]):
    _cont.append((s_, -w_))
_pts_cav = []
for i, (s_, t_) in enumerate(_cont):
    j_s = 0 if i in (0, len(_perfil) - 1) else _rnd2.uniform(-3.0, 3.0)
    j_t = 0 if t_ == 0 else (1 if t_ > 0 else -1) * _rnd2.uniform(-4.0, 4.5)
    _pts_cav.append(_P2(s_ + j_s, t_ + j_t))
CAVERNA2 = _PG2(_pts_cav).buffer(3.0, join_style=1).buffer(-3.0, join_style=1)
_paredes2 = CAVERNA2.buffer(6.0, join_style=1).difference(CAVERNA2)
FG(CAVERNA2, 'sub-piso3', 'caverna_portao_submundo', a=AF2)
# chão de pedra escura levemente mais claro no miolo (variação)
FG(CAVERNA2.buffer(-7.0), 'sub-zona', 'caverna_portao_submundo', color='#3a3040', a=AF2)
SG(_paredes2, 0, 9.0, '#2b2430', 'sub-paredes', 'caverna_portao_submundo', a=AF2)
SG(_paredes2.buffer(-1.6).intersection(_paredes2), 9.0, 10.2, '#1e1a24', 'sub-paredes', 'caverna_portao_submundo', a=AF2)

# --- rio raso de almas, atravessando a caverna de ponta a ponta (sem ponte; caminhável) ---
_rs = 78.0           # posição do rio ao longo do eixo
_rio_linha = _LSF([_P2(_rs - 10 + 20 * i / 24, -80 + 160 * i / 24 + 5.0 * math.sin(i / 24 * math.pi * 2)) for i in range(25)])
RIO2 = _rio_linha.buffer(15.0, cap_style=2).intersection(CAVERNA2.buffer(5.5))
FG(RIO2, 'sub-zona', 'rio_almas', color='#2fd6c4', a=AF2)
RIO2_IN = _rio_linha.buffer(10.5, cap_style=2).intersection(CAVERNA2)
FG(RIO2_IN, 'sub-zona', 'rio_almas', color='#1f8f9c', a=AF2)
# almas: vultos luminosos vagando na água rasa
_almas = []
for i in range(26):
    t_ = -62 + 124 * (i + 0.5) / 26 + _rnd2.uniform(-2, 2)
    s_ = _rs - 10 + 20 * ((t_ + 80) / 160) + 5.0 * math.sin(((t_ + 80) / 160) * math.pi * 2) + _rnd2.uniform(-7, 7)
    x_, y_ = _P2(s_, t_)
    if not RIO2_IN.contains(_PTF(x_, y_)):
        continue
    _almas.append((x_, y_))
    S(circ(x_, y_, 1.5, 8), 0.05, 0.35, '#b8fff2', 'sub-paredes', 'rio_almas', a=AF2)
    S(circ(x_, y_, 0.8, 7), 0.35, 2.2 + _rnd2.uniform(0, 1.2), '#d8fff8' if i % 2 else '#a6f5ea', 'sub-paredes', 'rio_almas', a=AF2)
    S(circ(x_, y_, 0.45, 6), 2.2, 3.0, '#f2fffd', 'sub-paredes', 'rio_almas', a=AF2)

# --- escada ↑ de volta aos Túneis em Pentagrama (−1), na entrada ---
for i in range(6):
    s0 = -9 + i * 2.0
    a_, b_ = _P2(s0, -3.4), _P2(s0 + 1.4, 3.4)
    SG(_PG2([_P2(s0, -3.4), _P2(s0 + 1.4, -3.4), _P2(s0 + 1.4, 3.4), _P2(s0, 3.4)]), 0, 0.35 * (i + 1), '#8f8677' if i % 2 == 0 else '#7f7669', 'sub-escadas', 'caverna_subida_m1', a=AF2)

# --- estalagmites / pilares quebrados espalhados ---
_deco = 0
for i in range(40):
    s_ = _rnd2.uniform(-8, 176); t_ = _rnd2.uniform(-56, 56)
    x_, y_ = _P2(s_, t_)
    if not CAVERNA2.buffer(-3.0).contains(_PTF(x_, y_)) or RIO2.buffer(2.5).contains(_PTF(x_, y_)):
        continue
    if s_ > 140 and abs(t_) < 26:
        continue
    if math.hypot(x_ - _ex, y_ - _ey) < 12:
        continue
    rr = _rnd2.uniform(1.3, 2.6)
    if i % 3 == 0:   # pilar quebrado
        h_ = _rnd2.uniform(3.0, 6.0)
        S(circ(x_, y_, rr, 6, _rnd2.uniform(0, 1)), 0, h_, '#3a3140', 'sub-paredes', 'caverna_portao_submundo', a=AF2)
        S(circ(x_ + 0.3, y_, rr * 0.8, 5, _rnd2.uniform(0, 1)), h_, h_ + 0.6, '#2a2330', 'sub-paredes', 'caverna_portao_submundo', a=AF2)
    else:            # estalagmite
        h_ = _rnd2.uniform(2.5, 5.5)
        S(circ(x_, y_, rr, 7), 0, h_ * 0.55, '#342c3a', 'sub-paredes', 'caverna_portao_submundo', a=AF2)
        S(circ(x_, y_, rr * 0.55, 6), h_ * 0.55, h_, '#2a2330', 'sub-paredes', 'caverna_portao_submundo', a=AF2)
    _deco += 1

# --- Portão do Submundo no fundo da caverna ---
_gs = 172.0
_gcx, _gcy = _P2(_gs)
_gw2 = 17.0     # meia largura do vão (ao longo de t)
_gd = 5.0       # profundidade
def _Q(s0, s1, t0, t1):
    return _PG2([_P2(s0, t0), _P2(s1, t0), _P2(s1, t1), _P2(s0, t1)])
# núcleo/fenda abissal
SG(_Q(_gs - 1.0, _gs + 2.5, -_gw2, _gw2), 0, 24.0, '#5a0f2e', 'sub-paredes', 'portao_submundo', a=AF2)
SG(_Q(_gs - 1.2, _gs + 0.2, -_gw2 + 4, _gw2 - 4), 0.5, 22.0, '#8e1a4a', 'sub-paredes', 'portao_submundo', a=AF2)
SG(_Q(_gs - 1.3, _gs - 0.4, -3.0, 3.0), 1.0, 20.0, '#c23a6e', 'sub-paredes', 'portao_submundo', a=AF2)
# pilares do arco monumental de pedra negra
for side in (-1, 1):
    SG(_Q(_gs - _gd, _gs + _gd, side * _gw2 - 4.0, side * _gw2 + 4.0), 0, 26.0, '#15121a', 'sub-paredes', 'portao_submundo', a=AF2)
    SG(_Q(_gs - _gd - 1.2, _gs + _gd + 1.2, side * _gw2 - 5.0, side * _gw2 + 5.0), 0, 2.0, '#221c28', 'sub-paredes', 'portao_submundo', a=AF2)
    SG(_Q(_gs - _gd - 0.8, _gs + _gd + 0.8, side * _gw2 - 4.8, side * _gw2 + 4.8), 26.0, 28.0, '#221c28', 'sub-paredes', 'portao_submundo', a=AF2)
# arquitrave / topo do arco
SG(_Q(_gs - _gd, _gs + _gd, -_gw2 - 5.0, _gw2 + 5.0), 24.0, 30.0, '#15121a', 'sub-paredes', 'portao_submundo', a=AF2)
SG(_Q(_gs - _gd + 1.0, _gs + _gd - 1.0, -_gw2 + 2, _gw2 - 2), 30.0, 32.0, '#2a1a30', 'sub-paredes', 'portao_submundo', a=AF2)
# runas brilhantes nos pilares
for side in (-1, 1):
    for zz in (7.0, 13.0, 19.0):
        SG(_Q(_gs - _gd - 0.25, _gs - _gd, side * _gw2 - 1.6, side * _gw2 + 1.6), zz, zz + 1.2, '#b03a78', 'sub-paredes', 'portao_submundo', a=AF2)
# degraus rituais diante do portão
for i in range(3):
    s0 = _gs - _gd - 3.0 * (3 - i)
    SG(_Q(s0, _gs - _gd, -_gw2 - 6 + i * 0.0, _gw2 + 6), 0, 0.45 * (3 - i), '#2a2430', 'sub-escadas', 'portao_submundo', a=AF2)
# círculo / altar mágico diante do portão
_circ_s = _gs - 30.0
_ccx, _ccy = _P2(_circ_s)
FG(_PTF(_ccx, _ccy).buffer(15.0, 48).difference(_PTF(_ccx, _ccy).buffer(13.2, 48)), 'sub-zona', 'portao_submundo', color='#a8326e', a=AF2)
FG(_PTF(_ccx, _ccy).buffer(9.0, 40).difference(_PTF(_ccx, _ccy).buffer(8.0, 40)), 'sub-zona', 'portao_submundo', color='#7a2a8a', a=AF2)
_pent = [_PTF(_ccx + math.cos(math.radians(90 + 72 * k)) * 12.8, _ccy + math.sin(math.radians(90 + 72 * k)) * 12.8) for k in range(5)]
for k in range(5):
    FG(_LSF([_pent[k], _pent[(k + 2) % 5]]).buffer(0.45, cap_style=2), 'sub-zona', 'portao_submundo', color='#a8326e', a=AF2)
SG(_PTF(_ccx, _ccy).buffer(3.2, 8), 0, 1.6, '#1c1822', 'sub-paredes', 'portao_submundo', a=AF2)   # altar
S(circ(_ccx, _ccy, 1.2, 8), 1.6, 2.4, '#b03a78', 'sub-paredes', 'portao_submundo', a=AF2)
for k in range(6):   # velas/braseiros rituais em volta do círculo
    a_ = math.radians(30 + 60 * k)
    bx, by = _ccx + math.cos(a_) * 18.0, _ccy + math.sin(a_) * 18.0
    if CAVERNA2.contains(_PTF(bx, by)):
        S(circ(bx, by, 0.9, 6), 0, 1.4, '#1c1822', 'sub-paredes', 'portao_submundo', a=AF2)
        S(circ(bx, by, 0.55, 6), 1.4, 2.6, '#9a3ad0', 'sub-paredes', 'portao_submundo', a=AF2)

# --- 25/12/2026: Quest das Três Caixas do Portão do Submundo (aprovada pelo Vinicyus) ---
# 3 caixas clicáveis em frente ao Portão do Submundo; cada uma entrega um item ao clicar, uma vez por personagem.
# 1ª caixa: 1 Essência do Submundo. 2ª caixa: Escudo Subrúneo (defesa 12). 3ª caixa: Grimório / livro mágico (nome, atributos e mecânica a definir). Posição exata e visual: Proposta minha.
_cx_s = _circ_s - 16.0
CAIXAS3 = []
for _k, _t in enumerate((-9.0, 0.0, 9.0)):
    _bx, _by = _P2(_cx_s, _t)
    CAIXAS3.append((round(_bx, 1), round(_by, 1)))
    SG(box(_bx - 1.5, _by - 1.0, _bx + 1.5, _by + 1.0), 0, 1.2, '#3b2a3a', 'sub-escadas', 'caixas_portao_submundo', a=AF2)
    SG(box(_bx - 1.6, _by - 1.1, _bx + 1.6, _by + 1.1), 1.2, 1.7, '#7a3a6a', 'sub-escadas', 'caixas_portao_submundo', a=AF2)
    _sub_cx = ['1ª caixa · 1 Essência do Submundo · 1 vez por personagem', '2ª caixa · Escudo Subrúneo (defesa 12) · 1 vez por personagem', '3ª caixa · Grimório / livro mágico · nome e mecânica A definir · 1 vez por personagem'][_k]
    SL(f'{_k + 1}ª caixa clicável', _bx, _by - 3.2, 'caixas_portao_submundo', AF2, _sub_cx)
print('caixas 3 portao submundo:', CAIXAS3, 'dentro da caverna:', [CAVERNA2.contains(_PTF(x_, y_)) for x_, y_ in CAIXAS3])

# --- monstros ilustrativos ---
def _zumbi(x, y):
    pl = 'mon_Goblin Zumbi'
    S(circ(x, y, 0.55, 6), 0, 1.0, '#5c6b52', 'sub-paredes', pl, a=AF2)
    S(circ(x + 0.25, y, 0.34, 6), 1.0, 1.45, '#7d8a6a', 'sub-paredes', pl, a=AF2)
    for sd in (-1, 1):   # braços estendidos (agarrão)
        S(circ(x + 0.55, y + sd * 0.45, 0.16, 5), 0.75, 0.95, '#6b7a5c', 'sub-paredes', pl, a=AF2)
def _mago(x, y):
    pl = 'mon_Goblin Mago'
    S(circ(x, y, 0.7, 6), 0, 0.5, '#3a2258', 'sub-paredes', pl, a=AF2)
    S(circ(x, y, 0.5, 6), 0.5, 1.25, '#4b2d70', 'sub-paredes', pl, a=AF2)
    S(circ(x, y, 0.32, 6), 1.25, 1.7, '#4f7d45', 'sub-paredes', pl, a=AF2)
    S(circ(x, y, 0.42, 3, 0.5), 1.7, 2.3, '#3a2258', 'sub-paredes', pl, a=AF2)
    S(circ(x + 0.6, y - 0.2, 0.1, 5), 0.2, 1.9, '#5a4630', 'sub-paredes', pl, a=AF2)   # varinha/cajado
    S(circ(x + 0.6, y - 0.2, 0.22, 6), 1.9, 2.25, '#b36bff', 'sub-paredes', pl, a=AF2)
_zpos = []
# perto da entrada
for s_, t_ in ((6, -14), (10, 15), (22, -24), (26, 22), (34, -4), (40, 8)):
    _zpos.append((s_, t_))
# atravessando o rio raso
for t_ in (-40, -22, -6, 12, 30, 44):
    _zpos.append((_rs - 10 + 20 * ((t_ + 80) / 160) + _rnd2.uniform(-4, 4), t_))
for t_ in (-32, 4, 36):
    _zpos.append((_rs + 8, t_))
# margem oposta, antes do círculo
for s_, t_ in ((112, -30), (116, 28), (124, -8), (128, 12), (108, 44), (106, -46)):
    _zpos.append((s_, t_))
_nz = 0
for s_, t_ in _zpos:
    x_, y_ = _P2(s_, t_)
    if CAVERNA2.contains(_PTF(x_, y_)):
        _zumbi(x_, y_); _nz += 1
_mpos = [(_circ_s - 12, -20), (_circ_s - 12, 20), (_circ_s + 8, -24), (_circ_s + 6, 24)]
_nm = 0
for s_, t_ in _mpos:
    x_, y_ = _P2(s_, t_)
    if CAVERNA2.contains(_PTF(x_, y_)):
        _mago(x_, y_); _nm += 1

# --- rótulos (fora do centro, sem cobrir o portão nem o rio) ---
_lx, _ly = _P2(-4, -30)
SL('Escada ↑ para os Túneis em Pentagrama (−1)', _ex - 6, _ey - 20, 'caverna_subida_m1', AF2, 'entrada da caverna · ponta sudeste do pentagrama')
_lx, _ly = _P2(30, 62)
SL('Caverna do Portão do Submundo (subsolo −2)', _lx, _ly + 6, 'caverna_portao_submundo', AF2, 'sob o pentagrama · Goblin Mago e Goblin Zumbi')
_lx, _ly = _P2(_rs + 4, -74)
_lx, _ly = _P2(_rs - 38, -66)
SL('Rio raso de almas', _lx, _ly, 'rio_almas', AF2, 'raso e caminhável · sem ponte')
_lx, _ly = _P2(_gs - 6, 52)
SL('Portão do Submundo', _lx, _ly + 4, 'portao_submundo', AF2, 'aberto pelos goblins · círculo ritual')

print('caverna -2: escada', (round(_ex), round(_ey)), 'eixo', (round(_ux, 3), round(_uy, 3)), 'area', round(CAVERNA2.area),
      'rio area', round(RIO2.area), 'almas', len(_almas), 'decoracoes', _deco, 'zumbis', _nz, 'magos', _nm,
      'portao', (round(_gcx), round(_gcy)), 'limites', [round(v) for v in CAVERNA2.bounds])

places['caverna_portao_submundo'] = {
    'nome': 'Caverna do Portão do Submundo (subsolo −2)', 'status': 'Parcial / com ressalva',
    'onde': f'Andar −2 do subsolo, sob os Túneis em Pentagrama (−1) do Forte de Madeira dos Goblins, acessada pela descida da ponta sudeste do pentagrama ({round(_ex)}, {round(_ey)}).',
    'oque': 'Aprovado em 21/12/2026: local bem sinistro, como se os goblins tivessem aberto um portão para o submundo; no estilo caverna, com um rio estranho, como se tivessem almas ali; o rio é raso, então o jogador anda em cima dele. Caverna de pedra escura cortada pelo rio raso de almas, que leva ao Portão do Submundo, com círculo ritual diante dele. Monstros: Goblins Magos e vários Goblins Zumbis. Na entrada, escada ↑ de volta aos Túneis em Pentagrama (−1).',
    'notas': 'Forma orgânica da caverna, dimensões, posição, traçado do rio, visual do portão e quantidades de monstros: Proposta minha. Loot do Goblin Mago e do Goblin Zumbi: A definir.',
    'mapa': 'Vista no andar −2: caverna irregular de pedra escura, escada ↑ na entrada, rio raso de almas (água espectral com vultos luminosos) atravessando a caverna sem ponte, e no fundo o Portão do Submundo de pedra negra com fenda abissal e círculo ritual; Goblins Zumbis espalhados e no rio, Goblins Magos junto ao círculo e ao portão.',
}
places['rio_almas'] = {
    'nome': 'Rio raso de almas (Caverna do Portão do Submundo, −2)', 'status': 'Parcial / com ressalva',
    'onde': 'Atravessa a Caverna do Portão do Submundo (subsolo −2) de ponta a ponta.',
    'oque': 'Aprovado em 21/12/2026: rio estranho, como se tivessem almas ali; raso, então o jogador anda em cima dele (sem ponte).', 'notas': 'Traçado, largura e visual: Proposta.', 'mapa': 'Faixa de água espectral com vultos luminosos (almas).',
}
places['portao_submundo'] = {
    'nome': 'Portão do Submundo (Caverna do Portão do Submundo, −2)', 'status': 'Parcial / com ressalva',
    'onde': 'No fundo da Caverna do Portão do Submundo (subsolo −2), na margem oposta do rio raso de almas.',
    'oque': 'Aprovado em 21/12/2026: como se os goblins tivessem aberto um portão para o submundo. Diante dele, círculo ritual.', 'notas': 'Visual e o que há além do portão: Proposta / A definir. Aprovado em 25/12/2026: 3 caixas clicáveis em frente ao portão (ver Três caixas clicáveis em frente ao Portão do Submundo).', 'mapa': 'Arco monumental de pedra negra com fenda abissal, degraus e círculo ritual; diante dele, 3 caixas clicáveis (25/12/2026).',
}
places['caixas_portao_submundo'] = {
    'nome': 'Três caixas clicáveis em frente ao Portão do Submundo (subsolo −2)', 'status': 'Parcial / com ressalva',
    'onde': f'Caverna do Portão do Submundo (subsolo −2), em frente ao Portão do Submundo, diante do círculo ritual (caixas em {", ".join(f"({x_}, {y_})" for x_, y_ in CAIXAS3)}; portão em ({round(_gcx)}, {round(_gcy)})).',
    'oque': 'Aprovado em 25/12/2026: 3 caixas clicáveis posicionadas em frente ao Portão do Submundo no subsolo −2. Cada caixa entrega um item ao clicar, uma vez por personagem (não repetível). 1ª caixa: 1 Essência do Submundo. 2ª caixa: Escudo Subrúneo (defesa 12). 3ª caixa: Grimório / livro mágico (nome, atributos e mecânica a definir). A Essência do Submundo tem duas rotas de uso separadas. Rota 1 — Talismã Oco: pode ser usada para preencher o Talismã Oco, no mesmo padrão do Líquido Vital e do Líquido Arcano; o talismã resultante e seu efeito estão A definir. Rota 2 — fusão direta com arma inicial (sem passar pelo Talismã Oco): Varinha Rabdi + Essência do Submundo → Varinha Rabdi do Submundo; Adaga Xira + Essência do Submundo → Adaga Xira do Submundo; Fenda + Essência do Submundo → Fenda do Submundo (as pedras arremessadas ganham o poder do submundo, ataque 7).',
    'notas': 'Posição exata das caixas e visual: Proposta minha. A 2ª caixa entrega o Escudo Subrúneo (defesa 12, aprovado em 25/12/2026). A 3ª caixa entrega um Grimório / livro mágico (nome, atributos e mecânica a definir), aprovado em 25/12/2026.',
    'mapa': 'Três caixas escuras com tampa arroxeada, lado a lado, diante do círculo ritual e do Portão do Submundo.',
}
places['caverna_subida_m1'] = {
    'nome': 'Escada ↑ da Caverna do Portão do Submundo para os Túneis em Pentagrama (−1)', 'status': 'Parcial / com ressalva',
    'onde': f'Entrada da Caverna do Portão do Submundo (andar −2), alinhada com a descida do −1 em ({round(_ex)}, {round(_ey)}).',
    'oque': 'Sobe de volta à ponta sudeste dos Túneis em Pentagrama (andar −1).', 'notas': 'Visual: Proposta.', 'mapa': 'Escada de pedra na entrada da caverna.',
}
