# 25/12/2026 — Vinicyus: maciço oeste, 7 Torres Goblin + Fortaleza Principal Goblin e pontes aéreas.
import json, math

ALTO = 'Superfície (0) · alto da montanha'
if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
solids = data['solids']['features']

def _hz(x, y):
    return _zt(x, y)

TORRES = [
    dict(n=1, nome='Torre Goblin 1', xy=(-512.0, 356.0), place='torre_orc_1',
         pisos=[(-19, 'torre_orc_1_terreo'), (-20, 'torre_orc_1_andar1'), (-21, 'torre_orc_1_andar2'), (-22, 'torre_orc_1_andar3')], quest=False),
    dict(n=2, nome='Torre Goblin 2', xy=(-575.0, 270.0), place='torre_orc_2',
         pisos=[(-23, 'torre_orc_2_terreo'), (-24, 'torre_orc_2_andar1'), (-25, 'torre_orc_2_andar2'), (-26, 'torre_orc_2_andar3')], quest=True),
    dict(n=3, nome='Torre Goblin 3', xy=(-600.0, 232.0), place='torre_orc_3',
         pisos=[(-27, 'torre_orc_3_terreo'), (-28, 'torre_orc_3_andar1'), (-29, 'torre_orc_3_andar2'), (-30, 'torre_orc_3_andar3')], quest=True),
    dict(n=4, nome='Torre Goblin 4', xy=(-911.0, 337.0), place='torre_orc_4',
         pisos=[(-31, 'torre_orc_4_terreo'), (-32, 'torre_orc_4_andar1'), (-33, 'torre_orc_4_andar2'), (-34, 'torre_orc_4_andar3')], quest=True),
    dict(n=5, nome='Torre Goblin 5', xy=(-932.0, 241.0), place='torre_orc_5',
         pisos=[(-35, 'torre_orc_5_terreo'), (-36, 'torre_orc_5_andar1'), (-37, 'torre_orc_5_andar2'), (-38, 'torre_orc_5_andar3')], quest=True),
    dict(n=6, nome='Torre Goblin 6', xy=(-1000.0, 280.0), place='torre_orc_6',
         pisos=[(-39, 'torre_orc_6_terreo'), (-40, 'torre_orc_6_andar1'), (-41, 'torre_orc_6_andar2'), (-42, 'torre_orc_6_andar3')], quest=True),
    dict(n=7, nome='Torre Goblin 7', xy=(-868.0, 426.0), place='torre_orc_7',
         pisos=[(-43, 'torre_orc_7_terreo'), (-44, 'torre_orc_7_andar1'), (-45, 'torre_orc_7_andar2'), (-46, 'torre_orc_7_andar3')], quest=True),
]
CONTEUDO = {
    2: '3 Pox Médias + 3 Mana Médias + 2 Antídotos',
    3: '15 Flechas Akída Resistentes + 10 Flechas Explosivas',
    4: '1 Talismã Vital + 2 Pox Médias',
    5: '1 Talismã Arcano + 2 Mana Médias',
    6: '5 Bombas de Presas + 3 Fogos Gregos + 10 Flechas Explosivas',
    7: 'A definir',
}
FORT = (-602.0, 188.0)
FORT_PLACE = 'fortaleza_principal_orc'

CAMINHO_ORC = [
    (-258.0, 326.0), (-284.0, 306.0), (-320.0, 320.0), (-360.0, 335.0),
    (-400.0, 348.0), (-440.0, 355.0), (-480.0, 358.0), (-512.0, 368.0),
]
_faixa(CAMINHO_ORC, 3.6, '#b7a48a', 'caminho_torre_orc_1', dz=0.4)

RAIO = 8.6
FAIXAS = [(0.0, 5.2, '#5c534c'), (5.2, 10.4, '#524a44'), (10.4, 15.6, '#48413c'), (15.6, 20.8, '#3e3834')]
TOPO_PONTE = 21.6

