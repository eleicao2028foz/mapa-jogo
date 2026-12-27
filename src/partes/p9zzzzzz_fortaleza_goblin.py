# 27/12/2026 — Vinicyus: estrutura inicial da Fortaleza Principal Goblin.
# Castelinho central de 4 andares, pátio com Goblin Fundeiro, Goblin Lanceiro e Goblin Guerreiro,
# muralhas com Goblin Arqueiro e Goblin Incendiário, e 5 escadas para o Subsolo (−1).
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
solids = data['solids']['features']
places = data['places']

FX, FY = -602.0, 188.0
ZF = 222.0
PATIO = ZF + 1.5
MURO = ZF + 12.5
FORT = 'fortaleza_principal_orc'
CAST = 'castelinho_fortaleza_goblin'
PISOS = [
    (-47, CAST + '_terreo', 'Térreo'),
    (-48, CAST + '_andar1', '1º andar'),
    (-49, CAST + '_andar2', '2º andar'),
    (-50, CAST + '_andar3', '3º andar'),
]
ALTO = 'Superfície (0) · alto da montanha'

# Tira o bloco solto que ficava no meio do pátio, substituído pelo castelinho.
solids[:] = [f for f in solids if not (
    f['properties'].get('p') == FORT and f['properties'].get('c') == '#6a5a48'
    and abs(float(f['properties'].get('b', 0)) - 240.5) < 0.05
)]

# Castelinho central, menor que o pátio e centrado em (−602, 188).
KX0, KX1 = FX - 7.0, FX + 7.0
KY0, KY1 = FY - 5.5, FY + 5.5
faixas = [
    (0.0, 5.2, '#5a5048'),
    (5.2, 10.4, '#524840'),
    (10.4, 15.6, '#4a413a'),
    (15.6, 21.2, '#433b35'),
]
S(rect(KX0 - 1.1, KY0 - 1.1, KX1 + 1.1, KY1 + 1.1), PATIO, PATIO + 0.45, '#8d8478', 'montanha', CAST)
for b, t, cor in faixas:
    S(rect(KX0, KY0, KX1, KY1), PATIO + 0.45 + b, PATIO + 0.45 + t, cor, 'montanha', CAST)
    S(rect(KX0 - 0.35, KY0 - 0.35, KX1 + 0.35, KY1 + 0.35), PATIO + 0.45 + t - 0.28, PATIO + 0.45 + t + 0.12, '#cfc6b8', 'montanha', CAST)
# torreões de canto do castelinho
for cx, cy in ((KX0, KY0), (KX1, KY0), (KX0, KY1), (KX1, KY1)):
    SG(Point(cx, cy).buffer(1.7, quad_segs=10), PATIO + 0.45, PATIO + 23.4, '#3c3530', 'montanha', CAST)
    SG(Point(cx, cy).buffer(2.05, quad_segs=10), PATIO + 23.4, PATIO + 24.5, '#2a2420', 'montanha', CAST)
# ameias e cobertura
topo = PATIO + 0.45 + 21.2
S(rect(KX0 - 0.5, KY0 - 0.5, KX1 + 0.5, KY1 + 0.5), topo, topo + 0.7, '#3a322c', 'montanha', CAST)
for i in range(-6, 7, 3):
    S(rect(FX + i - 0.55, KY0 - 0.7, FX + i + 0.55, KY0 - 0.15), topo + 0.7, topo + 2.0, '#2f2925', 'montanha', CAST)
    S(rect(FX + i - 0.55, KY1 + 0.15, FX + i + 0.55, KY1 + 0.7), topo + 0.7, topo + 2.0, '#2f2925', 'montanha', CAST)
S(rect(FX - 1.3, KY0 - 0.15, FX + 1.3, KY0 + 0.35), PATIO + 0.45, PATIO + 3.6, '#241c16', 'montanha', CAST)

def _escada_sup(x, y, place):
    for i in range(4):
        S(rect(x - 1.15, y - 1.35 + i * 0.7, x + 1.15, y - 0.75 + i * 0.7), PATIO, PATIO + 0.22 * (i + 1), '#b8ab90' if i % 2 == 0 else '#a39a84', 'montanha', place)

def _escada_int(x, y, a, place):
    for i in range(4):
        S(rect(x - 1.15, y - 1.35 + i * 0.7, x + 1.15, y - 0.75 + i * 0.7), 0, 0.22 * (i + 1), '#b8ab90' if i % 2 == 0 else '#a39a84', 'sub-escadas', place, a=a)

# 4 escadas sob as torres de canto, um pouco para dentro do pátio.
CANTOS = [
    ('sudoeste', FX - 26, FY - 20, FX - 21.2, FY - 15.4),
    ('sudeste', FX + 26, FY - 20, FX + 21.2, FY - 15.4),
    ('noroeste', FX - 26, FY + 20, FX - 21.2, FY + 15.4),
    ('nordeste', FX + 26, FY + 20, FX + 21.2, FY + 15.4),
]
ESC_TXT = 'Cada escada desce exatamente 1 andar, do térreo para o Subsolo (−1) da Fortaleza Principal Goblin. No Subsolo (−1) ficam Goblin Fundeiro, Goblin Lanceiro, Goblin Guerreiro e Goblin Cavaleiro de Lobo.'
for nome, cx, cy, sx, sy in CANTOS:
    pid = 'escada_subsolo_fortaleza_' + nome
    _escada_sup(sx, sy, pid)
    places[pid] = {
        'nome': 'Escada para o Subsolo (−1) · torre de canto ' + nome,
        'status': 'Aprovado',
        'andar': ALTO + ' · pátio da Fortaleza Principal Goblin',
        'onde': 'Debaixo da torre de canto ' + nome + ' da muralha da Fortaleza Principal Goblin.',
        'oque': 'Definido pelo Vinicyus em 27/12/2026: 1 das 5 escadas de descida para o Subsolo (−1), debaixo desta torre de canto. ' + ESC_TXT,
        'mapa': 'Posição da escada junto à torre de canto: ilustrativa.',
    }
    data['labels'].append({'t': 'Escada ↓ Subsolo (−1)', 'll': ll(sx, sy - 2.2), 'p': pid, 's': 'ok', 'sub': 'torre de canto ' + nome + ' · desce 1 andar'})

