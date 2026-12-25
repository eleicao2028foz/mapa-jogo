# 25/12/2026 — Torre do Pico Nevado (aprovada pelo Vinicyus) e ajustes do Códex.
# Visual da torre e dos interiores: Proposta (ilustrativo). Conteúdo dos pisos: aprovado.

ALTO = 'Superfície (0) · alto da montanha'
PICO = (-288.0, 16.0)
TX, TY = PICO

def _hz(x, y):
    return _zt(x, y)

Z0 = _hz(TX, TY)

# ---------- exterior no pico ----------
# 4 faixas empilhadas, uma por piso, para os 4 pisos ficarem legíveis por fora.
RAIO = 9.0
FAIXAS = [
    (0.0, 5.2, '#8d8680', 'Térreo'),
    (5.2, 10.4, '#7d7670', '1º andar'),
    (10.4, 15.6, '#6e6862', '2º andar'),
    (15.6, 20.8, '#625c56', '3º andar'),
]
SG(Point(TX, TY).buffer(RAIO + 2.2, quad_segs=16), Z0, Z0 + 0.6, '#d9d6d0', 'montanha', 'torre_pico_nevado')
for b, t, cor, _nome in FAIXAS:
    SG(Point(TX, TY).buffer(RAIO, quad_segs=16), Z0 + 0.6 + b, Z0 + 0.6 + t, cor, 'montanha', 'torre_pico_nevado')
    SG(Point(TX, TY).buffer(RAIO + 0.45, quad_segs=16).difference(Point(TX, TY).buffer(RAIO - 0.15, quad_segs=16)), Z0 + 0.6 + t - 0.35, Z0 + 0.6 + t + 0.15, '#cfcbc4', 'montanha', 'torre_pico_nevado')
# topo com neve
SG(Point(TX, TY).buffer(RAIO + 0.8, quad_segs=16), Z0 + 21.4, Z0 + 22.6, '#6a5140', 'montanha', 'torre_pico_nevado')
SG(Point(TX, TY).buffer(RAIO - 1.2, quad_segs=16), Z0 + 22.6, Z0 + 24.2, '#f4f3f0', 'montanha', 'torre_pico_nevado')
# porta no lado norte, de onde chega o caminho
S(rect(TX - 1.6, TY + RAIO - 0.4, TX + 1.6, TY + RAIO + 0.5), Z0 + 0.6, Z0 + 4.2, '#2c241c', 'montanha', 'torre_pico_nevado')

def _guerreiro(x, y, place, z=None, a=0, layer='montanha'):
    z = (Z0 + 0.6) if z is None else z
    S(circ(x, y, 0.7, 6), z, z + 1.8, '#4d6b3c', layer, place, a=a)
    S(circ(x, y, 0.45, 6), z + 1.8, z + 2.5, '#3d6b3a', layer, place, a=a)

def _incendiario(x, y, place, z, a=0, layer='sub-paredes'):
    S(circ(x, y, 0.65, 6), z, z + 1.7, '#8a3d22', layer, place, a=a)
    S(circ(x, y, 0.4, 6), z + 1.7, z + 2.4, '#d06a28', layer, place, a=a)
    S(circ(x + 0.7, y, 0.28, 6), z + 1.1, z + 1.6, '#f0a030', layer, place, a=a)

# exterior: Goblin Guerreiro
for x, y in ((TX - 4.5, TY + RAIO + 3.2), (TX + 4.5, TY + RAIO + 3.2)):
    _guerreiro(x, y, 'torre_pico_nevado')

# ---------- interiores, um piso por vista ----------
# ids internos de vista (não são andares de subsolo): -7 térreo, -8 1º, -9 2º, -10 3º
PISOS = [
    (-7, 'torre_pico_terreo', 'Térreo', 'Goblin Guerreiro'),
    (-8, 'torre_pico_andar1', '1º andar (acima do térreo)', 'Goblin Guerreiro + 1 Goblin Incendiário'),
    (-9, 'torre_pico_andar2', '2º andar', 'Goblin Guerreiro + pelo menos 2 Goblins Incendiários'),
    (-10, 'torre_pico_andar3', '3º andar (topo / 4º piso)', 'cerca de 4 Goblins Incendiários + quest do Grimorium Flammels'),
]

def _piso(a, place):
    disco = Point(TX, TY).buffer(RAIO - 0.8, quad_segs=16)
    FG(disco, 'sub-piso', place, a=a)
    SG(Point(TX, TY).buffer(RAIO + 0.6, quad_segs=16).difference(disco), 0, 4.6, '#6e6862', 'sub-paredes', place, a=a)

