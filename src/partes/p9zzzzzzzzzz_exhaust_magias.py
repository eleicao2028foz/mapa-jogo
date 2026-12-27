# 27/12/2026 — regra de exhaust entre magias de ataque, no topo da aba Magias.
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))

mags = data['codex']['magias']['itens']
nome = 'Regra de exhaust de magias de ataque'
mags[:] = [e for e in mags if e.get('nome') != nome]
mags.insert(0, {
    'nome': nome,
    'status': 'Aprovado',
    'grupo': 'Regras gerais',
    'campos': [
        ['Regra', 'Aprovado em 27/12/2026: além do cooldown/exhaust próprio de cada magia (ex.: 2 s, 4 s, 5 s, 6 s), entre uma magia de ataque e outra existe sempre um exhaust mínimo de 1,5 segundo, impedindo o jogador de clicar em duas magias de ataque e lançar ambas ao mesmo tempo.'],
    ],
})

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zzzzzzzzzz exhaust magias')