# Interiores do castelinho.
IX0, IX1 = FX - 5.6, FX + 5.6
IY0, IY1 = FY - 4.2, FY + 4.2
for idx, (a, pid, pn) in enumerate(PISOS):
    FG(box(IX0, IY0, IX1, IY1), 'sub-piso', pid, a=a)
    SG(box(IX0 - 0.7, IY0 - 0.7, IX1 + 0.7, IY1 + 0.7).difference(box(IX0, IY0, IX1, IY1)), 0, 4.2, '#4a433e', 'sub-paredes', pid, a=a)
    if idx < 3:
        _escada_int(FX + 3.2, FY + 1.6, a, pid)
    if idx > 0:
        _escada_int(FX - 3.2, FY + 1.6, a, pid)

_escada_int(FX, FY - 1.5, -47, 'escada_subsolo_fortaleza_centro')
places['escada_subsolo_fortaleza_centro'] = {
    'nome': 'Escada para o Subsolo (−1) · térreo do castelinho central',
    'status': 'Aprovado',
    'andar': 'Castelinho da Fortaleza Goblin · Térreo',
    'onde': 'No térreo do castelinho central, bem no meio da Fortaleza Principal Goblin.',
    'oque': 'Definido pelo Vinicyus em 27/12/2026: 1 das 5 escadas de descida para o Subsolo (−1), no térreo do castelinho central, bem no meio. ' + ESC_TXT,
    'mapa': 'Escada no meio do térreo do castelinho.',
}

def _sl(t, x, y, p, a, sub, andar):
    data['subLabels'].append({'t': t, 'll': ll(x, y), 'p': p, 'a': a, 'sub': sub, 'andar': andar})

_sl('Térreo do castelinho', FX, FY + 3.2, CAST + '_terreo', -47, '4 andares · térreo, 1º, 2º e 3º', 'Castelinho da Fortaleza Goblin · Térreo')
_sl('Escada ↓ Subsolo (−1)', FX, FY - 3.3, 'escada_subsolo_fortaleza_centro', -47, 'desce 1 andar · Goblin Fundeiro, Goblin Lanceiro, Goblin Guerreiro e Goblin Cavaleiro de Lobo', 'Castelinho da Fortaleza Goblin · Térreo')
_sl('Escada ↑ para o 1º andar', FX + 3.2, FY + 2.6, CAST + '_andar1', -47, 'sobe 1 andar', 'Castelinho da Fortaleza Goblin · Térreo')
_sl('1º andar', FX, FY + 3.2, CAST + '_andar1', -48, 'conteúdo interno A definir', 'Castelinho da Fortaleza Goblin · 1º andar')
_sl('Escada ↓ para o térreo', FX - 3.2, FY + 2.6, CAST + '_terreo', -48, 'desce 1 andar', 'Castelinho da Fortaleza Goblin · 1º andar')
_sl('Escada ↑ para o 2º andar', FX + 3.2, FY + 2.6, CAST + '_andar2', -48, 'sobe 1 andar', 'Castelinho da Fortaleza Goblin · 1º andar')
_sl('2º andar', FX, FY + 3.2, CAST + '_andar2', -49, 'conteúdo interno A definir', 'Castelinho da Fortaleza Goblin · 2º andar')
_sl('Escada ↓ para o 1º andar', FX - 3.2, FY + 2.6, CAST + '_andar1', -49, 'desce 1 andar', 'Castelinho da Fortaleza Goblin · 2º andar')
_sl('Escada ↑ para o 3º andar', FX + 3.2, FY + 2.6, CAST + '_andar3', -49, 'sobe 1 andar', 'Castelinho da Fortaleza Goblin · 2º andar')
_sl('3º andar', FX, FY + 3.2, CAST + '_andar3', -50, 'conteúdo interno A definir', 'Castelinho da Fortaleza Goblin · 3º andar')
_sl('Escada ↓ para o 2º andar', FX - 3.2, FY + 2.6, CAST + '_andar2', -50, 'desce 1 andar', 'Castelinho da Fortaleza Goblin · 3º andar')

data['andaresVista'].update({
    '-47': 'Castelinho da Fortaleza Goblin · Térreo',
    '-48': 'Castelinho da Fortaleza Goblin · 1º andar',
    '-49': 'Castelinho da Fortaleza Goblin · 2º andar',
    '-50': 'Castelinho da Fortaleza Goblin · 3º andar',
})
data['castelinhoFortalezaCentro'] = ll(FX, FY)

