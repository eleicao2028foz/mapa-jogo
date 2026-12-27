# 27/12/2026 — Vinicyus: portões da Fortaleza Principal Goblin e 3 caixinhas do 2º Subsolo (−2).
# O lado da Torre Goblin 3 é o lado de cima do mapa (norte geográfico), que aparece embaixo no print
# porque a vista da fortaleza usa bearing 180. O lado direito do print, rumo à Torre Goblin 4, é o oeste.
import json, math

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
solids = data['solids']['features']
places = data['places']

FX, FY = -602.0, 188.0
ZF = 222.0
FORT = 'fortaleza_principal_orc'
T3 = (-600.0, 232.0)
T4 = (-911.0, 337.0)

MXL, MYL = 1/111320.0, 1/110574.0
OXL, OYL = 335.0, 275.0

def _xy(lon, lat):
    return lon / MXL + OXL, lat / MYL + OYL

def _bounds(feat):
    pts = [_xy(*q) for q in feat['geometry']['coordinates'][0]]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return min(xs), max(xs), min(ys), max(ys)

# Terreno para apoiar a rampa.
_terr = []
for feat in solids:
    p = feat['properties']
    if p.get('p') == 'montanha' and p.get('a') in (None, 0):
        _terr.append((Polygon([_xy(*q) for q in feat['geometry']['coordinates'][0]]), float(p['t'])))

def _top(x, y):
    pt = Point(x, y)
    hs = [t for poly, t in _terr if poly.contains(pt)]
    return max(hs) if hs else 204.0

# Remove a ponte aérea da Torre Goblin 3 até a fortaleza e a ponte que saía do centro rumo à Torre Goblin 4.
solids[:] = [f for f in solids if f['properties'].get('p') not in ('ponte_aerea_orc_3_fortaleza', 'ponte_aerea_orc_fortaleza_4')]

def _overlap(a0, a1, b0, b1):
    return min(a1, b1) - max(a0, b0) > 0.15

# Abre o portão no térreo da muralha voltada para a Torre Goblin 3 (norte geográfico).
GATE_N = (-604.3, -599.7)
keep = []
north_wall = None
west_wall = None
for feat in solids:
    p = feat['properties']
    if p.get('p') != FORT:
        keep.append(feat)
        continue
    x0, x1, y0, y1 = _bounds(feat)
    # muralha norte
    if p.get('c') == '#4e4742' and y0 > 204.5 and y1 < 209.2 and (x1 - x0) > 20:
        north_wall = (p['b'], p['t'], y0, y1)
        continue
    # ameias da muralha norte no vão do portão
    if p.get('c') == '#3c3632' and y0 > 205.5 and _overlap(x0, x1, GATE_N[0] - 0.2, GATE_N[1] + 0.2):
        continue
    # muralha oeste
    if p.get('c') == '#4e4742' and x0 < -627.2 and x1 < -624.8 and (y1 - y0) > 20:
        west_wall = (p['b'], p['t'], x0, x1)
        continue
    keep.append(feat)
solids[:] = keep

nb, nt, ny0, ny1 = north_wall
S(rect(-628.0, ny0, GATE_N[0], ny1), nb, nt, '#4e4742', 'montanha', FORT)
S(rect(GATE_N[1], ny0, -576.0, ny1), nb, nt, '#4e4742', 'montanha', FORT)
# portão norte: ombreiras e verga, vão aberto no térreo
S(rect(GATE_N[0] - 0.35, ny0 - 0.15, GATE_N[0] + 0.15, ny1 + 0.15), nb, nb + 5.2, '#2c2622', 'montanha', 'portao_norte_fortaleza_goblin')
S(rect(GATE_N[1] - 0.15, ny0 - 0.15, GATE_N[1] + 0.35, ny1 + 0.15), nb, nb + 5.2, '#2c2622', 'montanha', 'portao_norte_fortaleza_goblin')
S(rect(GATE_N[0] - 0.35, ny0 - 0.15, GATE_N[1] + 0.35, ny1 + 0.15), nb + 4.6, nb + 5.6, '#3a2e28', 'montanha', 'portao_norte_fortaleza_goblin')

