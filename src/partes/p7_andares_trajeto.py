# 25/12/2026 — Andares e trajetos da montanha no mapa 3D (pedido do Vinicyus) +
# Parede de ferro e o que há atrás dela (aprovado em 25/12/2026).
# Roda por último: ajusta rótulos/fichas já montados e acrescenta o trajeto.

# ---------- 1. Parede de ferro: textos que ainda diziam "gelo" ----------
def _ferro(s):
    if not isinstance(s, str):
        return s
    s = s.replace('Parede de gelo', 'Parede de ferro').replace('parede de gelo', 'parede de ferro')
    s = s.replace('parede de ferro congelada', 'parede de ferro')
    return s

def _walk_ferro(o):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if isinstance(v, str):
                o[k] = _ferro(v)
            else:
                _walk_ferro(v)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                o[i] = _ferro(v)
            else:
                _walk_ferro(v)

for _l in labels:
    pass
labels = [tuple(_ferro(v) if isinstance(v, str) else v for v in t) for t in labels]
_walk_ferro(places)
_walk_ferro(SUBTX)
_walk_ferro(CODEX)

_FERRO_MEC = ('Aprovado em 25/12/2026 pelo Vinicyus: a Parede de ferro pode ser quebrada com a Picareta a partir do nível 16 de Mineração. '
              'Ao quebrar, o jogador extrai 5 Minérios de Ferro e abre uma ramificação com vários caminhos novos (não um caminho único). '
              'O 1º caminho leva à planície no topo da montanha (beiral do penhasco bem alto voltado para a cidade), onde fica a Cidade dos Goblins. '
              'Os demais caminhos da ramificação estão A definir. Depois de quebrada, a parede leva 5 horas para se restabelecer; '
              'durante essas 5 horas a ramificação fica acessível.')

_pw = places['parede_gelo_montanha']
_pw['nome'] = 'Parede de ferro no fim da subida da montanha'
_pw['mapa'] = ('No fim da trilha da subida, cercada de rochas (antes era de gelo; passou a ser de ferro em 25/12/2026). '
               + _FERRO_MEC + ' Posição e aparência no mapa: Proposta (a parede agora é desenhada em ferro escuro metálico).')
if 'Mineração 16' not in str(_pw.get('oque', '')):
    _pw['oque'] = str(_pw.get('oque', '')) + ' ' + _FERRO_MEC

_pa = places.get('altar_neve_montanha')
if _pa:
    for _k in ('onde', 'oque', 'mapa', 'notas'):
        if _k in _pa:
            _pa[_k] = _ferro(_pa[_k])

# ---------- 2. Andares reais de cada local ----------
# Andares do jogo: Superfície (0); subsolo −1, −2 e −3 (aprovado 20/11/2026);
# Adega Invertida: 5 andares abaixo do solo; interior da montanha (descida) e esconderijo
# dos goblins ficam dentro da montanha, sem número de andar aprovado.
SUP = 'Superfície (0)'
ALTO = 'Superfície (0) · alto da montanha'
INT = 'Interior da montanha · descida'
ESC = 'Dentro da montanha · sem número de andar aprovado'
ANDAR_PLACE = {}
def _set(txt, *keys):
    for k in keys:
        ANDAR_PLACE[k] = txt

_set(SUP, 'patio_mineiros', 'fenda_muro_montanha', 'caminho_rochedo_montanha', 'muro_encosta_montanha',
     'blocos_pedra', 'bichos_pedra_montanha', 'interior_entrada_montanha', 'montanha', 'guarita_desabada',
     'forte_madeira_goblins', 'subsolo', 'escada_lab', 'labirinto', 'torre_invertida')
_set(ALTO, 'caminho_sobe_montanha', 'vertentes_subida_montanha', 'caminho_vertente_mar', 'entrada_caverna_mar',
     'salao_megaglaux', 'estatua_coruja_mar', 'topo_verde_montanha', 'parede_gelo_montanha', 'altar_neve_montanha',
     'mon_Arachnos', 'ramificacao_parede_ferro', 'planicie_topo_montanha', 'cidade_goblins', 'mini_fortaleza_goblins')