# Figuras de superfície.
def _goblin(x, y, z, place, cor='#4d6b3c'):
    S(circ(x, y, 0.62, 7), z, z + 1.55, cor, 'montanha', place)
    S(circ(x, y, 0.4, 7), z + 1.55, z + 2.15, '#3d6b3a', 'montanha', place)

def _guerreiro(x, y, z, place):
    S(circ(x, y, 0.78, 7), z, z + 1.8, '#4a6238', 'montanha', place)
    S(circ(x, y, 0.48, 7), z + 1.8, z + 2.5, '#355c32', 'montanha', place)
    S(rect(x - 1.15, y - 0.18, x - 0.7, y + 0.55), z + 0.7, z + 1.7, '#8a8174', 'montanha', place)

def _cavaleiro(x, y, z, place):
    S(rect(x - 1.7, y - 0.55, x + 1.5, y + 0.55), z, z + 1.15, '#6b6258', 'montanha', place)
    S(circ(x + 1.55, y, 0.42, 7), z + 0.7, z + 1.55, '#5c554c', 'montanha', place)
    S(circ(x - 0.15, y, 0.42, 7), z + 1.15, z + 2.35, '#3d6b3a', 'montanha', place)

def _arqueiro(x, y, z, place):
    _goblin(x, y, z, place, '#3f6848')
    S(rect(x + 0.55, y - 0.7, x + 0.78, y + 0.7), z + 0.8, z + 2.0, '#6b4a2a', 'montanha', place)

def _mago(x, y, z, place):
    S(circ(x, y, 0.62, 7), z, z + 1.6, '#3d4f78', 'montanha', place)
    S(circ(x, y, 0.38, 7), z + 1.6, z + 2.25, '#2c3c62', 'montanha', place)
    S(rect(x + 0.55, y - 0.08, x + 0.72, y + 1.15), z + 0.2, z + 2.3, '#c4b48a', 'montanha', place)

def _zumbi(x, y, z, place):
    S(circ(x, y, 0.62, 7), z, z + 1.5, '#6d7a62', 'montanha', place)
    S(circ(x, y, 0.38, 7), z + 1.5, z + 2.05, '#8a9178', 'montanha', place)

def _incendiario(x, y, z, place):
    _goblin(x, y, z, place, '#6a4a32')
    S(circ(x + 0.7, y + 0.15, 0.28, 6), z + 1.15, z + 1.7, '#d06a28', 'montanha', place)

# Cartões clicáveis dos goblins que ainda não tinham lugar próprio.
def _card_mon(pid, nome, onde, oque):
    if pid not in places:
        places[pid] = {'nome': nome, 'status': 'Aprovado', 'andar': ALTO, 'onde': onde, 'oque': oque}

_card_mon('mon_Goblin Guerreiro', 'Goblin Guerreiro', 'Pátio térreo da Fortaleza Principal Goblin, entre outros locais já aprovados.',
          'Definido pelo Vinicyus em 27/12/2026: fica espalhado no pátio térreo da Fortaleza Principal Goblin, junto com os outros Goblins de superfície. O Goblin comum não fica neste pátio.')
_card_mon('mon_Goblin Arqueiro', 'Goblin Arqueiro', 'Em cima das muralhas da Fortaleza Principal Goblin, entre outros locais já aprovados.',
          'Definido pelo Vinicyus em 27/12/2026: fica em cima das muralhas da Fortaleza Principal Goblin, junto com o Goblin Incendiário. Não fica no pátio térreo.')


# Pátio: todos os outros tipos de Goblin de superfície, sem o Goblin comum.
PATIO_UNIDADES = [
    ('Goblin Guerreiro', 'mon_Goblin Guerreiro', _guerreiro, [(-614.5, 181.0), (-609.0, 176.5), (-590.5, 181.5), (-595.5, 196.5), (-612.0, 195.0)]),
    ('Goblin Lanceiro', 'mon_Goblin Lanceiro', _goblin, [(-614.0, 192.5), (-590.0, 193.5), (-598.0, 177.5), (-616.5, 188.5)]),
    ('Goblin Fundeiro', 'mon_Goblin Fundeiro', _goblin, [(-588.0, 188.0), (-602.0, 176.0), (-608.0, 179.0), (-594.0, 197.0), (-617.5, 183.5)]),
]
for nome, pid, draw, pts in PATIO_UNIDADES:
    for x, y in pts:
        draw(x, y, PATIO, pid)
        data['labels'].append({'t': nome, 'll': ll(x, y - 1.7), 'p': pid, 's': 'ok', 'sub': 'pátio térreo da Fortaleza Principal Goblin'})

# Muralhas: arqueiros e incendiários no adarve.
MUROS = [
    ('Goblin Arqueiro', 'mon_Goblin Arqueiro', _arqueiro, [(-618.0, 169.2), (-606.0, 169.2), (-586.0, 169.2), (-626.8, 182.0), (-577.2, 194.0), (-612.0, 206.8), (-590.0, 206.8)]),
    ('Goblin Incendiário', 'mon_Goblin Incendiário', _incendiario, [(-612.0, 169.2), (-592.0, 169.2), (-626.8, 194.0), (-577.2, 182.0), (-602.0, 206.8), (-584.0, 206.8)]),
]
for nome, pid, draw, pts in MUROS:
    for x, y in pts:
        draw(x, y, MURO, pid)
        data['labels'].append({'t': nome, 'll': ll(x, y), 'p': pid, 's': 'ok', 'sub': 'em cima da muralha · Fortaleza Principal Goblin'})