wb, wt, wx0, wx1 = west_wall
GATE_W = (185.6, 190.4)
S(rect(wx0, 168.0, wx1, GATE_W[0]), wb, wt, '#4e4742', 'montanha', FORT)
S(rect(wx0, GATE_W[1], wx1, 208.0), wb, wt, '#4e4742', 'montanha', FORT)
S(rect(wx0 - 0.15, GATE_W[0] - 0.35, wx1 + 0.15, GATE_W[0] + 0.15), wb, wb + 5.2, '#2c2622', 'montanha', 'portao_oeste_fortaleza_goblin')
S(rect(wx0 - 0.15, GATE_W[1] - 0.15, wx1 + 0.15, GATE_W[1] + 0.35), wb, wb + 5.2, '#2c2622', 'montanha', 'portao_oeste_fortaleza_goblin')
S(rect(wx0 - 0.15, GATE_W[0] - 0.35, wx1 + 0.15, GATE_W[1] + 0.35), wb + 4.6, wb + 5.6, '#3a2e28', 'montanha', 'portao_oeste_fortaleza_goblin')

# Porta térrea da Torre Goblin 3 virada para o portão da fortaleza (face sul da torre).
S(rect(T3[0] - 1.5, T3[1] - 8.6 - 0.45, T3[0] + 1.5, T3[1] - 8.6 + 0.3), 204.6, 208.0, '#241c16', 'montanha', 'torre_orc_3')

# Rampa pelo chão, da porta térrea da Torre Goblin 3 até o portão da fortaleza.
y_start = T3[1] - 8.6 - 0.2
y_end = ny1 + 0.15
steps = 14
for i in range(steps):
    ya = y_start + (y_end - y_start) * i / steps
    yb = y_start + (y_end - y_start) * (i + 1) / steps
    ym = (ya + yb) / 2.0
    z = _top(-601.0, ym)
    S(rect(-603.1, min(ya, yb) - 0.05, -598.9, max(ya, yb) + 0.05), z, z + 0.45, '#b7a48a', 'montanha', 'caminho_torre3_portao_fortaleza')

# Degraus nas mudanças de nível da rampa, para não deixar vão entre os patamares.
_prev = None
for i in range(steps):
    ya = y_start + (y_end - y_start) * i / steps
    yb = y_start + (y_end - y_start) * (i + 1) / steps
    ym = (ya + yb) / 2.0
    z = _top(-601.0, ym)
    if _prev is not None and abs(z - _prev[1]) > 0.4:
        yj = ya
        zlo, zhi = sorted((_prev[1], z))
        S(rect(-603.1, yj - 0.35, -598.9, yj + 0.35), zlo, zhi + 0.45, '#a89878', 'montanha', 'caminho_torre3_portao_fortaleza')
    _prev = (ym, z)

# Ponte aérea da passarela da muralha oeste até o 3º andar da Torre Goblin 4, sem passar pelo castelinho.
def _ponte_entre(p, q, z1, z2, place, a0=0.4, a1_cut=9.2):
    x1, y1 = p
    x2, y2 = q
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy) or 1.0
    ux, uy = dx / dist, dy / dist
    px, py = -uy, ux
    a_end = dist - a1_cut
    n = max(4, int((a_end - a0) / 3.2))
    for i in range(n):
        t0 = a0 + (a_end - a0) * i / n
        t1 = a0 + (a_end - a0) * (i + 1) / n
        tm = (t0 + t1) / 2.0
        z = z1 + (z2 - z1) * (tm / dist)
        cx = x1 + ux * tm
        cy = y1 + uy * tm
        hl = (t1 - t0) / 2.0 + 0.12
        def corner(along, side):
            return (cx + ux * along + px * side, cy + uy * along + py * side)
        S([corner(-hl, 1.7), corner(hl, 1.7), corner(hl, -1.7), corner(-hl, -1.7)], z, z + 0.45, '#8a6236' if i % 2 == 0 else '#7a552e', 'montanha', place)
        for side in (-1.9, 1.9):
            out = side + (0.28 if side > 0 else -0.28)
            S([corner(-hl, side), corner(hl, side), corner(hl, out), corner(-hl, out)], z + 0.45, z + 1.7, '#d8c7a2', 'montanha', place)

z_wall_top = 234.5
z_t4 = _top(*T4) + 21.6
_ponte_entre((wx0 - 0.2, 188.0), T4, z_wall_top, z_t4, 'ponte_aerea_orc_fortaleza_4')

