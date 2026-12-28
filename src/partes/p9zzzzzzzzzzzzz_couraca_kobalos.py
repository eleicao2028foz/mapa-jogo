# 27/12/2026 (chamada de voz, 23:11–23:13) — Couraça Kóbalos na quest do 3º andar do castelinho central
# e drop de 25% da Casca de Carvalho Vivo no Urso Dry.
# A quest do 3º andar do castelinho central passa a entregar 1 Elmo Kóbalos + 1 Couraça Kóbalos
# (qualquer vocação, uma vez por personagem).
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
places = data['places']
codex = data['codex']

CAIXA_C = 'caixa_quest_castelinho_andar3'
APROV2 = 'Aprovado pelo Vinicyus em 27/12/2026 (chamada de voz, 23:11–23:13)'
RECOMP = ('1 Elmo Kóbalos (capacete, armadura 6, Set Kóbalos, 55 oz) + '
          '1 Couraça Kóbalos (couraça de peito, armadura 8, Set Kóbalos, 99 oz)')

# Troca a recompensa antiga (só o Elmo) pela nova, em qualquer texto do mapa.
SUBS = [
    ('1 caixinha de quest que dá o Elmo Kóbalos (capacete, armadura 6, Set Kóbalos, 55 oz)',
     '1 caixinha de quest que dá ' + RECOMP),
    ('caixinha de quest: Elmo Kóbalos', 'caixinha de quest: 1 Elmo Kóbalos + 1 Couraça Kóbalos'),
    ('uma vez por personagem · Elmo Kóbalos', 'uma vez por personagem · 1 Elmo Kóbalos + 1 Couraça Kóbalos'),
]

def _troca(v):
    if not isinstance(v, str):
        return v
    for a, b in SUBS:
        v = v.replace(a, b)
    return v

def _anda(o):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            o[k] = _anda(v)
        return o
    if isinstance(o, list):
        return [_anda(v) for v in o]
    return _troca(o)

_anda(data)

if CAIXA_C in places and APROV2 not in places[CAIXA_C].get('oque', ''):
    places[CAIXA_C]['oque'] = places[CAIXA_C].get('oque', '') + ' ' + APROV2 + ': a caixinha passa a entregar ' + RECOMP + '.'

# Códex: Couraça Kóbalos (nova peça) e Set Kóbalos com 2 peças.
DESC_C = 'Couraça pesada de ferro escuro batido com placas sobrepostas, rebites grossos e reforço de couro grosso nos ombros.'
arm = codex['armaduras']['itens']
arm[:] = [e for e in arm if e.get('nome') != 'Couraça Kóbalos']
arm.append({
    'nome': 'Couraça Kóbalos',
    'status': 'Aprovado',
    'alvo': CAIXA_C,
    'campos': [
        ['Set', 'Set Kóbalos'],
        ['Tipo / slot', 'Couraça (peito)'],
        ['Armadura', '8'],
        ['Peso (oz)', '99'],
        ['Vocação', 'Qualquer'],
        ['Como se obtém', 'Quest do 3º andar do castelinho central da Fortaleza Principal Goblin: a caixinha de quest entrega ' + RECOMP + ' (qualquer vocação, uma vez por personagem). ' + APROV2 + '.'],
        ['Descrição aprovada', DESC_C],
        ['Notas', APROV2 + ': Couraça Kóbalos, 2ª peça do Set Kóbalos (set Goblin), junto com o Elmo Kóbalos; Couraça (peito); armadura 8 (a armadura de peito mais forte do jogo atualmente); peso 99 oz; vocação Qualquer.'],
    ],
})

for e in codex['sets']['itens']:
    if e.get('nome') == 'Set Kóbalos':
        campos = e.setdefault('campos', [])
        if not any(c[0] == 'Couraça Kóbalos' for c in campos):
            idx = next((i for i, c in enumerate(campos) if c[0] == 'Elmo Kóbalos'), len(campos) - 1)
            campos.insert(idx + 1, ['Couraça Kóbalos', 'Couraça (peito) · Armadura 8 · 99 oz · Qualquer · caixinha de quest no 3º andar do castelinho central da Fortaleza Principal Goblin (uma vez por personagem)'])
        for c in campos:
            if c[0] == 'Notas' and 'Couraça Kóbalos' not in c[1]:
                c[1] = c[1] + ' ' + APROV2 + ': o Set Kóbalos ganhou a 2ª peça, a Couraça Kóbalos (Couraça (peito), armadura 8, 99 oz, Qualquer).'

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9 couraca kobalos e casca 25%')