DESC_FORT = (
    'Definido pelo Vinicyus em 27/12/2026: a Fortaleza Principal Goblin tem pátio térreo, muralhas com 4 torres de canto e, bem no meio do pátio, um castelinho central de 4 andares (térreo, 1º andar, 2º andar e 3º andar). '
    'No pátio térreo ficam espalhados, de forma variada, Goblin Fundeiro, Goblin Lanceiro e Goblin Guerreiro. Não ficam no pátio o Goblin Zumbi, o Goblin Mago, o Goblin Cavaleiro de Lobo, o Goblin Esmagador, o Goblin Arqueiro nem o Goblin Incendiário. '
    'Em cima das muralhas ficam Goblin Arqueiro e Goblin Incendiário, patrulhando os panos da muralha. '
    'Há 5 escadas de descida para o Subsolo (−1): 1 debaixo de cada uma das 4 torres de canto da muralha e 1 no térreo do castelinho central, bem no meio. Cada escada desce exatamente 1 andar. '
    'Monstros e conteúdo interno dos andares superiores do castelinho: A definir. No Subsolo (−1) ficam Goblin Fundeiro, Goblin Lanceiro, Goblin Guerreiro e Goblin Cavaleiro de Lobo. '
    'Ao redor é penhasco/rochedo intransponível: não há caminho a pé no chão entre as torres nem até a fortaleza. A travessia é só pelas pontes aéreas do 3º andar (topo). Facção: Goblin.'
)
places[FORT] = {
    'nome': 'Fortaleza Principal Goblin',
    'status': 'Aprovado',
    'andar': ALTO,
    'onde': 'No grande platô central do topo do maciço oeste. Liga-se à Torre Goblin 3 e à Torre Goblin 4 pelas pontes aéreas.',
    'oque': DESC_FORT,
    'mapa': 'Silhueta, muralha, castelinho central e posições dos Goblins: ilustrativos. Estrutura inicial definida pelo Vinicyus em 27/12/2026.',
}
places[CAST] = {
    'nome': 'Castelinho da Fortaleza Goblin',
    'status': 'Aprovado',
    'andar': ALTO + ' · centro do pátio',
    'onde': 'Bem no meio do pátio da Fortaleza Principal Goblin, em (−602, 188).',
    'oque': 'Definido pelo Vinicyus em 27/12/2026: castelinho central de 4 andares (térreo, 1º andar, 2º andar e 3º andar), menor que o perímetro da muralha e centralizado no pátio. Monstros e conteúdo interno dos andares superiores: A definir. No térreo, bem no meio, há 1 escada que desce 1 andar para o Subsolo (−1). No Subsolo (−1) ficam Goblin Fundeiro, Goblin Lanceiro, Goblin Guerreiro e Goblin Cavaleiro de Lobo.',
    'mapa': 'Volume do castelinho: ilustrativo.',
}
for a, pid, pn in PISOS:
    extra = ' No térreo, bem no meio, há 1 escada que desce 1 andar para o Subsolo (−1) da fortaleza. No Subsolo (−1) ficam Goblin Fundeiro, Goblin Lanceiro, Goblin Guerreiro e Goblin Cavaleiro de Lobo.' if pn == 'Térreo' else ' Monstros e conteúdo interno deste andar: A definir.'
    places[pid] = {
        'nome': 'Castelinho da Fortaleza Goblin — ' + pn,
        'status': 'Aprovado',
        'andar': 'Castelinho da Fortaleza Goblin · ' + pn,
        'onde': pn + ' do castelinho central, bem no meio do pátio da Fortaleza Principal Goblin.',
        'oque': 'Definido pelo Vinicyus em 27/12/2026: o castelinho central tem 4 andares (térreo, 1º andar, 2º andar e 3º andar). Escadas internas ligam só o andar vizinho.' + extra,
        'mapa': 'Planta interna ilustrativa.',
    }

for lab in data['labels']:
    if lab.get('p') == FORT and lab.get('t') == 'Fortaleza Principal Goblin':
        lab['sub'] = ALTO + ' · castelinho central de 4 andares · 5 escadas para o Subsolo (−1)'
    if lab.get('p') == FORT and lab.get('t') == 'Interior: A definir (em desenvolvimento)':
        lab['t'] = 'Castelinho da Fortaleza Goblin'
        lab['p'] = CAST
        lab['s'] = 'ok'
        lab['sub'] = '4 andares · térreo, 1º, 2º e 3º · no meio do pátio'

for t in data['trajeto']:
    if str(t.get('n')) == '32':
        t['t'] = 'Fortaleza Principal Goblin · castelinho central de 4 andares · 5 escadas para o Subsolo (−1)'

