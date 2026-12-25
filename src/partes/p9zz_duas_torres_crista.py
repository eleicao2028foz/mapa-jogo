# 25/12/2026 — Vinicyus: a partir da subida da Torre do Pico Nevado, novo caminho pela crista nevada
# em direção ao SUL (os 2 picos circulados no topo do print, com o Norte da bússola para baixo),
# até 2 picos nevados ligados entre si. 4 acampamentos de barracas no caminho, com
# Goblin Guerreiro + Goblin Cavaleiro de Lobo e veios de Minério de Ferro.
# 2 torres novas de 4 pisos, mesma disposição da Torre do Pico Nevado.
# Nomes provisórios: Torre do Pico Nevado 2 e Torre do Pico Nevado 3.
# Grimorium Flammels continua exclusivo da 1ª torre. Quest/recompensa das torres novas: A definir.
# Traçado, posições e desenho: Proposta (ilustrativo).

import json

ALTO = 'Superfície (0) · alto da montanha'
if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
if 'solids' not in globals():
    solids = data['solids']['features']
solids = data['solids']['features']

def _hz(x, y):
    return _zt(x, y)

# Caminho pela crista, ao sul da Torre do Pico Nevado (-288, 16),
# passando pelo pico (-210, -260) e seguindo até o pico (-250, -335).
CAMINHO_CRISTA_SUL = [
    (-288.0, 8.0),
    (-305.0, -10.0),
    (-325.0, -40.0),
    (-330.0, -60.0),
    (-315.0, -85.0),
    (-295.0, -110.0),
    (-275.0, -140.0),
    (-255.0, -170.0),
    (-240.0, -200.0),
    (-225.0, -230.0),
    (-210.0, -248.0),
    (-210.0, -260.0),
    (-225.0, -290.0),
    (-240.0, -315.0),
    (-250.0, -335.0),
]
_faixa(CAMINHO_CRISTA_SUL, 3.8, '#cbb892', 'caminho_crista_sul', dz=0.4)

LIGACAO = [(-210.0, -260.0), (-225.0, -290.0), (-240.0, -315.0), (-250.0, -335.0)]

def _barraca(x, y, place, cor='#c4a46a', teto='#8d6236'):
    z = _hz(x, y) + 0.3
    S(rect(x - 2.4, y - 1.8, x + 2.4, y + 1.8), z, z + 1.5, cor, 'montanha', place)
    S(rect(x - 2.8, y - 0.7, x + 2.8, y + 0.7), z + 1.5, z + 2.7, teto, 'montanha', place)
    S(rect(x - 2.2, y - 0.25, x + 2.2, y + 0.25), z + 2.7, z + 3.3, '#6e4a28', 'montanha', place)

def _cavaleiro(x, y, place):
    z = _hz(x, y) + 0.35
    S(rect(x - 2.2, y - 0.8, x + 2.0, y + 0.8), z + 0.4, z + 1.7, '#6b6258', 'montanha', place)
    S(circ(x + 2.2, y, 0.7, 6), z + 1.1, z + 2.2, '#5c554c', 'montanha', place)
    S(circ(x - 0.2, y, 0.6, 6), z + 1.7, z + 3.1, '#3d6b3a', 'montanha', place)

def _guerreiro_sup(x, y, place):
    z = _hz(x, y) + 0.35
    S(circ(x, y, 0.7, 6), z, z + 1.8, '#4d6b3c', 'montanha', place)
    S(circ(x, y, 0.45, 6), z + 1.8, z + 2.5, '#3d6b3a', 'montanha', place)

def _minerio_ferro(x, y, place, seed):
    z = _hz(x, y)
    r = 2.6
    SG(Polygon(blob(x, y, r, r * 0.8, n=9, j=0.2, seed=seed)), z, z + 2.4, '#4a4642', 'montanha', place)
    SG(Polygon(blob(x, y, r * 0.7, r * 0.55, n=8, j=0.2, seed=seed + 20)), z + 2.4, z + 3.3, '#5c5852', 'montanha', place)
    SG(Polygon([(x - 1.5, y - 0.25), (x + 1.4, y + 0.15), (x + 1.3, y + 0.55), (x - 1.6, y + 0.15)]), z + 3.15, z + 3.45, '#c5c1b6', 'montanha', place)
    SG(Polygon([(x - 0.3, y - 1.2), (x + 0.25, y + 1.1), (x + 0.65, y + 1.0), (x + 0.1, y - 1.3)]), z + 3.15, z + 3.45, '#9ea3a8', 'montanha', place)

