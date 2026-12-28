# 27/12/2026 (23:36) — Couro Cravejado, produto de criatura do Goblin Esmagador (drop 20%).
# Aprovado pelo Vinicyus: "o puro cravejar tá aprovado". Descrição e preço de venda ainda não definidos.
# Idempotente: pode rodar várias vezes.
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
codex = data['codex']
places = data['places']

for e in codex['monstros']['itens']:
    if e.get('nome') == 'Goblin Esmagador':
        for campo in e.get('campos', []):
            if campo[0] == 'Drops' and 'Couro Cravejado' not in str(campo[1]):
                campo[1] = 'Clava Rópalon (5%), 5..50 Dracmas de bronze (100%), Filé Escuro (25%), Elmo Kóbalos (5%) e Couro Cravejado (20%).'

p = places.get('mon_Goblin Esmagador')
if p is not None:
    for campo in ('oque', 'notas'):
        v = p.get(campo)
        if isinstance(v, str) and 'Couro Cravejado' not in v and 'Filé Escuro (25%)' in v:
            p[campo] = v.replace('e Filé Escuro (25%) e Elmo Kóbalos (5%)', ', Filé Escuro (25%), Elmo Kóbalos (5%) e Couro Cravejado (20%)', 1).replace(') ,', '),')

itens = codex['itens']['itens']
itens[:] = [e for e in itens if e.get('nome') != 'Couro Cravejado']
itens.append({
    'nome': 'Couro Cravejado',
    'status': 'Parcial / com ressalva',
    'alvo': 'mon_Goblin Esmagador',
    'campos': [
        ['Categoria', 'Produto de criatura'],
        ['Peso (oz)', '4,5'],
        ['Empilhável', 'Sim'],
        ['Como se obtém', 'Drop do Goblin Esmagador, com 20% de chance. Aprovado pelo Vinicyus em 27/12/2026 (23:36).'],
        ['Descrição', 'A definir (ainda não definida pelo Vinicyus).'],
        ['Preço de venda', 'A definir.'],
        ['Notas', 'Aprovado pelo Vinicyus em 27/12/2026 (23:36): produto de criatura Couro Cravejado, drop de 20% do Goblin Esmagador; peso 4,5 oz; empilhável. Descrição e preço de venda ainda não definidos.'],
    ],
})

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9 couro cravejado')