def _escada(x, y, a, place):
    for i in range(4):
        S(rect(x - 1.3, y - 1.6 + i * 0.8, x + 1.3, y - 0.9 + i * 0.8), 0, 0.25 * (i + 1), '#b8ab90' if i % 2 == 0 else '#a39a84', 'sub-escadas', place, a=a)

for a, place, _nome, _cont in PISOS:
    _piso(a, place)

# térreo
_guerreiro(TX - 3.0, TY - 1.5, 'torre_pico_terreo', 0, -7, 'sub-paredes')
_guerreiro(TX + 3.2, TY - 2.0, 'torre_pico_terreo', 0, -7, 'sub-paredes')
_escada(TX + 4.6, TY + 2.2, -7, 'torre_pico_terreo')
# 1º andar
_guerreiro(TX - 3.2, TY - 1.2, 'torre_pico_andar1', 0, -8, 'sub-paredes')
_incendiario(TX + 2.6, TY - 1.6, 'torre_pico_andar1', 0, -8)
_escada(TX - 4.6, TY + 2.0, -8, 'torre_pico_andar1')
_escada(TX + 4.6, TY + 2.0, -8, 'torre_pico_andar1')
# 2º andar: pelo menos 2 incendiários — desenho com 2
_guerreiro(TX - 3.4, TY - 1.0, 'torre_pico_andar2', 0, -9, 'sub-paredes')
_incendiario(TX + 1.4, TY - 2.4, 'torre_pico_andar2', 0, -9)
_incendiario(TX + 3.6, TY + 0.4, 'torre_pico_andar2', 0, -9)
_escada(TX - 4.6, TY + 2.0, -9, 'torre_pico_andar2')
_escada(TX + 4.6, TY + 2.0, -9, 'torre_pico_andar2')
# 3º andar: cerca de 4 incendiários, sem guerreiro, e a quest
for x, y in ((TX - 3.4, TY - 2.2), (TX + 3.2, TY - 2.4), (TX - 3.6, TY + 1.6), (TX + 3.4, TY + 1.4)):
    _incendiario(x, y, 'torre_pico_andar3', 0, -10)
_escada(TX - 4.6, TY + 2.2, -10, 'torre_pico_andar3')
# ponto da quest
S(rect(TX - 1.3, TY - 0.9, TX + 1.3, TY + 0.9), 0, 1.1, '#5a3a22', 'sub-paredes', 'quest_grimorium_flammels', a=-10)
S(rect(TX - 0.9, TY - 0.6, TX + 0.9, TY + 0.6), 1.1, 1.45, '#c46a28', 'sub-paredes', 'quest_grimorium_flammels', a=-10)

def _sl(t, x, y, p, a, sub, andar):
    data['subLabels'].append({'t': t, 'll': ll(x, y), 'p': p, 'a': a, 'sub': sub, 'andar': andar})

_sl('Térreo', TX, TY + 5.5, 'torre_pico_terreo', -7, 'Goblin Guerreiro', 'Torre do Pico Nevado · Térreo')
_sl('Goblin Guerreiro', TX - 3.0, TY - 1.5, 'torre_pico_terreo', -7, 'térreo', 'Torre do Pico Nevado · Térreo')
_sl('Escada ↑ para o 1º andar', TX + 4.6, TY + 3.4, 'torre_pico_terreo', -7, 'sobe 1 andar', 'Torre do Pico Nevado · Térreo')
_sl('Saída ↓ para o exterior', TX, TY + RAIO - 1.2, 'torre_pico_nevado', -7, 'lado de fora: Goblin Guerreiro', 'Torre do Pico Nevado · Térreo')

_sl('1º andar', TX, TY + 5.5, 'torre_pico_andar1', -8, 'Goblin Guerreiro + 1 Goblin Incendiário', 'Torre do Pico Nevado · 1º andar')
_sl('Goblin Guerreiro', TX - 3.2, TY - 1.2, 'torre_pico_andar1', -8, '1º andar', 'Torre do Pico Nevado · 1º andar')
_sl('Goblin Incendiário', TX + 2.6, TY - 1.6, 'mon_Goblin Incendiário', -8, '1 neste andar', 'Torre do Pico Nevado · 1º andar')
_sl('Escada ↓ para o térreo', TX - 4.6, TY + 3.3, 'torre_pico_terreo', -8, 'desce 1 andar', 'Torre do Pico Nevado · 1º andar')
_sl('Escada ↑ para o 2º andar', TX + 4.6, TY + 3.3, 'torre_pico_andar2', -8, 'sobe 1 andar', 'Torre do Pico Nevado · 1º andar')

