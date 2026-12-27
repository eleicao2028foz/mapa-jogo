# 27/12/2026 — regra de exhaust entre magias de ataque, no topo da aba Magias.
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))

mags = data['codex']['magias']['itens']
nome = 'Regras de exhaust de magias e poções'
mags[:] = [e for e in mags if e.get('nome') not in (nome, 'Regra de exhaust de magias de ataque', 'Regra de exhaust de magias de ataque e de cura')]
mags.insert(0, {
    'nome': nome,
    'status': 'Aprovado',
    'grupo': 'Regras gerais',
    'campos': [
        ['Regra', 'Decisão final do Vinicyus em 27/12/2026: magias de ataque têm exhaust mínimo global de 1,5 s entre uma magia de ataque e outra, além do cooldown próprio de cada magia. Magias de cura (healing) têm exhaust mínimo global de 1 s entre uma magia de cura e outra, além do cooldown próprio de cada magia. Poções têm exhaust mínimo de 1 s entre uma poção e outra, independente das magias.'],
    ],
})

alq = data['codex']['alquimia']['itens']
alq[:] = [e for e in alq if e.get('nome') != 'Exhaust mínimo entre poções']
alq.insert(0, {
    'nome': 'Exhaust mínimo entre poções',
    'status': 'Aprovado',
    'grupo': 'Regras gerais',
    'campos': [['Regra', 'Decisão final do Vinicyus em 27/12/2026: poções têm exhaust mínimo de 1 s entre uma poção e outra, independente das magias.']],
})

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zzzzzzzzzz exhaust magias')