_set(INT, 'caminho_desce_montanha', 'salao_pedra_montanha', 'lithobras', 'trilhos_mina', 'corredores_mina_lithobras',
     'monolito_montanha', 'porta_inquebravel_montanha', 'grande_entrada_esculpida')
_set(ESC, 'esconderijo_goblins', 'caminho_kyras', 'sacos_goblins', 'saco_especial_goblins', 'mon_Kyra')
_set('Subsolo −1', 'subsolo1', 'escada_sup', 'escada_m2', 'agua_sub', 'tuneis_teia_goblins', 'teia_subida_forte', 'teia_descida_m2')
_set('Subsolo −1 · Labirinto subterrâneo (área separada)', 'labirinto_sub', 'escada_lab', 'raiz_dedalo', 'ponte_lab_sub', 'agua_lab_sub', 'laco_cipo_fixo')
_set('Subsolo −2', 'subsolo2', 'escada_m1', 'escada_m3', 'barreira_hades', 'corredores_karkios', 'catacumbas_complexas',
     'barreira_nivel15', 'entrada_barreira_nivel15', 'catacumbas_3corredores', 'corredor_sul_catacumbas', 'sala_nova_sul',
     'arvore_submundo', 'escudo_novo_corredor_norte', 'caverna_portao_submundo', 'caixas_portao_submundo', 'rio_almas',
     'portao_submundo', 'caverna_subida_m1')
_set('Subsolo −3', 'templo_hades', 'Hades', 'estatuas_dreno', 'escada_m2b', 'mineracao_lava', 'pedras_lava',
     'escada_sala_nova_sul', 'ligacao_escada_mineracao')

# rótulos de superfície: acrescenta o andar no subtítulo
_new_labels = []
for t in labels:
    t = list(t)
    a = ANDAR_PLACE.get(t[3])
    if t[3] == 'guarita_desabada':
        t[5] = 'Superfície (0) · Entrada / Descida ↓ para o esconderijo dos goblins (dentro da montanha)'
    elif t[3] == 'subsolo':
        t[5] = 'Superfície (0) · Descida ↓ para o Subsolo −1'
    elif t[3] == 'torre_invertida':
        t[5] = 'Superfície (0) · Escada ↓ para o 1º andar da Adega Invertida'
    elif t[3] == 'escada_lab':
        t[5] = 'Superfície (0) · Escada ↓ para o Labirinto subterrâneo (Subsolo −1)'
    elif a:
        t[5] = (a + ' · ' + t[5]) if t[5] else a
    _new_labels.append(tuple(t))
labels = _new_labels

# rótulos do subsolo: andar real de cada vista
_ANDAR_VISTA = {
    -1: 'Subsolo −1',
    -2: 'Subsolo −2',
    -3: 'Subsolo −3',
    -4: 'Adega Invertida · 4º andar abaixo do solo',
    -6: 'Adega Invertida · 5º andar abaixo do solo',
    -5: ESC,
}
for _s in SUBTX:
    a = _s.get('a')
    txt = _ANDAR_VISTA.get(a, '')
    if _s.get('p') == 'torre_invertida' and a in (-1, -2, -3):
        txt = f'Adega Invertida · {-a}º andar abaixo do solo (aparece junto com o Subsolo −{-a})'
    if a == -1 and _s.get('p') in ('labirinto_sub', 'escada_lab', 'raiz_dedalo', 'ponte_lab_sub', 'agua_lab_sub'):
        txt = 'Subsolo −1 · Labirinto subterrâneo'
    if txt:
        _s['andar'] = txt
        if _s.get('p') == 'guarita_desabada' and a == -5:
            _s['t'] = 'Saída / Subida ↑ para a guarita desabada (Superfície)'

# fichas: campo de andar
for _k, _v in ANDAR_PLACE.items():
    if _k in places and isinstance(places[_k], dict):
        places[_k]['andar'] = _v
for _k in ('mon_Goblin Lanceiro', 'mon_Goblin Fundeiro'):
    if _k in places:
        places[_k]['andar'] = ESC + ' (esconderijo dos goblins); também Floresta do leste, forte e Subsolo −1'

