# 09/12/2026 — andar abaixo da escada no fundo da sala nova (Catacumbas −2).
# Palavras do Vinicyus: “a escada para baixo, vai dar um loca de mineração, com umas pedras que tem tipo uma lava derretida nelas...
# um local nem grande nem pequeno de mineração com algumas pedras dessas ai, para poder minerar”.
# Aprovado: a área de mineração e as pedras com lava derretida, mineráveis. Sem monstros (ele não pediu).
# Aprovado em 10/12/2026, palavras do Vinicyus: “quando tem uma escada para baixo... ela desce um andar só”. Aprovado (“sim, sem passagem entre as duas”): a área de mineração fica no andar −3 do subsolo, como área separada do Templo de Hades (também no −3), sem passagem entre as duas. Cada uma tem a sua escada: a mineração pela escada da sala nova no −2, e o Templo de Hades pela escada do salão dos Karkíos no −2.
# O andar da mineração faz parte do −3 (a=-3), rótulo “−3 · mineração”; não há andar solto.
# Aprovado em 18/12/2026: nome “Caverna das Pedras de Lava”, tamanho ≈48 × 38 m, peso 3 oz e descrição da Pedra de Lava. Visual das pedras e da caverna: Proposta.
A6 = -3
MIN_X0, MIN_X1 = 162.0, 210.0     # 48 m leste-oeste
MIN_Y0, MIN_Y1 = -27.0, 11.0      # 38 m norte-sul  → ≈48 × 38 m (aprovado 18/12/2026)
_cave = blob((MIN_X0+MIN_X1)/2, (MIN_Y0+MIN_Y1)/2, (MIN_X1-MIN_X0)/2, (MIN_Y1-MIN_Y0)/2, n=28, j=0.07, seed=606)
CAVE_MIN = Polygon(_cave)
# chegada da escada: a escada do andar −2 ocupa x 181..191, y −2..10 e desce para o sul; o pé fica em y≈−2.
ESC_X0, ESC_X1 = 181.0, 191.0
LIGA_ESC = box(ESC_X0, -4.0, ESC_X1, 10.0)
floor6 = unary_union([CAVE_MIN, LIGA_ESC]).buffer(0)
assert floor6.contains(Point(186, -2.5)), 'pé da escada fora da área de mineração'
walls6 = floor6.buffer(6, join_style=2).difference(floor6)
FG(floor6, 'sub-piso2', 'mineracao_lava', a=A6)
SG(walls6, 0, 9, '#3e3a3a', 'sub-paredes', 'mineracao_lava', a=A6)
# escada (continuação da escada do −2): degraus subindo para o norte até o andar −2
FG(box(ESC_X0, -2.0, ESC_X1, 10.0), 'sub-poco', 'escada_sala_nova_sul', a=A6)
# 10/12/2026 — chegada da escada dentro da área de mineração, no mesmo ponto (x 181..191, y −2..10) da escada da sala nova.
# Mesmo objeto 3D do −2: degraus claros subindo para o norte (em direção à sala nova), muretas laterais e pilares dourados nos cantos.
for _i in range(6):
    _y0 = -2.0 + _i*2.0
    SG(box(ESC_X0, _y0, ESC_X1, _y0+2.0), 0, 1.0 + _i*1.0, '#efe6cf' if _i % 2 == 0 else '#c9bda0', 'sub-escadas', 'escada_sala_nova_sul', a=A6)
for _wx in (ESC_X0-1.2, ESC_X1):
    SG(box(_wx, -2.0, _wx+1.2, 10.0), 0, 6.6, '#8c7f66', 'sub-escadas', 'escada_sala_nova_sul', a=A6)
for _px in (ESC_X0-1.2, ESC_X1):
    for _py in (-2.0, 8.8):
        SG(box(_px-0.4, _py-0.4, _px+1.6, _py+1.6), 0, 9.5, '#f2c14e', 'sub-escadas', 'escada_sala_nova_sul', a=A6)