# 4 acampamentos bem espaçados ao longo do novo caminho, antes do 1º pico novo.
ACAMPS_SUL = [
    (6, -348.0, -42.0),
    (7, -318.0, -108.0),
    (8, -276.0, -168.0),
    (9, -246.0, -214.0),
]
for n, ax, ay in ACAMPS_SUL:
    pc = 'acampamento_barracas_%d' % n
    pm = 'minerio_ferro_acampamento_%d' % n
    for dx, dy in ((-5.5, 3.5), (0.5, 5.0), (5.5, 2.5), (-3.0, -3.5), (3.5, -4.0)):
        _barraca(ax + dx, ay + dy, pc)
    _cavaleiro(ax - 1.5, ay + 0.5, 'mon_Goblin Cavaleiro de Lobo')
    _cavaleiro(ax + 4.2, ay - 1.2, 'mon_Goblin Cavaleiro de Lobo')
    _guerreiro_sup(ax - 4.0, ay - 0.4, 'mon_Goblin Guerreiro')
    _guerreiro_sup(ax + 1.2, ay + 1.6, 'mon_Goblin Guerreiro')
    for k, (dx, dy) in enumerate(((-7.5, -1.0), (-6.0, -6.5), (7.0, -2.0))):
        _minerio_ferro(ax + dx, ay + dy, pm, 900 + n * 10 + k)

# ---------- duas torres ----------
TORRES = [
    {
        'n': 2,
        'nome': 'Torre do Pico Nevado 2',
        'xy': (-210.0, -260.0),
        'place': 'torre_pico_nevado_2',
        'pisos': [
            (-11, 'torre2_terreo', 'Térreo'),
            (-12, 'torre2_andar1', '1º andar'),
            (-13, 'torre2_andar2', '2º andar'),
            (-14, 'torre2_andar3', '3º andar'),
        ],
        'centro': 'torrePico2Centro',
    },
    {
        'n': 3,
        'nome': 'Torre do Pico Nevado 3',
        'xy': (-250.0, -335.0),
        'place': 'torre_pico_nevado_3',
        'pisos': [
            (-15, 'torre3_terreo', 'Térreo'),
            (-16, 'torre3_andar1', '1º andar'),
            (-17, 'torre3_andar2', '2º andar'),
            (-18, 'torre3_andar3', '3º andar'),
        ],
        'centro': 'torrePico3Centro',
    },
]

RAIO = 9.0
FAIXAS = [
    (0.0, 5.2, '#8d8680', 'Térreo'),
    (5.2, 10.4, '#7d7670', '1º andar'),
    (10.4, 15.6, '#6e6862', '2º andar'),
    (15.6, 20.8, '#625c56', '3º andar'),
]

def _guerreiro_in(x, y, place, a):
    S(circ(x, y, 0.7, 6), 0, 1.8, '#4d6b3c', 'sub-paredes', place, a=a)
    S(circ(x, y, 0.45, 6), 1.8, 2.5, '#3d6b3a', 'sub-paredes', place, a=a)

def _incendiario_in(x, y, place, a):
    S(circ(x, y, 0.65, 6), 0, 1.7, '#8a3d22', 'sub-paredes', place, a=a)
    S(circ(x, y, 0.4, 6), 1.7, 2.4, '#d06a28', 'sub-paredes', place, a=a)
    S(circ(x + 0.7, y, 0.28, 6), 1.1, 1.6, '#f0a030', 'sub-paredes', place, a=a)

def _piso(tx, ty, a, place):
    disco = Point(tx, ty).buffer(RAIO - 0.8, quad_segs=16)
    FG(disco, 'sub-piso', place, a=a)
    SG(Point(tx, ty).buffer(RAIO + 0.6, quad_segs=16).difference(disco), 0, 4.6, '#6e6862', 'sub-paredes', place, a=a)

def _escada(x, y, a, place):
    for i in range(4):
        S(rect(x - 1.3, y - 1.6 + i * 0.8, x + 1.3, y - 0.9 + i * 0.8), 0, 0.25 * (i + 1), '#b8ab90' if i % 2 == 0 else '#a39a84', 'sub-escadas', place, a=a)

def _sl(t, x, y, p, a, sub, andar):
    data['subLabels'].append({'t': t, 'll': ll(x, y), 'p': p, 'a': a, 'sub': sub, 'andar': andar})