# ---------- 3. Ramificação atrás da Parede de ferro, planície e Cidade dos Goblins ----------
# Posições e desenho: Proposta (ilustrativo). Conteúdo aprovado em 25/12/2026 pelo Vinicyus.
def _zt(x, y):
    if 'SUBIDA_GELO_CUT' in globals() and SUBIDA_GELO_CUT is not None and SUBIDA_GELO_CUT.contains(Point(x, y)):
        return Z_GELO + 6.12
    lv = serra_level(x, y)
    return float((lv + 1) * STEP) if lv >= 0 else 0.0

def _faixa(pts, larg, cor, place, dz=0.35):
    ls = LineString(pts)
    n = max(2, int(ls.length / 4.0))
    for i in range(n):
        a = ls.interpolate(ls.length * i / n)
        b = ls.interpolate(ls.length * (i + 1) / n)
        seg = LineString([(a.x, a.y), (b.x, b.y)]).buffer(larg / 2, cap_style=2)
        z = max(_zt(a.x, a.y), _zt(b.x, b.y))
        SG(seg, z, z + dz, cor, 'montanha', place)

RAM_INI = (-258.0, 326.0)          # logo além (atrás) da Parede de ferro
CAMINHO1 = [(-258.0, 326.0), (-246.0, 318.0), (-230.0, 312.0), (-214.0, 309.0), (-204.0, 308.0)]
RAMO_B = [(-258.0, 326.0), (-272.0, 318.0), (-284.0, 306.0)]
RAMO_C = [(-258.0, 326.0), (-250.0, 312.0), (-246.0, 298.0)]
_faixa(CAMINHO1, 4.2, '#d8c39a', 'planicie_topo_montanha')
_faixa(RAMO_B, 3.4, '#c9b48c', 'ramificacao_parede_ferro')
_faixa(RAMO_C, 3.4, '#c9b48c', 'ramificacao_parede_ferro')

# Planície no topo (beiral do penhasco voltado para a cidade): platô da Cidade dos Goblins
CID_CX, CID_CY = -168.0, 308.0
CID_RX, CID_RY = 36.0, 27.0
_plato = Polygon(blob(CID_CX, CID_CY, CID_RX + 6, CID_RY + 5, n=26, j=0.08, seed=77))
_zp = _zt(CID_CX, CID_CY)
SG(_plato, _zp - 0.3, _zp + 0.25, '#8f9a5e', 'montanha', 'planicie_topo_montanha')
SG(_plato.buffer(-3.0), _zp + 0.25, _zp + 0.45, '#a08a5c', 'montanha', 'cidade_goblins')

# paliçada oval com abertura na entrada principal (oeste, de onde chega o 1º caminho)
_anel = Polygon(blob(CID_CX, CID_CY, CID_RX, CID_RY, n=30, j=0.04, seed=78))
_pal = _anel.buffer(1.1).difference(_anel.buffer(-1.1))
_vao = box(-CID_RX - 8 + CID_CX - 36 + 36, CID_CY - 5.0, CID_CX - CID_RX + 4.0, CID_CY + 5.0)
_pal = _pal.difference(box(CID_CX - CID_RX - 4, CID_CY - 4.5, CID_CX - CID_RX + 4, CID_CY + 4.5))
# Portão de saída no lado sul da paliçada (25/12/2026): abertura para o caminho dos acampamentos.
_pal = _pal.difference(box(CID_CX - 3.6, CID_CY - CID_RY - 4.0, CID_CX + 3.6, CID_CY - CID_RY + 4.0))
SG(_pal, _zp + 0.45, _zp + 4.2, '#6b4a2b', 'montanha', 'cidade_goblins')

def _casa(x, y, w, d, h, cor, telhado, place='cidade_goblins'):
    z = _zp + 0.45
    S(rect(x - w/2, y - d/2, x + w/2, y + d/2), z, z + h, cor, 'montanha', place)
    S(rect(x - w/2 - 0.6, y - d/2 - 0.6, x + w/2 + 0.6, y + d/2 + 0.6), z + h, z + h + 1.6, telhado, 'montanha', place)

# casas
for (x, y) in [(-176, 322), (-164, 324), (-152, 320), (-178, 294), (-166, 292), (-154, 296), (-146, 310)]:
    _casa(x, y, 7.0, 6.0, 3.6, '#8a6a45', '#5e4630')