nota_patio = ' Definido pelo Vinicyus em 27/12/2026: também fica espalhado no pátio térreo da Fortaleza Principal Goblin, junto com Goblin Fundeiro, Goblin Lanceiro e Goblin Guerreiro.'
nota_muro = ' Definido pelo Vinicyus em 27/12/2026: também fica em cima das muralhas da Fortaleza Principal Goblin, junto com o Goblin Incendiário.'
nota_ambos_arq = ' Definido pelo Vinicyus em 27/12/2026: também fica em cima das muralhas da Fortaleza Principal Goblin, junto com o Goblin Incendiário. Não fica no pátio térreo.'
nota_inc = ' Definido pelo Vinicyus em 27/12/2026: também fica em cima das muralhas da Fortaleza Principal Goblin, junto com o Goblin Arqueiro. Não fica no pátio térreo.'
for e in data['codex']['monstros']['itens']:
    nome = e.get('nome')
    extra = None
    if nome == 'Goblin Guerreiro':
        extra = nota_patio + ' Também fica no Subsolo (−1) da Fortaleza Principal Goblin, junto com Goblin Lanceiro e Goblin Cavaleiro de Lobo.' 
    elif nome == 'Goblin Lanceiro':
        extra = nota_patio + ' No Subsolo (−1) da Fortaleza Principal Goblin também ficam Goblin Fundeiro, Goblin Lanceiro, Goblin Guerreiro e Goblin Cavaleiro de Lobo.'
    elif nome == 'Goblin Fundeiro':
        extra = nota_patio + ' Também fica no Subsolo (−1) da Fortaleza Principal Goblin, junto com Goblin Lanceiro, Goblin Guerreiro e Goblin Cavaleiro de Lobo.'
    elif nome == 'Goblin Cavaleiro de Lobo':
        extra = ' Definido pelo Vinicyus em 27/12/2026: fica no Subsolo (−1) da Fortaleza Principal Goblin, junto com Goblin Lanceiro e Goblin Guerreiro. Não fica no pátio térreo.' 
    elif nome == 'Goblin Arqueiro':
        extra = nota_ambos_arq
    elif nome == 'Goblin Incendiário':
        extra = nota_inc
    if not extra:
        continue
    for campo in e.get('campos', []):
        if campo[0] == 'Local' and 'Fortaleza Principal Goblin' not in campo[1]:
            campo[1] = campo[1] + extra


# Subsolo (−1) da fortaleza: câmaras de depósito ligadas por corredores, sob as 5 escadas.
SUB = 'subsolo_fortaleza_goblin'
A_SUB = -51
SUB2 = 'subsolo2_fortaleza_goblin'
A_SUB2 = -52

CAMARAS = [
    ('sudoeste', FX - 26.2, FY - 19.2, FX - 14.0, FY - 8.2),
    ('sudeste', FX + 14.0, FY - 19.2, FX + 26.2, FY - 8.2),
    ('noroeste', FX - 26.2, FY + 8.2, FX - 14.0, FY + 19.2),
    ('nordeste', FX + 14.0, FY + 8.2, FX + 26.2, FY + 19.2),
    ('oeste', FX - 26.2, FY - 5.2, FX - 14.0, FY + 5.2),
    ('leste', FX + 14.0, FY - 5.2, FX + 26.2, FY + 5.2),
    ('central', FX - 7.2, FY - 6.4, FX + 7.2, FY + 6.4),
]
CORREDORES = [
    (FX - 15.2, FY - 15.2, FX - 6.0, FY - 12.2),   # sudoeste -> sul
    (FX + 6.0, FY - 15.2, FX + 15.2, FY - 12.2),
    (FX - 15.2, FY + 12.2, FX - 6.0, FY + 15.2),
    (FX + 6.0, FY + 12.2, FX + 15.2, FY + 15.2),
    (FX - 22.0, FY - 9.4, FX - 19.0, FY - 4.0),    # laterais
    (FX - 22.0, FY + 4.0, FX - 19.0, FY + 9.4),
    (FX + 19.0, FY - 9.4, FX + 22.0, FY - 4.0),
    (FX + 19.0, FY + 4.0, FX + 22.0, FY + 9.4),
    (FX - 15.2, FY - 1.5, FX - 6.0, FY + 1.5),     # oeste/leste -> centro
    (FX + 6.0, FY - 1.5, FX + 15.2, FY + 1.5),
    (FX - 1.5, FY - 13.8, FX + 1.5, FY - 5.2),     # eixo sul-norte até o centro
    (FX - 1.5, FY + 5.2, FX + 1.5, FY + 13.8),
    (FX - 8.0, FY - 15.2, FX + 8.0, FY - 12.2),
    (FX - 8.0, FY + 12.2, FX + 8.0, FY + 15.2),
]
chao = unary_union([box(*c[1:]) for c in CAMARAS] + [box(*c) for c in CORREDORES])
FG(chao, 'sub-piso', SUB, a=A_SUB)
SG(chao.buffer(0.75, join_style=2).difference(chao), 0, 3.4, '#3f3935', 'sub-paredes', SUB, a=A_SUB)

def _caixote(x, y, a, place):
    S(rect(x - 0.7, y - 0.55, x + 0.7, y + 0.55), 0, 0.9, '#7a5a32', 'sub-paredes', place, a=a)
    S(rect(x - 0.55, y - 0.4, x + 0.55, y + 0.4), 0.9, 1.55, '#8d6a3c', 'sub-paredes', place, a=a)

for nome, x0, y0, x1, y1 in CAMARAS:
    _caixote(x0 + 1.6, y1 - 1.5, A_SUB, SUB)
    _caixote(x1 - 1.6, y0 + 1.5, A_SUB, SUB)
    _sl('Depósito · ' + nome, (x0 + x1) / 2, y1 - 0.4, SUB, A_SUB, 'câmara de armazém', 'Fortaleza Principal Goblin · Subsolo (−1)')

for nome, cx, cy, sx, sy in CANTOS:
    _escada_int(sx, sy, A_SUB, 'escada_subsolo_fortaleza_' + nome)
    _sl('Escada ↑ para o pátio', sx, sy + 2.2, 'escada_subsolo_fortaleza_' + nome, A_SUB, 'sobe 1 andar · torre de canto ' + nome, 'Fortaleza Principal Goblin · Subsolo (−1)')
