# --- SUBSOLO (layout PROPOSTA). a=-1 / a=-2. Mesmas coordenadas da superfície. ---
CORW = 7.0   # meia-largura dos túneis
PATHS1 = []
def corr(pts):
    PATHS1.append(pts)
    return LineString(pts).buffer(CORW, cap_style=2, join_style=2)
SUBTX = []   # rótulos do subsolo
def SL(t, x, y, p, a, sub=''): SUBTX.append({'t': t, 'll': ll(x, y), 'p': p, 'a': a, 'sub': sub})
# andar −1
E = SUB
tun1 = [corr([E[0], (100, 60), (100, 400)]), corr([E[0], (300, 60), E[4]]), corr([(300, 60), (571, 60), E[2], E[3]]),
        corr([E[3], (571, 400), (375, 400), E[5]]), corr([(375, 400), (100, 400)]), corr([(100, 210), (150, 210)]),
        corr([(260, 210), (300, 210), (300, 180), (360, 180)]), corr([E[4], (300, 180)]), corr([(500, 180), (571, 180)]),
        corr([(520, 330), (571, 330)]), corr([(460, 370), (460, 400)]), corr([E[1], (100, 338)])]
H1 = box(150, 160, 260, 262)                     # Salão das Pedras (Lithos)
H2 = Polygon(blob(430, 180, 75, 55, n=18, j=0.10, seed=5))   # Ninho dos caranguejos
H3 = box(400, 290, 520, 370)                     # Cisterna + escada para o −2
floor1 = unary_union(tun1 + [H1, H2, H3]).buffer(0)
walls1 = floor1.buffer(5, join_style=2).difference(floor1)
FG(floor1, 'sub-piso', 'subsolo1', a=-1)
SG(walls1, 0, 7, '#5d554b', 'sub-paredes', 'subsolo1', a=-1)
SG(walls1.buffer(-1.5).intersection(walls1), 7, 7.6, '#4a433b', 'sub-paredes', 'subsolo1', a=-1)
# ESGOTO (diretriz aprovada 20/11/2026; traçado proposta): canal de água corrente no meio das galerias,
# passarelas de pedra dos dois lados, arcos de pedra a cada trecho
CANAL1 = unary_union([LineString(pp).buffer(2.2, cap_style=2, join_style=2) for pp in PATHS1]).intersection(floor1.buffer(-1)).difference(H1).difference(H2)
FG(CANAL1, 'sub-agua', 'agua_sub', a=-1)
SG(CANAL1.buffer(0.6).difference(CANAL1).intersection(floor1), 0, 0.35, '#7a6f60', 'sub-paredes', 'agua_sub', a=-1)   # meio-fio das passarelas
def arcos(paths, floor, a, cor, passo=26, h0=5.6, h1=7.0, place='subsolo1'):
    for pp in paths:
        ls = LineString(pp); n = int(ls.length // passo)
        for k in range(1, n+1):
            q = ls.interpolate(k*passo); q2 = ls.interpolate(min(ls.length, k*passo+0.5))
            dx, dy = q2.x-q.x, q2.y-q.y; L_ = math.hypot(dx, dy) or 1; nx, ny = -dy/L_, dx/L_; tx, ty = dx/L_, dy/L_
            w = CORW + 1.5
            rib = Polygon([(q.x+nx*w-tx*1.0, q.y+ny*w-ty*1.0), (q.x+nx*w+tx*1.0, q.y+ny*w+ty*1.0), (q.x-nx*w+tx*1.0, q.y-ny*w+ty*1.0), (q.x-nx*w-tx*1.0, q.y-ny*w-ty*1.0)])
            SG(rib, h0, h1, cor, 'sub-paredes', place, a=a)          # arco (lintel)
            for s_ in (1, -1):                                        # pés do arco junto às paredes
                cx_, cy_ = q.x+nx*s_*(CORW-0.6), q.y+ny*s_*(CORW-0.6)
                SG(box(cx_-0.9, cy_-0.9, cx_+0.9, cy_+0.9), 0, h0, cor, 'sub-paredes', place, a=a)
arcos(PATHS1, floor1, -1, '#6f665a')
# piscina da cisterna
FG(box(412, 300, 482, 360), 'sub-agua', 'agua_sub', a=-1)
SG(box(410, 298, 484, 362).difference(box(412, 300, 482, 360)), 0, 0.8, '#7a6f60', 'sub-paredes', 'agua_sub', a=-1)
# pilares nos salões
for gx in range(165, 255, 22):
    for gy in range(175, 255, 22): SG(box(gx-2, gy-2, gx+2, gy+2), 0, 7, '#6b6257', 'sub-paredes', 'subsolo1', a=-1)
for (gx, gy) in [(395, 160), (395, 200), (430, 145), (430, 215), (465, 160), (465, 200)]: SG(box(gx-2.5, gy-2.5, gx+2.5, gy+2.5), 0, 7, '#6b6257', 'sub-paredes', 'subsolo1', a=-1)
# escadas das 6 entradas (sobem para a superfície)
def escada_sobe(x, y, a, place, n=6, w=5.0, dirx=1):
    for i in range(n):
        x0 = x - 6 + i*2.0
        SG(box(x0, y-w, x0+2.0, y+w), 0, 0.6*(i+1), '#a39a8a' if i % 2 == 0 else '#968d7e', 'sub-escadas', place, a=a)
for i, (x, y) in enumerate(E):
    escada_sobe(x, y, -1, 'escada_sup')
    for k in range(-2, 3):   # grade de ferro na boca da entrada (esgoto)
        SG(box(x+6.2, y+k*2.0-0.25, x+6.8, y+k*2.0+0.25), 0, 6.5, '#3b3b3b', 'sub-escadas', 'escada_sup', a=-1)
    SL(f'Escada ↑ Entrada {i+1}', x, y, 'escada_sup', -1, 'sobe para a superfície')
# escada para o −2 (desce): poço escuro com degraus
FG(box(494, 340, 514, 364), 'sub-poco', 'escada_m2', a=-1)
for i in range(6):
    SG(box(494, 340 + i*4, 514, 344 + i*4), 0, max(0.2, 2.4 - i*0.45), '#8f8677', 'sub-escadas', 'escada_m2', a=-1)
SL('Escada ↓ para o andar −2', 504, 352, 'escada_m2', -1)
# zonas de monstros (−1)
Z_LITHOS = H1.buffer(-4)
Z_KARKINION = H2.intersection(box(350, 100, 430, 260)).buffer(-3)
Z_KARKINOS = H2.intersection(box(430, 100, 520, 260)).buffer(-3)
FG(Z_LITHOS, 'sub-zona', 'mon_Lithos', color='#c9b38a', a=-1)
FG(Z_KARKINION, 'sub-zona', 'mon_Karkínion', color='#e07a52', a=-1)
FG(Z_KARKINOS, 'sub-zona', 'mon_Karkinos', color='#c4472f', a=-1)
SL('Lithos', 205, 225, 'mon_Lithos', -1, 'câmara do esgoto')
SL('Karkínion', 400, 180, 'mon_Karkínion', -1, 'junção do esgoto')
SL('Karkinos', 462, 180, 'mon_Karkinos', -1, 'junção do esgoto')
SL('Câmara-cisterna', 447, 330, 'agua_sub', -1, 'poço para o −2')
SL('Galerias do esgoto −1', 335, 400, 'subsolo1', -1, 'estilo aprovado · traçado proposta')
# andar −2: CATACUMBAS (tema aprovado 20/11/2026; traçado PROPOSTA)
# parte simples (leste): galerias largas escavadas na pedra
# parte complexa (oeste): salão/cripta vasta e aberta (aprovado 23/11/2026; substitui a forma labiríntica)
CA = box(330, 230, 510, 370)                                   # salão de nichos (acesso simples, chegada da escada)
PATHS2 = [[(330, 300), (300, 300), (300, 230)], [(504, 352), (480, 330)]]
tun2 = [LineString(pp).buffer(8, cap_style=2, join_style=2) for pp in PATHS2]
CW, CH_, CC = 10, 9, 13.0                                      # recinto da parte complexa (mesmo tamanho; agora um salão aberto)
CX0, CY0 = 160.0, 110.0
CREG = box(CX0, CY0, CX0+CW*CC, CY0+CH_*CC)
# ligação com a galeria da parte simples (canto nordeste do salão)
LIGA = box(278, 214, 310, 238)
floor2 = unary_union([CA, CREG, LIGA] + tun2).buffer(0)
FLOOR2_ORIG = floor2   # salão/galerias originais (usado para a zona do Eídolon e as árvores do submundo)
# 09/12/2026 — pedido do Vinicyus (palavras dele: “faça um corredor para cá... e varias pesquenos bolsões... esse corredor
# vai se extender até uma nova sala”), a partir do print com duas linhas vermelhas paralelas saindo da parede SUL do salão
# da parte complexa (a parede de baixo na câmera inclinada; norte para cima), logo acima do rótulo “Catacumbas −2 · parte complexa”.
# Aprovado: existe a passagem na parede sul, o corredor com curvas leves, vários bolsões pequenos dos dois lados e uma sala nova no fim.
# Aprovado em 18/12/2026: ponto da passagem, traçado, largura (8 m) e comprimento (≈80 m) do corredor, 8 bolsões (4 de cada lado, ≈6 × 8 m),
# sala nova ≈44 × 34 m e Eídolons (3 no corredor, 4 na sala nova). Nome e conteúdo da sala nova e conteúdo dos bolsões: não definidos.
CORR_SUL_PTS = [(206, 118), (205.5, 100), (204, 85), (200, 70), (194, 56), (188, 44), (185, 34)]
# 09/12/2026 (Vinicyus: “mas tem que ter acesso a sala ali”): o eixo terminava em (185, 34), 0,85 m antes da parede norte
# da sala nova (y=32), e essa faixa de parede fechava a entrada. O eixo agora segue na mesma direção até dentro da sala.
_dx, _dy = 185-188, 34-44; _n = math.hypot(_dx, _dy)
CORR_SUL_PTS = CORR_SUL_PTS + [(185 + _dx/_n*12, 34 + _dy/_n*12)]
CORR_SUL_LARG = 8.0
CORR_SUL = LineString(CORR_SUL_PTS).buffer(CORR_SUL_LARG/2, cap_style=2, join_style=1)
def _corr_sul_em(s):
    p_ = CORR_SUL_CL.interpolate(s); q_ = CORR_SUL_CL.interpolate(min(CORR_SUL_CL.length, s+0.5)); r_ = CORR_SUL_CL.interpolate(max(0, s-0.5))
    tx_, ty_ = q_.x-r_.x, q_.y-r_.y; n_ = math.hypot(tx_, ty_)
    return p_, (tx_/n_, ty_/n_)
CORR_SUL_CL = LineString(CORR_SUL_PTS[:-1])   # eixo original (sem a extensão para dentro da sala) para manter os bolsões onde estavam
BOLSOES_SUL = []
for _i, _f in enumerate((0.24, 0.40, 0.56, 0.72)):
    for _lado in (+1, -1):
        _s = CORR_SUL_CL.length*_f + (0 if _lado > 0 else CORR_SUL_CL.length*0.075)
        _p, (_tx, _ty) = _corr_sul_em(_s)
        _nx, _ny = -_ty*_lado, _tx*_lado
        _cx, _cy = _p.x + _nx*7.0, _p.y + _ny*7.0
        _ang = math.atan2(_ty, _tx)
        _hw, _hd = 3.0, 4.0          # bolsão ~6 m ao longo do corredor × ~8 m de profundidade (aprovado 18/12/2026)
        _cs = []
        for _a, _b in ((-_hw, -_hd), (_hw, -_hd), (_hw, _hd), (-_hw, _hd)):
            _cs.append((_cx + _a*math.cos(_ang) - _b*math.sin(_ang), _cy + _a*math.sin(_ang) + _b*math.cos(_ang)))
        BOLSOES_SUL.append(Polygon(_cs))
SALA_NOVA_SUL = box(164, -2, 208, 32)     # sala nova ~44 × 34 m (aprovado 18/12/2026), mesmo estilo das Catacumbas −2
floor2 = unary_union([floor2, CORR_SUL, SALA_NOVA_SUL] + BOLSOES_SUL).buffer(0)

# 10/12/2026 — Vinicyus: “quero que voce faça alguns corredores aleatorios com curbas etc trazendo mais karkios”.
# Corredores saindo das paredes livres do salão azul dos Karkíos (CA, x 330..510, y 230..370): norte, leste (abaixo da escada ↑ −1) e sul.
# Não tocam a escada ↑ para o andar −1 (nordeste), a barreira mágica (oeste) nem as passagens existentes (oeste e sudoeste).
# Aprovado em 18/12/2026: os 3 corredores com curvas, sem saída, largura 7 m e 2 Karkíos por corredor.
KARK_CORR = {
    'norte': [(392, 366), (391, 384), (398, 398), (394, 412), (404, 426), (414, 434)],          # sai da parede norte, curva, beco sem saída
    'leste': [(506, 300), (524, 303), (538, 296), (552, 302), (566, 294)],                      # sai da parede leste, sinuoso, beco sem saída
    'sul':   [(452, 234), (455, 216), (446, 202), (456, 188), (450, 172), (462, 160)],          # sai da parede sul, curvas, beco sem saída
}
KARK_CORR_GEOM = {k: LineString(v).buffer(3.5, cap_style=1, join_style=1) for k, v in KARK_CORR.items()}
floor2 = unary_union([floor2] + list(KARK_CORR_GEOM.values())).buffer(0)
walls2 = floor2.buffer(6, join_style=2).difference(floor2)
# GAM-20: vão na parede oeste do salão (ponto vermelho) para a barreira de nível 15
# centro y=181 (entre as colunas 164 e 198); NÃO mistura com a barreira da Bênção de Hades (x≈322)
# 1/12/2026: a barreira é a divisória entre a sala da entrada (salão) e a sala depois da barreira.
# A parede imediatamente a oeste (atrás) da barreira, no vão, foi removida; o vão acompanha
# a barreira (mesmo y) para não abrir passagem alternativa pelos lados.
BAR15 = box(158.4, 175.2, 161.6, 186.8)
VAO15 = box(150.0, 175.2, 166.0, 186.8)   # corta a parede no vão e atrás (oeste) da barreira; também o colar de parede à leste, só neste y
LIGA15 = box(158.0, 175.2, 160.0, 186.8)  # piso ligando a sala oeste ao salão, só no vão da barreira
walls2 = walls2.difference(VAO15)
FG(floor2, 'sub-piso2', 'subsolo2', a=-2)
SG(walls2, 0, 8, '#4a4f5a', 'sub-paredes', 'subsolo2', a=-2)
for gx in range(345, 500, 30):                                 # pilares de rocha do salão
    for gy in (245, 355): SG(box(gx-2.5, gy-2.5, gx+2.5, gy+2.5), 0, 8, '#565b66', 'sub-paredes', 'subsolo2', a=-2)
# salão vasto da parte complexa: colunas e túmulos/sarcófagos (decoração ilustrativa; sem corredores de labirinto)
for gx in range(int(CX0 + 20), int(CX0 + CW*CC - 16), 32):
    for gy in range(int(CY0 + 20), int(CY0 + CH_*CC - 16), 34):
        SG(box(gx-2.3, gy-2.3, gx+2.3, gy+2.3), 0, 8, '#565b66', 'sub-paredes', 'catacumbas_complexas', a=-2)
def _sarcofago(x, y):
    SG(box(x-2.8, y-1.15, x+2.8, y+1.15), 0, 1.15, '#6a6570', 'sub-paredes', 'catacumbas_complexas', a=-2)
    SG(box(x-2.5, y-0.9, x+2.5, y+0.9), 1.15, 1.5, '#8a8490', 'sub-paredes', 'catacumbas_complexas', a=-2)
    SG(box(x-0.5, y-0.3, x+0.5, y+0.3), 1.5, 1.65, '#cfc6b4', 'sub-paredes', 'catacumbas_complexas', a=-2)
for (sx, sy) in ((185, 135), (230, 145), (200, 175), (250, 188), (175, 200), (215, 208), (258, 158), (192, 162)):
    _sarcofago(sx, sy)
# nichos com urnas nas paredes do salão vasto (mesmo tema já aprovado das catacumbas)
for gx in range(int(CX0 + 10), int(CX0 + CW*CC - 8), 16):
    for gy, d_ in ((CY0 + 1.6, 1), (CY0 + CH_*CC - 1.6, -1)):
        if d_ > 0 and abs(gx - 206) < 8:   # vão da passagem para o corredor sul (09/12/2026): sem nicho na abertura
            continue
        SG(box(gx-2.6, gy-0.15*d_, gx+2.6, gy+2.0*d_) if d_ > 0 else box(gx-2.6, gy+2.0*d_, gx+2.6, gy+0.15),
           1.2, 4.0, '#2b2e35', 'sub-paredes', 'catacumbas_complexas', a=-2)
        SG(Point(gx, gy+1.0*d_).buffer(0.7, quad_segs=3), 1.2, 2.5, '#b59a6a', 'sub-paredes', 'catacumbas_complexas', a=-2)
# nichos com urnas e ossos nas paredes do salão e das galerias simples
for gx in range(340, 505, 14):
    for gy, d_ in ((231.5, 1), (368.5, -1)):
        SG(box(gx-3, gy-0.1*d_, gx+3, gy+2.2*d_) if d_ > 0 else box(gx-3, gy+2.2*d_, gx+3, gy+0.1), 1.2, 4.2, '#2b2e35', 'sub-paredes', 'subsolo2', a=-2)
        SG(Point(gx, gy+1.1*d_).buffer(0.8, quad_segs=3), 1.2, 2.6, '#b59a6a', 'sub-paredes', 'subsolo2', a=-2)      # urna
        SG(box(gx+1.3, gy+0.5*d_-0.3, gx+2.6, gy+0.5*d_+0.3), 1.2, 1.6, '#e8e1cc', 'sub-paredes', 'subsolo2', a=-2)  # ossos
# raízes descendo do teto (parte simples e complexa)
rnd2 = random.Random(77)
for _ in range(46):
    x_, y_ = rnd2.uniform(170, 500), rnd2.uniform(115, 365)
    if floor2.buffer(-3).contains(Point(x_, y_)):
        SG(Point(x_, y_).buffer(0.45, quad_segs=2), 4.5 + rnd2.uniform(0, 1.8), 8, '#5a4630', 'sub-paredes', 'subsolo2', a=-2)
# luz fraca e azulada
for (x_, y_) in [(360, 300), (420, 255), (480, 340), (300, 265), (220, 140), (265, 205), (180, 210)]:
    SG(Point(x_, y_).buffer(0.9, quad_segs=4), 3.0, 3.8, '#8fd0ff', 'sub-paredes', 'subsolo2', a=-2)
# chegada da escada (sobe para o −1) na mesma posição
for i in range(6):
    SG(box(494, 340 + i*4, 514, 344 + i*4), 0, 0.5*(6-i), '#8f98a2', 'sub-escadas', 'escada_m1', a=-2)
SL('Escada ↑ para o andar −1', 504, 352, 'escada_m1', -2)
# descida direta para o −3 (Templo de Hades), a partir da área dos Karkíos (aprovado 20/11/2026)
HX, HY = 345.0, 247.0                                          # escada direta no início das catacumbas (área dos Karkíos)
FG(box(HX-5, HY-5, HX+5, HY+5), 'sub-poco', 'escada_m3', a=-2)
for i in range(5): SG(box(HX-5, HY-5+i*2, HX+5, HY-3+i*2), 0, max(0.2, 2.0-i*0.4), '#7f8794', 'sub-escadas', 'escada_m3', a=-2)
SL('Escada ↓ Templo de Hades (−3)', HX, HY, 'escada_m3', -2, 'acesso direto · aprovado em princípio')
# barreira mágica (não é portal): só passa quem tem a Bênção de Hades
BAR = box(321, 291, 324, 309)
SG(BAR, 0, 8, '#b48cff', 'sub-paredes', 'barreira_hades', a=-2)
for k_ in range(4): SG(box(321.4, 292+k_*4.5, 323.6, 294+k_*4.5), 8, 8.6, '#e6d6ff', 'sub-paredes', 'barreira_hades', a=-2)
SL('Barreira mágica', 322, 300, 'barreira_hades', -2, 'só com a Bênção de Hades')
Z_KARKIOS = CA.buffer(-6)
FG(Z_KARKIOS, 'sub-zona', 'mon_Karkíos', color='#3f7fd0', a=-2)
SL('Karkíos (azul)', 400, 345, 'mon_Karkíos', -2, 'início das catacumbas · acesso livre')
FG(unary_union(list(KARK_CORR_GEOM.values())).buffer(-0.4), 'sub-zona', 'mon_Karkíos', color='#3f7fd0', a=-2)
# Karkíos nos corredores novos (2 por corredor, aprovado em 18/12/2026; posições ilustrativas)
for (_kx, _ky, _kc) in ((395, 402, 'corredor norte'), (409, 429, 'corredor norte'),
                        (536, 298, 'corredor leste'), (560, 296, 'corredor leste'),
                        (449, 204, 'corredor sul'), (456, 166, 'corredor sul')):
    SL('Karkíos', _kx, _ky, 'mon_Karkíos', -2, _kc + ' · 2 por corredor (aprovado 18/12/2026)')
SL('Corredores dos Karkíos', 470, 440, 'corredores_karkios', -2, '3 corredores com curvas · becos sem saída · 7 m · 2 Karkíos cada (aprovado 18/12/2026)')
SL('Catacumbas −2 · partes simples', 300, 250, 'subsolo2', -2, 'atrás da barreira · traçado proposta')
SL('Catacumbas −2 · parte complexa', CX0+CW*CC/2+38, CY0-8, 'catacumbas_complexas', -2, 'atrás da barreira · salão vasto')   # deslocado para leste em 09/12/2026 para não cobrir a passagem do corredor sul
# Eídolon e árvores do submundo (local aceito 20/11/2026; posições e quantidade desenhadas: proposta)
ATRAS = FLOOR2_ORIG.intersection(box(0, 0, 321, 800))
Z_EIDOLON = ATRAS.buffer(-1)
if not Z_EIDOLON.is_empty:
    FG(Z_EIDOLON, 'sub-zona', 'mon_Eídolon', color='#7a3a4e', a=-2)
SL('Eídolon', 250, 190, 'mon_Eídolon', -2, 'morto-vivo · atrás da barreira')
def arvore_submundo(x, y):
    S(circ(x, y, 0.4, 5), 0, 1.8, '#2a1a14', 'sub-paredes', 'arvore_submundo', a=-2)
    S(blob(x, y, 1.8, 1.6, n=8, j=0.2, seed=int(x*3+y)), 1.8, 4.6, '#4a1c2a', 'sub-paredes', 'arvore_submundo', a=-2)
    S(blob(x, y, 1.0, 0.9, n=7, j=0.15, seed=int(x+y*5)), 4.6, 6.0, '#5c2234', 'sub-paredes', 'arvore_submundo', a=-2)
    for dx, dy in ((0.9, 0.4), (-0.8, 0.6), (0.2, -0.9), (-0.5, -0.5)):
        S(circ(x+dx, y+dy, 0.35, 5), 4.2, 5.2, '#8b1e2d', 'sub-paredes', 'arvore_submundo', a=-2)
ARV_SUB = []
for (x_, y_) in ((300, 248), (300, 268), (310, 300), (292, 236)):
    if ATRAS.buffer(-2).contains(Point(x_, y_)):
        arvore_submundo(x_, y_); ARV_SUB.append((x_, y_))
rnd_t = random.Random(91)
for _ in range(240):
    x_, y_ = rnd_t.uniform(170, 315), rnd_t.uniform(120, 305)
    if ATRAS.buffer(-3.2).contains(Point(x_, y_)):
        if all((x_-ax)**2 + (y_-ay)**2 > 64 for ax, ay in ARV_SUB):
            arvore_submundo(x_, y_); ARV_SUB.append((round(x_, 1), round(y_, 1)))
            if len(ARV_SUB) >= 8:
                break
assert len(ARV_SUB) >= 4, ('poucas árvores do submundo', ARV_SUB)
SL('Árvores do submundo', 300, 255, 'arvore_submundo', -2, 'Romã de Perséfone · clique para colher')
# GAM-20 (1/12/2026): barreira de nível 15 no ponto vermelho (parede oeste do salão)
# e layout dos 3 corredores como PROPOSTA, a partir do desenho do Vinicyus.
# Entrada pelo lado direito (a partir do salão); 3 corredores para a esquerda:
# cima → sala quadrada; meio → sala circular; baixo → sala retangular maior;
# duas passagens verticais ligam topo e base à sala central.
# Barreira NOVA, distinta da barreira da Bênção de Hades (barreira_hades, x≈322).
# Nome e conteúdo das salas aprovados em 1/12/2026 (A Prova das Erínias; só atmosfera). Layout dos corredores: aprovado em 18/12/2026. Recompensa: Escudo Estígio (aprovado). Quest comum. Erínias: 1 no fim de cada corredor (3 no total), aprovado 1/12/2026.
# A zona do Eídolon do salão e as árvores do submundo continuam no floor2 original (ATRAS).
# Aprovado em 1/12/2026: +3 Eídolon em cada corredor da barreira de nível 15 (9 no total); os do salão não se movem.
_s15 = 0.32
def _x15(xi):
    return 158.0 - (428.0 - xi) * _s15
def _y15(yi):
    return 181.0 + (312.0 - yi) * _s15
def _box15(x0, y0, x1, y1):
    return box(min(_x15(x0), _x15(x1)), min(_y15(y0), _y15(y1)),
               max(_x15(x0), _x15(x1)), max(_y15(y0), _y15(y1)))
# interiores medidos no desenho (pixels); corredores alongados para unir as salas
SALA_Q = _box15(88, 22, 199, 122)
SALA_C = Point(_x15(106.5), _y15(292.5)).buffer(((140 + 146) / 4) * _s15, quad_segs=24)
SALA_R = _box15(83, 414, 194, 587)
SALA_CENTRO = _box15(322, 243, 428, 381)
CORR_TOPO = _box15(199, 63, 360, 96)
CORR_MEIO = _box15(176, 275, 322, 324)
CORR_BASE = _box15(194, 504, 365, 549)
VERT_TOPO = _box15(360, 63, 386, 243)
VERT_BASE = _box15(365, 381, 389, 549)
floor15 = unary_union([SALA_Q, SALA_C, SALA_R, SALA_CENTRO, CORR_TOPO, CORR_MEIO, CORR_BASE, VERT_TOPO, VERT_BASE, LIGA15]).buffer(0)
walls15 = floor15.buffer(6, join_style=2).difference(floor15).difference(VAO15)
FG(floor15, 'sub-piso2', 'catacumbas_3corredores', a=-2)
SG(walls15, 0, 8, '#4a4f5a', 'sub-paredes', 'catacumbas_3corredores', a=-2)
FG(floor15.buffer(-1), 'sub-zona', 'catacumbas_3corredores', color='#5a4a62', a=-2)
# barreira de nível 15 (visual no mesmo estilo da outra, mas chave e texto distintos).
# Correção 1/12/2026: a barreira NÃO é a entrada; há uma entrada separada (posição aprovada em 18/12/2026) no caminho, antes dela.
# 1/12/2026: a barreira é a divisória entre as duas salas (BAR15 já definido acima, no vão).
SG(BAR15, 0, 8, '#c45cff', 'sub-paredes', 'barreira_nivel15', a=-2)
for k_ in range(3):
    SG(box(158.7, 176.2 + k_ * 3.2, 161.3, 178.2 + k_ * 3.2), 8, 8.6, '#f0d6ff', 'sub-paredes', 'barreira_nivel15', a=-2)
SL('Barreira mágica (nível 15)', 160, 181, 'barreira_nivel15', -2, 'separa as salas · libera a partir do nível 15 · distinta da Bênção de Hades · não é a entrada')
SL('Entrada', 178, 181, 'entrada_barreira_nivel15', -2, 'posição aprovada 18/12/2026 · no caminho até a barreira de nível 15')
SL('Catacumbas −2 · 3 corredores', _x15(200), _y15(312), 'catacumbas_3corredores', -2, 'layout aprovado 18/12/2026 · 3 Erínias (uma no fim de cada corredor)')
SL('Erínias (fim do corredor de cima)', _x15(110), _y15(72), 'mon_Erínias', -2, '1 de 3 · aprovado 1/12/2026')
SL('Escudo Estígio', _x15(210), _y15(72), 'escudo_novo_corredor_norte', -2, 'defesa 8, refinável até 11 · 55 oz · sem custo · recompensa da quest comum · aprovado 1/12/2026')
SL('Erínias (fim do corredor do meio)', _x15(90), _y15(292.5), 'mon_Erínias', -2, '1 de 3 · aprovado 1/12/2026')
SL('Erínias (fim do corredor de baixo)', _x15(110), _y15(500.5), 'mon_Erínias', -2, '1 de 3 · aprovado 1/12/2026')
SL('Eídolon (corredor de cima)', _x15(239.25), _y15(79.5), 'mon_Eídolon', -2, '3 por corredor · 9 no total · aprovado 1/12/2026')
SL('Eídolon (corredor de cima)', _x15(279.5), _y15(79.5), 'mon_Eídolon', -2, '3 por corredor · 9 no total · aprovado 1/12/2026')
SL('Eídolon (corredor de cima)', _x15(319.75), _y15(79.5), 'mon_Eídolon', -2, '3 por corredor · 9 no total · aprovado 1/12/2026')
SL('Eídolon (corredor de meio)', _x15(212.5), _y15(299.5), 'mon_Eídolon', -2, '3 por corredor · 9 no total · aprovado 1/12/2026')
SL('Eídolon (corredor de meio)', _x15(249.0), _y15(299.5), 'mon_Eídolon', -2, '3 por corredor · 9 no total · aprovado 1/12/2026')
SL('Eídolon (corredor de meio)', _x15(285.5), _y15(299.5), 'mon_Eídolon', -2, '3 por corredor · 9 no total · aprovado 1/12/2026')
SL('Eídolon (corredor de baixo)', _x15(236.75), _y15(526.5), 'mon_Eídolon', -2, '3 por corredor · 9 no total · aprovado 1/12/2026')
SL('Eídolon (corredor de baixo)', _x15(279.5), _y15(526.5), 'mon_Eídolon', -2, '3 por corredor · 9 no total · aprovado 1/12/2026')
SL('Eídolon (corredor de baixo)', _x15(322.25), _y15(526.5), 'mon_Eídolon', -2, '3 por corredor · 9 no total · aprovado 1/12/2026')
SL('Sala quadrada', _x15(143.5), _y15(72), 'catacumbas_3corredores', -2, 'câmara funerária · conteúdo aprovado')
SL('Sala circular', _x15(106.5), _y15(292.5), 'catacumbas_3corredores', -2, 'braseiro apagado · conteúdo aprovado')
SL('Sala retangular', _x15(138.5), _y15(500.5), 'catacumbas_3corredores', -2, 'colunas e sarcófagos · conteúdo aprovado')

# decoração da sala nova e do corredor sul (mesmo tema das Catacumbas −2; ilustrativa / proposta)
for (_gx, _gy) in ((174, 8), (198, 8), (174, 24), (198, 24)):
    SG(box(_gx-2.3, _gy-2.3, _gx+2.3, _gy+2.3), 0, 8, '#565b66', 'sub-paredes', 'sala_nova_sul', a=-2)          # colunas
for (_sx, _sy) in ((196, 12), (186, 24)):   # sarcófago do sul deslocado em 09/12/2026 para liberar o fundo (escada)
    SG(box(_sx-2.8, _sy-1.15, _sx+2.8, _sy+1.15), 0, 1.15, '#6a6570', 'sub-paredes', 'sala_nova_sul', a=-2)      # sarcófago
    SG(box(_sx-2.5, _sy-0.9, _sx+2.5, _sy+0.9), 1.15, 1.5, '#8a8490', 'sub-paredes', 'sala_nova_sul', a=-2)
for _gx in (170, 204):                                                                                       # nichos com urnas na parede sul da sala nova (os do meio saíram em 09/12/2026: escada para baixo no fundo)
    SG(box(_gx-2.6, -1.85, _gx+2.6, 0.15), 1.2, 4.0, '#2b2e35', 'sub-paredes', 'sala_nova_sul', a=-2)
    SG(Point(_gx, -0.85).buffer(0.7, quad_segs=3), 1.2, 2.5, '#b59a6a', 'sub-paredes', 'sala_nova_sul', a=-2)
SL('Corredor com bolsões', 236, 70, 'corredor_sul_catacumbas', -2, '8 bolsões · curvas leves · 8 m × ≈80 m (aprovado 18/12/2026)')
SL('Sala nova', 186, 15, 'sala_nova_sul', -2, '≈44 × 34 m (aprovado 18/12/2026) · estilo das Catacumbas −2 · nome e conteúdo a definir')

# 09/12/2026 — Vinicyus: “se coloca os mesmos montros no corredor e nesse salão final, mas no final ali, se faz um escada e já vou descrever oque terá embaixo”.
# Monstro do salão da parte complexa (atrás da barreira da Bênção de Hades): Eídolon. Zona do Eídolon estendida ao corredor sul, bolsões e sala nova.
NOVO_SUL = unary_union([CORR_SUL, SALA_NOVA_SUL] + BOLSOES_SUL).buffer(0)
FG(NOVO_SUL.buffer(-0.5), 'sub-zona', 'mon_Eídolon', color='#7a3a4e', a=-2)
# posições ilustrativas (quantidade aprovada em 18/12/2026): 3 no corredor, 4 na sala nova
for (_ex, _ey, _sub) in ((205.6, 97, 'corredor · 3 Eídolons (aprovado 18/12/2026)'), (200.5, 76, 'corredor · 3 Eídolons (aprovado 18/12/2026)'), (193.5, 56, 'corredor · 3 Eídolons (aprovado 18/12/2026)'),
                         (172, 12, 'sala nova · 4 Eídolons (aprovado 18/12/2026)'), (177, 26, 'sala nova · 4 Eídolons (aprovado 18/12/2026)'), (199, 26, 'sala nova · 4 Eídolons (aprovado 18/12/2026)'), (203, 14, 'sala nova · 4 Eídolons (aprovado 18/12/2026)')):
    SL('Eídolon', _ex, _ey, 'mon_Eídolon', -2, _sub)
# escada para baixo no fundo da sala nova (lado sul, o mais longe do corredor). Andar de baixo: nada definido.
EX0_, EX1_ = 181.0, 191.0          # escada de 10 m de largura, encostada na parede sul (fundo) da sala nova
EYS_, EYN_ = -2.0, 10.0           # desce para o sul, do lado de dentro (y=10) até a parede (y=-2)
FG(box(EX0_, EYS_, EX1_, EYN_), 'sub-poco', 'escada_sala_nova_sul', a=-2)
_n = 6
# 10/12/2026 — Vinicyus: “mas essa escada que deve ligar esse lugar de mineiração ai” (confirmou “isso” para o plano).
# Escada refeita como objeto 3D bem visível: degraus claros, mais altos, muretas laterais e pilares nos cantos (indicador vertical da ligação).
# A etiqueta saiu da borda sudoeste (x=168) e foi para cima da própria escada (x=186).
_ESC = box(EX0_, EYS_, EX1_, EYN_)
for _i in range(_n):
    _y1 = EYN_ - _i*2.0; _y0 = _y1 - 2.0
    SG(box(EX0_, _y0, EX1_, _y1), 0, 6.0 - _i*1.0, '#efe6cf' if _i % 2 == 0 else '#c9bda0', 'sub-escadas', 'escada_sala_nova_sul', a=-2)
for _wx in (EX0_-1.2, EX1_):
    SG(box(_wx, EYS_, _wx+1.2, EYN_), 0, 6.6, '#8c7f66', 'sub-escadas', 'escada_sala_nova_sul', a=-2)
for _px in (EX0_-1.2, EX1_):
    for _py in (EYS_, EYN_-1.2):
        SG(box(_px-0.4, _py-0.4, _px+1.6, _py+1.6), 0, 9.5, '#f2c14e', 'sub-escadas', 'escada_sala_nova_sul', a=-2)
SL('Escada para baixo', 186, 4.0, 'escada_sala_nova_sul', -2, 'desce para a área de mineração · alinhada com a chegada embaixo (10/12/2026)')

# andar −3: TEMPLO DE HADES (tema, forma e posições aprovados em princípio em 1/12/2026; números do desenho não alterados)
T3 = box(200, 30, 500, 225)                                    # salão escuro e muito grande (estilo biblioteca da Atena)
D3 = LineString([(HX, HY), (HX, 225)]).buffer(6, cap_style=2, join_style=2)
floor3 = unary_union([T3, D3]).buffer(0)
walls3 = floor3.buffer(6, join_style=2).difference(floor3)
FG(floor3, 'sub-piso3', 'subsolo3', a=-3)
SG(walls3, 0, 12, '#231c28', 'sub-paredes', 'subsolo3', a=-3)
FG(T3.buffer(-2), 'sub-zona', 'templo_hades', color='#3a1f44', a=-3)
for gx in range(215, 490, 34):                                  # colunas
    for gy in (45, 210): SG(Point(gx, gy).buffer(2.4, quad_segs=4), 0, 12, '#3d3445', 'sub-paredes', 'templo_hades', a=-3)
for (bx, by) in [(330, 205), (360, 205), (260, 120), (440, 120)]:   # braseiros (luz fraca)
    SG(Point(bx, by).buffer(1.8, quad_segs=5), 0, 1.6, '#4a3b2a', 'sub-paredes', 'templo_hades', a=-3)
    SG(Point(bx, by).buffer(1.2, quad_segs=5), 1.6, 2.6, '#c8541a', 'sub-paredes', 'templo_hades', a=-3)
# dezenas de estátuas menores que drenam vida e mana (posições: aprovadas em princípio em 1/12/2026; números do desenho não alterados)
rnd3 = random.Random(4013); n_est = 0
HSX, HSY = 214.0, 42.0                                           # estátua de Hades, escondida no canto noroeste
for gx in range(222, 486, 18):
    for gy in range(58, 198, 18):
        x_, y_ = gx + rnd3.uniform(-4, 4), gy + rnd3.uniform(-4, 4)
        if abs(x_-HX) < 10 and gy > 180: continue
        SG(box(x_-1.3, y_-1.3, x_+1.3, y_+1.3), 0, 0.8, '#3a3340', 'sub-paredes', 'estatuas_dreno', a=-3)
        SG(Point(x_, y_).buffer(0.9, quad_segs=3), 0.8, 4.2, '#4d4554', 'sub-paredes', 'estatuas_dreno', a=-3); n_est += 1
for (x_, y_) in [(222, 50), (206, 54), (226, 36), (218, 60)]:   # estátuas menores escondendo a de Hades
    SG(Point(x_, y_).buffer(0.9, quad_segs=3), 0, 4.2, '#4d4554', 'sub-paredes', 'estatuas_dreno', a=-3); n_est += 1
SG(box(HSX-4, HSY-4, HSX+4, HSY+4), 0, 0.8, '#3a3340', 'sub-paredes', 'Hades', a=-3)
SG(Point(HSX, HSY).buffer(2.0, quad_segs=4), 0.8, 7.5, '#5b5262', 'sub-paredes', 'Hades', a=-3)
SG(Point(HSX, HSY).buffer(1.0, quad_segs=4), 7.5, 8.8, '#5b5262', 'sub-paredes', 'Hades', a=-3)
print('Templo de Hades: estátuas menores', n_est)
for i in range(5): SG(box(HX-5, HY-5+i*2, HX+5, HY-3+i*2), 0, 0.4*(5-i), '#6f6878', 'sub-escadas', 'escada_m2b', a=-3)
SL('Escada ↑ início das catacumbas (−2)', HX, HY, 'escada_m2b', -3, 'aprovado em princípio')
SL('Templo de Hades', 350, 130, 'templo_hades', -3, 'aprovado em princípio')
SL('Estátua de Hades', HSX, HSY, 'Hades', -3, 'escondida · nível 4 · Vocare · aprovado em princípio')
SL('Estátuas que drenam vida e mana', 400, 160, 'estatuas_dreno', -3, 'dezenas · posições aprovadas em princípio')
# contorno da cidade (fantasma) para orientar nos dois andares
for a_ in (-1, -2, -3, -4, -6):
    F(rect(0, 0, X_JOG, YN_MURO), 'sub-fantasma', 'subsolo', a=a_)
    F(rect(X_JOG, 0, XE, YN_MURO_E), 'sub-fantasma', 'subsolo', a=a_)
PROP = 'Subsolo com 3 andares (aprovado 20/11/2026): −1 esgoto, −2 catacumbas, −3 Templo de Hades. O tema de cada andar está aprovado; o traçado exato (galerias, câmaras, água, escadas) é PROPOSTA. Sem ratos e sem aranhas. Nome oficial do local ainda não definido.'
places['subsolo1'] = {'nome': 'Subsolo — andar −1 (esgoto)', 'status': 'Proposta', 'onde': places['subsolo']['onde'], 'oque': 'Só esgoto: galerias de pedra em arco, canal de água corrente com passarelas, grades e bueiros nas 6 entradas, junções e câmaras de cisterna. Karkínion, Karkinos e Lithos. Sem ratos e sem aranhas.', 'notas': places['subsolo']['notas'], 'mapa': PROP}
places['subsolo2'] = {'nome': 'Subsolo — andar −2 (catacumbas)', 'status': 'Proposta', 'onde': places['subsolo']['onde'], 'oque': 'Catacumbas (não esgoto): galerias escavadas em pedra, nichos com urnas e ossos, raízes descendo do teto, luz fraca e azulada. A área dos Karkíos (azul) é o início das catacumbas, de acesso livre; dela sai uma escada direta para o Templo de Hades (−3). O resto (partes simples e a parte complexa, que desde 23/11/2026 é um salão/cripta vasta e aberta, sem labirinto) fica atrás de uma barreira mágica (não é portal) que só deixa passar quem tem a Bênção de Hades. Atrás da barreira (local aceito em 20/11/2026) há Eídolon (mortos-vivos) e árvores do submundo que dão a Romã de Perséfone. Aprovado em 1/12/2026: na parede oeste (esquerda) do salão da parte complexa há uma NOVA barreira mágica, distinta da barreira da Bênção de Hades; resolvido em 1/12/2026: “lvl 15 libera já” (a partir do nível 15, inclusive). Quando o personagem atingir o nível 15, os guias dos jogadores avisarão dessa missão. O layout dos 3 corredores atrás dessa barreira nova é Proposta. Sem ratos e sem aranhas.', 'notas': 'Eídolon aprovado por completo em 21/11/2026. Coleta da Romã aprovada em 21/11/2026: 1 a 3 por clique (substitui 2 a 3); a árvore volta em 5 minutos. Barreira de nível 15 e aviso dos guias aprovados em 1/12/2026; resolvido em 1/12/2026: lvl 15 libera já (a partir do nível 15, inclusive). Conteúdo das salas pendente.', 'mapa': PROP}
places['agua_sub'] = {'nome': 'Água do subsolo', 'status': 'Proposta', 'oque': 'Canal de água corrente no meio das galerias do esgoto (−1) e tanque da câmara-cisterna (estilo aprovado; traçado proposta).', 'mapa': PROP}
places['escada_sup'] = {'nome': 'Escada para a superfície', 'status': 'Proposta', 'oque': 'Cada uma das 6 entradas da cidade desce por uma escada até o andar −1, na mesma posição.', 'mapa': 'As 6 entradas estão aprovadas; as posições são proposta.'}
places['escada_m2'] = {'nome': 'Escada para o andar −2', 'status': 'Proposta', 'oque': 'Poço com degraus: desce da câmara-cisterna do −1 até o salão de nichos das catacumbas (−2, Karkíos).', 'mapa': PROP}
places['escada_m1'] = {'nome': 'Escada para o andar −1', 'status': 'Proposta', 'oque': 'Sobe do salão de nichos das catacumbas (−2) até a câmara-cisterna do −1.', 'mapa': PROP}
places['templo_hades'] = L('Templo de Hades')
places['templo_hades']['mapa'] = 'Aprovado: o Templo de Hades é o andar −3 do subsolo, com colunas, braseiros e a estátua de Hades; o acesso é uma escada direta a partir da área dos Karkíos, no início das catacumbas (−2), sem passar pelo resto das catacumbas. Aprovado em 1/12/2026: tema, forma e posições (estátuas que drenam vida e mana, escada no início das catacumbas −2 e estátua de Hades escondida, nível 4 / Vocare) aprovados em princípio. Números do desenho não alterados.'
places['subsolo3'] = {'nome': 'Subsolo — andar −3 (Templo de Hades)', 'status': 'Aprovado', 'onde': 'Abaixo das catacumbas; escada direta a partir da área dos Karkíos (início das catacumbas)', 'oque': 'Templo de Hades: colunas, braseiros e a estátua de Hades, onde, na Missão de Hades (nível 4), o jogador ganha a magia Vocare e a Bênção de Hades. Abaixo do nível 4: “Volte quando for mais forte”. Aprovado em 1/12/2026: tema, forma e posições aprovados em princípio.', 'notas': 'Aprovado em princípio em 1/12/2026 (números do desenho não alterados).', 'mapa': 'Andar −3: Templo de Hades, aprovado em princípio em 1/12/2026 (tema, forma, posições das estátuas, escada no início das catacumbas −2 e estátua de Hades escondida, nível 4 / Vocare).'}
places['catacumbas_complexas'] = {'nome': 'Catacumbas — parte complexa (salão vasto)', 'status': 'Proposta', 'onde': 'Andar −2, lado oeste, atrás da barreira mágica da Bênção de Hades', 'oque': 'Aprovado em 23/11/2026: não é um labirinto. É um espaço amplo e aberto (salão/cripta vasta), com algumas colunas e túmulos ou sarcófagos espalhados, sem corredores de labirinto. Continua atrás da barreira mágica (só passa quem tem a Bênção de Hades). Eídolon e árvores do submundo permanecem. A decoração desenhada é ilustrativa; o traçado exato é Proposta. Aprovado em 1/12/2026: na parede oeste (esquerda) deste salão (ponto vermelho) há uma NOVA barreira mágica de nível 15, distinta da barreira da Bênção de Hades; resolvido em 1/12/2026: “lvl 15 libera já” (a partir do nível 15, inclusive).', 'mapa': PROP}
places['estatuas_dreno'] = {'nome': 'Estátuas menores do Templo de Hades', 'status': 'Aprovado', 'onde': 'Espalhadas pelo salão do Templo de Hades (−3)', 'oque': 'Sugam a vida e a mana do jogador: cancelam a regeneração natural e tiram 1% da vida máxima e 1% da mana máxima por segundo (perda líquida sempre 1%/s). O dreno pode matar, sem proteção de 1 de vida. É preciso usar poções para aguentar.', 'notas': 'Suposição pendente: arredondar para cima, mínimo 1 (o jogo só usa inteiros). Pendente: alcance das estátuas.', 'mapa': 'Aprovado em 1/12/2026: posições aprovadas em princípio (números do desenho não alterados).'}
places['corredores_karkios'] = {'nome': 'Corredores novos dos Karkíos (salão azul, Catacumbas −2)', 'status': 'Aprovado', 'onde': 'Andar −2, saindo das paredes livres do salão azul “Karkíos (azul) · início das catacumbas · acesso livre”: um da parede norte, um da parede leste (abaixo da escada ↑ para o andar −1) e um da parede sul.', 'oque': 'Pedido do Vinicyus em 10/12/2026, palavras dele: “quero que voce faça alguns corredores aleatorios com curbas etc trazendo mais karkios”. Desenhados 3 corredores irregulares, com curvas e trechos tortos, todos terminando em beco sem saída. Não bloqueiam a escada ↑ para o andar −1, a barreira mágica nem as passagens existentes. Monstros: mais Karkíos, 2 por corredor (aprovado em 18/12/2026). Monstros não usam escada (regra aprovada em 09/12/2026). Aprovado em 18/12/2026: os 3 corredores com curvas, sem saída, 7 m de largura e 2 Karkíos em cada.', 'mapa': 'Aprovado em 18/12/2026.'}
places['barreira_hades'] = {'nome': 'Barreira mágica das catacumbas', 'status': 'Aprovado', 'onde': 'Andar −2, entre a área dos Karkíos e o resto das catacumbas', 'oque': 'Barreira mágica (não é portal). Só deixa passar quem tem a Bênção de Hades, ganha na Missão de Hades. Não confundir com a barreira mágica do nível 15, que fica na parede oeste do salão da parte complexa (aprovada em 1/12/2026) e é uma barreira distinta.', 'mapa': 'Existência e função aprovadas em 20/11/2026; posição e aparência desenhadas são proposta.'}
places['barreira_nivel15'] = {'nome': 'Barreira mágica do nível 15 e área dos 3 corredores (Catacumbas −2)', 'status': 'Aprovado', 'onde': 'Parede oeste (esquerda) do salão da parte complexa das Catacumbas −2 (o ponto vermelho no mapa). Já atrás da barreira da Bênção de Hades.', 'oque': 'Correção de 1/12/2026: a Barreira mágica (nível 15) NÃO é a entrada. Existe uma entrada separada (posição aprovada em 18/12/2026) no caminho até ela; o jogador passa por essa entrada e depois chega na barreira, mais adiante (sem a entrada não teria como chegar nela). Aprovado em 1/12/2026: a barreira é a divisória entre as duas salas (a sala da entrada e a sala depois da barreira); a parede que ficava atrás (a oeste) da barreira, no vão, foi removida, sem abrir passagem alternativa fora da barreira. A barreira libera a partir do nível 15. Distinta da Bênção de Hades. Aprovado em 1/12/2026: barreira mágica NOVA, distinta da barreira da Bênção de Hades. Quando o personagem atingir o nível 15, os guias dos jogadores avisarão dessa missão. Resolvido em 1/12/2026: “lvl 15 libera já” — a barreira libera a partir do nível 15, inclusive (o nível 15 já passa). Quando o personagem atingir o nível 15, os guias dos jogadores avisarão dessa missão. Aprovado em 18/12/2026 (Catacumbas −2, 100% aprovadas): o desenho/traçado no mapa da A Prova das Erínias — os 3 corredores, entrada pelo lado direito, salas quadrada, circular e retangular ligadas à sala central, e a posição da entrada separada no caminho até a barreira. Aprovado em 1/12/2026: nesses corredores terão os mortos-vivos e 3 Erínias (uma no fim de cada corredor) e 3 Eídolon por corredor (9 no total; os do salão não se movem), aprovado em 1/12/2026. Aprovado em 1/12/2026: nos corredores ficam só Eídolon, 3 por corredor (9 no total). Os Eídolon do salão não se movem. Aprovado em 1/12/2026: no corredor mais ao norte haverá o Escudo Estígio (defesa 8, refinável no Chalkeús até 11; peso 55 oz, sem custo; recompensa da quest comum do nível 15). Aprovado em 1/12/2026: vocação Qualquer; descrição “Escudo escuro e pesado, de face opaca, frio como água parada.” Aprovado em 1/12/2026: nome da quest “A Prova das Erínias”; conteúdo das três salas só atmosfera (sem monstro ou loot novos). A recompensa é o Escudo Estígio. É quest comum (não missão especial); quem não tem nível 15 não entra (barreira já registrada).', 'mapa': 'Função e o ponto (parede oeste do salão) aprovados em 1/12/2026; o marcador da barreira permanece neste local (160, 181; não foi movido). A barreira é a divisória entre a sala da entrada e a sala depois da barreira: a parede imediatamente a oeste (atrás), no vão, foi retirada; o vão acompanha a barreira, sem passagem alternativa pelos lados. A entrada até a barreira é um ponto separado (178, 181), com posição aprovada em 18/12/2026. O layout desenhado da área depois da barreira foi aprovado em 18/12/2026. Não confundir com a Barreira mágica só com a Bênção de Hades.'}
places['entrada_barreira_nivel15'] = {'nome': 'Entrada no caminho até a barreira mágica do nível 15 (Catacumbas −2)', 'status': 'Aprovado', 'onde': 'No salão da parte complexa das Catacumbas −2, no caminho até a barreira mágica do nível 15 (antes da barreira; a barreira fica mais adiante).', 'oque': 'Correção de 1/12/2026; posição aprovada em 18/12/2026: existe uma entrada separada; o jogador passa por ela e depois chega na barreira, mais adiante (sem a entrada não teria como chegar na barreira). A barreira em si não é a entrada; ela libera a partir do nível 15 e é distinta da Bênção de Hades. Nada além da existência dessa entrada e de que ela fica antes da barreira foi definido (não inventar).', 'notas': 'Decisão de 1/12/2026 (correção). Ponto desenhado em (178, 181), no eixo do salão até a barreira em (160, 181); posição aprovada em 18/12/2026.', 'mapa': 'Posição aprovada em 18/12/2026, no salão, antes da barreira. Sem parede ou vão novo inventado: o marcador fica no chão já existente do salão, no caminho até a barreira.'}
places['corredor_sul_catacumbas'] = {'nome': 'Corredor ao sul do salão da parte complexa (Catacumbas −2) — com bolsões', 'status': 'Aprovado', 'onde': 'Andar −2, saindo da parede SUL do salão da parte complexa (a parede de baixo na câmera inclinada, com o norte para cima), num ponto logo acima do rótulo “Catacumbas −2 · parte complexa”, no meio-esquerdo dessa parede. O corredor desce para o sul com curvas leves e chega a uma sala nova.', 'oque': 'Pedido do Vinicyus em 09/12/2026, palavras dele: “faça um corredor para cá... e varias pesquenos bolsões... esse corredor vai se extender até uma nova sala” (print com duas linhas vermelhas paralelas). Aprovado: a passagem na parede sul, o corredor com curvas leves, vários bolsões pequenos dos dois lados e a sala nova no fim. Aprovado em 18/12/2026: posição da passagem (desenhada em x≈206, parede sul y=110), traçado, largura do corredor (8 m) e comprimento (≈80 m do meio da parede sul até a sala nova), quantidade de bolsões (8: 4 de cada lado, alternados) e tamanho dos bolsões (≈6 m ao longo do corredor × 8 m de profundidade); 3 Eídolons no corredor. Conteúdo dos bolsões: não definido. A barreira mágica do nível 15 e os 3 corredores a oeste não foram alterados.', 'mapa': 'Traçado, larguras e bolsões: aprovados em 18/12/2026.'}
places['escada_sala_nova_sul'] = {'nome': 'Escada para baixo no fundo da sala nova (Catacumbas −2)', 'status': 'Aprovado', 'onde': 'No fundo da sala nova, no lado sul, o mais longe do corredor com bolsões.', 'oque': 'Aprovado em 09/12/2026, palavras do Vinicyus: “se coloca os mesmos montros no corredor e nesse salão final, mas no final ali, se faz um escada e já vou descrever oque terá embaixo”. A escada desce para um nível abaixo. O que há embaixo não foi descrito: nada foi inventado; ele vai descrever.', 'mapa': 'Posição no fundo (lado sul) e desenho da escada: Proposta.'}
places['sala_nova_sul'] = {'nome': 'Sala nova no fim do corredor ao sul (Catacumbas −2)', 'status': 'Aprovado', 'onde': 'Andar −2, ao sul do salão da parte complexa, no fim do corredor com bolsões.', 'oque': 'Pedido do Vinicyus em 09/12/2026: o corredor “vai se extender até uma nova sala”. A existência da sala está aprovada; o tamanho (desenhada com ≈44 × 34 m) e os 4 Eídolons foram aprovados em 18/12/2026. Nome e conteúdo: não definidos. Desenhada no mesmo estilo das Catacumbas −2 (colunas, sarcófagos e nichos com urnas, ilustrativos). Monstros: 4 Eídolons (aprovado em 18/12/2026); posições ilustrativas.', 'mapa': 'Tamanho aprovado em 18/12/2026; decoração ilustrativa.'}
places['catacumbas_3corredores'] = {'nome': 'Catacumbas −2 · 3 corredores', 'status': 'Aprovado', 'onde': 'Logo atrás da barreira mágica do nível 15, na parede oeste do salão da parte complexa.', 'oque': 'Desenho de 1/12/2026 do Vinicyus, aprovado em 18/12/2026: o jogador entra pelo lado direito e se depara com 3 corredores. Sala retangular central à direita; o corredor de cima leva a uma sala quadrada, o do meio a uma sala circular, o de baixo a uma sala retangular maior; duas passagens verticais ligam topo e base à sala central. Aprovado em 1/12/2026: “nesses corredores terão os mortos-vivos e uma Erínias, um bicho novo que ainda vamos criar.” Aprovado em 1/12/2026: nos corredores ficam só Eídolon, 3 por corredor (9 no total). Os Eídolon do salão não se movem. A Erínias (monstro novo) teve vida e danos aprovados em 1/12/2026 (vida 220; físico de perto 20..70; grito de dor 70..140, que não é defendido; pode combinar os danos). Aprovado em 1/12/2026: o grito é solto aleatoriamente a cada 2 s (sorteia-se se lança ou não a cada ataque); a chance é de 15% por ataque (aprovada em 1/12/2026). Aprovado em 1/12/2026: o ataque físico acontece sempre a cada 2 s e o grito sai às vezes, com 15% de chance, junto com o físico. Aprovado em 1/12/2026: a Erínias persegue e se aproxima do jogador (ataque físico de perto). Aprovado em 1/12/2026: o Mago não precisa vencer a Erínias sozinho. Resolvido em 1/12/2026: a magia dele contra a Erínias é o Impetus. Atualizado em 17/12/2026: rank E (antes: Poder 4, aprovado em 1/12/2026). Aprovado em 1/12/2026: fica 1 Erínias por corredor, no fim de cada corredor — 3 no total. A ficha da Erínias está aprovada em 1/12/2026 (defesa 3, armadura 1, XP 180, velocidade 230, onda de 4 SQM ao redor, encosta e não foge, loot 15..80 dracmas 80% e Essência de Alma 1..2 20%, já aprovados; também o item de drop Grito Cristalizado (drop 5%, peso 5 oz, material para refinar o Escudo Estígio; receita aprovada em 1/12/2026: o Escudo Estígio + 1 Grito Cristalizado + 3.000 dracmas, sem Essência de Alma; valor de venda 80 dracmas, aprovado em 1/12/2026); e a Adaga Timória (drop 8%, peso 25 oz, venda 100 dracmas), rank E, atualizado em 17/12/2026; antes: Poder 4). Aprovado em 1/12/2026: no corredor mais ao norte haverá o Escudo Estígio (defesa 8, refinável no Chalkeús até 11; peso 55 oz, sem custo; recompensa da quest comum do nível 15). Aprovado em 1/12/2026: vocação Qualquer; descrição do escudo “Escudo escuro e pesado, de face opaca, frio como água parada.”; valor do Grito 80 dracmas; descrição do Grito “Cristal opaco e frio, que parece guardar um grito preso no silêncio.”; nome da quest “A Prova das Erínias”; conteúdo das três salas só atmosfera (quadrada: câmara funerária; circular: braseiro apagado; retangular: colunas e sarcófagos), sem monstro ou loot novos. Resolvido em 1/12/2026: a magia do Mago contra a Erínias é o Impetus. Receita do Escudo Estígio Refinado já aprovada (1 Grito + 3.000 dracmas, sem Essência de Alma). Testes de simulação com skill 35. Recompensa já aprovada: Escudo Estígio (quest comum). Não é o Labirinto subterrâneo do Labirinto de Dédalo (GAM-1); esta área é nas Catacumbas −2 e não altera aquele labirinto. O salão vasto da parte complexa permanece como aprovado em 23/11/2026.', 'mapa': 'Layout aprovado em 18/12/2026, a partir do desenho de 1/12/2026. Nada do conteúdo interno foi inventado.'}
places['mon_Erínias'] = {'nome': 'Erínias', 'status': 'Aprovado', 'onde': 'Uma no fim de cada um dos 3 corredores atrás da barreira mágica do nível 15 (Catacumbas −2). São 3 Erínias no total. Aprovado em 1/12/2026.', 'oque': 'Aprovado em 1/12/2026: vida 220; físico de perto 20..70 sempre a cada 2 s; grito de dor 70..140 com 15% de chance, junto com o físico, não defendido; onda sonora ao redor dela, alcance 4 SQM; defesa 3; armadura 1; sem pontos de ataque à parte; XP 180; velocidade 230; persegue, encosta no jogador e não foge; loot 15..80 dracmas (80%) e Essência de Alma 1..2 (20%), já aprovados; também o item de drop Grito Cristalizado (drop 5%, peso 5 oz, material para refinar o Escudo Estígio; receita aprovada em 1/12/2026: o Escudo Estígio + 1 Grito Cristalizado + 3.000 dracmas, sem Essência de Alma; valor de venda 80 dracmas, aprovado em 1/12/2026); e a Adaga Timória (drop 8%, peso 25 oz, venda 100 dracmas); rank E (atualizado em 17/12/2026; antes: Poder 4). O Mago não precisa vencer sozinho. Resolvido em 1/12/2026: a magia dele contra a Erínias é o Impetus. Resultado oficial da regra aprovada (skill 35, nível 15, defesa 3 e armadura 1, 1 por vez): Knight morre em cerca de 68,0%, Paladino em cerca de 69,8%, Mago em 100%. Resultado de simulação de 1/12/2026 com Impetus (não é decisão; arquivo simulacoes/erinias_mago_impetus_skill35): o Mago morre em 99,985% das lutas (3 vitórias em 20.000), tempo médio 11,38 s, mana média gasta 234,2; sem Impetus permanece 100% de morte, tempo médio 11,40 s, mana média 38,8.', 'notas': 'Registrada em 1/12/2026 a partir da frase: “nesses corredores terão os mortos-vivos e uma Erínias, um bicho novo que ainda vamos criar.” Os Eídolon do salão permanecem no local já aprovado.', 'mapa': 'Uma no fim de cada corredor (3 no total), aprovado em 1/12/2026.'}

places['escudo_novo_corredor_norte'] = {'nome': 'Escudo Estígio', 'status': 'Parcial / com ressalva', 'onde': 'Corredor mais ao norte das Catacumbas −2, atrás da barreira mágica do nível 15.', 'oque': 'Aprovado em 1/12/2026: o nome é Escudo Estígio. Recompensa da quest comum do nível 15 (não missão especial), naquele corredor. Defesa 8 inicial; pode ser refinado no Chalkeús (sistema já existente de melhoria para a versão Refinada, Escudo Estígio Refinado) e vai até defesa 11 (8 até 11). Aprovado em 1/12/2026: peso 55 oz; sem custo (não tem preço de compra/venda nem receita para obter o escudo; não inventar valores). Receita do refino aprovada em 1/12/2026: o Escudo Estígio + 1 Grito Cristalizado + 3.000 dracmas, sem Essência de Alma. Aprovado em 1/12/2026: vocação Qualquer; descrição “Escudo escuro e pesado, de face opaca, frio como água parada.” A descrição do item não deve dizer de onde ele vem.', 'notas': 'Decisão de 1/12/2026. Ver Armaduras e Escudos.', 'mapa': 'Posição ilustrativa no corredor norte; o corredor é aprovado, o ponto exato no chão é ilustrativo.'}
places['item_Grito Cristalizado'] = {'nome': 'Grito Cristalizado', 'status': 'Parcial / com ressalva', 'onde': 'Item de drop (loot) da Erínias.', 'oque': 'Aprovado em 1/12/2026: item de drop da Erínias, chance 5%, peso 5 oz, uso = material para refinar o Escudo Estígio. Receita aprovada em 1/12/2026: o Escudo Estígio + 1 Grito Cristalizado + 3.000 dracmas, sem Essência de Alma. Aprovado em 1/12/2026: valor de venda 80 dracmas; descrição “Cristal opaco e frio, que parece guardar um grito preso no silêncio.” A descrição do item não deve dizer de onde ele vem.', 'notas': 'O loot já aprovado da Erínias permanece: 15..80 dracmas (80%) e Essência de Alma 1..2 (20%). Aprovado em 1/12/2026: valor de venda 80 dracmas.', 'mapa': 'Não é um objeto no chão; aparece no loot da Erínias.'}

places['escada_m3'] = {'nome': 'Escada para o andar −3', 'status': 'Aprovado', 'oque': 'Escada direta da área dos Karkíos (início das catacumbas, acesso livre) até o Templo de Hades, sem passar pelo resto das catacumbas. Aprovado em 1/12/2026: aprovado em princípio (posição do desenho não alterada).', 'mapa': 'Aprovado em princípio em 1/12/2026; números do desenho não alterados.'}
places['escada_m2b'] = {'nome': 'Escada para as catacumbas (−2)', 'status': 'Aprovado', 'oque': 'Sobe do Templo de Hades até a área dos Karkíos, no início das catacumbas. Aprovado em 1/12/2026: aprovado em princípio (posição do desenho não alterada).', 'mapa': 'Aprovado em princípio em 1/12/2026; números do desenho não alterados.'}
places['templo_hades']['missoes'] = ['Nível 4: ao clicar na estátua de Hades, o jogador recebe a magia Vocare (invoca o guia de novo; 60 de mana; todas as vocações). Abaixo do nível 4: “Volte quando for mais forte”.']
places['Hades']['mapa'] = places['templo_hades']['mapa']
places['mon_Lithos'] = monplace('Lithos', 'Zona do Lithos no andar −1: local na planilha aprovado (andar −1); o salão desenhado é proposta. Aprovado em 21/11/2026: o Lithos também aparece na boca (entrada) da montanha, junto aos blocos de pedra, e ao longo da descida longa depois da bifurcação, sem sair deste andar −1.')
places['mon_Karkínion'] = monplace('Karkínion', 'Zona no andar −1: o andar está aprovado; o salão desenhado é proposta. Aprovado em 23/11/2026: também espalhado pelo labirinto subterrâneo do Labirinto de Dédalo (quantidades pela regra geral, depois; posições: Proposta).')
places['mon_Karkinos'] = monplace('Karkinos', 'Zona no andar −1: o andar está aprovado; o salão desenhado é proposta. Aprovado em 23/11/2026: também aparece no início da subida da montanha (quantidades: Proposta). Aprovado em 23/11/2026: também espalhado pelo labirinto subterrâneo do Labirinto de Dédalo (quantidades pela regra geral, depois; posições: Proposta).')
places['mon_Karkíos'] = monplace('Karkíos', 'Zona nas catacumbas (−2): o andar está aprovado; o traçado desenhado é proposta. Aprovado em 23/11/2026: também espalhado pelo labirinto subterrâneo do Labirinto de Dédalo (quantidades pela regra geral, depois; posições: Proposta).')
places['mon_Eídolon'] = monplace('Eídolon', 'Zona atrás da barreira mágica no andar −2 (local aceito em 20/11/2026; traçado da zona do salão: proposta). Aprovado em 1/12/2026: também 3 Eídolon em cada um dos 3 corredores da barreira de nível 15 (9 no total). Os do salão não se movem. Posições nos corredores no mapa: ilustrativas do total aprovado.')
places['arvore_submundo'] = {'nome': 'Árvores do submundo — clique e colha 1 a 3', 'status': 'Aprovado', 'onde': 'Catacumbas do andar −2, atrás da barreira mágica (local aceito em 20/11/2026)', 'oque': 'Árvores do submundo que dão a Romã de Perséfone (0,5 oz). O jogador colhe clicando na árvore: 1 a 3 por clique, a árvore volta em 5 minutos.', 'notas': 'Coleta aprovada em 21/11/2026: 1 a 3 por clique (substitui 2 a 3); volta em 5 min. Posições desenhadas no mapa: proposta.', 'mapa': 'Local aceito em 20/11/2026; posições das árvores no mapa são proposta.'}
SL('Escada ↑ Labirinto de Dédalo', LSX, LSY, 'escada_lab', -1, 'sobe para a praça central')
SL('Labirinto subterrâneo', LX0+8*UC, UY0+UH*UC+10, 'labirinto_sub', -1, 'layout proposto')
for i, (rx, ry) in enumerate(RAIZ_SPAWNS, 1):
    SL(f'Raiz de Dédalo ({i}/5)', rx, ry, 'raiz_dedalo', -1, 'spawn proposta · a cada 10 min')
SL('Ponte estreita sobre a água', (PONTE_X0+PONTE_X1)/2, (PONTE_Y0+PONTE_Y1)/2, 'ponte_lab_sub', -1, 'Echînos atacam de longe · posição proposta')
SL('Água com Echînos', AGUA_X0+8, (AGUA_Y0+AGUA_Y1)/2, 'agua_lab_sub', -1, 'ouriços que jogam espinhos · proposta')
SL('Echînos', 926.0, 408.0, 'mon_Echînos', -1, 'atacam a ponte de longe · proposta')
SL('Arachnídion', 711.0, 337.0, 'mon_Arachnídion', -1, 'espalhado · quantidades depois · proposta')
SL('Arachnos', 1019.0, 351.0, 'mon_Arachnos', -1, 'espalhado · quantidades depois · proposta')
SL('Karkínion', 599.0, 337.0, 'mon_Karkínion', -1, 'espalhado · quantidades depois · proposta')
SL('Karkinos', 669.0, 393.0, 'mon_Karkinos', -1, 'espalhado · quantidades depois · proposta')
SL('Karkíos', 949.0, 323.0, 'mon_Karkíos', -1, 'espalhado · quantidades depois · proposta')
SL('Karkóchlos', 627.0, 463.0, 'mon_Karkóchlos', -1, 'espalhado · quantidades depois · proposta')
SL('Hera Viva (paredes)', 820.0, 450.0, 'mon_Hera Viva', -1, 'nas paredes · liga ao labirinto de cima · proposta')
SL('Laço de Cipó (armadilha fixa)', 800.0, 340.0, 'laco_cipo_fixo', -1, 'prende só o jogador · quantidade e tempo pendentes · proposta')

places['labirinto'] = L('Labirinto de Dédalo')
places['labirinto']['mapa'] = 'Nome definitivo aprovado em 21/11/2026: Labirinto de Dédalo. O traçado (gerado por computador com semente fixa, com caminho das entradas até o centro) é PROPOSTA. Use "Subsolo" → "−1" para ver o andar subterrâneo (desde 16/12/2026 o labirinto subterrâneo aparece junto com o andar −1, sem botão próprio). No centro, num baú, fica a Fórmula do Antídoto (4ª missão de Atos; cura envenenamento, combina com a picada do Arachnídion). Monstros aprovados na superfície: Arachnídion e Hera Viva. Aprovado em 23/11/2026 o conteúdo do subsolo (ver Labirinto −1): aranhas e caranguejos espalhados, água com Echînos e ponte estreita, Laços de Cipó fixos (prendem só o jogador), Hera Viva nas paredes.'
places['labirinto']['missoes'] = mtext('4ª missão de Atos')
places['formula_antidoto'] = {
    'nome': 'Baú da Fórmula do Antídoto',
    'status': 'Aprovado',
    'onde': 'Centro da praça do Labirinto de Dédalo, ao sul da fonte',
    'oque': 'Baú com a Fórmula do Antídoto, recompensa da 4ª missão de Atos (nível 6; só a fórmula, sem XP e sem dracmas). A fórmula cura envenenamento e combina com a picada do Arachnídion. Aprovado em 20/11/2026: fórmulas de missão ficam sempre num baú, nunca em altar nem em estátua.',
    'notas': 'Receita: 3 Fios de Arachnídion + 2 Patas de Arachnídion, Alquimia 12. Fórmula também vendida pelo Émporos (3500, só para quem já fez a 4ª missão e tem Alquimia 12). Peso 0,5 oz.',
    'mapa': 'Local aprovado (centro do labirinto); a forma do baú é ilustrativa.',
    'missoes': mtext('4ª missão de Atos'),
}
places['formula_pedra_astra_reforcada'] = {
    'nome': 'Estátua com compartimento secreto (Fórmula da Pedra Astra Reforçada)',
    'status': 'Aprovado',
    'onde': 'Labirinto de Dédalo (labirinto de sebe da superfície), num beco sem saída escondido no canto noroeste. Mudada em 09/12/2026 do canto sudeste.',
    'oque': 'Aprovado em 09/12/2026: a Fórmula da Pedra Astra Reforçada (Fórmula consumível, 0,5 oz, descrição “Ensina a preparar a Pedra Astra Reforçada.”) também fica escondida no labirinto, além de ser vendida pelo Émporos por 3000 dracmas (só libera com Alquimia 15). Aprovado em 09/12/2026 (“ai coloque tipo uma estatua que ele clica e da o pergaminho”): aqui há uma pequena estátua grega; o jogador clica na estátua e recebe o pergaminho da fórmula, 1 clique, 1 vez por personagem (“pega com um clique”). Mudança de lugar aprovada em 09/12/2026: “só coloque em outro lugar no labirindo, não o mesmo onde o paladino acha”.',
    'notas': 'Aprovado em 09/12/2026: a estátua tem um compartimento secreto (funciona como um baú). Ao clicar, mensagem: “Esta estátua tem um compartimento secreto! Você ganhou a Fórmula da Pedra Astra Reforçada.” 1 clique, 1 vez por personagem. Exceção aprovada em 09/12/2026 à regra de 20/11/2026 (fórmulas de missão ficam sempre num baú, nunca em altar nem em estátua): estátua com compartimento secreto vale como baú. O beco do canto noroeste é alcançável pelo caminho do labirinto a partir das duas entradas; não foi preciso abrir passagem. Fica longe do centro (baú da Fórmula do Antídoto) e longe do canto sudeste anterior.',
    'mapa': 'Estilo/figura da estátua: Proposta (pedestal de mármore com pequena figura grega segurando um pergaminho).',
}
places['labirinto_sub'] = {'nome': 'Labirinto subterrâneo (andar −1)', 'status': 'Proposta', 'onde': 'Embaixo do Labirinto de Dédalo; escada a partir da praça central (só desce quem tem a Bênção do Labirinto de Dédalo, dada pelo Atos ao pedir a 6ª missão).', 'oque': 'O andar no subsolo está aprovado; o traçado continua Proposta. Aprovado em 23/11/2026: conteúdo (aranhas, caranguejos, água com Echînos e ponte estreita, Laços de Cipó fixos que prendem só o jogador, Hera Viva nas paredes) e a Raiz de Dédalo (respawn em pelo menos 5 lugares a cada 10 minutos). Quantidades pela regra geral (depois). Aprovado em 1/12/2026: os Laços de Cipó fixos travam o jogador por 2 s e pesam 8 oz. Aprovado em 18/12/2026: quantidade de 15 a 20, espalhados pelos corredores.', 'mapa': 'Traçado gerado com semente fixa (proposta). Aprovado em 23/11/2026: espalhados, Arachnídion, Arachnos e todos os caranguejos (Karkínion, Karkinos, Karkíos, Karkóchlos); uma parte com água com Echînos e uma ponte/passagem estreita onde eles atacam de longe; Laços de Cipó fixos que prendem apenas o jogador (trava de 2 s só no jogador e peso 8 oz, aprovados em 1/12/2026; quantidade de 15 a 20, aprovada em 18/12/2026); Hera Viva nas paredes, para ligar ao labirinto de cima. Quantidades pela regra geral (depois). Posições no mapa (água, ponte, monstros, plantas, laços e spawns da Raiz) são Proposta. Sem Polýpous e sem baú neste andar. Pedido do Vinicyus em 16/12/2026: “O labirindo pode aparecer nesse mesmo andar ai (-1) não precisa de um botão em separado.” Agora aparece junto com o andar −1 (esgoto), no mesmo botão; continua sendo uma área separada, sem passagem para o esgoto (a regra “sem ratos e sem aranhas” é do esgoto/catacumbas da cidade, não deste labirinto).'}
places['escada_lab'] = {'nome': 'Escada do Labirinto de Dédalo', 'status': 'Proposta', 'onde': 'No meio do Labirinto de Dédalo, na praça central (ao norte da fonte).', 'oque': 'Liga a praça central do labirinto ao labirinto subterrâneo. Aprovado em 23/11/2026: só desce quem tem a Bênção do Labirinto de Dédalo (dada pelo Atos ao pedir a 6ª missão, no início, não é recompensa). A posição da escada no mapa é Proposta.', 'mapa': 'Posição proposta (não aprovada): no meio do labirinto, na praça central, ao norte da fonte.'}
places['expansao'] = L('Expansão da cidade para o leste')
places['mon_Arachnídion'] = monplace('Arachnídion', 'Área do Labirinto de Dédalo (contorno roxo tracejado). Monstro aprovado em 16/11/2026 (atributos e loot). Aprovado em 23/11/2026: também aparece no início da subida da montanha (quantidades: Proposta). Aprovado em 23/11/2026: também espalhado pelo labirinto subterrâneo (quantidades pela regra geral, depois; posições: Proposta).')
places['mon_Hera Viva'] = monplace('Hera Viva', 'Labirinto de Dédalo, junto com o Arachnídion (contorno roxo). Aprovada em 21/11/2026: vida 16, defesa 1, armadura 0, dano 1..5, 20% de agarrar (trava 2 s), XP 12, loot 1 a 3 Cipós. Completa em 21/11/2026: descrição “Planta viva das profundezas, agarra e aperta quem chega perto.”; intervalo 2 s. Aprovado em 23/11/2026: também aparece espalhada pela trilha da subida da montanha (quantidades: Proposta). Aprovado em 23/11/2026: também nas paredes do labirinto subterrâneo, para ligar ao labirinto de cima (posições: Proposta; quantidades pela regra geral, depois).')

places['raiz_dedalo'] = {'nome': 'Raiz de Dédalo (pontos de spawn)', 'status': 'Proposta', 'onde': 'Labirinto subterrâneo do Labirinto de Dédalo (pelo menos 5 lugares).', 'oque': 'Aprovado em 23/11/2026: raiz mística da 6ª missão de Atos; descrição “Raiz retorcida e viva, que pulsa uma luz fraca e parece sempre apontar para uma saída.”; peso 3 oz; dá respawn em pelo menos 5 lugares, a cada 10 minutos (se perder, busca outra). As 5 posições no mapa são Proposta.', 'mapa': 'Cinco pontos ilustrativos (Proposta), espalhados no labirinto do subsolo.'}

places['ponte_lab_sub'] = {'nome': 'Ponte/passagem estreita sobre a água', 'status': 'Proposta', 'onde': 'Labirinto subterrâneo do Labirinto de Dédalo, sobre a parte com água.', 'oque': 'Aprovado em 23/11/2026: o jogador é atacado de longe pelos Echînos (os que jogam espinhos) ao cruzar esta passagem. A posição no mapa é Proposta.', 'mapa': 'Passagem estreita ilustrativa (Proposta) no corredor sobre a água.'}
places['agua_lab_sub'] = {'nome': 'Parte com água (Echînos)', 'status': 'Proposta', 'onde': 'Uma parte do labirinto subterrâneo do Labirinto de Dédalo.', 'oque': 'Aprovado em 23/11/2026: há uma parte com água, com Echînos. Quantidades pela regra geral (depois). Posição no mapa: Proposta.', 'mapa': 'Água e margens ilustrativas (Proposta).'}
places['laco_cipo_fixo'] = {'nome': 'Laço de Cipó (armadilha fixa)', 'status': 'Aprovado', 'onde': 'Espalhado por todo o labirinto subterrâneo do Labirinto de Dédalo.', 'oque': 'Aprovado em 23/11/2026: armadilha fixa; prende APENAS o jogador, não os monstros. Não confundir com o Laço armado pelo Selo de Dionísio, que continua travando monstros. Aprovado em 1/12/2026: trava o jogador por 2 s; peso 8 oz. Aprovado em 18/12/2026: quantidade de 15 a 20, espalhados pelos corredores do labirinto subterrâneo. Posições no mapa: Proposta.', 'mapa': 'Laços ilustrativos no chão (Proposta): o mapa desenha ' + str(len(LACOS_FIXOS_SUB)) + ' laços; a quantidade aprovada em 18/12/2026 é de 15 a 20.'}
places['mon_Echînos'] = monplace('Echînos', 'Aprovado em 23/11/2026: também numa parte com água do labirinto subterrâneo, de onde atacam de longe o jogador na ponte/passagem estreita. Quantidades pela regra geral (depois); posições: Proposta. Continuam nas cabines e no corredor do barco abandonado.')
places['mon_Karkóchlos'] = monplace('Karkóchlos', 'Aprovado em 23/11/2026: também espalhado pelo labirinto subterrâneo do Labirinto de Dédalo (quantidades pela regra geral, depois; posições: Proposta). Continua no porão do barco abandonado.')
