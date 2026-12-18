# Torre invertida embaixo da guarita nordeste (pedido do Vinicyus em 16/12/2026; 8ª missão de Atos, nível 16).
# Palavras dele: “Quero que faça um escada para o subsolo nessa guarita. E depois mais uma escada, teremos uma torre
# invertida ai nessa guarita. Com pelo menos 5 andares abaixo do solo... Redondos.” ... “Essa torre invertida não serão
# muito grande, serão compartimentos pequenos, estruturado como se fosse depositos de de bebidas escondidos ali.”
# Aprovado: local, 5 andares redondos, monstros por andar, baú no 5º andar. Cada escada desce um andar só.
# Aprovado em 18/12/2026: nome “Adega Invertida” e traçado (raio ~16 m, 8 compartimentos). A posição das escadas e dos monstros dentro do traçado é só arranjo visual.
# Separada do esgoto, das catacumbas, do Templo de Hades e do labirinto subterrâneo: sem passagem.
TORRE_NOME = 'Adega Invertida — torre invertida da guarita nordeste'
TX, TY, TR = float(XE), float(YN_MURO_E), 16.0
TORRE_ANDARES = [(1, -1), (2, -2), (3, -3), (4, -4), (5, -6)]   # (andar da torre, id do andar no mapa)
TORRE_MONSTROS = {1: [('Arachnos', 2)], 2: [('Arachnos', 3)], 3: [('Erínias', 2)], 4: [('Arachnos', 2), ('Erínias', 2)], 5: []}
# escada k→k+1 em ângulos alternados (norte/sul), no corredor redondo em volta do pilar
ANG_ESC = {0: 90, 1: 270, 2: 90, 3: 270, 4: 90}   # 0 = superfície → 1º andar
def _pol(r, ang): return (TX + r*math.cos(math.radians(ang)), TY + r*math.sin(math.radians(ang)))
_c = Point(TX, TY)
assert _c.buffer(TR + 1.4).distance(box(UX0, UY0, UX0+UW*UC, UY0+UH*UC)) > 5, 'torre encostando no labirinto subterrâneo'
def _escada_desce(ang, a):
    x, y = _pol(4.7, ang)
    FG(Point(x, y).buffer(1.9, quad_segs=2), 'sub-poco', 'torre_invertida', a=a)
    for i in range(4):
        SG(Point(x, y).buffer(1.9 - i*0.42, quad_segs=2), 0, 0.12, '#2a2420' if i % 2 else '#3a322c', 'sub-escadas', 'torre_invertida', a=a)
def _escada_sobe(ang, a):
    x, y = _pol(4.7, ang)
    for i in range(5):
        SG(Point(x, y).buffer(1.9 - i*0.35, quad_segs=2), 0, 0.55*(i+1), '#b8ab90' if i % 2 == 0 else '#a39a84', 'sub-escadas', 'torre_invertida', a=a)