_escada_int(FX, FY - 1.2, A_SUB, 'escada_subsolo_fortaleza_centro')
_sl('Escada ↑ para o térreo do castelinho', FX, FY - 3.4, 'escada_subsolo_fortaleza_centro', A_SUB, 'sobe 1 andar · bem no meio', 'Fortaleza Principal Goblin · Subsolo (−1)')

# 1 escada −1 → −2, na câmara leste.
DX, DY = FX + 20.2, FY + 2.4
_escada_int(DX, DY, A_SUB, 'escada_subsolo2_fortaleza')
places['escada_subsolo2_fortaleza'] = {
    'nome': 'Escada para o 2º Subsolo da Fortaleza Principal Goblin (−2)',
    'status': 'Aprovado',
    'andar': 'Fortaleza Principal Goblin · Subsolo (−1)',
    'onde': 'Na câmara leste de depósito do Subsolo (−1) da Fortaleza Principal Goblin.',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026: 1 escada de descida do Subsolo (−1) para o 2º Subsolo (−2). Cada escada desce exatamente 1 andar. O 2º Subsolo (−2) é uma câmara redonda rústica escavada na rocha, com Goblin Mago, Goblin Cavaleiro de Lobo e Goblin Esmagador, e 1 caixinha de quest (1× por personagem; recompensa A definir).',
    'mapa': 'Posição da escada na câmara leste: ilustrativa.',
}
_sl('Escada ↓ 2º Subsolo (−2)', DX, DY - 2.2, 'escada_subsolo2_fortaleza', A_SUB, 'desce 1 andar · câmara redonda rústica', 'Fortaleza Principal Goblin · Subsolo (−1)')

def _sub_goblin(x, y, place, cor):
    S(circ(x, y, 0.62, 7), 0, 1.55, cor, 'sub-paredes', place, a=A_SUB)
    S(circ(x, y, 0.4, 7), 1.55, 2.15, '#3d6b3a', 'sub-paredes', place, a=A_SUB)

def _sub_guerreiro(x, y, place):
    S(circ(x, y, 0.78, 7), 0, 1.8, '#4a6238', 'sub-paredes', place, a=A_SUB)
    S(circ(x, y, 0.48, 7), 1.8, 2.5, '#355c32', 'sub-paredes', place, a=A_SUB)

def _sub_cavaleiro(x, y, place):
    S(rect(x - 1.7, y - 0.55, x + 1.5, y + 0.55), 0, 1.15, '#6b6258', 'sub-paredes', place, a=A_SUB)
    S(circ(x + 1.55, y, 0.42, 7), 0.7, 1.55, '#5c554c', 'sub-paredes', place, a=A_SUB)
    S(circ(x - 0.15, y, 0.42, 7), 1.15, 2.35, '#3d6b3a', 'sub-paredes', place, a=A_SUB)

SUB_UNIDADES = [
    ('Goblin Fundeiro', 'mon_Goblin Fundeiro', lambda x, y: _sub_goblin(x, y, 'mon_Goblin Fundeiro', '#5a7040'), [(FX - 20.0, FY - 1.0), (FX + 18.5, FY - 13.5), (FX - 18.5, FY + 13.0)]),
    ('Goblin Lanceiro', 'mon_Goblin Lanceiro', lambda x, y: _sub_goblin(x, y, 'mon_Goblin Lanceiro', '#4d6b3c'), [(FX - 18.5, FY - 13.2), (FX + 20.0, FY + 13.2), (FX - 4.0, FY + 2.4)]),
    ('Goblin Guerreiro', 'mon_Goblin Guerreiro', lambda x, y: _sub_guerreiro(x, y, 'mon_Goblin Guerreiro'), [(FX - 22.0, FY + 1.6), (FX + 22.0, FY - 1.4), (FX + 4.0, FY + 2.2), (FX - 20.0, FY + 15.0)]),
    ('Goblin Cavaleiro de Lobo', 'mon_Goblin Cavaleiro de Lobo', lambda x, y: _sub_cavaleiro(x, y, 'mon_Goblin Cavaleiro de Lobo'), [(FX + 18.5, FY + 14.6), (FX - 4.2, FY - 2.6), (FX + 20.5, FY + 0.6)]),
]
for nome, pid, draw, pts in SUB_UNIDADES:
    for x, y in pts:
        draw(x, y)
        _sl(nome, x, y - 1.7, pid, A_SUB, 'Subsolo (−1) da Fortaleza Principal Goblin', 'Fortaleza Principal Goblin · Subsolo (−1)')

places[SUB] = {
    'nome': 'Subsolo da Fortaleza Principal Goblin (−1)',
    'status': 'Aprovado',
    'andar': 'Fortaleza Principal Goblin · Subsolo (−1)',
    'onde': 'Subsolo (−1) abaixo da Fortaleza Principal Goblin, no grande platô central do maciço oeste.',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026: o Subsolo (−1) tem várias câmaras no estilo de depósitos/armazéns, interligadas por corredores sob a fortaleza, conectadas às 5 escadas que descem do térreo (4 sob as torres de canto + 1 no térreo do castelinho central). Cada escada desce exatamente 1 andar. No Subsolo (−1) ficam Goblin Fundeiro, Goblin Lanceiro, Goblin Guerreiro e Goblin Cavaleiro de Lobo. Na câmara leste há 1 escada de descida para o 2º Subsolo (−2). O 2º Subsolo (−2) é uma câmara redonda rústica escavada na rocha, com Goblin Mago, Goblin Cavaleiro de Lobo e Goblin Esmagador, e 1 caixinha de quest (1× por personagem; recompensa A definir). A planta das câmaras é ilustrativa.',
    'mapa': 'Planta das câmaras, corredores e posições dos Goblins: ilustrativas.',
}
data['andaresVista']['-51'] = 'Fortaleza Principal Goblin · Subsolo (−1) · depósitos'

