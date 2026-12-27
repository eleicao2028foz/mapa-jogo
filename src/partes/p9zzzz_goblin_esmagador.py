# 27/12/2026 — Goblin Esmagador, 32º monstro, aprovado pelo Vinicyus.
# 1 guardião no térreo de cada Torre Goblin 2 a 7. Não fica na Torre Goblin 1.
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
solids = data['solids']['features']

TORRES = [
    (2, (-575.0, 270.0), -23, 'torre_orc_2_terreo'),
    (3, (-600.0, 232.0), -27, 'torre_orc_3_terreo'),
    (4, (-911.0, 337.0), -31, 'torre_orc_4_terreo'),
    (5, (-932.0, 241.0), -35, 'torre_orc_5_terreo'),
    (6, (-1000.0, 280.0), -39, 'torre_orc_6_terreo'),
    (7, (-868.0, 426.0), -43, 'torre_orc_7_terreo'),
]
PLACE = 'mon_Goblin Esmagador'

def _esmagador(x, y, a):
    S(circ(x, y, 0.85, 8), 0, 2.1, '#6a4a32', 'sub-paredes', PLACE, a=a)
    S(circ(x, y, 0.5, 8), 2.1, 2.9, '#3d6b3a', 'sub-paredes', PLACE, a=a)
    S(rect(x + 0.7, y - 0.18, x + 1.8, y + 0.18), 1.3, 1.7, '#5a4632', 'sub-paredes', PLACE, a=a)
    S(circ(x + 1.9, y, 0.38, 6), 1.1, 1.9, '#7a746c', 'sub-paredes', PLACE, a=a)

_GUARD = 'Aprovado pelo Vinicyus em 27/12/2026: 1 Goblin Esmagador guardião no térreo, protegendo a caixinha de quest.'

for n, (tx, ty), a, piso in TORRES:
    gx, gy = tx + 3.0, ty - 1.4
    _esmagador(gx, gy, a)
    data['subLabels'].append({
        't': 'Goblin Esmagador',
        'll': ll(gx, gy - 1.6),
        'p': PLACE,
        'a': a,
        'sub': '1 guardião · protege a caixinha de quest',
        'andar': 'Torre Goblin %d · Térreo' % n,
    })
    card = places.get(piso)
    if card and 'Goblin Esmagador' not in card.get('oque', ''):
        card['oque'] = card.get('oque', '') + ' ' + _GUARD
    vista = data['andaresVista'].get(str(a), '')
    if 'Goblin Esmagador' not in vista:
        data['andaresVista'][str(a)] = vista + ' · 1 Goblin Esmagador'

places[PLACE] = {
    'nome': 'Goblin Esmagador',
    'status': 'Aprovado',
    'andar': 'Térreo das Torres Goblin 2 a 7',
    'onde': '1 guardião no térreo de cada Torre Goblin 2 a 7, protegendo a caixinha de quest. Não fica na Torre Goblin 1.',
    'oque': 'Aprovado pelo Vinicyus em 27/12/2026, 32º monstro do jogo. Rank D; vida 300; XP 200; defesa 4; armadura 3; velocidade 125. Ataque: clava corpo a corpo 30..110, intervalo 2 s; 20% de chance de stun por 1,5 s, com recarga de 8 s entre stuns. Drops: Clava Rópalon (5%), 5..50 Dracmas de bronze (100%) e Filé Escuro (25%).',
    'mapa': 'Figura no térreo, junto da caixinha: Proposta (ilustrativo).',
}
tgt(PLACE, -575.0 + 3.0, 270.0 - 1.4, 18.8, a=-23, pitch=40, bearing=0)

codex = data['codex']
mons = codex['monstros']['itens']
mons[:] = [e for e in mons if e.get('nome') != 'Goblin Esmagador']
mons.append({
    'nome': 'Goblin Esmagador',
    'status': 'Aprovado',
    'alvo': PLACE,
    'campos': [
        ['Local', 'Térreo de cada Torre Goblin 2 a 7: 1 guardião em cada térreo, protegendo a caixinha de quest. Não fica na Torre Goblin 1, que é a entrada pelo chão. Aprovado pelo Vinicyus em 27/12/2026.'],
        ['HP', '300'],
        ['Defesa', '4'],
        ['Armadura', '3'],
        ['Dano', '30..110 (clava, corpo a corpo)'],
        ['Tipo de dano', 'Físico, corpo a corpo (clava); 20% de chance de atordoar (stun) por 1,5 s, com recarga de 8 s entre stuns'],
        ['Intervalo', '2 s'],
        ['Alcance', 'corpo a corpo'],
        ['XP', '200'],
        ['Rank (F a A, S especial)', 'D'],
        ['Velocidade de movimento', '125'],
        ['Outras regras', 'Aprovado pelo Vinicyus em 27/12/2026 (32º monstro do jogo). 1 guardião no térreo de cada Torre Goblin 2 a 7, protegendo a caixinha de quest (fora da Torre Goblin 1).'],
        ['Drops', 'Clava Rópalon (5%), 5..50 Dracmas de bronze (100%) e Filé Escuro (25%).'],
    ],
})

for e in codex['armas']['itens']:
    if e.get('nome') == 'Clava Rópalon':
        for campo in e.get('campos', []):
            if campo[0] == 'Como se obtém' and 'Goblin Esmagador' not in campo[1]:
                campo[1] = campo[1] + ' A partir de 27/12/2026, também dropa do Goblin Esmagador (5%), além da quest do monólito (nível 6).'
            if campo[0] == 'Notas' and 'Goblin Esmagador' not in campo[1]:
                campo[1] = campo[1] + ' Decisão do Vinicyus em 27/12/2026: a Clava Rópalon também dropa do Goblin Esmagador (5%), além de continuar sendo recompensa da quest do monólito (nível 6).'

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zzzz goblin esmagador')