SL('Escada para cima · volta à sala nova', 186, -6.0, 'escada_sala_nova_sul', A6, 'chegada da escada do fundo da sala nova (−2) · mesmo ponto nos dois andares')
# contornos de ligação entre andares (linha tracejada laranja): no −2, o contorno da área de mineração de baixo; no −6, o contorno da sala nova de cima.
FG(floor6, 'liga-andares', 'ligacao_escada_mineracao', color='#ff9a3c', a=-2)
# 16/12/2026: o tracejado da sala nova encostava ~10 m no canto do Templo de Hades (−3). Recortado com folga de 8 m
# em volta do templo e das paredes dele, para não parecer ligação/passagem (continua sem passagem entre os dois).
SALA_NOVA_SUL_M3 = SALA_NOVA_SUL.difference(floor3.buffer(8, join_style=2)).buffer(0)
assert SALA_NOVA_SUL_M3.distance(floor3) >= 7.9, 'contorno da sala nova encostando no Templo de Hades'
FG(SALA_NOVA_SUL_M3, 'liga-andares', 'ligacao_escada_mineracao', color='#ff9a3c', a=A6)
SL('Contorno da área de mineração (andar −3)', 186, -25, 'ligacao_escada_mineracao', -2, 'tracejado laranja · andar −3, ligado por esta escada')
SL('Contorno da sala nova (em cima)', 186, 29, 'ligacao_escada_mineracao', A6, 'tracejado laranja · sala nova do −2, ligada por esta escada')
# pedras mineráveis com veios de lava derretida (quantidade: 8, aprovado em 10/12/2026)
PEDRAS_LAVA = [(172, -4), (176, -17), (190, -20), (201, -12), (202, 2), (170, -11), (186, -12), (195, -19)]
_rnd_l = random.Random(1209)
for _k, (_px, _py) in enumerate(PEDRAS_LAVA):
    _r = 3.2 + (_k % 3) * 0.5
    _rock = blob(_px, _py, _r, _r*0.8, n=9, j=0.2, seed=300+_k)
    SG(Polygon(_rock), 0, 2.6 + (_k % 2)*0.6, '#4a4340', 'sub-paredes', 'pedras_lava', a=A6)
    SG(Polygon(blob(_px, _py, _r*0.7, _r*0.55, n=8, j=0.2, seed=400+_k)), 2.6 + (_k % 2)*0.6, 3.6 + (_k % 2)*0.6, '#554c47', 'sub-paredes', 'pedras_lava', a=A6)
    # veios de lava derretida (laranja/vermelho brilhante) sobre a pedra
    _top = 3.6 + (_k % 2)*0.6
    for _v in range(3):
        _ang = _rnd_l.uniform(0, math.pi)
        _ln = _r*0.75
        _cx = _px + _rnd_l.uniform(-0.8, 0.8); _cy = _py + _rnd_l.uniform(-0.6, 0.6)
        _dx, _dy = math.cos(_ang)*_ln, math.sin(_ang)*_ln
        _nx, _ny = -math.sin(_ang)*0.35, math.cos(_ang)*0.35
        _veio = Polygon([(_cx-_dx+_nx, _cy-_dy+_ny), (_cx+_dx+_nx, _cy+_dy+_ny), (_cx+_dx-_nx, _cy+_dy-_ny), (_cx-_dx-_nx, _cy-_dy-_ny)])
        SG(_veio, _top-0.05, _top+0.25, '#ff6a1a' if _v % 2 == 0 else '#e0341a', 'sub-paredes', 'pedras_lava', a=A6)
    SG(Point(_px, _py).buffer(0.9, quad_segs=4), _top+0.2, _top+0.45, '#ffb347', 'sub-paredes', 'pedras_lava', a=A6)
print('mineração de lava: pedras', len(PEDRAS_LAVA), 'área m²', round(floor6.area))
SL('−3 · Caverna das Pedras de Lava', 150, -34, 'mineracao_lava', A6, 'área de mineração · separada do Templo de Hades · sem passagem')
# 09/12/2026 — aprovado pelo Vinicyus: “e uma unica - Erínia vagando por ali”: UMA única Erínia vagando na área de mineração; nenhum outro monstro.
# Posição ilustrativa. Regra aprovada 09/12/2026: monstro não sobe nem desce escadas (fica presa ao andar −3).
SL('Erínias (única, vagando)', 204, 6, 'mon_Erínias', A6, '1 única · aprovado 09/12/2026 · não sobe a escada')
SL('Pedra de Lava', 204, -13, 'pedras_lava', A6, 'mineráveis · Mineração 16 · sem Luvas Cheirís · 8 rochas (aprovado) · 1 por clique')

# contorno da cidade (fantasma) do −3 já é desenhado em p5_subsolo.py

