# 27/12/2026 — Elmo Kóbalos e conteúdo da caixinha da Torre Goblin 7.
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))

codex = data['codex']
DESC = 'Elmo escuro de ferro batido com rebites grossos e proteção frontal rígida.'

caps = codex['capacetes']['itens']
caps[:] = [e for e in caps if e.get('nome') != 'Elmo Kóbalos']
caps.append({
    'nome': 'Elmo Kóbalos',
    'status': 'Aprovado',
    'alvo': 'mon_Goblin Esmagador',
    'campos': [
        ['Set', 'Set Kóbalos'],
        ['Tipo / slot', 'Capacete'],
        ['Armadura', '6'],
        ['Peso (oz)', '55'],
        ['Vocação', 'Qualquer'],
        ['Como se obtém', 'Drop do Goblin Esmagador, com 5% de chance. Aprovado pelo Vinicyus em 27/12/2026.'],
        ['Descrição aprovada', DESC],
        ['Notas', 'Aprovado pelo Vinicyus em 27/12/2026: primeiro item do Set Kóbalos (set Goblin). Capacete, armadura 6, todas as vocações (Qualquer), 55 oz. Drop do Goblin Esmagador com 5% de chance.'],
    ],
})

sets = codex['sets']['itens']
sets[:] = [e for e in sets if e.get('nome') != 'Set Kóbalos']
sets.append({
    'nome': 'Set Kóbalos',
    'status': 'Aprovado',
    'alvo': 'mon_Goblin Esmagador',
    'campos': [
        ['Elmo Kóbalos', 'Capacete · Armadura 6 · 55 oz · Qualquer · drop do Goblin Esmagador (5%)'],
        ['Notas', 'Aprovado pelo Vinicyus em 27/12/2026: o Set Kóbalos é o set Goblin. O primeiro item é o Elmo Kóbalos. Descrição: “' + DESC + '”'],
    ],
})

for e in codex['monstros']['itens']:
    if e.get('nome') == 'Goblin Esmagador':
        for campo in e.get('campos', []):
            if campo[0] == 'Drops' and 'Elmo Kóbalos' not in campo[1]:
                campo[1] = 'Clava Rópalon (5%), 5..50 Dracmas de bronze (100%), Filé Escuro (25%) e Elmo Kóbalos (5%).'

CONTEUDO7 = '3 Pox Médias + 3 Mana Médias + 2 Tachis'

def _troca_caixa7(texto):
    if not isinstance(texto, str):
        return texto
    return (texto
        .replace('Conteúdo da caixinha: A definir.', 'Conteúdo aprovado pelo Vinicyus em 27/12/2026: ' + CONTEUDO7 + '.')
        .replace('Conteúdo: A definir.', 'Conteúdo aprovado pelo Vinicyus em 27/12/2026: ' + CONTEUDO7 + '.')
        .replace('conteúdo A definir', CONTEUDO7)
        .replace('o conteúdo dela está A definir', 'o conteúdo dela é ' + CONTEUDO7))

for k in ('torre_orc_7', 'torre_orc_7_terreo', 'torre_orc_7_andar1', 'torre_orc_7_andar2', 'torre_orc_7_andar3', 'caixa_quest_torre_orc_7'):
    if k in places:
        for campo in ('oque', 'onde', 'mapa', 'nome'):
            if campo in places[k]:
                places[k][campo] = _troca_caixa7(places[k][campo])

for l in data.get('subLabels', []):
    if l.get('p') == 'caixa_quest_torre_orc_7' or ('Torre Goblin 7' in str(l.get('andar', '')) and 'A definir' in str(l.get('sub', '')) and 'caixinha' in str(l.get('t', '')).lower()):
        l['sub'] = _troca_caixa7(l.get('sub', ''))
        if l.get('sub') == '1× por personagem · A definir':
            l['sub'] = '1× por personagem · ' + CONTEUDO7

for t in data.get('trajeto', []):
    if str(t.get('n')) == '36':
        t['t'] = _troca_caixa7(t.get('t', ''))

for e in codex['missoes']['itens']:
    nome = str(e.get('nome', ''))
    if nome == 'Caixinha de quest — Torre Goblin 7':
        e['status'] = 'Aprovado'
        for campo in e.get('campos', []):
            if campo[0] == 'Recompensa':
                campo[1] = CONTEUDO7
            if campo[0] == 'Detalhes e regras':
                campo[1] = 'Aprovado pelo Vinicyus em 27/12/2026: a caixinha de quest no térreo da Torre Goblin 7 dá ' + CONTEUDO7 + '. É 1× por personagem.'
    if nome.startswith('Caixinhas de quest das Torres Goblin 2 a 7'):
        e['status'] = 'Aprovado'
        for campo in e.get('campos', []):
            if campo[0] == 'Recompensa':
                campo[1] = campo[1].replace('Torre Goblin 7 (térreo): A definir.', 'Torre Goblin 7 (térreo): ' + CONTEUDO7 + '.')
            if campo[0] == 'Detalhes e regras':
                campo[1] = campo[1].replace('o conteúdo dela está A definir', 'o conteúdo dela é ' + CONTEUDO7)
                if 'todas as 6 caixinhas' not in campo[1]:
                    campo[1] += ' Em 27/12/2026 o Vinicyus fechou o conteúdo da caixinha da Torre Goblin 7: ' + CONTEUDO7 + '. As 6 caixinhas das Torres Goblin 2 a 7 estão fechadas.'

if PLACE := places.get('mon_Goblin Esmagador'):
    if 'Elmo Kóbalos' not in PLACE.get('oque', ''):
        PLACE['oque'] = PLACE.get('oque', '').replace('Filé Escuro (25%).', 'Filé Escuro (25%) e Elmo Kóbalos (5%).')

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zzzzz elmo kobalos e torre 7')