# 2º Subsolo (−2): câmara redonda rústica escavada na rocha.
CX2, CY2, R2 = FX + 8.0, FY + 1.0, 17.5
rocha = Point(CX2, CY2).buffer(R2, quad_segs=18)
# contorno irregular para parecer escavado na pedra
rocha = rocha.buffer(0.6, quad_segs=8).buffer(-0.6, quad_segs=8)
SG(rocha, 0, 0.28, '#7a7062', 'sub-paredes', SUB2, a=A_SUB2)
SG(rocha.buffer(1.3, quad_segs=12).difference(rocha), 0, 3.8, '#5a5348', 'sub-paredes', SUB2, a=A_SUB2)
# blocos de pedra rústica na borda
for i, ang in enumerate(range(0, 360, 40)):
    rx = CX2 + (R2 - 1.1) * math.cos(math.radians(ang))
    ry = CY2 + (R2 - 1.1) * math.sin(math.radians(ang))
    SG(Point(rx, ry).buffer(1.15 + (i % 3) * 0.15, quad_segs=6), 0.2, 1.3 + (i % 2) * 0.4, '#6a6256' if i % 2 == 0 else '#4e4940', 'sub-paredes', SUB2, a=A_SUB2)

_escada_int(DX, DY, A_SUB2, 'escada_subsolo2_fortaleza')
_sl('Escada ↑ para o Subsolo (−1)', DX, DY - 2.3, 'escada_subsolo2_fortaleza', A_SUB2, 'sobe 1 andar · câmara leste do −1', 'Fortaleza Principal Goblin · 2º Subsolo (−2)')
_sl('Câmara redonda rústica', CX2, CY2 + 6.5, SUB2, A_SUB2, 'escavada na rocha', 'Fortaleza Principal Goblin · 2º Subsolo (−2)')

def _mago2(x, y):
    S(circ(x, y, 0.62, 7), 0.28, 1.85, '#3d4f78', 'sub-paredes', 'mon_Goblin Mago', a=A_SUB2)
    S(circ(x, y, 0.38, 7), 1.85, 2.5, '#2c3c62', 'sub-paredes', 'mon_Goblin Mago', a=A_SUB2)
    S(rect(x + 0.55, y - 0.08, x + 0.72, y + 1.15), 0.4, 2.5, '#c4b48a', 'sub-paredes', 'mon_Goblin Mago', a=A_SUB2)

def _cavaleiro2(x, y):
    S(rect(x - 1.7, y - 0.55, x + 1.5, y + 0.55), 0.28, 1.4, '#6b6258', 'sub-paredes', 'mon_Goblin Cavaleiro de Lobo', a=A_SUB2)
    S(circ(x + 1.55, y, 0.42, 7), 0.9, 1.8, '#5c554c', 'sub-paredes', 'mon_Goblin Cavaleiro de Lobo', a=A_SUB2)
    S(circ(x - 0.15, y, 0.42, 7), 1.4, 2.6, '#3d6b3a', 'sub-paredes', 'mon_Goblin Cavaleiro de Lobo', a=A_SUB2)

def _esmagador2(x, y):
    S(circ(x, y, 0.85, 8), 0.28, 2.3, '#6a4a32', 'sub-paredes', 'mon_Goblin Esmagador', a=A_SUB2)
    S(circ(x, y, 0.5, 8), 2.3, 3.1, '#3d6b3a', 'sub-paredes', 'mon_Goblin Esmagador', a=A_SUB2)
    S(rect(x + 0.7, y - 0.18, x + 1.8, y + 0.18), 1.5, 1.9, '#5a4632', 'sub-paredes', 'mon_Goblin Esmagador', a=A_SUB2)

if 'mon_Goblin Mago' not in places:
    places['mon_Goblin Mago'] = {
        'nome': 'Goblin Mago', 'status': 'Aprovado', 'andar': 'Fortaleza Principal Goblin · 2º Subsolo (−2)',
        'onde': 'Câmara redonda rústica do 2º Subsolo (−2) da Fortaleza Principal Goblin.',
        'oque': 'Aprovado pelo Vinicyus em 27/12/2026: fica no 2º Subsolo (−2) da Fortaleza Principal Goblin, junto com Goblin Cavaleiro de Lobo e Goblin Esmagador.',
    }

for nome, draw, pts in [
    ('Goblin Mago', _mago2, [(CX2 - 6.5, CY2 + 3.5), (CX2 - 2.0, CY2 - 6.0)]),
    ('Goblin Cavaleiro de Lobo', _cavaleiro2, [(CX2 + 5.5, CY2 - 5.0), (CX2 - 8.0, CY2 - 2.0)]),
    ('Goblin Esmagador', _esmagador2, [(CX2 - 1.5, CY2 + 4.5), (CX2 + 3.0, CY2 + 1.0)]),
]:
    pid = 'mon_' + nome
    for x, y in pts:
        draw(x, y)
        _sl(nome, x, y - 1.8, pid, A_SUB2, '2º Subsolo (−2) · câmara redonda rústica', 'Fortaleza Principal Goblin · 2º Subsolo (−2)')