def _torre_ext(tx, ty, place):
    z0 = _hz(tx, ty)
    SG(Point(tx, ty).buffer(RAIO + 2.0, quad_segs=16), z0, z0 + 0.6, '#8d8680', 'montanha', place)
    for b, t, cor in FAIXAS:
        SG(Point(tx, ty).buffer(RAIO, quad_segs=16), z0 + 0.6 + b, z0 + 0.6 + t, cor, 'montanha', place)
        SG(Point(tx, ty).buffer(RAIO + 0.4, quad_segs=16).difference(Point(tx, ty).buffer(RAIO - 0.15, quad_segs=16)), z0 + 0.6 + t - 0.3, z0 + 0.6 + t + 0.15, '#cfc6b8', 'montanha', place)
    SG(Point(tx, ty).buffer(RAIO + 0.7, quad_segs=16), z0 + 21.4, z0 + 22.4, '#3a2e28', 'montanha', place)
    S(rect(tx - 1.5, ty + RAIO - 0.3, tx + 1.5, ty + RAIO + 0.45), z0 + 0.6, z0 + 4.0, '#241c16', 'montanha', place)

def _piso(tx, ty, a, place):
    disco = Point(tx, ty).buffer(RAIO - 0.8, quad_segs=16)
    FG(disco, 'sub-piso', place, a=a)
    SG(Point(tx, ty).buffer(RAIO + 0.55, quad_segs=16).difference(disco), 0, 4.4, '#4a433e', 'sub-paredes', place, a=a)

def _escada(x, y, a, place):
    for i in range(4):
        S(rect(x - 1.2, y - 1.5 + i * 0.75, x + 1.2, y - 0.85 + i * 0.75), 0, 0.25 * (i + 1), '#b8ab90' if i % 2 == 0 else '#a39a84', 'sub-escadas', place, a=a)

def _caixa(x, y, a, place):
    S(rect(x - 1.1, y - 0.8, x + 1.1, y + 0.8), 0, 1.0, '#6b4423', 'sub-paredes', place, a=a)
    S(rect(x - 1.2, y - 0.9, x + 1.2, y + 0.9), 1.0, 1.35, '#c4a15a', 'sub-paredes', place, a=a)

def _sl(t, x, y, p, a, sub, andar):
    data['subLabels'].append({'t': t, 'll': ll(x, y), 'p': p, 'a': a, 'sub': sub, 'andar': andar})

_ORC = 'Facção: Goblin. Os monstros e os stats dos Goblins ainda serão definidos (A definir).'
_ESC = 'São 4 pisos: térreo + 3 andares acima, com escadas internas de 1 em 1 andar.'
_PEN = 'Ao redor é penhasco/rochedo intransponível: não há caminho a pé no chão entre as torres nem até a fortaleza. A travessia é só pelas pontes aéreas do 3º andar (topo).'