_sl('2º andar', TX, TY + 5.5, 'torre_pico_andar2', -9, 'Goblin Guerreiro + pelo menos 2 Goblins Incendiários', 'Torre do Pico Nevado · 2º andar')
_sl('Goblin Guerreiro', TX - 3.4, TY - 1.0, 'torre_pico_andar2', -9, '2º andar', 'Torre do Pico Nevado · 2º andar')
_sl('Goblins Incendiários', TX + 2.4, TY - 1.2, 'mon_Goblin Incendiário', -9, 'pelo menos 2', 'Torre do Pico Nevado · 2º andar')
_sl('Escada ↓ para o 1º andar', TX - 4.6, TY + 3.3, 'torre_pico_andar1', -9, 'desce 1 andar', 'Torre do Pico Nevado · 2º andar')
_sl('Escada ↑ para o 3º andar', TX + 4.6, TY + 3.3, 'torre_pico_andar3', -9, 'sobe 1 andar', 'Torre do Pico Nevado · 2º andar')

_sl('3º andar · topo', TX, TY + 5.5, 'torre_pico_andar3', -10, 'cerca de 4 Goblins Incendiários, só eles', 'Torre do Pico Nevado · 3º andar (topo)')
_sl('Goblins Incendiários', TX - 3.4, TY - 2.2, 'mon_Goblin Incendiário', -10, 'cerca de 4 · sem Goblin Guerreiro', 'Torre do Pico Nevado · 3º andar (topo)')
_sl('Quest do Grimorium Flammels', TX, TY, 'quest_grimorium_flammels', -10, '1× por personagem · só o Mago consome', 'Torre do Pico Nevado · 3º andar (topo)')
_sl('Escada ↓ para o 2º andar', TX - 4.6, TY + 3.5, 'torre_pico_andar2', -10, 'desce 1 andar', 'Torre do Pico Nevado · 3º andar (topo)')

# ---------- fichas ----------
_DIST = ('Distribuição aprovada pelo Vinicyus em 25/12/2026: lado de fora e térreo com Goblin Guerreiro; '
         '1º andar (acima do térreo) com Goblin Guerreiro + 1 Goblin Incendiário; '
         '2º andar com Goblin Guerreiro + pelo menos 2 Goblins Incendiários; '
         '3º andar (topo / 4º piso) com cerca de 4 Goblins Incendiários, só eles, e o ponto da quest do Grimorium Flammels.')
