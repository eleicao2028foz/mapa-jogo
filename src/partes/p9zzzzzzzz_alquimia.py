# 27/12/2026 — aba Alquimia do Códex, lida da planilha design_jogo.xlsx (somente leitura).
import json
import openpyxl

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))

wb = openpyxl.load_workbook('/workspace/jogo/design_jogo.xlsx', data_only=True, read_only=True)
ws = wb['Alquimia']
rows = []
for row in ws.iter_rows(values_only=True):
    rows.append([('' if c is None else str(c).strip()) for c in row])

def cell(r, i):
    return r[i] if i < len(r) else ''

intro = ''
regras = []
receitas = []
curva = []
for r in rows:
    nome = cell(r, 0)
    if nome == 'Alquimia e Produção':
        continue
    if not nome and cell(r, 0) == '':
        # intro is the long paragraph in row 2, first cell
        pass
    if nome.startswith('Começa em 10'):
        intro = nome
        continue
    if nome.startswith('Receita '):
        receitas.append(r)
    elif nome.startswith('Produções de '):
        curva.append(r)
    elif nome and nome not in ('Tema',) and cell(r, 1):
        regras.append(r)

VOC = {
    'Pox Mini': 'Qualquer vocação',
    'Mana Mini': 'Qualquer vocação',
    'Poção Tachis': 'Qualquer vocação',
    'Antídoto': 'Qualquer vocação',
    'Pox Média': 'Qualquer vocação',
    'Mana Média': 'Qualquer vocação',
    'Pedra Astra Reforçada': 'Somente Paladino',
    'Bomba de Presas': 'Somente Paladino (a bomba pronta pode ser arremessada por qualquer vocação)',
    'Orvalho de Selḗnē': 'Somente Mago',
    'Líquido Vital': 'Somente Mago',
    'Líquido Arcano': 'Somente Mago',
}

FORMULA = {
    'Pox Mini': 'Fórmula da Pox Mini · Émporos · 1000 dracmas · sem limite de compra · exige só Alquimia 10, sem missão',
    'Mana Mini': 'Fórmula da Mana Mini · Émporos · 1500 dracmas · sem limite de compra · exige só Alquimia 10, sem missão',
    'Poção Tachis': 'Fórmula da Tachis · 3ª missão de Atos ou Émporos · 3000 dracmas · sem limite de compra, só para quem já fez a 3ª missão de Atos e tem Alquimia 12',
    'Antídoto': 'Fórmula do Antídoto · centro do Labirinto de Dédalo, 4ª missão de Atos, ou Émporos · 3500 dracmas · sem limite de compra, só para quem já fez a 4ª missão de Atos e tem Alquimia 12',
    'Pox Média': 'Fórmula da Pox Média · Émporos · 2500 dracmas',
    'Mana Média': 'Fórmula da Mana Média · Émporos · 2500 dracmas',
    'Pedra Astra Reforçada': 'Fórmula da Pedra Astra Reforçada · Émporos · 3000 dracmas, só libera com Alquimia 15 · também na Estátua com compartimento secreto no canto noroeste do Labirinto de Dédalo',
    'Orvalho de Selḗnē': 'Fórmula do Orvalho de Selḗnē · Émporos · 2500 dracmas, só com Alquimia 14',
    'Bomba de Presas': 'Fórmula da Bomba de Presas · Émporos · 7.000 dracmas · sem limite de compra · libera com Alquimia 16',
    'Líquido Vital': 'Fórmula do Líquido Vital · Émporos · 8.000 dracmas · requisito Alquimia 15, somente Mago',
    'Líquido Arcano': 'Fórmula do Líquido Arcano · Émporos · 8.000 dracmas · requisito Alquimia 15, somente Mago',
}

MAT = {
    'Pox Mini': '10 Kerási + 2 Penas de Kórax',
    'Mana Mini': '2 Penas de Glaux + 1 Gota de Sophía',
    'Poção Tachis': '3 Tentáculos de Polýpous + 2 Penas de Kórax, por frasco',
    'Antídoto': '3 Fios de Arachnídion + 2 Patas de Arachnídion, por frasco',
    'Pox Média': '15 Romãs de Perséfone + 2 Penas de Kórax',
    'Mana Média': '10 Romãs de Perséfone + 2 Penas de Glaux + 1 Gota de Sophía + 1 Essência de Alma',
    'Pedra Astra Reforçada': '10 Pedras Astra + 20 Argilas + 2 Lascas de Karkóchlos → 5 Pedras Astra Reforçadas',
    'Orvalho de Selḗnē': '5 Romãs de Perséfone + 2 Penas de Glaux + 1 Gota de Sophía → 1 Orvalho de Selḗnē',
    'Bomba de Presas': '1 Pedra Astra Reforçada + 5 Presas Finas → 1 Bomba de Presas',
    'Líquido Vital': '1 Grito Cristalizado + 5 Essências de Alma + 1 Pox Média → 1 Líquido Vital',
    'Líquido Arcano': '5 Essências de Alma + 5 Gotas de Sophía + 1 Mana Média → 1 Líquido Arcano',
}