_DIST = ('Mesma disposição aprovada da Torre do Pico Nevado, confirmada pelo Vinicyus em 25/12/2026 para as 2 torres novas: '
         'lado de fora e térreo com Goblin Guerreiro; '
         '1º andar (acima do térreo) com Goblin Guerreiro + 1 Goblin Incendiário; '
         '2º andar com Goblin Guerreiro + pelo menos 2 Goblins Incendiários (no mapa, 2); '
         '3º andar (topo / 4º piso) com cerca de 4 Goblins Incendiários, só eles, como área de caça. '
         'O Grimorium Flammels continua exclusivo da 1ª Torre do Pico Nevado. Eventual quest ou recompensa nesta torre: A definir.')
_ESC = 'São 4 pisos no total: térreo + 3 andares acima, com escadas internas subindo 1 andar por vez. Monstro não sobe nem desce escada.'

for T in TORRES:
    TX, TY = T['xy']
    nome = T['nome']
    place = T['place']
    Z0 = _hz(TX, TY)
    SG(Point(TX, TY).buffer(RAIO + 2.2, quad_segs=16), Z0, Z0 + 0.6, '#d9d6d0', 'montanha', place)
    for b, t, cor, _nome in FAIXAS:
        SG(Point(TX, TY).buffer(RAIO, quad_segs=16), Z0 + 0.6 + b, Z0 + 0.6 + t, cor, 'montanha', place)
        SG(Point(TX, TY).buffer(RAIO + 0.45, quad_segs=16).difference(Point(TX, TY).buffer(RAIO - 0.15, quad_segs=16)), Z0 + 0.6 + t - 0.35, Z0 + 0.6 + t + 0.15, '#cfcbc4', 'montanha', place)
    SG(Point(TX, TY).buffer(RAIO + 0.8, quad_segs=16), Z0 + 21.4, Z0 + 22.6, '#6a5140', 'montanha', place)
    SG(Point(TX, TY).buffer(RAIO - 1.2, quad_segs=16), Z0 + 22.6, Z0 + 24.2, '#f4f3f0', 'montanha', place)
    # porta no lado norte, de onde chega o caminho
    S(rect(TX - 1.6, TY + RAIO - 0.4, TX + 1.6, TY + RAIO + 0.5), Z0 + 0.6, Z0 + 4.2, '#2c241c', 'montanha', place)
    for x, y in ((TX - 4.5, TY + RAIO + 3.2), (TX + 4.5, TY + RAIO + 3.2)):
        _guerreiro_sup(x, y, place)

    a0, p0, _ = T['pisos'][0]
    a1, p1, _ = T['pisos'][1]
    a2, p2, _ = T['pisos'][2]
    a3, p3, _ = T['pisos'][3]
    for a, pl, _nm in T['pisos']:
        _piso(TX, TY, a, pl)

    _guerreiro_in(TX - 3.0, TY - 1.5, p0, a0)
    _guerreiro_in(TX + 3.2, TY - 2.0, p0, a0)
    _escada(TX + 4.6, TY + 2.2, a0, p0)

    _guerreiro_in(TX - 3.2, TY - 1.2, p1, a1)
    _incendiario_in(TX + 2.6, TY - 1.6, p1, a1)
    _escada(TX - 4.6, TY + 2.0, a1, p1)
    _escada(TX + 4.6, TY + 2.0, a1, p1)

    _guerreiro_in(TX - 3.4, TY - 1.0, p2, a2)
    _incendiario_in(TX + 1.4, TY - 2.4, p2, a2)
    _incendiario_in(TX + 3.6, TY + 0.4, p2, a2)
    _escada(TX - 4.6, TY + 2.0, a2, p2)
    _escada(TX + 4.6, TY + 2.0, a2, p2)

    for x, y in ((TX - 3.4, TY - 2.2), (TX + 3.2, TY - 2.4), (TX - 3.6, TY + 1.6), (TX + 3.4, TY + 1.4)):
        _incendiario_in(x, y, p3, a3)
    _escada(TX - 4.6, TY + 2.2, a3, p3)

    _sl('Térreo', TX, TY + 5.5, p0, a0, 'Goblin Guerreiro', nome + ' · Térreo')
    _sl('Goblin Guerreiro', TX - 3.0, TY - 1.5, p0, a0, 'térreo', nome + ' · Térreo')
    _sl('Escada ↑ para o 1º andar', TX + 4.6, TY + 3.4, p0, a0, 'sobe 1 andar', nome + ' · Térreo')
    _sl('Saída ↓ para o exterior', TX, TY + RAIO - 1.2, place, a0, 'lado de fora: Goblin Guerreiro', nome + ' · Térreo')

    _sl('1º andar', TX, TY + 5.5, p1, a1, 'Goblin Guerreiro + 1 Goblin Incendiário', nome + ' · 1º andar')
    _sl('Goblin Guerreiro', TX - 3.2, TY - 1.2, p1, a1, '1º andar', nome + ' · 1º andar')
    _sl('Goblin Incendiário', TX + 2.6, TY - 1.6, 'mon_Goblin Incendiário', a1, '1 neste andar', nome + ' · 1º andar')
    _sl('Escada ↓ para o térreo', TX - 4.6, TY + 3.3, p0, a1, 'desce 1 andar', nome + ' · 1º andar')
    _sl('Escada ↑ para o 2º andar', TX + 4.6, TY + 3.3, p1, a1, 'sobe 1 andar', nome + ' · 1º andar')

    _sl('2º andar', TX, TY + 5.5, p2, a2, 'Goblin Guerreiro + pelo menos 2 Goblins Incendiários', nome + ' · 2º andar')
    _sl('Goblin Guerreiro', TX - 3.4, TY - 1.0, p2, a2, '2º andar', nome + ' · 2º andar')
    _sl('Goblins Incendiários', TX + 2.4, TY - 1.2, 'mon_Goblin Incendiário', a2, 'pelo menos 2', nome + ' · 2º andar')
    _sl('Escada ↓ para o 1º andar', TX - 4.6, TY + 3.3, p1, a2, 'desce 1 andar', nome + ' · 2º andar')
    _sl('Escada ↑ para o 3º andar', TX + 4.6, TY + 3.3, p2, a2, 'sobe 1 andar', nome + ' · 2º andar')

    _sl('3º andar · topo', TX, TY + 5.5, p3, a3, 'cerca de 4 Goblins Incendiários, só eles · área de caça', nome + ' · 3º andar (topo)')
    _sl('Goblins Incendiários', TX - 3.4, TY - 2.2, 'mon_Goblin Incendiário', a3, 'cerca de 4 · sem Goblin Guerreiro', nome + ' · 3º andar (topo)')
    _sl('Quest / recompensa: A definir', TX, TY, p3, a3, 'sem Grimorium Flammels · exclusivo da 1ª torre', nome + ' · 3º andar (topo)')
    _sl('Escada ↓ para o 2º andar', TX - 4.6, TY + 3.5, p2, a3, 'desce 1 andar', nome + ' · 3º andar (topo)')

    places[place] = {
        'nome': nome + ' (nome provisório)',
        'status': 'Aprovado',
        'andar': ALTO + ' · exterior da torre',
        'onde': 'Num dos 2 picos nevados ao sul da Torre do Pico Nevado, na crista nevada. As duas torres novas ficam ligadas pelo caminho curto entre os dois picos.',
        'oque': 'Confirmado pelo Vinicyus em 25/12/2026: torre de 4 pisos (térreo + 3 andares acima), na mesma disposição da Torre do Pico Nevado. ' + _ESC + ' ' + _DIST + ' Nome provisório até o Vinicyus dar um nome próprio.',
        'mapa': 'Arquitetura, altura e posição: Proposta (ilustrativo). As 4 faixas externas marcam os 4 pisos. Os interiores abrem pelos botões da própria torre.',
    }
    places[p0] = {
        'nome': nome + ' — Térreo',
        'status': 'Aprovado',
        'andar': nome + ' · Térreo (1º piso)',
        'onde': 'Térreo da ' + nome + '.',
        'oque': 'O térreo é guardado por Goblin Guerreiro, assim como o lado de fora. Escada interna sobe 1 andar, para o 1º andar.',
        'mapa': 'Planta interna: Proposta (ilustrativo).',
    }
    places[p1] = {
        'nome': nome + ' — 1º andar',
        'status': 'Aprovado',
        'andar': nome + ' · 1º andar (acima do térreo, 2º piso)',
        'onde': '1º andar acima do térreo da ' + nome + '.',
        'oque': '1º andar com Goblin Guerreiro + 1 Goblin Incendiário. Escadas internas ligam só o andar vizinho: desce ao térreo e sobe ao 2º andar.',
        'mapa': 'Planta interna: Proposta (ilustrativo).',
    }
    places[p2] = {
        'nome': nome + ' — 2º andar',
        'status': 'Aprovado',
        'andar': nome + ' · 2º andar (3º piso)',
        'onde': '2º andar acima do térreo da ' + nome + '.',
        'oque': '2º andar com Goblin Guerreiro + pelo menos 2 Goblins Incendiários. No mapa há 2. Escadas internas ligam só o andar vizinho: desce ao 1º andar e sobe ao 3º andar.',
        'mapa': 'Planta interna com 2 Goblins Incendiários: Proposta (ilustrativo).',
    }
    places[p3] = {
        'nome': nome + ' — 3º andar (topo)',
        'status': 'Aprovado',
        'andar': nome + ' · 3º andar (topo / 4º piso)',
        'onde': 'Último andar da ' + nome + '.',
        'oque': '3º andar (topo) com cerca de 4 Goblins Incendiários, só eles, área de caça. O Grimorium Flammels continua exclusivo da 1ª Torre do Pico Nevado. Eventual quest ou recompensa: A definir. Escada interna desce 1 andar, para o 2º andar.',
        'mapa': 'Planta interna: Proposta (ilustrativo).',
    }
    data['labels'].append({'t': nome, 'll': ll(TX + 14, TY + 14), 'p': place, 's': 'ok', 'sub': ALTO + ' · nome provisório · 4 pisos · sem Grimorium Flammels'})
    data['labels'].append({'t': 'Exterior · Goblin Guerreiro', 'll': ll(TX + 8, TY - 16), 'p': place, 's': 'ok', 'sub': ALTO + ' · lado de fora da ' + nome})
    tgt(place, TX, TY + 4, 17.4, pitch=58, bearing=180)
    tgt(p0, TX, TY, 18.6, a=a0, pitch=40, bearing=0)
    tgt(p1, TX, TY, 18.6, a=a1, pitch=40, bearing=0)
    tgt(p2, TX, TY, 18.6, a=a2, pitch=40, bearing=0)
    tgt(p3, TX, TY, 18.6, a=a3, pitch=40, bearing=0)
    data[T['centro']] = ll(TX, TY)
    data['andaresVista'].update({
        str(a0): nome + ' · Térreo · Goblin Guerreiro',
        str(a1): nome + ' · 1º andar · Goblin Guerreiro + 1 Goblin Incendiário',
        str(a2): nome + ' · 2º andar · Goblin Guerreiro + pelo menos 2 Goblins Incendiários',
        str(a3): nome + ' · 3º andar (topo) · cerca de 4 Goblins Incendiários · área de caça · quest/recompensa A definir',
    })