# armazéns (maiores, alongados)
for (x, y) in [(-160, 309), (-146, 296)]:
    _casa(x, y, 12.0, 7.0, 4.4, '#7a5a38', '#4e3a28')

def _torre_vigia(x, y):
    z = _zp + 0.45
    S(circ(x, y, 2.6, 8), z, z + 9.0, '#5a4632', 'montanha', 'cidade_goblins')
    S(circ(x, y, 3.4, 8), z + 9.0, z + 10.2, '#6e563c', 'montanha', 'cidade_goblins')
    S(circ(x, y, 2.4, 8), z + 10.2, z + 12.4, '#7a3b2a', 'montanha', 'cidade_goblins')
    # Goblin Arqueiro no topo (ilustrativo)
    S(circ(x, y, 0.55, 6), z + 10.2, z + 11.4, '#3d6b3a', 'montanha', 'cidade_goblins')

for (x, y) in [(-196, 328), (-196, 288), (-138, 326), (-136, 290)]:
    _torre_vigia(x, y)

# Mini fortaleza na entrada principal (oeste)
_fx = CID_CX - CID_RX + 1.0
_fz = _zp + 0.45
for _sy in (-7.0, 7.0):
    S(rect(_fx - 4.0, CID_CY + _sy - 3.2, _fx + 4.0, CID_CY + _sy + 3.2), _fz, _fz + 8.5, '#6d675c', 'montanha', 'mini_fortaleza_goblins')
    S(rect(_fx - 4.6, CID_CY + _sy - 3.8, _fx + 4.6, CID_CY + _sy + 3.8), _fz + 8.5, _fz + 9.6, '#57524a', 'montanha', 'mini_fortaleza_goblins')
S(rect(_fx - 2.2, CID_CY - 4.2, _fx + 2.2, CID_CY + 4.2), _fz, _fz + 6.6, '#625d54', 'montanha', 'mini_fortaleza_goblins')
S(rect(_fx - 2.4, CID_CY - 2.2, _fx - 1.2, CID_CY + 2.2), _fz, _fz + 4.2, '#1e1a16', 'montanha', 'mini_fortaleza_goblins')

# Goblin Cavaleiro de Lobo (ilustrativo) dentro da cidade
_kx, _ky = -172.0, 308.0
S(rect(_kx - 2.2, _ky - 0.8, _kx + 2.0, _ky + 0.8), _fz + 0.6, _fz + 1.8, '#6b6258', 'montanha', 'mon_Goblin Cavaleiro de Lobo')
S(circ(_kx + 2.2, _ky, 0.7, 6), _fz + 1.2, _fz + 2.3, '#5c554c', 'montanha', 'mon_Goblin Cavaleiro de Lobo')
S(circ(_kx - 0.2, _ky, 0.6, 6), _fz + 1.8, _fz + 3.2, '#3d6b3a', 'montanha', 'mon_Goblin Cavaleiro de Lobo')