for T in TORRES:
    tx, ty = T['xy']
    _torre_ext(tx, ty, T['place'])
    a0, p0 = T['pisos'][0]
    a1, p1 = T['pisos'][1]
    a2, p2 = T['pisos'][2]
    a3, p3 = T['pisos'][3]
    for a, pl in T['pisos']:
        _piso(tx, ty, a, pl)
    _escada(tx + 4.2, ty + 1.6, a0, p0)
    if T['quest']:
        _caixa(tx, ty - 1.2, a0, 'caixa_quest_torre_orc_%d' % T['n'])
    for a, pl in ((a1, p1), (a2, p2)):
        _escada(tx - 4.2, ty + 1.6, a, pl)
        _escada(tx + 4.2, ty + 1.6, a, pl)
    _escada(tx - 4.2, ty + 1.6, a3, p3)
    nome = T['nome']
    if T['n'] == 1:
        fluxo_t = 'Entrada pelo térreo, sem caixinha de quest. Sobe até o 3º andar e sai pela ponte aérea para a Torre Goblin 2.'
    elif T['n'] == 7:
        fluxo_t = 'O jogador chega sempre por cima, pela ponte aérea no 3º andar, e pode descer até o térreo, onde há 1 caixinha de quest (1× por personagem). Conteúdo da caixinha: A definir.'
    else:
        fluxo_t = 'O jogador chega sempre por cima, pela ponte aérea no 3º andar, e pode descer até o térreo, onde há 1 caixinha de quest (1× por personagem). Conteúdo aprovado pelo Vinicyus em 27/12/2026: ' + CONTEUDO[T['n']] + '.'
    places[T['place']] = {
        'nome': nome, 'status': 'Aprovado', 'andar': ALTO + ' · exterior da torre',
        'onde': ('No platô elevado ao norte da Torre Goblin 4, voltado para o mar, no maciço oeste.' if T['n'] == 7 else 'Num pico natural do maciço oeste da montanha, no lado oposto à Torre do Pico Nevado, a oeste da bifurcação em Y da Parede de ferro.'),
        'oque': 'Definido pelo Vinicyus em 25/12/2026: torre de 4 pisos (térreo + 3 andares acima) do domínio dos Goblins. ' + _ESC + ' ' + fluxo_t + ' ' + _PEN + ' ' + _ORC,
        'mapa': 'Arquitetura, altura e posição no pico: Proposta (ilustrativo). As 4 faixas externas marcam os 4 pisos.',
    }
    for pl, pn in ((p0, 'Térreo'), (p1, '1º andar'), (p2, '2º andar'), (p3, '3º andar (topo)')):
        places[pl] = {
            'nome': nome + ' — ' + pn, 'status': 'Aprovado', 'andar': nome + ' · ' + pn,
            'onde': pn + ' da ' + nome + ', no maciço oeste.',
            'oque': fluxo_t + ' Escadas internas ligam só o andar vizinho. ' + _ORC,
            'mapa': 'Planta interna: Proposta (ilustrativo).',
        }
    if T['quest']:
        places['caixa_quest_torre_orc_%d' % T['n']] = {
            'nome': 'Caixinha de quest — ' + nome, 'status': 'Aprovado', 'andar': nome + ' · Térreo',
            'onde': 'No térreo da ' + nome + '.',
            'oque': ('1 caixinha de quest no térreo, 1× por personagem. Conteúdo: A definir.' if T['n'] == 7 else 'Definido pelo Vinicyus em 25/12/2026: 1 caixinha de quest no térreo, 1× por personagem. Conteúdo aprovado pelo Vinicyus em 27/12/2026: ' + CONTEUDO[T['n']] + '.'),
            'mapa': 'Caixinha desenhada no térreo: Proposta (ilustrativo).',
        }
    data['labels'].append({'t': nome, 'll': ll(tx + 12, ty + 12), 'p': T['place'], 's': 'ok', 'sub': ALTO + ' · Goblins · 4 pisos · ponte aérea no topo'})
    tgt(T['place'], tx, ty, 17.2, pitch=58, bearing=180)
    for a, pl in T['pisos']:
        tgt(pl, tx, ty, 18.6, a=a, pitch=40, bearing=0)
    if T['quest']:
        tgt('caixa_quest_torre_orc_%d' % T['n'], tx, ty - 1.2, 19.0, a=a0, pitch=40, bearing=0)
    _sl('Térreo', tx, ty + 5.2, p0, a0, ('entrada · sem caixinha de quest' if T['n'] == 1 else '1 caixinha de quest · 1× por personagem'), nome + ' · Térreo')
    if T['n'] == 1:
        _sl('Entrada pelo térreo', tx, ty + RAIO - 1.0, p0, a0, 'sobe até o 3º andar', nome + ' · Térreo')
    else:
        _sl('Caixinha de quest', tx, ty - 1.2, 'caixa_quest_torre_orc_%d' % T['n'], a0, '1× por personagem · ' + CONTEUDO[T['n']], nome + ' · Térreo')
    _sl('Escada ↑ para o 1º andar', tx + 4.2, ty + 3.0, p1, a0, 'sobe 1 andar', nome + ' · Térreo')
    _sl('1º andar', tx, ty + 5.2, p1, a1, 'escadas de 1 em 1 andar', nome + ' · 1º andar')
    _sl('Escada ↓ para o térreo', tx - 4.2, ty + 3.0, p0, a1, 'desce 1 andar', nome + ' · 1º andar')
    _sl('Escada ↑ para o 2º andar', tx + 4.2, ty + 3.0, p2, a1, 'sobe 1 andar', nome + ' · 1º andar')
    _sl('2º andar', tx, ty + 5.2, p2, a2, 'escadas de 1 em 1 andar', nome + ' · 2º andar')
    _sl('Escada ↓ para o 1º andar', tx - 4.2, ty + 3.0, p1, a2, 'desce 1 andar', nome + ' · 2º andar')
    _sl('Escada ↑ para o 3º andar', tx + 4.2, ty + 3.0, p3, a2, 'sobe 1 andar', nome + ' · 2º andar')
    _sl('3º andar · topo', tx, ty + 5.2, p3, a3, 'ponte aérea', nome + ' · 3º andar (topo)')
    _sl('Escada ↓ para o 2º andar', tx - 4.2, ty + 3.0, p2, a3, 'desce 1 andar', nome + ' · 3º andar (topo)')
    _sl('Ponte aérea', tx + 3.6, ty - 2.4, p3, a3, 'sai do topo · atravessa o penhasco', nome + ' · 3º andar (topo)')
    data['andaresVista'].update({
        str(a0): nome + ' · Térreo' + (' · entrada · sem caixinha de quest' if T['n'] == 1 else ' · 1 caixinha de quest'),
        str(a1): nome + ' · 1º andar',
        str(a2): nome + ' · 2º andar',
        str(a3): nome + ' · 3º andar (topo) · ponte aérea',
    })
    data['torreOrc%dCentro' % T['n']] = ll(tx, ty)

