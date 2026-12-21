# 21/12/2026 — aprovado pelo Vinicyus: grande forte circular de madeira no coração da Floresta do leste (círculo marrom
# desenhado por ele entre as duas trilhas secundárias que descem para as aldeias do sul), com 2 portões (oeste e leste)
# ligados às trilhas, Goblin Lanceiro, Goblin Fundeiro e Goblin Guerreiro espalhados (sem Goblin Arqueiro) e um buraco grande
# no centro que desce ao subsolo −1: rede de túneis em estilo teia de aranha, com os mesmos goblins e 1 descida para o −2
# (a elaborar depois). Posição exata, medidas, traçado da teia e visual: Proposta minha.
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

# ================= SUBSOLO −1: túneis em teia de aranha =================
AF = -1
TEIA_RAIOS = 8
TEIA_ANEIS = (48.0, 82.0, 116.0)
TEIA_CENTRO_R = 26.0
_angs = [2 * math.pi * i / TEIA_RAIOS + math.pi / TEIA_RAIOS for i in range(TEIA_RAIOS)]
_partes = [_PTF(_fx, _fy).buffer(TEIA_CENTRO_R, 40)]
for a in _angs:
    _partes.append(_LSF([(_fx, _fy), (_fx + math.cos(a) * (TEIA_ANEIS[-1] + 4), _fy + math.sin(a) * (TEIA_ANEIS[-1] + 4))]).buffer(4.0, cap_style=1))
for R in TEIA_ANEIS:
    _partes.append(_PTF(_fx, _fy).buffer(R + 3.6, 96).difference(_PTF(_fx, _fy).buffer(R - 3.6, 96)))
    for a in _angs:   # pequenas câmaras nos cruzamentos
        _partes.append(_PTF(_fx + math.cos(a) * R, _fy + math.sin(a) * R).buffer(6.5, 16))
# descida para o −2: câmara numa ponta da teia (raio sudeste), a elaborar depois
_a_desc = _angs[7]
DESC2 = (_fx + math.cos(_a_desc) * (TEIA_ANEIS[-1] + 4), _fy + math.sin(_a_desc) * (TEIA_ANEIS[-1] + 4))
_partes.append(_PTF(*DESC2).buffer(11.0, 24))
TEIA = _uuf(_partes).buffer(0)
_paredes_teia = TEIA.buffer(3.4, join_style=1).difference(TEIA)
FG(TEIA, 'sub-piso', 'tuneis_teia_goblins', a=AF)
SG(_paredes_teia, 0, 6.5, '#5a4a38', 'sub-paredes', 'tuneis_teia_goblins', a=AF)
SG(_paredes_teia.buffer(-1.0).intersection(_paredes_teia), 6.5, 7.0, '#463a2c', 'sub-paredes', 'tuneis_teia_goblins', a=AF)
# escoras de madeira nos cruzamentos
for R in TEIA_ANEIS:
    for a in _angs:
        for side in (-1, 1):
            px = _fx + math.cos(a) * R - math.sin(a) * side * 5.6; py = _fy + math.sin(a) * R + math.cos(a) * side * 5.6
            if TEIA.contains(_PTF(px, py)):
                continue
            S(circ(px, py, 0.5, 6), 0, 6.3, '#5e3d20', 'sub-paredes', 'tuneis_teia_goblins', a=AF)
# subida central de volta à superfície (escada sob o buraco)
for i in range(6):
    yy = _fy - 14 + i * 2.2
    SG(_LSF([(_fx - 3.2, yy), (_fx + 3.2, yy)]).buffer(0.8, cap_style=2), 0, 0.35 * (i + 1), '#8f8677' if i % 2 == 0 else '#7f7669', 'sub-escadas', 'teia_subida_forte', a=AF)
SL('Escada ↑ para o forte de madeira (superfície)', _fx, _fy + 4, 'teia_subida_forte', AF, 'buraco central do forte')
# descida para o −2
FG(_PTF(*DESC2).buffer(5.0, 16), 'sub-poco', 'teia_descida_m2', a=AF)
for i in range(5):
    SG(_LSF([(DESC2[0] - 3.5, DESC2[1] - 4 + i * 1.8), (DESC2[0] + 3.5, DESC2[1] - 4 + i * 1.8)]).buffer(0.7, cap_style=2), 0, max(0.2, 2.2 - i * 0.42), '#7f7669', 'sub-escadas', 'teia_descida_m2', a=AF)