# ---------- 4. Fichas e rótulos novos ----------
places['ramificacao_parede_ferro'] = {
    'nome': 'Ramificação após a Parede de ferro — vários caminhos novos (a definir)',
    'status': 'Pendente',
    'andar': ALTO,
    'onde': 'Atrás da Parede de ferro, no fim da trilha da subida da montanha.',
    'oque': ('Aprovado em 25/12/2026 pelo Vinicyus: ao quebrar a Parede de ferro com a Picareta (Mineração 16), abre-se uma ramificação com vários caminhos novos. '
             'O 1º caminho leva à planície no topo da montanha, onde fica a Cidade dos Goblins. Os demais caminhos (destino, monstros, itens, mecânicas) estão A definir. '
             'A ramificação fica acessível durante as 5 horas até a parede se restabelecer.'),
    'mapa': 'Traçado dos caminhos desenhado atrás da parede: Proposta (ilustrativo). Os caminhos “a definir” aparecem como dois ramais curtos.',
}
places['planicie_topo_montanha'] = {
    'nome': 'Planície no topo da montanha (beiral / penhasco sobre a cidade)',
    'status': 'Pendente',
    'andar': ALTO,
    'onde': 'No topo da montanha, num pedaço de terreno que faz beiral para a cidade, com um penhasco bem alto; chega-se pelo 1º caminho da ramificação atrás da Parede de ferro.',
    'oque': ('Aprovado em 25/12/2026 pelo Vinicyus: o 1º caminho da ramificação leva a uma planície no topo da montanha, num pedaço de terreno que faz beiral para a cidade, '
             'com um penhasco bem alto (olhando para a cidade lá embaixo). Nessa planície fica a Cidade dos Goblins. Monstros, itens e mecânicas da planície: A definir.'),
    'mapa': 'Posição e tamanho da planície no mapa: Proposta (ilustrativo), a leste da Parede de ferro, no lado voltado para a cidade.',
}
_LOBO = ('Goblin Cavaleiro de Lobo (Rank D, confirmado pelo Vinicyus em 25/12/2026): goblin montado em um lobo, mais forte que os demais goblins da Cidade dos Goblins; '
         'vida 220; carrega um machado com ataque 50..120 e causa dano em área (dano em campo) igual ao Machado Hóplon do jogador (alvo principal + 50% nos adjacentes); '
         'velocidade 268 (> jogador level 20, que tem 258; 10 pontos acima), aprovada pelo Vinicyus em 25/12/2026. Loot: 10..30 Dracmas de bronze, Filé Escuro (a mesma carne que o Lobo Skiakos; 20% de chance) e Machado Hóplon (5% de chance), aprovados pelo Vinicyus em 25/12/2026. Defesa, armadura, XP e demais drops: A definir.')
places['cidade_goblins'] = {
    'nome': 'Cidade dos Goblins',
    'status': 'Pendente',
    'andar': ALTO,
    'onde': 'Na planície no topo da montanha, no beiral do penhasco bem alto voltado para a cidade; chega-se depois de andar um trecho pelo 1º caminho após a Parede de ferro.',
    'oque': ('Aprovado em 25/12/2026 pelo Vinicyus: é uma Cidade dos Goblins (vila de goblins avançada, mais avançada que as aldeias de caça da Floresta do leste), '
             'cerca de 10 vezes menor que a cidade do jogador. Tem uma mini fortaleza como entrada principal, além de casas, torres de vigia e armazéns. '
             'Monstros: Goblin Guerreiro, Goblin Zumbi, Goblin Arqueiro (posicionados nas torres de vigia) e ' + _LOBO + ' '
             'Demais detalhes (outros goblins, defesas, itens): A definir.'),
    'mapa': 'Desenho, posição e tamanho no mapa: Proposta (ilustrativo). A escala de cerca de 10 vezes menor é a aprovada; o tamanho desenhado é ilustrativo.',
}
places['mini_fortaleza_goblins'] = {
    'nome': 'Mini fortaleza — entrada principal da Cidade dos Goblins',
    'status': 'Aprovado',
    'andar': ALTO,
    'onde': 'Na entrada principal da Cidade dos Goblins, no fim do 1º caminho após a Parede de ferro.',
    'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: a Cidade dos Goblins tem uma mini fortaleza na entrada, que é a entrada principal.',
    'mapa': 'Aparência desenhada: Proposta (ilustrativo).',
}
places['mon_Goblin Cavaleiro de Lobo'] = {
    'nome': 'Goblin Cavaleiro de Lobo',
    'status': 'Parcial / com ressalva',
    'andar': ALTO,
    'onde': 'Cidade dos Goblins, na planície no topo da montanha.',
    'oque': _LOBO,
    'mapa': 'Posição no mapa: ilustrativa (Proposta).',
}

labels.append(('Ramificação após a Parede de ferro', -262, 318, 'ramificacao_parede_ferro', 'prop', ALTO + ' · vários caminhos novos (a definir)'))
labels.append(('1º caminho → planície no topo', -228, 306, 'planicie_topo_montanha', 'prop', ALTO + ' · beiral do penhasco sobre a cidade'))
labels.append(('Caminhos a definir', -286, 302, 'ramificacao_parede_ferro', 'def', ALTO + ' · ramificação'))
labels.append(('Planície no topo da montanha', -168, 282, 'planicie_topo_montanha', 'prop', ALTO + ' · penhasco bem alto voltado para a cidade'))
labels.append(('Cidade dos Goblins', -168, 312, 'cidade_goblins', 'prop', ALTO + ' · ~10× menor que a cidade do jogador · casas, torres de vigia, armazéns'))
labels.append(('Mini fortaleza (entrada principal)', -206, 300, 'mini_fortaleza_goblins', 'ok', ALTO))
labels.append(('Goblin Cavaleiro de Lobo', -176, 303, 'mon_Goblin Cavaleiro de Lobo', 'parcial', ALTO + ' · Rank D · vida 220 · machado 50..120'))
labels.append(('Goblin Arqueiro (torre de vigia)', -138, 330, 'cidade_goblins', 'prop', ALTO + ' · nas torres de vigia'))