EFEITO = {
    'Pox Mini': 'Poção geral. Também pode ser obtida na troca do Allaxos com os mesmos materiais.',
    'Mana Mini': 'Poção geral. As duas primeiras fórmulas do jogo, junto com a Pox Mini.',
    'Poção Tachis': 'Poção geral.',
    'Antídoto': 'Poção geral. Peso da poção: 2 oz.',
    'Pox Média': 'Cura 60..100 de vida na hora. Espera 1 s. Peso 2 oz. Também pode ser obtida na troca do Allaxos com os mesmos materiais.',
    'Mana Média': 'Restaura 60..100 de mana. Espera 1 s. Peso 2 oz. Também é troca no Allaxos com os mesmos materiais. O Bíblos vende a poção por 150 dracmas.',
    'Pedra Astra Reforçada': 'Munição da Fenda, ataque 10, peso 4 oz. Produz 5 unidades.',
    'Orvalho de Selḗnē': 'Peso 1 oz. Material da troca no Allaxos: 2 Orvalhos de Selḗnē = 1 Talismã Selḗnē.',
    'Bomba de Presas': 'Armadilha arremessável / granada. Alcance 5 SQM, espera 2 s, dano radial 20..50 em área de raio 1 SQM (3×3). Peso 10 oz. Qualquer vocação pode arremessar depois de pronta.',
    'Líquido Vital': 'Peso 2 oz. Usado para preencher o Talismã Oco e criar o Talismã Vital.',
    'Líquido Arcano': 'Peso 2 oz. Usado para preencher o Talismã Oco e criar o Talismã Arcano.',
}

itens = []
itens.append({
    'nome': 'Regras gerais de Alquimia',
    'status': 'Aprovado',
    'grupo': 'Regras gerais',
    'campos': [
        ['Resumo', intro],
        ['Fonte', 'Aba Alquimia da planilha design_jogo.xlsx.'],
    ],
})
for r in regras:
    itens.append({
        'nome': cell(r, 0),
        'status': cell(r, 3) or 'Aprovado',
        'grupo': 'Regras gerais',
        'campos': [x for x in [
            ['Detalhe', cell(r, 1)],
            ['Valor', cell(r, 2)],
            ['Notas', cell(r, 4)],
        ] if x[1]],
    })
if curva:
    linhas = []
    for r in curva:
        linhas.append(cell(r, 0) + ': ' + cell(r, 2) + ' (' + (cell(r, 3) or '') + ')')
    itens.append({
        'nome': 'Curva de produções por nível',
        'status': 'Aprovado',
        'grupo': 'Regras gerais',
        'campos': [['Níveis', ' · '.join(linhas)]],
        'lista': ['Produções por nível'] + linhas,
    })

def _nivel(r):
    txt = cell(r, 2)
    num = ''.join(ch for ch in txt if ch.isdigit())
    return int(num) if num else 99
receitas.sort(key=_nivel)

for r in receitas:
    nome = cell(r, 0).replace('Receita ', '', 1)
    nivel = cell(r, 2) or ''
    itens.append({
        'nome': nome,
        'status': cell(r, 3) or 'Aprovado',
        'grupo': 'Receitas · ' + nivel,
        'campos': [x for x in [
            ['Nível de Alquimia', nivel],
            ['Vocação', VOC.get(nome, '')],
            ['Fórmula', FORMULA.get(nome, '')],
            ['Materiais', MAT.get(nome, '')],
            ['Resultado / efeito', EFEITO.get(nome, '')],
            ['Detalhe da planilha', cell(r, 1)],
            ['Notas', cell(r, 4)],
        ] if x[1]],
    })

data['codex']['alquimia'] = {'titulo': 'Alquimia', 'itens': itens}

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zzzzzzzz alquimia', len(receitas), 'receitas', len(itens), 'itens')