# Textos
ACESSO = (
    'Aprovado pelo Vinicyus em 27/12/2026: a entrada vinda da Torre Goblin 3 é por baixo, pelo térreo. '
    'Não há mais ponte aérea da Torre Goblin 3 para a fortaleza. Há um portão no térreo da muralha voltada para a Torre Goblin 3 '
    '(lado de baixo no print), e um caminho/rampa pelo chão liga a porta térrea da Torre Goblin 3 a esse portão. '
    'Na muralha do lado da Torre Goblin 4 (lado direito no print) há outro portão no térreo. '
    'A saída por cima para a Torre Goblin 4 é uma ponte aérea que sai do topo/adarve dessa muralha, sem encostar no castelinho central, e segue até o 3º andar da Torre Goblin 4. '
    'O castelinho central fica livre no meio do pátio, sem ponte encostando nele.'
)
fort = places[FORT]
fort['onde'] = 'No grande platô central do topo do maciço oeste. Entra-se por baixo, pelo portão térreo voltado para a Torre Goblin 3. A saída por cima para a Torre Goblin 4 sai do adarve da muralha desse lado.'
if 'ponte' in fort.get('oque', '').lower() or 'Ponte' in fort.get('oque', ''):
    pass
fort['oque'] = fort.get('oque', '') + ' ' + ACESSO

places['portao_norte_fortaleza_goblin'] = {
    'nome': 'Portão térreo da Fortaleza Principal Goblin · lado da Torre Goblin 3',
    'status': 'Aprovado',
    'andar': 'Superfície (0) · alto da montanha',
    'onde': 'Na muralha da Fortaleza Principal Goblin voltada para a Torre Goblin 3, embaixo no print.',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026: portão no térreo. O jogador entra na fortaleza por baixo, vindo da porta térrea da Torre Goblin 3 por um caminho/rampa pelo chão. A ponte aérea que passava por cima dessa muralha e batia no castelinho central foi removida.',
}
places['portao_oeste_fortaleza_goblin'] = {
    'nome': 'Portão térreo da Fortaleza Principal Goblin · lado da Torre Goblin 4',
    'status': 'Aprovado',
    'andar': 'Superfície (0) · alto da montanha',
    'onde': 'Na muralha da Fortaleza Principal Goblin do lado da Torre Goblin 4, à direita no print.',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026: portão no térreo desta muralha. A ponte aérea para a Torre Goblin 4 sai do topo/adarve desta muralha, não do castelinho central.',
}
places['caminho_torre3_portao_fortaleza'] = {
    'nome': 'Caminho pelo chão · Torre Goblin 3 → portão da Fortaleza Principal Goblin',
    'status': 'Aprovado',
    'andar': 'Superfície (0) · alto da montanha',
    'onde': 'Entre a porta térrea da Torre Goblin 3 e o portão térreo da Fortaleza Principal Goblin voltado para ela.',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026: passagem pelo chão, em rampa, ligando a porta térrea da Torre Goblin 3 ao portão térreo da fortaleza, sem vão flutuando e sem ponte aérea por cima.',
}
places['ponte_aerea_orc_3_fortaleza'] = {
    'nome': 'Acesso pelo chão · Torre Goblin 3 → Fortaleza Principal Goblin',
    'status': 'Aprovado',
    'andar': 'Térreo',
    'onde': 'Do térreo da Torre Goblin 3 ao portão térreo da Fortaleza Principal Goblin.',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026: esta ligação deixou de ser ponte aérea. O acesso é por baixo, pelo caminho no chão até o portão térreo da fortaleza.',
}
p4 = places['ponte_aerea_orc_fortaleza_4']
p4['nome'] = 'Ponte aérea · adarve da Fortaleza Principal Goblin → Torre Goblin 4'
p4['oque'] = 'Aprovado pelo Vinicyus em 27/12/2026: a ponte aérea para a Torre Goblin 4 sai do topo da muralha / passarela (adarve) do lado da Torre Goblin 4, e não do alto do castelinho central. Liga de forma contínua o adarve ao 3º andar da Torre Goblin 4. O castelinho central fica livre no meio do pátio.'
p4['onde'] = 'Do adarve da muralha da Fortaleza Principal Goblin, no lado da Torre Goblin 4, até o 3º andar da Torre Goblin 4.'

for lab in data['labels']:
    if lab.get('p') == 'ponte_aerea_orc_3_fortaleza':
        lab['t'] = 'Caminho pelo chão · Torre Goblin 3 → portão da Fortaleza'
        lab['p'] = 'caminho_torre3_portao_fortaleza'
        lab['sub'] = 'entrada por baixo · portão no térreo'
        lab['ll'] = ll(-601.0, 216.0)
    if lab.get('p') == 'ponte_aerea_orc_fortaleza_4':
        lab['t'] = 'Ponte aérea · adarve da Fortaleza → Torre Goblin 4'
        lab['sub'] = 'sai do topo da muralha · não passa pelo castelinho'