SL('Descida ↓ para o −2 (a elaborar depois)', DESC2[0], DESC2[1] + 8, 'teia_descida_m2', AF, 'ponta sudeste da teia')
SL('Túneis em Teia de Aranha (subsolo −1)', _fx, _fy + TEIA_CENTRO_R + 8, 'tuneis_teia_goblins', AF, 'sob o forte de madeira · Goblin Lanceiro, Fundeiro e Guerreiro')
# goblins ilustrativos no subsolo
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
for i, a in enumerate(_angs):
    for j, R in enumerate(TEIA_ANEIS):
        am = a + math.pi / TEIA_RAIOS
        x, y = _fx + math.cos(am) * R, _fy + math.sin(am) * R
        _gob_sub(x, y, ['L', 'F', 'G'][(i + j) % 3]); _cnt += 1
    rm = (TEIA_ANEIS[i % 2] + TEIA_ANEIS[i % 2 + 1]) / 2
    _gob_sub(_fx + math.cos(a) * rm + 1.5, _fy + math.sin(a) * rm, ['F', 'L', 'G', 'L'][i % 4]); _cnt += 1
for a in (0.6, 2.6, 4.2):
    _gob_sub(_fx + math.cos(a) * 19, _fy + math.sin(a) * 19, 'G'); _cnt += 1

print('forte de madeira: centro', FORTE_C, 'raio', FORTE_R, 'portoes', (round(_gw[0]), round(_gw[1])), (round(_ge[0]), round(_ge[1])),
      'ligacoes', (round(_pw[0]), round(_pw[1])), (round(_pe[0]), round(_pe[1])), 'arvores removidas', _rem,
      'descida -2', (round(DESC2[0]), round(DESC2[1])), 'goblins teia', _cnt, 'trilha oeste?', _oeste_tr.centroid.x < _fx)

places['forte_madeira_goblins'] = {
    'nome': 'Forte de Madeira dos Goblins (superfície)', 'status': 'Parcial / com ressalva',
    'onde': f'Coração da Floresta do leste, entre as duas trilhas secundárias que descem para as aldeias do sul (centro em {round(_fx)}, {round(_fy)}).',
    'oque': 'Aprovado em 21/12/2026: grande forte circular de muro de madeira (paliçada alta de troncos reforçados), com 2 portões de madeira (oeste e leste) ligados às trilhas dos dois lados. Dentro ficam espalhados Goblin Lanceiro, Goblin Fundeiro e Goblin Guerreiro (sem Goblin Arqueiro). No meio há um buraco grande que dá para o subsolo −1 (túneis em teia de aranha).',
    'notas': 'Local marcado pelo Vinicyus com um círculo marrom no mapa 3D. “o globin arqueiro” não fica aqui (“espalhado esses goblins ai... menos o arqueiro”). Posição exata, medidas, ligações e visual: Proposta minha. Quantidades de goblins: A definir.',
    'mapa': 'Visual Proposta: paliçada circular de troncos com pontas, cintas de reforço, 2 portões com torres-poste e tochas, pátio de terra batida com fogueiras e buraco central escuro com borda de madeira e escada.',
}
places['tuneis_teia_goblins'] = {
    'nome': 'Túneis em Teia de Aranha (subsolo −1, sob o forte de madeira)', 'status': 'Parcial / com ressalva',
    'onde': f'Andar −1 do subsolo, sob o Forte de Madeira dos Goblins (centro em {round(_fx)}, {round(_fy)}), descendo pelo buraco central do forte.',
    'oque': 'Aprovado em 21/12/2026: no subsolo, rede de túneis no estilo teia de aranha. Goblin Lanceiro, Goblin Fundeiro e Goblin Guerreiro espalhados (sem Goblin Arqueiro). Há 1 descida para o −2, que será elaborada depois.',
    'notas': 'Traçado (sala central + 8 corredores radiais + 3 anéis), posição da descida para o −2 e visual: Proposta minha. O −2 ainda não foi elaborado.',
    'mapa': 'Vista no andar −1: sala central sob o buraco com escada de volta à superfície, 8 raios e 3 anéis formando a teia; descida para o −2 na ponta sudeste.',
}
places['teia_subida_forte'] = {
    'nome': 'Escada ↑ dos túneis em teia para o forte (superfície)', 'status': 'Parcial / com ressalva',
    'onde': 'Sala central dos túneis em teia de aranha (andar −1), sob o buraco central do forte.',
    'oque': 'Sobe pelo buraco central do Forte de Madeira dos Goblins até a superfície.', 'notas': 'Visual: Proposta.', 'mapa': 'Escada rústica na sala central.',
}
places['teia_descida_m2'] = {
    'nome': 'Descida ↓ para o −2 (túneis em teia de aranha)', 'status': 'Parcial / com ressalva',
    'onde': f'Ponta sudeste da rede de túneis em teia de aranha (andar −1), em ({round(DESC2[0])}, {round(DESC2[1])}).',
    'oque': 'Aprovado em 21/12/2026: há mais uma descida (para o −2); “terá mais uma decisão e depois elaboramos ela como será”.', 'notas': 'O −2 ainda não foi elaborado. Posição: Proposta.', 'mapa': 'Poço escuro com degraus numa câmara na ponta sudeste da teia.',
}