places['caminho_crista_sul'] = {
    'nome': 'Caminho da crista nevada ao sul',
    'status': 'Aprovado',
    'andar': ALTO,
    'onde': 'Sai da subida da Torre do Pico Nevado e segue pela crista nevada para o sul, até os 2 picos nevados ligados entre si.',
    'oque': 'Confirmado pelo Vinicyus em 25/12/2026: novo caminho pela crista nevada, a partir da subida da Torre do Pico Nevado, em direção aos 2 picos nevados mais ao sul, ligando os dois picos entre si. Ao longo dele há 4 acampamentos de barracas.',
    'mapa': 'Traçado: Proposta (ilustrativo), seguindo a crista.',
}
places['ligacao_picos_nevados_sul'] = {
    'nome': 'Ligação entre os 2 picos nevados do sul',
    'status': 'Aprovado',
    'andar': ALTO,
    'onde': 'Caminho curto entre a Torre do Pico Nevado 2 e a Torre do Pico Nevado 3.',
    'oque': 'Confirmado pelo Vinicyus em 25/12/2026: os 2 picos nevados ficam ligados entre si por este caminho curto.',
    'mapa': 'Traçado: Proposta (ilustrativo).',
}

_LAVA = ('Mesmo contexto da Pedra de Lava: 1 unidade por clique na rocha, instantâneo; a partir de Mineração 14, 10% de chance de sair 2; a rocha volta em 5 minutos; exige Mineração 16; minerar não exige as Luvas Cheirís. '
         'A diferença é o item extraído: sai Minério de Ferro, e não Pedra de Lava.')