QX, QY = CX2 - 3.5, CY2 + 0.4
CAIXA = 'caixa_quest_subsolo2_fortaleza'
S(rect(QX - 1.1, QY - 0.8, QX + 1.1, QY + 0.8), 0.28, 1.25, '#6b4423', 'sub-paredes', CAIXA, a=A_SUB2)
S(rect(QX - 1.2, QY - 0.9, QX + 1.2, QY + 0.9), 1.25, 1.6, '#c4a15a', 'sub-paredes', CAIXA, a=A_SUB2)
places[CAIXA] = {
    'nome': 'Caixinha de quest — 2º Subsolo da Fortaleza Principal Goblin (−2)',
    'status': 'Aprovado',
    'andar': 'Fortaleza Principal Goblin · 2º Subsolo (−2)',
    'onde': 'Dentro da câmara redonda rústica do 2º Subsolo (−2) da Fortaleza Principal Goblin.',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026: 1 caixinha de quest dentro da câmara redonda rústica do 2º Subsolo (−2). Uma vez por personagem. Desafio alto, com Goblin Mago, Goblin Cavaleiro de Lobo e Goblin Esmagador. Recompensa: A definir.',
    'mapa': 'Posição da caixinha na câmara: ilustrativa.',
}
_sl('Caixinha de quest', QX, QY - 2.0, CAIXA, A_SUB2, '1× por personagem · recompensa A definir', 'Fortaleza Principal Goblin · 2º Subsolo (−2)')

places[SUB2] = {
    'nome': '2º Subsolo da Fortaleza Principal Goblin (−2)',
    'status': 'Aprovado',
    'andar': 'Fortaleza Principal Goblin · 2º Subsolo (−2)',
    'onde': 'Abaixo do Subsolo (−1) da Fortaleza Principal Goblin, alcançado pela escada da câmara leste de depósito.',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026: uma câmara redonda rústica escavada diretamente na rocha, diferente das câmaras de depósito de alvenaria do Subsolo (−1). Acesso pela escada de descida (−1 → −2) da câmara leste. Cada escada desce exatamente 1 andar. Monstros: Goblin Mago, Goblin Cavaleiro de Lobo e Goblin Esmagador. Há 1 caixinha de quest (1× por personagem), desafio alto, recompensa A definir.',
    'mapa': 'Forma da câmara e posições: ilustrativas.',
}
data['andaresVista']['-52'] = 'Fortaleza Principal Goblin · 2º Subsolo (−2) · câmara redonda rústica'

_mis = data['codex']['missoes']['itens']
_nome_cx = 'Caixinha de quest — 2º Subsolo da Fortaleza Principal Goblin (−2)'
_mis[:] = [e for e in _mis if e.get('nome') != _nome_cx]
_mis.append({
    'nome': _nome_cx,
    'status': 'Aprovado',
    'alvo': CAIXA,
    'campos': [
        ['Onde', 'Dentro da câmara redonda rústica do 2º Subsolo (−2) da Fortaleza Principal Goblin'],
        ['Recompensa', 'A definir'],
        ['Repetível?', 'Não repetível (1× por personagem)'],
        ['Detalhes e regras', 'Aprovado pelo Vinicyus em 27/12/2026: 1 caixinha de quest no 2º Subsolo (−2), uma vez por personagem. Desafio alto, com Goblin Mago, Goblin Cavaleiro de Lobo e Goblin Esmagador. Recompensa: A definir.'],
    ],
})

# O Códex vem da planilha; corrige só as frases da fortaleza para a lista final.
_corr = {
    'Goblin Guerreiro': (
        'Definido pelo Vinicyus em 27/12/2026: também fica espalhado no pátio térreo da Fortaleza Principal Goblin, junto com Goblin Mago e Goblin Zumbi (correção definitiva do Vinicyus em 27/12/2026).',
        'Definido pelo Vinicyus em 27/12/2026: também fica espalhado no pátio térreo da Fortaleza Principal Goblin, junto com Goblin Fundeiro e Goblin Lanceiro, e no Subsolo (−1) da fortaleza, junto com Goblin Fundeiro, Goblin Lanceiro e Goblin Cavaleiro de Lobo.',
    ),
    'Goblin Mago': (
        'Ajuste do Vinicyus em 27/12/2026: também fica espalhado no pátio térreo da Fortaleza Principal Goblin, junto com Goblin Guerreiro e Goblin Zumbi (correção definitiva do Vinicyus em 27/12/2026).',
        'Lista final do Vinicyus em 27/12/2026: o Goblin Mago não fica na Fortaleza Principal Goblin.',
    ),
    'Goblin Zumbi': (
        'Correção definitiva do Vinicyus em 27/12/2026: também fica espalhado no pátio térreo da Fortaleza Principal Goblin, junto com Goblin Guerreiro e Goblin Mago.',
        'Lista final do Vinicyus em 27/12/2026: o Goblin Zumbi não fica na Fortaleza Principal Goblin.',
    ),
}
for e in data['codex']['monstros']['itens']:
    par = _corr.get(e.get('nome'))
    if not par:
        continue
    for campo in e.get('campos', []):
        if par[0] in campo[1]:
            campo[1] = campo[1].replace(par[0], par[1])

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zzzzzz fortaleza goblin')
