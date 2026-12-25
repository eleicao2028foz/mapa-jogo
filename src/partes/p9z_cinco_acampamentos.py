import json
# 25/12/2026 — Vinicyus: na subida até a torre havia só 2 acampamentos pequenos; passar para 5,
# bem distribuídos ao longo do caminho do portão sul da Cidade dos Goblins até a Torre do Pico Nevado.
# Posições: Proposta (ilustrativo). Mesmo padrão visual e de conteúdo dos acampamentos já desenhados.

ALTO = 'Superfície (0) · alto da montanha'
if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
if 'solids' not in globals():
    solids = data['solids']['features']
MX_, MY_ = 1/111320.0, 1/110574.0
OX_, OY_ = 335.0, 275.0

def _xy(lon, lat):
    return lon / MX_ + OX_, lat / MY_ + OY_

def _centro(feat):
    ring = feat['geometry']['coordinates'][0]
    pts = [_xy(a, b) for a, b in ring]
    return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)

_remover = {'acampamento_barracas_1', 'acampamento_barracas_2', 'minerio_ferro_acampamento_1', 'minerio_ferro_acampamento_2'}
_novos = []
for feat in data['solids']['features']:
    p = feat['properties'].get('p')
    if p in _remover:
        continue
    if p == 'mon_Goblin Cavaleiro de Lobo':
        cx, cy = _centro(feat)
        if cy < 260:  # cavaleiros dos acampamentos, não o da Cidade dos Goblins
            continue
    _novos.append(feat)
data['solids']['features'] = _novos
solids = _novos

def _hz(x, y):
    return _zt(x, y)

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

def _minerio_ferro(x, y, place, seed):
    z = _hz(x, y)
    r = 2.6
    SG(Polygon(blob(x, y, r, r * 0.8, n=9, j=0.2, seed=seed)), z, z + 2.4, '#4a4642', 'montanha', place)
    SG(Polygon(blob(x, y, r * 0.7, r * 0.55, n=8, j=0.2, seed=seed + 20)), z + 2.4, z + 3.3, '#5c5852', 'montanha', place)
    SG(Polygon([(x - 1.5, y - 0.25), (x + 1.4, y + 0.15), (x + 1.3, y + 0.55), (x - 1.6, y + 0.15)]), z + 3.15, z + 3.45, '#c5c1b6', 'montanha', place)
    SG(Polygon([(x - 0.3, y - 1.2), (x + 0.25, y + 1.1), (x + 0.65, y + 1.0), (x + 0.1, y - 1.3)]), z + 3.15, z + 3.45, '#9ea3a8', 'montanha', place)

# 5 acampamentos ao lado oeste do caminho, espaçados ao longo dos ~336 m até a torre.
ACAMPS = [
    (-178.0, 223.2),
    (-169.5, 167.0),
    (-170.3, 118.0),
    (-201.7, 83.8),
    (-247.1, 52.6),
]
for _i, (_ax, _ay) in enumerate(ACAMPS):
    _place_c = 'acampamento_barracas_%d' % (_i + 1)
    _place_m = 'minerio_ferro_acampamento_%d' % (_i + 1)
    for _dx, _dy in ((-5.5, 3.5), (0.5, 5.0), (5.5, 2.5), (-3.0, -3.5), (3.5, -4.0)):
        _barraca(_ax + _dx, _ay + _dy, _place_c)
    _cavaleiro(_ax - 1.5, _ay + 0.5, 'mon_Goblin Cavaleiro de Lobo')
    _cavaleiro(_ax + 4.0, _ay - 1.0, 'mon_Goblin Cavaleiro de Lobo')
    for _k, (_dx, _dy) in enumerate(((-7.5, -1.0), (-6.0, -6.5), (7.0, -2.0))):
        _minerio_ferro(_ax + _dx, _ay + _dy, _place_m, 700 + _i * 10 + _k)

_LAVA = ('Mesmo contexto da Pedra de Lava: 1 unidade por clique na rocha, instantâneo; a partir de Mineração 14, 10% de chance de sair 2; a rocha volta em 5 minutos; exige Mineração 16; minerar não exige as Luvas Cheirís. '
         'A diferença é o item extraído: sai Minério de Ferro (o mesmo item das 5 unidades da Parede de ferro), e não Pedra de Lava.')
_CAMP = ('Aprovado em 25/12/2026 pelo Vinicyus: acampamento de barracas (não é uma aldeia), guardado por Goblins Cavaleiros de Lobo (goblins montados em lobos), com veios/rochas de Minério de Ferro para minerar. '
         + _LAVA + ' Quantidade de barracas, de cavaleiros e de rochas, e o desenho: Proposta (ilustrativo).')