fx, fy = FORT
zf = _hz(fx, fy)
S(rect(fx - 28, fy - 22, fx + 28, fy + 22), zf, zf + 1.2, '#8a8178', 'montanha', FORT_PLACE)
wall = 2.4
S(rect(fx - 26, fy - 20, fx + 26, fy - 20 + wall), zf + 1.2, zf + 12.5, '#4e4742', 'montanha', FORT_PLACE)
S(rect(fx - 26, fy + 20 - wall, fx + 26, fy + 20), zf + 1.2, zf + 12.5, '#4e4742', 'montanha', FORT_PLACE)
S(rect(fx - 26, fy - 20, fx - 26 + wall, fy + 20), zf + 1.2, zf + 12.5, '#4e4742', 'montanha', FORT_PLACE)
S(rect(fx + 26 - wall, fy - 20, fx + 26, fy + 20), zf + 1.2, zf + 12.5, '#4e4742', 'montanha', FORT_PLACE)
for i in range(-24, 25, 4):
    S(rect(fx + i - 0.8, fy - 20.3, fx + i + 0.8, fy - 18.8), zf + 12.5, zf + 14.2, '#3c3632', 'montanha', FORT_PLACE)
    S(rect(fx + i - 0.8, fy + 18.8, fx + i + 0.8, fy + 20.3), zf + 12.5, zf + 14.2, '#3c3632', 'montanha', FORT_PLACE)
for cx, cy in ((fx - 26, fy - 20), (fx + 26, fy - 20), (fx - 26, fy + 20), (fx + 26, fy + 20)):
    SG(Point(cx, cy).buffer(5.2, quad_segs=12), zf + 1.2, zf + 18.0, '#3f3935', 'montanha', FORT_PLACE)
    SG(Point(cx, cy).buffer(5.8, quad_segs=12), zf + 18.0, zf + 19.4, '#2c2622', 'montanha', FORT_PLACE)
S(rect(fx - 20, fy - 14, fx + 20, fy + 14), zf + 1.2, zf + 1.5, '#9a9084', 'montanha', FORT_PLACE)
S(rect(fx - 8, fy - 6, fx + 8, fy + 6), zf + 18.5, zf + 20.2, '#6a5a48', 'montanha', FORT_PLACE)
places[FORT_PLACE] = {
    'nome': 'Fortaleza Principal Goblin', 'status': 'Aprovado', 'andar': ALTO,
    'onde': 'No grande platô central do topo do maciço oeste. Liga-se à Torre Goblin 3 e à Torre Goblin 4 pelas pontes aéreas.',
    'oque': 'Definido pelo Vinicyus em 25/12/2026: Fortaleza Principal no platô central. A silhueta e a muralha externa estão no mapa. O interior fica vazio: A definir (em desenvolvimento). ' + _PEN + ' ' + _ORC,
    'mapa': 'Silhueta, muralha e posição: Proposta (ilustrativo). Interior vazio, A definir (em desenvolvimento).',
}
data['labels'].append({'t': 'Fortaleza Principal Goblin', 'll': ll(fx, fy + 30), 'p': FORT_PLACE, 's': 'ok', 'sub': ALTO + ' · interior vazio · A definir (em desenvolvimento)'})
data['labels'].append({'t': 'Interior: A definir (em desenvolvimento)', 'll': ll(fx, fy - 28), 'p': FORT_PLACE, 's': 'prop', 'sub': 'pátio vazio por enquanto'})
tgt(FORT_PLACE, fx, fy, 16.6, pitch=55, bearing=180)
data['fortalezaOrcCentro'] = ll(fx, fy)

