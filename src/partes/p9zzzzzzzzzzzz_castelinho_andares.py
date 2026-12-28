# 27/12/2026 (chamada de voz, 23:07–23:09) — andares e quest do castelinho central da Fortaleza Principal Goblin.
# 1º andar: Goblin Mago. 2º andar: continua A definir.
# 3º andar (último andar): Goblin Mago, Goblin Incendiário e Goblin Cavaleiro de Lobo juntos,
# e 1 caixinha de quest com o Elmo Kóbalos (qualquer vocação, uma vez por personagem).
# O Elmo Kóbalos continua também como drop de 5% do Goblin Esmagador.
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))
places = data['places']
codex = data['codex']

_FX, _FY = -602.0, 188.0
CAST3 = 'castelinho_fortaleza_goblin'
CAIXA_C = 'caixa_quest_castelinho_andar3'
APROV = 'Aprovado pelo Vinicyus em 27/12/2026 (chamada de voz, 23:07–23:09)'

T1 = 'Goblin Mago'
T3 = 'Goblin Mago, Goblin Incendiário e Goblin Cavaleiro de Lobo juntos'
QUEST = ('1 caixinha de quest que dá o Elmo Kóbalos (capacete, armadura 6, Set Kóbalos, 55 oz); '
         'qualquer vocação pode pegar, uma vez por personagem')
RESUMO = ('1º andar: Goblin Mago; 2º andar: continua A definir; 3º andar (último andar): ' + T3 +
          ', e ' + QUEST + '. O Elmo Kóbalos continua também como drop de 5% do Goblin Esmagador.')

# Caixinha desenhada no 3º andar (ilustrativo), longe das escadas.
_cx, _cy = _FX, _FY - 1.2
S(rect(_cx - 1.1, _cy - 0.8, _cx + 1.1, _cy + 0.8), 0, 1.0, '#6b4423', 'sub-paredes', CAIXA_C, a=-50)
S(rect(_cx - 1.2, _cy - 0.9, _cx + 1.2, _cy + 0.9), 1.0, 1.35, '#c4a15a', 'sub-paredes', CAIXA_C, a=-50)
tgt(CAIXA_C, _cx, _cy, 19.0, a=-50, pitch=40, bearing=0)
data['alvos'][CAIXA_C] = {'ll': ll(_cx, _cy), 'z': 19.0, 'a': -50, 'p': CAIXA_C, 'pitch': 40, 'bearing': 0}

places[CAIXA_C] = {
    'nome': 'Caixinha de quest — 3º andar do castelinho central',
    'status': 'Aprovado',
    'andar': 'Castelinho da Fortaleza Goblin · 3º andar',
    'onde': 'No 3º andar (último andar) do castelinho central, bem no meio do pátio da Fortaleza Principal Goblin.',
    'oque': APROV + ': ' + QUEST + '. O 3º andar tem ' + T3 + '. O Elmo Kóbalos continua também como drop de 5% do Goblin Esmagador.',
    'mapa': 'Caixinha desenhada no 3º andar: ilustrativo.',
}

# Rótulos dos andares.
for l in data.get('subLabels', []):
    if l.get('andar') == 'Castelinho da Fortaleza Goblin · 1º andar' and l.get('t') == '1º andar':
        l['sub'] = T1
    if l.get('andar') == 'Castelinho da Fortaleza Goblin · 3º andar' and l.get('t') == '3º andar':
        l['sub'] = T3 + ' · caixinha de quest: Elmo Kóbalos'
if not any(l.get('p') == CAIXA_C for l in data.get('subLabels', [])):
    data['subLabels'].append({'t': 'Caixinha de quest', 'll': ll(_cx, _cy), 'p': CAIXA_C, 'a': -50,
                              'sub': 'uma vez por personagem · Elmo Kóbalos',
                              'andar': 'Castelinho da Fortaleza Goblin · 3º andar'})

# Textos dos locais.
_OLD_SUP = 'Monstros e conteúdo interno dos andares superiores do castelinho: A definir.'
_OLD_SUP2 = 'Monstros e conteúdo interno dos andares superiores: A definir.'
_OLD_ESTE = ' Monstros e conteúdo interno deste andar: A definir.'
for k, p in places.items():
    if not str(k).startswith(CAST3) and k != 'fortaleza_principal_goblin' and 'Fortaleza Principal Goblin' != p.get('nome'):
        pass
    for campo in ('oque', 'onde', 'mapa'):
        v = p.get(campo)
        if isinstance(v, str):
            v = v.replace(_OLD_SUP, APROV + ': ' + RESUMO)
            v = v.replace(_OLD_SUP2, APROV + ': ' + RESUMO)
            p[campo] = v

_pisos = {
    CAST3 + '_andar1': ' ' + APROV + ': neste andar fica o Goblin Mago.',
    CAST3 + '_andar2': ' Conteúdo e monstros deste andar: continua A definir.',
    CAST3 + '_andar3': ' ' + APROV + ': neste andar ficam ' + T3 + ', e há ' + QUEST + '. O Elmo Kóbalos continua também como drop de 5% do Goblin Esmagador.',
}
for pid, txt in _pisos.items():
    p = places.get(pid)
    if p is None:
        continue
    oq = p.get('oque', '')
    if _OLD_ESTE in oq:
        p['oque'] = oq.replace(_OLD_ESTE, txt)
    elif txt.strip() not in oq:
        p['oque'] = oq + txt

# Códex: Elmo Kóbalos e Set Kóbalos.
OBT = ('Vem de duas formas: drop do Goblin Esmagador, com 5% de chance, e caixinha de quest no 3º andar '
       'do castelinho central da Fortaleza Principal Goblin (qualquer vocação, uma vez por personagem). '
       'Aprovado pelo Vinicyus em 27/12/2026.')
for e in codex['capacetes']['itens']:
    if e.get('nome') == 'Elmo Kóbalos':
        for campo in e.get('campos', []):
            if campo[0] == 'Como se obtém':
                campo[1] = OBT
            if campo[0] == 'Notas':
                campo[1] = ('Aprovado pelo Vinicyus em 27/12/2026: primeiro item do Set Kóbalos (set Goblin). Capacete, armadura 6, '
                            'todas as vocações (Qualquer), 55 oz. ' + OBT)
for e in codex['sets']['itens']:
    if e.get('nome') == 'Set Kóbalos':
        for campo in e.get('campos', []):
            if campo[0] == 'Elmo Kóbalos':
                campo[1] = ('Capacete · Armadura 6 · 55 oz · Qualquer · drop do Goblin Esmagador (5%) e caixinha de quest '
                            'no 3º andar do castelinho central da Fortaleza Principal Goblin (uma vez por personagem)')

# Códex de Missões: nova quest (vem da aba Missões da planilha).
_nome_q = 'Caixinha de quest do 3º andar do castelinho central da Fortaleza Principal Goblin'
for e in codex['missoes']['itens']:
    if e.get('nome') == _nome_q:
        e['alvo'] = CAIXA_C
        e['status'] = 'Aprovado'

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9 castelinho central: andares e quest do Elmo Kóbalos')