places['mineracao_lava'] = {'nome': 'Área de mineração — andar −3 do subsolo, área separada do Templo de Hades, sem passagem entre as duas, chegada pela escada da sala nova das Catacumbas −2', 'status': 'Parcial / com ressalva', 'onde': 'Andar abaixo da escada que fica no fundo (lado sul) da sala nova, no fim do corredor com bolsões das Catacumbas −2. Chega-se pelo pé da escada.', 'oque': 'Aprovado em 09/12/2026, palavras do Vinicyus: “a escada para baixo, vai dar um loca de mineração, com umas pedras que tem tipo uma lava derretida nelas... um local nem grande nem pequeno de mineração com algumas pedras dessas ai, para poder minerar”. A área de mineração e as pedras com lava derretida, mineráveis, estão aprovadas. Visual de caverna no estilo das Catacumbas. Aprovado em 09/12/2026, palavras do Vinicyus: “e uma unica - Erínia vagando por ali”: UMA única Erínias vagando pela área e nenhum outro monstro. Regra aprovada 09/12/2026: monstro não sobe nem desce escadas, então a Erínias fica presa a este andar. Aprovado em 10/12/2026, palavras do Vinicyus: “a pedra de lava é assim mesmo” / “ela será extraida e usada dessa forma”. Mecânica de extração aprovada: 1 Pedra de Lava por clique na rocha, instantâneo; a partir de Mineração 14, 10% de chance de sair 2; 8 rochas na área de mineração; a rocha volta em 5 minutos. As opções de dificultar (30% de chance por clique ou volta de 10 min) foram descartadas. Aprovado em 18/12/2026: nome da área “Caverna das Pedras de Lava” e tamanho ≈48 × 38 m (≈1 400 m² de piso), entre o Barreiro (32 × 20 m) e a sala nova acima (44 × 34 m). Visual de caverna: Proposta. Aprovado em 09/12/2026, palavras do Vinicyus: “então vamos por lvl 16 de mineração” / “a exigência”: para minerar a pedra é preciso Mineração 16. Aprovado em 09/12/2026, palavras do Vinicyus: “e vai sair uma pedra de lava... para mineirar num precisa da luva”: o que sai ao minerar é a própria “Pedra de Lava” (substitui o “Fragmento de Lava” proposto), e minerar NÃO exige as Luvas Cheirís.', 'mapa': '8 rochas: aprovado em 10/12/2026. Nome e tamanho da área: aprovados em 18/12/2026. Visual das pedras: Proposta.'}
places['pedras_lava'] = {'nome': 'Pedras com lava derretida (mineráveis)', 'status': 'Parcial / com ressalva', 'onde': 'Área de mineração — andar −3 do subsolo, área separada do Templo de Hades, sem passagem entre as duas, chegada pela escada da sala nova das Catacumbas −2.', 'oque': 'Aprovado em 09/12/2026: pedras com tipo uma lava derretida nelas, para poder minerar. Aprovado em 09/12/2026, palavras do Vinicyus: “e vai sair uma pedra de lava... para mineirar num precisa da luva”: o que sai ao minerar é a própria “Pedra de Lava” (substitui o “Fragmento de Lava” proposto), e minerar NÃO exige as Luvas Cheirís. Aprovado em 09/12/2026, palavras do Vinicyus: “então vamos por lvl 16 de mineração” / “a exigência”: para minerar a pedra é preciso Mineração 16. Aprovado em 10/12/2026, palavras do Vinicyus: “a pedra de lava é assim mesmo” / “ela será extraida e usada dessa forma”. Mecânica de extração aprovada: 1 Pedra de Lava por clique na rocha, instantâneo; a partir de Mineração 14, 10% de chance de sair 2; 8 rochas na área de mineração; a rocha volta em 5 minutos. As opções de dificultar (30% de chance por clique ou volta de 10 min) foram descartadas. Aprovado em 18/12/2026 para o item Pedra de Lava: peso 3 oz; descrição “Pedra escura e quente ao toque, com um brilho vermelho por dentro.” Uso e manuseio encerrado em 10/12/2026: a Pedra de Lava é usada do jeito atual (ingrediente do Fogo Grego, 2 por unidade, e do Talismã Pyrós, 5 por talismã no Allaxos), e o manuseio não exige luvas.', 'mapa': 'Visual (rocha escura com veios laranja/vermelho): Proposta.'}