_CAMP = ('Confirmado pelo Vinicyus em 25/12/2026: pequeno acampamento de barracas no novo caminho da crista nevada ao sul, no mesmo padrão visual dos acampamentos da subida, '
         'com mistura de Goblin Guerreiro + Goblin Cavaleiro de Lobo e veios de Minério de Ferro para minerar. ' + _LAVA +
         ' Quantidade de barracas, de goblins e de rochas, e o desenho: Proposta (ilustrativo).')
_ONDE = {
    6: 'No novo caminho da crista nevada ao sul, no primeiro trecho depois da Torre do Pico Nevado.',
    7: 'No novo caminho da crista nevada ao sul, no trecho da descida da crista.',
    8: 'No novo caminho da crista nevada ao sul, no trecho do meio, antes da subida ao primeiro pico novo.',
    9: 'No novo caminho da crista nevada ao sul, pouco antes da Torre do Pico Nevado 2.',
}
for n, ax, ay in ACAMPS_SUL:
    places['acampamento_barracas_%d' % n] = {
        'nome': 'Acampamento de barracas %d' % n,
        'status': 'Aprovado',
        'andar': ALTO,
        'onde': _ONDE[n],
        'oque': _CAMP,
        'mapa': 'Posição ao lado do caminho: Proposta (ilustrativo).',
    }
    places['minerio_ferro_acampamento_%d' % n] = {
        'nome': 'Minério de Ferro — acampamento de barracas %d' % n,
        'status': 'Aprovado',
        'andar': ALTO,
        'onde': 'No acampamento de barracas %d, no novo caminho da crista nevada ao sul.' % n,
        'oque': 'Confirmado em 25/12/2026: há veios de Minério de Ferro para minerar neste acampamento. ' + _LAVA,
        'mapa': 'Rochas com veios metálicos claros: Proposta (ilustrativo). Quantidade de rochas: Proposta.',
    }
    tgt('acampamento_barracas_%d' % n, ax, ay, 18.0, pitch=55, bearing=180)
    tgt('minerio_ferro_acampamento_%d' % n, ax - 6, ay - 4, 18.6, pitch=58, bearing=180)
    data['labels'].append({'t': 'Acampamento de barracas %d' % n, 'll': ll(ax - 12, ay + 6), 'p': 'acampamento_barracas_%d' % n, 's': 'ok', 'sub': ALTO + ' · Goblin Guerreiro + Goblin Cavaleiro de Lobo · Minério de Ferro'})
    data['labels'].append({'t': 'Minério de Ferro', 'll': ll(ax - 8, ay - 9), 'p': 'minerio_ferro_acampamento_%d' % n, 's': 'ok', 'sub': ALTO + ' · Mineração 16 · mesmo contexto da Pedra de Lava'})

