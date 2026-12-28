# 27/12/2026 (23:37) — 2º andar do castelinho central da Fortaleza Principal Goblin:
# Goblin Incendiário e Goblin Cavaleiro de Lobo. Idempotente: pode rodar várias vezes.
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
places = data['places']

T2 = 'Goblin Incendiário e Goblin Cavaleiro de Lobo'
DEC = 'Definido pelo Vinicyus em 27/12/2026 (23:37)'

def _fix(v):
    if not isinstance(v, str):
        return v
    v = v.replace('2º andar: continua A definir', '2º andar: ' + T2 + ' (definido pelo Vinicyus em 27/12/2026, 23:37)')
    v = v.replace('Conteúdo e monstros deste andar: continua A definir.',
                  DEC + ': neste andar ficam o Goblin Incendiário e o Goblin Cavaleiro de Lobo.')
    return v

for p in places.values():
    for campo in ('oque', 'onde', 'mapa'):
        if campo in p:
            p[campo] = _fix(p[campo])

for l in data.get('subLabels', []):
    if l.get('andar') == 'Castelinho da Fortaleza Goblin · 2º andar' and l.get('t') == '2º andar':
        l['sub'] = T2

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9 castelinho central: 2º andar')