_ESC = 'São 4 pisos no total: térreo + 3 andares acima, com escadas internas subindo 1 andar por vez. Monstro não sobe nem desce escada.'
places['torre_pico_nevado'] = {
    'nome': 'Torre do Pico Nevado',
    'status': 'Aprovado',
    'andar': ALTO + ' · exterior da torre',
    'onde': 'No pico nevado, o ponto mais alto da montanha, destino do caminho que sai do portão sul da Cidade dos Goblins e passa pelos 2 acampamentos de barracas.',
    'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: no pico nevado há a Torre do Pico Nevado. ' + _ESC + ' ' + _DIST + ' Lado de fora: Goblin Guerreiro.',
    'mapa': 'Arquitetura, altura e posição da torre: Proposta (ilustrativo). As 4 faixas externas marcam os 4 pisos. Os interiores abrem pelos botões Térreo, 1º, 2º e 3º andar.',
}
places['pico_nevado_montanha'] = {
    'nome': 'Pico nevado — Torre do Pico Nevado',
    'status': 'Aprovado',
    'andar': ALTO,
    'onde': 'No ponto mais alto da montanha, destino do caminho que sai do portão sul da Cidade dos Goblins e passa pelos 2 acampamentos de barracas.',
    'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: no pico nevado fica a Torre do Pico Nevado, com 4 pisos (térreo + 3 andares acima). ' + _DIST,
    'mapa': 'O marco anterior de destino foi substituído pela torre. Visual: Proposta (ilustrativo).',
}
places['torre_pico_terreo'] = {
    'nome': 'Torre do Pico Nevado — Térreo',
    'status': 'Aprovado',
    'andar': 'Torre do Pico Nevado · Térreo (1º piso)',
    'onde': 'Térreo da Torre do Pico Nevado, no pico nevado.',
    'oque': 'Aprovado em 25/12/2026: o térreo é guardado por Goblin Guerreiro, assim como o lado de fora. Escada interna sobe 1 andar, para o 1º andar.',
    'mapa': 'Planta interna: Proposta (ilustrativo).',
}
places['torre_pico_andar1'] = {
    'nome': 'Torre do Pico Nevado — 1º andar',
    'status': 'Aprovado',
    'andar': 'Torre do Pico Nevado · 1º andar (acima do térreo, 2º piso)',
    'onde': '1º andar acima do térreo da Torre do Pico Nevado.',
    'oque': 'Aprovado em 25/12/2026: 1º andar (acima do térreo) com Goblin Guerreiro + 1 Goblin Incendiário. Escadas internas ligam só o andar vizinho: desce ao térreo e sobe ao 2º andar.',
    'mapa': 'Planta interna: Proposta (ilustrativo).',
}
places['torre_pico_andar2'] = {
    'nome': 'Torre do Pico Nevado — 2º andar',
    'status': 'Aprovado',
    'andar': 'Torre do Pico Nevado · 2º andar (3º piso)',
    'onde': '2º andar acima do térreo da Torre do Pico Nevado.',
    'oque': 'Aprovado em 25/12/2026: 2º andar com Goblin Guerreiro + pelo menos 2 Goblins Incendiários. Escadas internas ligam só o andar vizinho: desce ao 1º andar e sobe ao 3º andar.',
    'mapa': 'Planta interna com 2 Goblins Incendiários: Proposta (ilustrativo). O aprovado é pelo menos 2.',
}
places['torre_pico_andar3'] = {
    'nome': 'Torre do Pico Nevado — 3º andar (topo)',
    'status': 'Aprovado',
    'andar': 'Torre do Pico Nevado · 3º andar (topo / 4º piso)',
    'onde': 'Último andar da Torre do Pico Nevado.',
    'oque': 'Aprovado em 25/12/2026: 3º andar (topo / 4º piso) com cerca de 4 Goblins Incendiários, só eles, sem Goblin Guerreiro, e o ponto da quest do Grimorium Flammels. Escada interna desce 1 andar, para o 2º andar.',
    'mapa': 'Planta interna: Proposta (ilustrativo).',
}
places['quest_grimorium_flammels'] = {
    'nome': 'Quest do Grimorium Flammels',
    'status': 'Aprovado',
    'andar': 'Torre do Pico Nevado · 3º andar (topo / 4º piso)',
    'onde': 'No 3º andar (topo) da Torre do Pico Nevado.',
    'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: no topo da Torre do Pico Nevado fica a quest do Grimorium Flammels. Qualquer vocação pode pegar a quest 1 vez por personagem e receber o Grimorium Flammels, mas somente o Mago pode consumi-lo para aprender a magia Flammels. O Grimório é consumível de uso único, peso 16 oz. Descrição: “Tomo encadernado em couro escurecido por brasas, cujas páginas ardem ao toque de um mago e ensinam a palavra Flammels.”',
    'mapa': 'Ponto da quest desenhado no centro do 3º andar: Proposta (ilustrativo).',
}
places['mon_Goblin Incendiário'] = {
    'nome': 'Goblin Incendiário',
    'status': 'Aprovado',
    'andar': 'Torre do Pico Nevado · 1º, 2º e 3º andares',
    'onde': 'Torre do Pico Nevado: 1 no 1º andar, pelo menos 2 no 2º andar e cerca de 4 no 3º andar (topo).',
    'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: Rank D; vida 180; defesa 2; armadura 1; velocidade 145; XP 150. Ataque: arremessa uma bombinha incendiária estilo Fogo Grego, alcance 5 SQM, intervalo 2 s; a bombinha fica 2 s no chão e explode em área de cerca de 3×3, causando 30..80 de dano. Drops: 0..50 Dracmas de bronze (100%) e 1 Fogo Grego (10%).',
    'mapa': 'Posição dos goblins dentro dos andares: Proposta (ilustrativo).',
}

# rótulos da superfície
for lab in data['labels']:
    if lab.get('p') == 'pico_nevado_montanha':
        lab['t'] = 'Torre do Pico Nevado'
        lab['s'] = 'ok'
        lab['sub'] = ALTO + ' · 4 pisos: térreo + 3 andares · quest do Grimorium Flammels no topo'
    if lab.get('p') == 'caminho_acampamentos_goblins' and 'pico' in str(lab.get('sub', '')):
        lab['sub'] = ALTO + ' · até a Torre do Pico Nevado'