def _ponte(p, q, nome, place):
    x1, y1 = p
    x2, y2 = q
    z1 = _hz(x1, y1) + TOPO_PONTE
    z2 = _hz(x2, y2) + TOPO_PONTE
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy) or 1.0
    ux, uy = dx / dist, dy / dist
    px, py = -uy, ux
    a0 = 9.2
    a1 = dist - 9.2
    if a1 <= a0:
        a0, a1 = dist * 0.25, dist * 0.75
    n = max(4, int((a1 - a0) / 3.2))
    for i in range(n):
        t0 = a0 + (a1 - a0) * i / n
        t1 = a0 + (a1 - a0) * (i + 1) / n
        tm = (t0 + t1) / 2.0
        z = z1 + (z2 - z1) * (tm / dist)
        cx = x1 + ux * tm
        cy = y1 + uy * tm
        hl = (t1 - t0) / 2.0 + 0.15
        def corner(along, side):
            return (cx + ux * along + px * side, cy + uy * along + py * side)
        S([corner(-hl, 1.7), corner(hl, 1.7), corner(hl, -1.7), corner(-hl, -1.7)], z, z + 0.45, '#8a6236' if i % 2 == 0 else '#7a552e', 'montanha', place)
        for side in (-1.9, 1.9):
            out = side + (0.28 if side > 0 else -0.28)
            S([corner(-hl, side), corner(hl, side), corner(hl, out), corner(-hl, out)], z + 0.45, z + 1.7, '#d8c7a2', 'montanha', place)
        if i % 2 == 0:
            for side in (-1.9, 1.9):
                sx, sy = cx + px * side, cy + py * side
                S(rect(sx - 0.22, sy - 0.22, sx + 0.22, sy + 0.22), z - 1.6, z + 2.3, '#5a4632', 'montanha', place)
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    data['labels'].append({'t': nome, 'll': ll(mx, my), 'p': place, 's': 'ok', 'sub': 'Ponte aérea no 3º andar (topo) · sobre o penhasco'})
    tgt(place, mx, my, 16.8, pitch=62, bearing=180)
    places[place] = {
        'nome': nome, 'status': 'Aprovado', 'andar': '3º andar (topo) das torres',
        'onde': 'Suspensa sobre o penhasco entre os picos do maciço oeste.',
        'oque': 'Definido pelo Vinicyus em 25/12/2026: a ponte aérea é construída no último andar (3º andar / topo) e liga o topo de uma construção ao topo da próxima. ' + _PEN,
        'mapa': 'Tabuado suspenso, guarda-corpos e postes: Proposta (ilustrativo).',
    }

for p, q, nome, place in [
    (TORRES[0]['xy'], TORRES[1]['xy'], 'Ponte aérea · Torre Goblin 1 → Torre Goblin 2', 'ponte_aerea_orc_1_2'),
    (TORRES[1]['xy'], TORRES[2]['xy'], 'Ponte aérea · Torre Goblin 2 → Torre Goblin 3', 'ponte_aerea_orc_2_3'),
    (TORRES[2]['xy'], FORT, 'Ponte aérea · Torre Goblin 3 → Fortaleza Principal Goblin', 'ponte_aerea_orc_3_fortaleza'),
    (FORT, TORRES[3]['xy'], 'Ponte aérea · Fortaleza Principal Goblin → Torre Goblin 4', 'ponte_aerea_orc_fortaleza_4'),
    (TORRES[3]['xy'], TORRES[4]['xy'], 'Ponte aérea · Torre Goblin 4 → Torre Goblin 5', 'ponte_aerea_orc_4_5'),
    (TORRES[4]['xy'], TORRES[5]['xy'], 'Ponte aérea · Torre Goblin 5 → Torre Goblin 6', 'ponte_aerea_orc_5_6'),
    (TORRES[3]['xy'], TORRES[6]['xy'], 'Ponte aérea · Torre Goblin 4 → Torre Goblin 7', 'ponte_aerea_orc_4_7'),
]:
    _ponte(p, q, nome, place)