for _l in labels:
    if _l[3] == 'parede_gelo_montanha':
        pass
labels = [ (t, x, y, p, s, ('Mineração 16 · Picareta · 5 Minérios de Ferro · abre a ramificação · volta em 5 h' if p == 'parede_gelo_montanha' else sub)) for (t, x, y, p, s, sub) in labels ]
# reaplica andar no rótulo da parede, que foi trocado acima
labels = [ (t, x, y, p, s, (ALTO + ' · ' + sub if p == 'parede_gelo_montanha' and not str(sub).startswith(ALTO) else sub)) for (t, x, y, p, s, sub) in labels ]

tgt('ramificacao_parede_ferro', -258, 318, 18.0, pitch=50, bearing=-20)
tgt('planicie_topo_montanha', -190, 310, 17.6, pitch=52, bearing=-30)
tgt('cidade_goblins', -168, 308, 18.0, pitch=55, bearing=-25)
tgt('mon_Goblin Cavaleiro de Lobo', -172, 308, 18.8, pitch=55, bearing=-25)
tgt('mini_fortaleza_goblins', -204, 308, 18.6, pitch=58, bearing=-10)

# ---------- 5. Trajeto da montanha (passos numerados) ----------
def _passo(n, x, y, txt, andar, ramo, p):
    return {'n': n, 'll': ll(x, y), 't': txt, 'andar': andar, 'ramo': ramo, 'p': p}