data['labels'].append({'t': 'Portão térreo', 'll': ll(-602.0, 210.2), 'p': 'portao_norte_fortaleza_goblin', 's': 'ok', 'sub': 'lado da Torre Goblin 3 · entrada por baixo'})
data['labels'].append({'t': 'Portão térreo', 'll': ll(-630.4, 188.0), 'p': 'portao_oeste_fortaleza_goblin', 's': 'ok', 'sub': 'lado da Torre Goblin 4 · ponte aérea sai do adarve'})
data['labels'].append({'t': 'Porta térrea', 'll': ll(-600.0, 221.6), 'p': 'torre_orc_3', 's': 'ok', 'sub': 'Torre Goblin 3 · virada para o portão da fortaleza'})

for key in ('torre_orc_3', 'torre_orc_3_terreo'):
    card = places.get(key)
    if card and 'porta térrea virada' not in card.get('oque', ''):
        card['oque'] = card.get('oque', '') + ' Aprovado pelo Vinicyus em 27/12/2026: a Torre Goblin 3 tem porta/saída térrea virada para o portão térreo da Fortaleza Principal Goblin, além da ponte aérea que chega da Torre Goblin 2 no 3º andar.'

for t in data.get('trajeto', []):
    if str(t.get('n')) == '32':
        t['t'] = 'Fortaleza Principal Goblin · entrada por baixo pelo portão térreo vindo da Torre Goblin 3 · ponte aérea do adarve para a Torre Goblin 4'

# 3 caixinhas no 2º Subsolo (−2), no lugar da caixinha única.
solids[:] = [f for f in solids if f['properties'].get('p') != 'caixa_quest_subsolo2_fortaleza']
data['subLabels'] = [l for l in data['subLabels'] if l.get('p') != 'caixa_quest_subsolo2_fortaleza']

A2 = -52
CX2, CY2 = FX + 8.0, FY + 1.0
BOXES = [
    ('caixa_quest_machado_labris', 'Machado Lábris', CX2 - 7.2, CY2 - 1.2, 'Ataque 18 · 2 mãos · 120 oz · Somente Knight'),
    ('caixa_quest_arco_drakon', 'Arco Drákon', CX2 - 3.6, CY2 - 1.2, 'Ataque 7 · alcance 6 SQM · 2 mãos · 55 oz · Somente Paladino'),
    ('caixa_quest_varinha_keraunos', 'Varinha Keraunós', CX2 + 0.0, CY2 - 1.2, 'Dano mágico 15..22 · 4 SQM · 1 mão com escudo · 11 mana · 32 oz · Somente Mago'),
]
ESCOLHA = 'O personagem só pode escolher 1 das 3 armas. Ao escolher uma, as outras duas travam para aquele personagem. Uma vez por personagem.'
for pid, nome, x, y, stats in BOXES:
    S(rect(x - 1.15, y - 0.8, x + 1.15, y + 0.8), 0.28, 1.25, '#6b4423', 'sub-paredes', pid, a=A2)
    S(rect(x - 1.25, y - 0.9, x + 1.25, y + 0.9), 1.25, 1.6, '#c4a15a', 'sub-paredes', pid, a=A2)
    places[pid] = {
        'nome': 'Caixinha de quest — ' + nome,
        'status': 'Aprovado',
        'andar': 'Fortaleza Principal Goblin · 2º Subsolo (−2)',
        'onde': 'Dentro da câmara redonda rústica do 2º Subsolo (−2) da Fortaleza Principal Goblin, lado a lado com as outras duas caixinhas.',
        'oque': 'Aprovado pelo Vinicyus em 27/12/2026: uma das 3 caixinhas de quest lado a lado. Recompensa: ' + nome + ' (' + stats + '). ' + ESCOLHA + ' Desafio alto, com Goblin Mago, Goblin Cavaleiro de Lobo e Goblin Esmagador.',
    }
    data['subLabels'].append({'t': nome, 'll': ll(x, y - 2.0), 'p': pid, 'a': A2, 'sub': '1 das 3 · escolha única', 'andar': 'Fortaleza Principal Goblin · 2º Subsolo (−2)'})