data['labels'].append({'t': 'Exterior · Goblin Guerreiro', 'll': ll(TX + 8, TY + 16), 'p': 'torre_pico_nevado', 's': 'ok', 'sub': ALTO + ' · lado de fora da torre'})

for t in data.get('trajeto', []):
    if t.get('p') == 'pico_nevado_montanha':
        t['t'] = 'Torre do Pico Nevado · pico nevado'

# alvos: exterior na superfície; pisos nas vistas internas
tgt('torre_pico_nevado', TX, TY + 4, 17.4, pitch=58, bearing=180)
tgt('pico_nevado_montanha', TX, TY + 4, 17.4, pitch=58, bearing=180)
tgt('torre_pico_terreo', TX, TY, 18.6, a=-7, pitch=40, bearing=0)
tgt('torre_pico_andar1', TX, TY, 18.6, a=-8, pitch=40, bearing=0)
tgt('torre_pico_andar2', TX, TY, 18.6, a=-9, pitch=40, bearing=0)
tgt('torre_pico_andar3', TX, TY, 18.6, a=-10, pitch=40, bearing=0)
tgt('quest_grimorium_flammels', TX, TY, 19.0, a=-10, pitch=40, bearing=0)
tgt('mon_Goblin Incendiário', TX, TY, 18.8, a=-10, pitch=40, bearing=0)

data['torrePicoCentro'] = ll(TX, TY)
data['andaresVista'].update({
    '-7': 'Torre do Pico Nevado · Térreo · Goblin Guerreiro',
    '-8': 'Torre do Pico Nevado · 1º andar · Goblin Guerreiro + 1 Goblin Incendiário',
    '-9': 'Torre do Pico Nevado · 2º andar · Goblin Guerreiro + pelo menos 2 Goblins Incendiários',
    '-10': 'Torre do Pico Nevado · 3º andar (topo) · cerca de 4 Goblins Incendiários + quest do Grimorium Flammels',
})

# ---------- Códex ----------
codex = data['codex']
# Armadilhas: incluir Bomba de Presas
_arm = codex['armadilhas']['itens']
if not any(e.get('nome') == 'Bomba de Presas' for e in _arm):
    _src = next((e for e in codex['itens']['itens'] if e.get('nome') == 'Bomba de Presas'), None)
    if _src:
        _arm.append(dict(_src))

def _tem(sec, nome):
    return any(e.get('nome') == nome or str(e.get('nome', '')).startswith(nome) for e in codex[sec]['itens'])

for _sec in codex.values():
    for _e in _sec.get('itens', []):
        n = str(_e.get('nome', ''))
        if n == 'Goblin Incendiário':
            _e['alvo'] = 'mon_Goblin Incendiário'
        elif n.startswith('Grimorium Flammels'):
            _e['alvo'] = 'quest_grimorium_flammels'
        elif n.startswith('Flammels'):
            _e['alvo'] = 'quest_grimorium_flammels'
        elif n == 'Flecha Explosiva':
            _e['alvo'] = 'Chalkeús'
        elif n == 'Bomba de Presas':
            _e['alvo'] = _e.get('alvo') or 'Ákis'

if not any('Grimorium Flammels' in str(e.get('nome', '')) or 'Torre do Pico Nevado' in str(e.get('nome', '')) for e in codex['missoes']['itens']):
    codex['missoes']['itens'].append({
        'nome': 'Quest do Grimorium Flammels — Torre do Pico Nevado',
        'status': 'Aprovado',
        'alvo': 'quest_grimorium_flammels',
        'campos': [
            ['Onde', '3º andar (topo / 4º piso) da Torre do Pico Nevado'],
            ['Recompensa', 'Grimorium Flammels (16 oz, consumível de uso único)'],
            ['Repetível?', 'Não repetível (uma vez por personagem)'],
            ['Detalhes e regras', 'Qualquer vocação pode pegar a quest 1 vez por personagem e receber o Grimorium Flammels. Somente o Mago pode consumi-lo para aprender a magia Flammels.'],
        ],
    })

with open(OUT, 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9 torre do pico nevado')
print('codex', {k: len(v['itens']) for k, v in codex.items()})
print('armadilhas', [e['nome'] for e in codex['armadilhas']['itens']])
print('incendiario', _tem('monstros', 'Goblin Incendiário'), 'flammels magia', _tem('magias', 'Flammels'), 'grimorium', _tem('itens', 'Grimorium Flammels'), 'flecha', _tem('municoes', 'Flecha Explosiva'))
