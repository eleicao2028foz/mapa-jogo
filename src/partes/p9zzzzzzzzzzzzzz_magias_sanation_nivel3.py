# 27/12/2026 (chamada de voz, 23:15–23:16) — cards de Sanation dentro do grupo Nível 3 de Magias.
# Não deve existir um grupo/cabeçalho separado "Nível 1 ★" em Magias.
# Dentro de "Nível 3" ficam, como cards separados e clicáveis, nesta ordem:
#   1. Recuperação / Sanation — Knight
#   2. Recuperação / Sanation — Nível 1 ★
#   3. Sanation Max — Mago e Paladino
#   4. Sanation Max — Nível 1 ★
# O nível próprio de cada magia (campo "Nível") não muda. Idempotente: pode rodar várias vezes.
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))

mags = data['codex']['magias']['itens']
ORDEM_SAN = [
    'Recuperação / Sanation — Knight',
    'Recuperação / Sanation — Nível 1 ★',
    'Sanation Max — Mago e Paladino',
    'Sanation Max — Nível 1 ★',
]
por_nome = {}
for e in mags:
    if e.get('nome') in ORDEM_SAN and e.get('nome') not in por_nome:
        por_nome[e.get('nome')] = e
faltando = [n for n in ORDEM_SAN if n not in por_nome]
if faltando:
    raise SystemExit('Cards de Sanation não encontrados: ' + ', '.join(faltando))

resto = [e for e in mags if e.get('nome') not in ORDEM_SAN]
for n in ORDEM_SAN:
    por_nome[n]['grupo'] = 'Nível 3'

# Posição: logo depois do último card que já está no grupo Nível 3 (sem contar os de Sanation).
idx_n3 = [i for i, e in enumerate(resto) if e.get('grupo') == 'Nível 3']
if idx_n3:
    pos = idx_n3[-1] + 1
else:
    pos = len(resto)
novo = resto[:pos] + [por_nome[n] for n in ORDEM_SAN] + resto[pos:]
mags[:] = novo

# Nenhum card de Magias pode ficar num grupo "Nível 1 ★".
for e in mags:
    if str(e.get('grupo', '')).startswith('Nível 1 ★'):
        raise SystemExit('Ainda há grupo Nível 1 ★ em Magias: ' + str(e.get('nome')))

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9 magias: 4 cards de Sanation no grupo Nível 3')
