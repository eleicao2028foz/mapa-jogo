# 27/12/2026 — cartões de Nível 1 das magias de cura e aba Grimórios.
import json

if 'data' not in globals():
    _raw = open('/workspace/jogo/mapa3d/data.js', encoding='utf-8').read()
    data = json.loads(_raw[len('window.CIDADE='):].rstrip().rstrip(';'))

mags = data['codex']['magias']['itens']
mags[:] = [e for e in mags if e.get('nome') not in (
    'Recuperação / Sanation — Nível 1 ★',
    'Sanation Max — Nível 1 ★',
)]

def _apos(nome, novo):
    for i, e in enumerate(mags):
        if e.get('nome') == nome:
            mags.insert(i + 1, novo)
            return
    mags.append(novo)

_apos('Recuperação / Sanation — Knight', {
    'nome': 'Recuperação / Sanation — Nível 1 ★',
    'status': 'Aprovado',
    'alvo': 'caixas_portao_submundo',
    'grupo': 'Nível 1 ★',
    'campos': [
        ['Palavra mágica', 'Sanation'],
        ['Vocação', 'Knight'],
        ['Nível', '3 + Grimorium Sanation'],
        ['Magic Level mínimo', '0'],
        ['Mana', '50'],
        ['Efeito', 'Cura 15 de vida/s por 4 s = 60 no total'],
        ['Como se desbloqueia', 'Uso único do Grimorium Sanation. Exibe estrelinha de nível na interface de magias.'],
        ['Notas', 'Aprovado em 25/12/2026. A entrada base Recuperação / Sanation — Knight continua no Códex, com o nível base.'],
    ],
})
_apos('Sanation Max — Mago e Paladino', {
    'nome': 'Sanation Max — Nível 1 ★',
    'status': 'Aprovado',
    'alvo': 'caixas_portao_submundo',
    'grupo': 'Nível 1 ★',
    'campos': [
        ['Palavra mágica', 'Sanation Max'],
        ['Vocação', 'Mago e Paladino'],
        ['Nível', '5 + Grimorium Sanation'],
        ['Magic Level mínimo', '0'],
        ['Mana', '110'],
        ['Efeito', 'Cura 25 de vida/s por 5 s = 125 no total'],
        ['Como se desbloqueia', 'Uso único do Grimorium Sanation. Exibe estrelinha de nível na interface de magias.'],
        ['Notas', 'Aprovado em 25/12/2026. A entrada base Sanation Max — Mago e Paladino continua no Códex, com o nível base.'],
    ],
})

data['codex']['grimorios'] = {
    'titulo': 'Grimórios',
    'itens': [
        {
            'nome': 'Grimorium Sanation',
            'status': 'Aprovado',
            'alvo': 'caixas_portao_submundo',
            'campos': [
                ['Peso (oz)', '16'],
                ['Onde se obtém', 'Entregue pela 3ª caixa clicável em frente ao Portão do Submundo (Caverna do Portão do Submundo, subsolo −2), uma vez por personagem.'],
                ['Quem pode pegar', 'Uma vez por personagem, na 3ª caixa clicável em frente ao Portão do Submundo.'],
                ['Quem pode consumir', 'Qualquer vocação pode consumir o Grimorium Sanation. Ele sobe a Sanation do Knight e a Sanation Max do Mago e do Paladino.'],
                ['Efeito', 'Aumenta em 1 nível as magias de cura Sanation (Knight) e Sanation Max (Mago e Paladino), exibindo uma estrelinha de nível na interface de magias. Nível 1: Sanation cura 15 de vida por segundo durante 4 s (60 no total) e custa 50 de mana; Sanation Max cura 25 de vida por segundo durante 5 s (125 no total) e custa 110 de mana. Uso único: é consumido ao ler. Serve exclusivamente para subir essas duas magias para o nível 1. Não permite subir para o nível 2 nem upar outras magias, mesmo que o jogador encontre outro Grimorium Sanation.'],
                ['Notas', 'Aprovado em 25/12/2026. O peso 16 oz está na planilha como proposta, até confirmação.'],
            ],
        },
        {
            'nome': 'Grimorium Flammels',
            'status': 'Aprovado',
            'alvo': 'quest_grimorium_flammels',
            'campos': [
                ['Peso (oz)', '16'],
                ['Onde se obtém', 'Recompensa da quest da Torre do Pico Nevado.'],
                ['Quem pode pegar', 'Qualquer vocação pode pegar a quest uma vez por personagem e receber o Grimório.'],
                ['Quem pode consumir', 'Somente o Mago pode consumi-lo.'],
                ['Efeito', 'Consumível de uso único. Ao ser consumido por um Mago, o Mago ganha uma nova magia de cone de fogo: rajada/onda de fogo em formato de cone aberto à frente dele, dano 40..100, 200 de mana, cooldown de 4 segundos.'],
                ['Descrição', 'Tomo encadernado em couro escurecido por brasas, cujas páginas ardem ao toque de um mago e ensinam a palavra Flammels.'],
            ],
        },
    ],
}

with open('/workspace/jogo/mapa3d/data.js', 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p9zzzzzzzzz magias nivel 1 e grimorios')