_ONDE = [
    'No caminho que sai do portão sul da Cidade dos Goblins, no primeiro trecho da subida pela crista.',
    'No mesmo caminho, no segundo trecho da subida pela crista.',
    'No mesmo caminho, no trecho do meio da subida pela crista.',
    'No mesmo caminho, depois da curva da crista, na subida em direção à Torre do Pico Nevado.',
    'No mesmo caminho, no último trecho antes da Torre do Pico Nevado.',
]
for _i, (_ax, _ay) in enumerate(ACAMPS):
    n = _i + 1
    places['acampamento_barracas_%d' % n] = {
        'nome': 'Acampamento de barracas %d' % n,
        'status': 'Aprovado',
        'andar': ALTO,
        'onde': _ONDE[_i],
        'oque': _CAMP + ' Em 25/12/2026 o Vinicyus pediu para passar de 2 para 5 acampamentos de barracas ao longo desse caminho, para a subida não ficar vazia.',
        'mapa': 'Posição ao lado oeste do caminho: Proposta (ilustrativo), distribuída ao longo da crista.',
    }
    places['minerio_ferro_acampamento_%d' % n] = {
        'nome': 'Minério de Ferro — acampamento de barracas %d' % n,
        'status': 'Aprovado',
        'andar': ALTO,
        'onde': 'No acampamento de barracas %d, ao longo do caminho que sai do portão sul da Cidade dos Goblins.' % n,
        'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: nesses acampamentos há minério de ferro para minerar, no mesmo contexto da Pedra de Lava (o tempo e as regras), só que sai Minério de Ferro. ' + _LAVA,
        'mapa': 'Rochas desenhadas com veios metálicos claros: Proposta (ilustrativo). Quantidade de rochas: Proposta.',
    }
    tgt('acampamento_barracas_%d' % n, _ax, _ay, 18.0, pitch=55, bearing=180)
    tgt('minerio_ferro_acampamento_%d' % n, _ax - 6, _ay - 4, 18.6, pitch=58, bearing=180)

# rótulos: tira os antigos dos acampamentos e recoloca os 5
data['labels'] = [l for l in data['labels'] if l.get('p') not in _remover]
for _i, (_ax, _ay) in enumerate(ACAMPS):
    n = _i + 1
    data['labels'].append({'t': 'Acampamento de barracas %d' % n, 'll': ll(_ax - 10, _ay + 4), 'p': 'acampamento_barracas_%d' % n, 's': 'ok', 'sub': ALTO + ' · Goblins Cavaleiros de Lobo · Minério de Ferro'})
    data['labels'].append({'t': 'Minério de Ferro', 'll': ll(_ax - 8, _ay - 8), 'p': 'minerio_ferro_acampamento_%d' % n, 's': 'ok', 'sub': ALTO + ' · Mineração 16 · mesmo contexto da Pedra de Lava'})

# passos do trajeto: 15 a 19 acampamentos, 20 torre
_keep = []
_torre = None
for t in data['trajeto']:
    if t.get('p') in ('acampamento_barracas_1', 'acampamento_barracas_2'):
        continue
    if str(t.get('n')) == '17' and t.get('p') in ('pico_nevado_montanha', 'torre_pico_nevado'):
        _torre = t
        continue
    _keep.append(t)
data['trajeto'] = _keep
for _i, (_ax, _ay) in enumerate(ACAMPS):
    n = _i + 1
    data['trajeto'].append({'n': str(14 + n), 'll': ll(_ax + 8, _ay), 't': 'Acampamento de barracas %d' % n, 'andar': ALTO, 'ramo': 'ferro', 'p': 'acampamento_barracas_%d' % n})
if _torre:
    _torre['n'] = '20'
    data['trajeto'].append(_torre)

def _troca(v):
    if isinstance(v, str):
        return v.replace('2 acampamentos de barracas', '5 acampamentos de barracas').replace('dois acampamentos de barracas', 'cinco acampamentos de barracas')
    if isinstance(v, list):
        return [_troca(x) for x in v]
    if isinstance(v, dict):
        return {k: _troca(x) for k, x in v.items()}
    return v

for _k in ('places', 'labels', 'codex', 'trajeto', 'subLabels'):
    if _k in data:
        data[_k] = _troca(data[_k])
places = data['places']

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p10 cinco acampamentos')