data['labels'].append({'t': 'Caminho da crista nevada ao sul', 'll': ll(-300, -120), 'p': 'caminho_crista_sul', 's': 'ok', 'sub': ALTO + ' · até os 2 picos nevados do sul'})
data['labels'].append({'t': 'Ligação entre os 2 picos', 'll': ll(-248, -292), 'p': 'ligacao_picos_nevados_sul', 's': 'ok', 'sub': ALTO + ' · Torre do Pico Nevado 2 ↔ Torre do Pico Nevado 3'})
tgt('caminho_crista_sul', -275, -140, 16.2, pitch=52, bearing=180)
tgt('ligacao_picos_nevados_sul', -230, -298, 17.2, pitch=52, bearing=180)

data['rotas']['features'].append({
    'type': 'Feature',
    'properties': {'p': 'caminho_crista_sul', 'ramo': 'ferro'},
    'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in CAMINHO_CRISTA_SUL]},
})

# passos 21 a 26
data['trajeto'] = [t for t in data['trajeto'] if str(t.get('n')) not in ('21', '22', '23', '24', '25', '26', '27')]
data['trajeto'].append({'n': '21', 'll': ll(-300, -90), 't': 'Caminho da crista nevada ao sul', 'andar': ALTO, 'ramo': 'ferro', 'p': 'caminho_crista_sul'})
for i, (n, ax, ay) in enumerate(ACAMPS_SUL):
    data['trajeto'].append({'n': str(22 + i), 'll': ll(ax + 8, ay), 't': 'Acampamento de barracas %d' % n, 'andar': ALTO, 'ramo': 'ferro', 'p': 'acampamento_barracas_%d' % n})
data['trajeto'].append({'n': '26', 'll': ll(-210, -260), 't': 'Torre do Pico Nevado 2 (nome provisório)', 'andar': ALTO, 'ramo': 'ferro', 'p': 'torre_pico_nevado_2'})
data['trajeto'].append({'n': '27', 'll': ll(-250, -335), 't': 'Torre do Pico Nevado 3 (nome provisório)', 'andar': ALTO, 'ramo': 'ferro', 'p': 'torre_pico_nevado_3'})

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zz duas torres crista sul')