rnd_t = random.Random(1616)
for k, a in TORRE_ANDARES:
    disco = _c.buffer(TR, quad_segs=8)
    FG(disco, 'sub-piso', 'torre_invertida', a=a)
    SG(_c.buffer(TR + 1.4, quad_segs=8).difference(disco), 0, 5.2, '#5a4a38', 'sub-paredes', 'torre_invertida', a=a)
    SG(_c.buffer(2.6, quad_segs=4), 0, 5.2, '#6e5c46', 'sub-paredes', 'torre_invertida', a=a)    # pilar central
    anel = _c.buffer(7.3, quad_segs=8).difference(_c.buffer(6.7, quad_segs=8))
    portas = unary_union([Point(*_pol(7.0, 22.5 + 45*j)).buffer(1.0) for j in range(8)])
    SG(anel.difference(portas), 0, 3.6, '#6a5844', 'sub-paredes', 'torre_invertida', a=a)
    for j in range(8):                                   # paredes entre os compartimentos
        SG(LineString([_pol(7.0, 45*j), _pol(TR, 45*j)]).buffer(0.3, cap_style=2), 0, 3.6, '#6a5844', 'sub-paredes', 'torre_invertida', a=a)
    # barris e ânforas (depósitos de bebidas escondidos); o compartimento do baú (5º andar, 270°) fica livre
    for j in range(8):
        angc = 22.5 + 45*j
        if k == 5 and j == 5: continue
        for r_, da in ((11.0, -9), (13.4, 7), (10.2, 10)):
            x, y = _pol(r_, angc + da)
            if rnd_t.random() < 0.6:
                SG(Point(x, y).buffer(0.75, quad_segs=3), 0, 1.25, '#7a5230', 'sub-paredes', 'torre_invertida', a=a)
                SG(Point(x, y).buffer(0.55, quad_segs=3), 1.25, 1.35, '#4a3220', 'sub-paredes', 'torre_invertida', a=a)
            else:
                SG(Point(x, y).buffer(0.45, quad_segs=3), 0, 1.1, '#b0703a', 'sub-paredes', 'torre_invertida', a=a)
                SG(Point(x, y).buffer(0.22, quad_segs=2), 1.1, 1.45, '#9a5e30', 'sub-paredes', 'torre_invertida', a=a)
    # escadas: sobe para o andar de cima (ou a guarita) e desce para o de baixo, cada uma liga só dois andares vizinhos
    _escada_sobe(ANG_ESC[k-1], a)
    SL('Escada ↑ ' + ('guarita nordeste (superfície)' if k == 1 else f'{k-1}º andar da torre'), *_pol(4.7, ANG_ESC[k-1]), 'torre_invertida', a,
       'mesmo ponto nos dois andares · posição proposta')
    if k < 5:
        _escada_desce(ANG_ESC[k], a)
        SL(f'Escada ↓ {k+1}º andar da torre', *_pol(4.7, ANG_ESC[k]), 'torre_invertida', a, 'desce um andar só · posição proposta')
    SL(f'Torre invertida · {k}º andar', TX, TY + TR + 7, 'torre_invertida', a,
       'Adega Invertida · 8ª missão de Atos · nível 16' + (' · separada, sem passagem para o resto do subsolo' if k <= 3 else ''))
    # monstros (quantidades aprovadas; posições proposta)
    slots = [22.5 + 45*j for j in range(8)]
    rnd_t.shuffle(slots)
    for nome, qtd in TORRE_MONSTROS[k]:
        for _q in range(qtd):
            x, y = _pol(11.8, slots.pop())
            if nome == 'Arachnos':
                SG(Point(x, y).buffer(1.2, quad_segs=3), 0, 0.9, '#3a1a40', 'sub-paredes', 'mon_Arachnos', a=a)
                SG(Point(x, y).buffer(0.6, quad_segs=3), 0.9, 1.5, '#5a2060', 'sub-paredes', 'mon_Arachnos', a=a)
            else:
                SG(Point(x, y).buffer(0.8, quad_segs=3), 0, 2.4, '#2a2230', 'sub-paredes', 'mon_Erínias', a=a)
                SG(Point(x, y).buffer(0.45, quad_segs=3), 2.4, 3.0, '#c8c0d0', 'sub-paredes', 'mon_Erínias', a=a)
                SG(LineString([(x-1.8, y), (x+1.8, y)]).buffer(0.35, cap_style=2), 1.6, 2.2, '#3a3040', 'sub-paredes', 'mon_Erínias', a=a)
            SL(nome, x, y, 'mon_' + nome, a, f'{qtd} neste andar (aprovado 16/12/2026) · posição proposta')
    if k == 5:
        x, y = _pol(11.8, 270)
        SG(box(x-1.5, y-1.0, x+1.5, y+1.0), 0, 1.2, '#8a5a24', 'sub-escadas', 'bau_torre_invertida', a=a)
        SG(box(x-1.6, y-1.1, x+1.6, y+1.1), 1.2, 1.7, '#c9a034', 'sub-escadas', 'bau_torre_invertida', a=a)
        SL('Baú (caixa de tesouro)', x, y - 3.5, 'bau_torre_invertida', a, 'ao abrir: Caixa de bebidas fechada · levar ao Atos = 10.000 dracmas')
# superfície: porta da escada na face sul (lado de dentro) da guarita nordeste
S(rect(TX-13, TY-19.4, TX-7, TY-18.9), 0, 4.4, '#1c1814', 'muros', 'torre_invertida')
S(rect(TX-13.6, TY-19.6, TX-6.4, TY-18.9), 4.4, 5.1, '#c9a034', 'muros', 'torre_invertida')
print('torre invertida: andares', len(TORRE_ANDARES), 'raio', TR, 'centro', (TX, TY))
_base = L(TORRE_NOME) if TORRE_NOME in loc else {'nome': TORRE_NOME, 'status': 'Parcial / com ressalva', 'onde': '', 'oque': '', 'notas': ''}
_base['mapa'] = ('Andares no mapa: o 1º, o 2º e o 3º aparecem junto com os botões −1, −2 e −3 (área separada, sem passagem); o 4º e o 5º têm botões próprios '
                 '(“−4 Torre invertida” e “−5 Torre invertida (baú)”). Cada escada liga só dois andares vizinhos, no mesmo ponto nos dois andares. '
                 'Nome “Adega Invertida” e traçado (raio ~16 m, pilar central, corredor redondo e 8 compartimentos com barris e ânforas): aprovados em 18/12/2026. A posição exata das escadas, dos monstros e do baú dentro do traçado é só arranjo visual.')
_base['missoes'] = mtext('8ª missão de Atos')
places['torre_invertida'] = _base
places['bau_torre_invertida'] = {'nome': 'Baú do 5º andar da torre invertida', 'status': 'Aprovado', 'onde': '5º andar (o mais fundo) da torre invertida da guarita nordeste.',
    'oque': 'Aprovado em 16/12/2026: caixa de tesouro; ao abrir, o personagem ganha uma Caixa de bebidas fechada, que deve levar de volta ao Atos, que dá 10.000 dracmas de bronze (8ª missão de Atos, nível 16).',
    'notas': 'Peso (30 oz) e descrição da Caixa de bebidas fechada: aprovados em 18/12/2026.', 'mapa': 'Posição do baú no andar: arranjo visual dentro do traçado aprovado em 18/12/2026.', 'missoes': mtext('8ª missão de Atos')}
places['Atos']['missoes'] = places['Atos'].get('missoes', []) + mtext('8ª missão de Atos')