TRAJETO = [
    _passo('1', 104, 404, 'Pátio dos Mineiros', SUP, 'entrada', 'patio_mineiros'),
    _passo('2', 203, 457, 'Fenda no muro de pedra', SUP, 'entrada', 'fenda_muro_montanha'),
    _passo('3', 172, 444, 'Caminho entre rochedos (~92 m, sem monstros)', SUP, 'entrada', 'caminho_rochedo_montanha'),
    _passo('4', 186, 478, 'Boca da montanha · Blocos de pedra (Mineração 15)', SUP, 'entrada', 'blocos_pedra'),
    _passo('5', 159, 478, 'Bifurcação: sobe ou desce', SUP, 'entrada', 'interior_entrada_montanha'),
    _passo('6', 110, 526, 'Subida · trilha da serra (Karkinos e Arachnídions no início)', ALTO, 'subida', 'caminho_sobe_montanha'),
    _passo('7', -175, 532, 'Vertente que segue ao mar', ALTO, 'subida', 'caminho_vertente_mar'),
    _passo('8', -550, 540, 'Caverna à beira-mar · 3 Megaglaux · Estátua do Escudo Glaux', ALTO, 'subida', 'salao_megaglaux'),
    _passo('9', -258, 342, 'Fim da trilha · platô verde, Parede de ferro e altar', ALTO, 'subida', 'parede_gelo_montanha'),
    _passo('6', 140, 462, 'Descida · mina abandonada (trilhos, Lithos e Superlithos)', INT, 'descida', 'caminho_desce_montanha'),
    _passo('7', 86, 456, 'Salão do Lithobras', INT, 'descida', 'salao_pedra_montanha'),
    _passo('8', 60, 486, 'Corredores de mina → Monólito (Clava Rópalon) e Porta inquebrável', INT, 'descida', 'corredores_mina_lithobras'),
    _passo('9', -100, 480, 'Grande Entrada Esculpida (fundo da descida)', INT, 'descida', 'grande_entrada_esculpida'),
    _passo('10', -250, 322, 'Atrás da Parede de ferro · ramificação (vários caminhos novos)', ALTO, 'ferro', 'ramificacao_parede_ferro'),
    _passo('11', -226, 311, '1º caminho da ramificação', ALTO, 'ferro', 'planicie_topo_montanha'),
    _passo('12', -204, 308, 'Mini fortaleza · entrada principal da Cidade dos Goblins', ALTO, 'ferro', 'mini_fortaleza_goblins'),
    _passo('13', -160, 316, 'Cidade dos Goblins na planície do topo', ALTO, 'ferro', 'cidade_goblins'),
]
ROTAS = {
    'type': 'FeatureCollection',
    'features': [
        {'type': 'Feature', 'properties': {'ramo': 'entrada'}, 'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in [(104, 404), (150, 430), (203, 457)] + CAMINHO_ROCHEDO[1:] + [(168, 478), (159, 478)]]}},
        {'type': 'Feature', 'properties': {'ramo': 'subida'}, 'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in [(159, 478)] + SUBIDA_TRILHA]}},
        {'type': 'Feature', 'properties': {'ramo': 'subida'}, 'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in SUBIDA_CAMINHO_MAR + [(-550, 542), (-550, 500)]]}},
        {'type': 'Feature', 'properties': {'ramo': 'descida'}, 'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in [(159, 478)] + CAV_DESCE + [(86, 456)] + CAV_DESCE_FUNDO + [(-115, 480)]]}},
        {'type': 'Feature', 'properties': {'ramo': 'descida'}, 'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in [(86, 456)] + CAV_CORR_NW[1:] + [(20, 512)]]}},
        {'type': 'Feature', 'properties': {'ramo': 'ferro'}, 'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in [(-258, 335)] + CAMINHO1 + [(CID_CX, CID_CY)]]}},
        {'type': 'Feature', 'properties': {'ramo': 'esconderijo'}, 'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in PATH]}},
    ],
}
PASSAGENS = [
    {'ll': ll(0, 440), 't': 'Entrada / Descida ↓ para o esconderijo dos goblins (dentro da montanha)', 'vista': 'sup', 'p': 'guarita_desabada'},
    {'ll': ll(-12, 440), 't': 'Saída / Subida ↑ para a guarita desabada (Superfície)', 'vista': 'esc', 'p': 'guarita_desabada'},
]

# ---------- 6. Regrava data.js com as mudanças ----------
labelsF = [{'t': t, 'll': ll(x, y), 'p': p, 's': s, 'sub': sub} for t, x, y, p, s, sub in labels]
data['labels'] = labelsF
data['subLabels'] = SUBTX
data['places'] = places
data['trajeto'] = TRAJETO
data['rotas'] = ROTAS
data['passagens'] = PASSAGENS
data['andaresVista'] = {
    'sup': 'Superfície (0)',
    '-1': 'Subsolo −1 · esgoto, labirinto subterrâneo, Túneis em Pentagrama e 1º andar da Adega Invertida',
    '-2': 'Subsolo −2 · catacumbas, Caverna do Portão do Submundo e 2º andar da Adega Invertida',
    '-3': 'Subsolo −3 · Templo de Hades, mineração de lava e 3º andar da Adega Invertida',
    '-4': 'Adega Invertida · 4º andar abaixo do solo',
    '-6': 'Adega Invertida · 5º andar abaixo do solo (baú)',
    '-5': 'Esconderijo dos goblins · dentro da montanha (sem número de andar aprovado)',
}
with open(OUT, 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p7 andares/trajeto: rótulos', len(labelsF), 'passos', len(TRAJETO))

# Códex: chance de 20% do Filé Escuro aprovada pelo Vinicyus em 25/12/2026 (a planilha ainda dizia A definir).
for _sec in CODEX.values():
    for _e in _sec.get('itens', []):
        if 'Cavaleiro de Lobo' in str(_e.get('nome', '')):
            _e['campos'] = [[k, str(v).replace('o Filé Escuro (quantidade e chance: A definir)', 'o Filé Escuro (chance de 20%, aprovada em 25/12/2026; quantidade: A definir)')] for k, v in _e.get('campos', [])]
            _e['alvo'] = 'mon_Goblin Cavaleiro de Lobo'
labelsF = data['labels']
with open(OUT, 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