places['caminho_torre_orc_1'] = {
    'nome': 'Caminho da bifurcação até a Torre Goblin 1', 'status': 'Aprovado', 'andar': ALTO,
    'onde': 'Sai da bifurcação em Y da Parede de ferro e segue para o oeste, até a Torre Goblin 1, primeiro pico da cadeia oeste.',
    'oque': 'Definido pelo Vinicyus em 25/12/2026: da bifurcação em Y (Parede de ferro), um caminho para o oeste leva até a Torre Goblin 1. Dali em diante a passagem entre torres e fortaleza é só pelas pontes aéreas do topo.',
    'mapa': 'Traçado: Proposta (ilustrativo).',
}
places['penhasco_macico_oeste'] = {
    'nome': 'Penhascos do maciço oeste', 'status': 'Aprovado', 'andar': ALTO,
    'onde': 'Ao redor das 7 Torres Goblin e da Fortaleza Principal Goblin.',
    'oque': _PEN,
    'mapa': 'Os penhascos são o próprio relevo da serra. Não foi desenhado caminho a pé entre as torres.',
}
data['labels'].append({'t': 'Caminho até a Torre Goblin 1', 'll': ll(-390, 360), 'p': 'caminho_torre_orc_1', 's': 'ok', 'sub': ALTO + ' · da bifurcação da Parede de ferro, para o oeste'})
data['labels'].append({'t': 'Penhasco intransponível', 'll': ll(-740, 250), 'p': 'penhasco_macico_oeste', 's': 'ok', 'sub': 'sem caminho a pé entre as torres · só pontes aéreas'})
tgt('caminho_torre_orc_1', -390, 345, 16.4, pitch=55, bearing=180)
data['rotas']['features'].append({'type': 'Feature', 'properties': {'ramo': 'ferro'}, 'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in CAMINHO_ORC]}})

data['trajeto'] = [t for t in data['trajeto'] if str(t.get('n')) not in [str(i) for i in range(28, 37)]]
for n, x, y, t, p in [
    ('28', -360, 335, 'Caminho oeste até a Torre Goblin 1', 'caminho_torre_orc_1'),
    ('29', -512, 356, 'Torre Goblin 1 · entrada pelo térreo', 'torre_orc_1'),
    ('30', -575, 270, 'Torre Goblin 2 · chegada pelo topo · caixinha no térreo', 'torre_orc_2'),
    ('31', -600, 232, 'Torre Goblin 3 · chegada pelo topo · caixinha no térreo', 'torre_orc_3'),
    ('32', -602, 188, 'Fortaleza Principal Goblin · interior A definir', 'fortaleza_principal_orc'),
    ('33', -911, 337, 'Torre Goblin 4 · chegada pelo topo · caixinha no térreo', 'torre_orc_4'),
    ('34', -932, 241, 'Torre Goblin 5 · chegada pelo topo · caixinha no térreo', 'torre_orc_5'),
    ('35', -1000, 280, 'Torre Goblin 6 · chegada pelo topo · caixinha no térreo', 'torre_orc_6'),
    ('36', -868, 426, 'Torre Goblin 7 · chegada pelo topo · caixinha no térreo (conteúdo A definir)', 'torre_orc_7'),
]:
    data['trajeto'].append({'n': n, 'll': ll(x, y), 't': t, 'andar': ALTO, 'ramo': 'ferro', 'p': p})


# Códex de Missões: conteúdo aprovado das 5 caixinhas
_mis = data['codex']['missoes']['itens']
for _n in (2, 3, 4, 5, 6, 7):
    _nome_m = 'Caixinha de quest — Torre Goblin %d' % _n
    _mis[:] = [e for e in _mis if e.get('nome') != _nome_m]
    _mis.append({
        'nome': _nome_m,
        'status': 'Aprovado',
        'alvo': 'caixa_quest_torre_orc_%d' % _n,
        'campos': [
            ['Onde', 'Térreo da Torre Goblin %d, no maciço oeste' % _n],
            ['Recompensa', CONTEUDO[_n]],
            ['Repetível?', 'Não repetível (1× por personagem)'],
            ['Detalhes e regras', ('Pedido do Vinicyus em 27/12/2026: 1 caixinha de quest no térreo da Torre Goblin 7, 1× por personagem. Conteúdo: A definir.' if _n == 7 else 'Aprovado pelo Vinicyus em 27/12/2026: a caixinha de quest no térreo da Torre Goblin %d dá ' % _n + CONTEUDO[_n] + '. É 1× por personagem.')],
        ],
    })

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zzz torres orc e fortaleza')