# Placa na frente das caixinhas.
PX, PY = CX2 - 3.6, CY2 - 4.0
S(rect(PX - 3.4, PY - 0.18, PX + 3.4, PY + 0.18), 0.28, 1.7, '#cbb892', 'sub-paredes', 'placa_escolha_armas_fortaleza', a=A2)
S(rect(PX - 0.12, PY - 0.12, PX + 0.12, PY + 0.12), 0.28, 0.7, '#5a4632', 'sub-paredes', 'placa_escolha_armas_fortaleza', a=A2)
places['placa_escolha_armas_fortaleza'] = {
    'nome': 'Placa das 3 caixinhas de quest · 2º Subsolo (−2)',
    'status': 'Aprovado',
    'andar': 'Fortaleza Principal Goblin · 2º Subsolo (−2)',
    'onde': 'Na frente das 3 caixinhas de quest, na câmara redonda rústica do 2º Subsolo (−2).',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026: ' + ESCOLHA + ' As 3 armas são Machado Lábris (Ataque 18, 2 mãos, 120 oz, Somente Knight), Arco Drákon (Ataque 7, alcance 6 SQM, 2 mãos, 55 oz, Somente Paladino) e Varinha Keraunós (dano mágico 15..22, 4 SQM, 1 mão com escudo, 11 mana, 32 oz, Somente Mago).',
}
data['subLabels'].append({'t': 'Escolha só 1 das 3 armas', 'll': ll(PX, PY - 1.3), 'p': 'placa_escolha_armas_fortaleza', 'a': A2, 'sub': 'as outras duas travam · 1× por personagem', 'andar': 'Fortaleza Principal Goblin · 2º Subsolo (−2)'})

if 'caixa_quest_subsolo2_fortaleza' in places:
    places['caixa_quest_subsolo2_fortaleza'] = {
        'nome': 'Caixinhas de quest — 2º Subsolo da Fortaleza Principal Goblin (−2)',
        'status': 'Aprovado',
        'andar': 'Fortaleza Principal Goblin · 2º Subsolo (−2)',
        'onde': 'Dentro da câmara redonda rústica do 2º Subsolo (−2) da Fortaleza Principal Goblin.',
        'oque': 'Aprovado pelo Vinicyus em 27/12/2026: são 3 caixinhas de quest lado a lado, com uma placa na frente. ' + ESCOLHA + ' Recompensas: Machado Lábris, Arco Drákon ou Varinha Keraunós.',
    }

sub2 = places.get('subsolo2_fortaleza_goblin')
if sub2:
    sub2['oque'] = (
        'Aprovado pelo Vinicyus em 27/12/2026: uma câmara redonda rústica escavada diretamente na rocha, diferente das câmaras de depósito de alvenaria do Subsolo (−1). '
        'Acesso pela escada de descida (−1 → −2) da câmara leste. Cada escada desce exatamente 1 andar. '
        'Monstros: Goblin Mago, Goblin Cavaleiro de Lobo e Goblin Esmagador. '
        'Há 3 caixinhas de quest lado a lado e uma placa na frente. ' + ESCOLHA + ' '
        'Armas: Machado Lábris (Ataque 18, 2 mãos, 120 oz, Somente Knight); Arco Drákon (Ataque 7, alcance 6 SQM, 2 mãos, 55 oz, Somente Paladino); Varinha Keraunós (dano mágico 15..22, 4 SQM, 1 mão com escudo, 11 mana, 32 oz, Somente Mago).'
    )

_mis = data['codex']['missoes']['itens']
_nome_cx = 'Caixinha de quest — 2º Subsolo da Fortaleza Principal Goblin (−2)'
_mis[:] = [e for e in _mis if e.get('nome') != _nome_cx and e.get('nome') != 'Caixinhas de quest — 2º Subsolo da Fortaleza Principal Goblin (−2)']
_mis.append({
    'nome': 'Caixinhas de quest — 2º Subsolo da Fortaleza Principal Goblin (−2)',
    'status': 'Aprovado',
    'alvo': 'placa_escolha_armas_fortaleza',
    'campos': [
        ['Onde', 'Dentro da câmara redonda rústica do 2º Subsolo (−2) da Fortaleza Principal Goblin'],
        ['Recompensa', 'Escolha de 1 entre: Machado Lábris (Ataque 18, 2 mãos, 120 oz, Somente Knight); Arco Drákon (Ataque 7, alcance 6 SQM, 2 mãos, 55 oz, Somente Paladino); Varinha Keraunós (dano mágico 15..22, 4 SQM, 1 mão com escudo, 11 mana, 32 oz, Somente Mago).'],
        ['Repetível?', 'Não repetível (1× por personagem)'],
        ['Detalhes e regras', 'Aprovado pelo Vinicyus em 27/12/2026: 3 caixinhas de quest lado a lado, com placa na frente. ' + ESCOLHA],
    ],
})

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zzzzzzz portoes fortaleza e 3 caixinhas')
