# ===== CONFIG DA CIDADE (mude aqui para expandir) =====
XE = 1170       # muralha leste (expandida para o leste em 16/11/2026; antes 670)
YS_MURO = -140  # muralha sul empurrada para a área verde (aprovado 23/11/2026; tamanho e traçado: Proposta)
# Expansão sul adicional (2/12/2026, Proposta). Pedido GAM-24 (2/12/2026): a
# grama a oeste da avenida, ao sul do Templo de Apolo e da antiga muralha sul,
# ao lado do Portão sul, é o Templo de Zeus (o maior do jogo). A muralha avança
# para abranger essa área (“dentro do muro” / “trazer o muro mais para cá”).
# YS_MURO_ZEUS = -360 a oeste da avenida (traçado Proposta). A leste da avenida
# o muro permanece em YS_MURO_LESTE = -210 (casas + estábulos, que saíram da
# área oeste para não ocupar o templo). O Portão sul fica no vão da avenida,
# em y=−210, e permanece livre. Não invade o Templo de Apolo (ao norte da rua
# em y=−148..−132) nem o de Ártemis.
X_SUL_CASAS = 905
YS_MURO_LESTE = -210
YS_MURO_ZEUS = -360
X_ZEUS_E = 488  # muro leste do recinto de Zeus, a oeste da avenida / torres do portão
# Muro norte recuado (aprovado 23/11/2026): praia, porto e farol ficam FORA dos muros,
# entre a muralha e o mar. YN é o canto nordeste (logo ao norte do Labirinto).
YN_COSTA = 552          # antiga linha da muralha / referência da beira
YN_MURO = 452           # muralha norte (oeste/centro): entre prédios/biblioteca e a praia
YN_MURO_W = 468         # encontro com a encosta/serra, a norte da fenda (y=457)
YN_MURO_E = 516         # muralha norte (leste): logo ao norte do Labirinto (LY1=492)
X_JOG = 582             # dogleg: sobe do muro 452 ao 516, entre o eixo N–S (562) e o labirinto (592)
YN = YN_MURO_E          # canto nordeste / fim da muralha leste
# --- terreno ---
# Expansão do mapa em 18/12/2026 (pedido do Vinicyus: “aumenta mais o mapa / para eu poder ir imaginando mais coisas”):
# terreno antes: x −2500..3000, y −2500..548 (5500 × 3048 m); mar antes até y 2600.
# Agora: x −7000..8000, y −7000..548 (15000 × 7548 m); mar até y 6000. Locais existentes não mudam de lugar.
MUNDO_X0, MUNDO_X1, MUNDO_Y0, MAR_Y1 = -7000, 8000, -7000, 6000
# Costa noroeste (18/12/2026, pedido do Vinicyus: “nos teremos uma faixa de terra ai / o mar encerrará nela”).
# A leste da montanha a costa segue reta em y 548. Logo a oeste da montanha a costa curva suavemente para noroeste,
# subindo até a borda norte (y 6000); o lado oeste/sudoeste da curva é terra e o mar encerra na curva.
# Traçado da curva seguindo o desenho dele: Proposta minha.
import numpy as _np
_COSTA_NO_PTS = [(-1426, 548), (-1560, 548), (-1760, 575), (-1960, 665), (-2150, 880), (-2450, 1250), (-2750, 1700),
                 (-3150, 2150), (-3650, 2500), (-4150, 2900), (-4550, 3400), (-4950, 3950), (-5350, 4500), (-5750, 5050),
                 (-6150, 5550), (-6500, 6050)]
def _catmull(P, n=40):
    P = [P[0]] + P + [P[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = [_np.array(p, float) for p in P[i-1:i+3]]
        for t in _np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t*t, t*t*t
            out.append(tuple(0.5*((2*p1) + (-p0+p2)*t + (2*p0-5*p1+4*p2-p3)*t2 + (-p0+3*p1-3*p2+p3)*t3)))
    out.append(tuple(map(float, P[-2])))
    return out
COSTA_NO = LineString(_catmull(_COSTA_NO_PTS)).simplify(1.5)
_cc = list(COSTA_NO.coords)
_xa, _ya = _cc[-2]; _xb, _yb = _cc[-1]
COSTA_NO_EXT = LineString(_cc + [(_xb + (_xb - _xa)/(_yb - _ya)*(MAR_Y1 + 50 - _yb), MAR_Y1 + 50)])
_MUNDO = box(MUNDO_X0, MUNDO_Y0, MUNDO_X1, MAR_Y1)
TERRA_OESTE = Polygon(list(COSTA_NO_EXT.coords) + [(MUNDO_X0, MAR_Y1 + 50), (MUNDO_X0, 548)]).buffer(0).intersection(_MUNDO)
def _faixa_costa(linha, d_terra, d_mar):
    # deslocamento positivo = lado da terra (esquerda no sentido oeste->noroeste fica ao sul no início)
    a = list(linha.offset_curve(d_terra).coords); b = list(linha.offset_curve(-d_mar).coords)
    return Polygon(a + b[::-1]).buffer(0).intersection(_MUNDO)
AREIA_OESTE = _faixa_costa(COSTA_NO_EXT, 28, 4)
RASO_OESTE = _faixa_costa(COSTA_NO_EXT, 0, 18)
MONT_COSTA_O, MONT_COSTA_E = -1426, 183   # onde a base da montanha cruza a praia (a montanha corta a faixa de areia)
LAND = unary_union([box(MUNDO_X0, MUNDO_Y0, MUNDO_X1, 548), TERRA_OESTE])
FG(unary_union([box(MUNDO_X0, 520, MUNDO_X1, MAR_Y1), AREIA_OESTE, RASO_OESTE]).intersection(_MUNDO), 'mar', 'mar')
FG(unary_union([box(MONT_COSTA_E, 548, MUNDO_X1, 566), RASO_OESTE]), 'raso', 'mar')
FG(LAND, 'campo', 'fora')
FG(unary_union([box(MONT_COSTA_E, 520, MUNDO_X1, 552), AREIA_OESTE]), 'areia', 'praia')
print('costa noroeste: curva', round(COSTA_NO.length), 'm; terra a oeste', round(TERRA_OESTE.area/1e6, 2), 'km²')
F(rect(3, 455, XE-3, 552), 'areia', 'praia')
F(rect(3, YS_MURO_ZEUS+3, X_ZEUS_E, 455), 'grama', 'visao')
F(rect(X_ZEUS_E, YS_MURO_LESTE+3, XE-3, 455), 'grama', 'visao')
LOTES = {'nw': (8, 345, 200, 428),
         'sw': (8, 8, 200, 125),  # Centro de Treinamento (23/11/2026; conteúdo a definir). 'w' passou ao Templo (templo comum).
         # Expansão sul (23/11/2026, aprovada; tamanho e traçado: Proposta): uma faixa de quarteirões
         # 'a definir' alinhada às colunas da cidade, com rua leste–oeste no traçado da antiga muralha.
         # sul_w (8–200) e a parte oeste de sul_h (213–355) formam o Templo de Apolo (25/11/2026).
         # sul_h: a parte oeste (213–355) passou ao Templo de Apolo (aprovado 25/11/2026; forma: Proposta).
         'sul_h': (365, -132, 500, -7),  # Casas dos jogadores, oeste da avenida (2/12/2026; local aprovado; visual: Proposta)
         'sul_se': (580, -132, 662, -7),  # extensão oeste das casas (2/12/2026, Proposta)
         'sul_le': (680, -132, 793, -7),  # extensão oeste das casas (2/12/2026, Proposta)
         'sul_art': (793, -132, 905, -7),  # extensão oeste das casas (2/12/2026, Proposta); não invade Ártemis
         'sul_le2': (915, -132, XE-8, -7),  # Casas dos jogadores (2/12/2026; local aprovado; visual: Proposta)
         # Expansão sul das casas (2/12/2026, Proposta): faixa imediatamente ao sul de sul_le2,
         # até o novo muro em YS_MURO_LESTE, sem invadir sul_art nem o restante da muralha sul.
         'sul_casas_ext': (915, YS_MURO_LESTE+8, XE-8, -132),
         # Templo de Zeus (2/12/2026, GAM-24; local do pedido; visual/tamanho: Proposta).
         # Grama a oeste da avenida, ao sul de Apolo e da antiga muralha, ao lado
         # do Portão sul, agora dentro do muro. Não invade Apolo nem Ártemis.
         'sul_zeus': (8, YS_MURO_ZEUS+8, X_ZEUS_E, -148),
         # Estábulos (2/12/2026, Proposta): o local marcado a oeste da avenida
         # passou ao Templo de Zeus; os estábulos ficam a leste da avenida, ao
         # sul do bairro de casas, ainda dentro do muro (YS_MURO_LESTE = -210).
         'sul_estab_l': (580, YS_MURO_LESTE+8, 905, -132),
         # se e s saíram: ocupados (23/11/2026) pelo Centro de Guerreiros e pela Torre de Hermes.
         # le1 (metade direita do quarteirão grande à direita do Centro, 793–905) passou
         # ao Templo de Ártemis (aprovado 23/11/2026; forma no mapa: Proposta).
         # A metade esquerda, até o meio, continua do Centro.
         # le2: Templo de Hera (1/12/2026; local aprovado; visual aprovado em 18/12/2026; missão/provação aprovada, definição do Vinicyus).
         'le2': (915, 8, XE-8, 222)}
for key, (a, b, c, d) in LOTES.items():
    F(rect(a, b, c, d), 'lote', 'lote')
RY0, RY1 = 236, 284            # caminho principal (largura dobrada)
NX0, NX1 = 510, 562            # eixo norte–sul
PX0, PX1 = 210, 260            # trecho píer -> comerciantes (PROPOSTA)
F(rect(PX0, RY0, XE + 30, RY1), 'caminho', 'caminho')   # 18/12/2026: a estrada reta termina logo depois do Portão leste; na floresta segue a trilha irregular (p4g_floresta.py)
F(rect(NX0, -2500, NX1, 470), 'caminho', 'trevo')
# Rua leste–oeste no traçado da antiga muralha sul + continuação dos vãos existentes (Proposta, 23/11/2026)
F(rect(8, -7, NX0, 8), 'caminho', 'caminho')
F(rect(NX1, -7, XE-8, 8), 'caminho', 'caminho')
F(rect(355, -132, 365, -7), 'caminho', 'caminho')  # caminho claro que cruza o quarteirão (oeste = Templo de Apolo)
F(rect(8, -148, NX0, -132), 'caminho', 'caminho')  # rua entre Apolo (norte) e o Templo de Zeus (sul); Proposta
F(rect(662, -132, 680, -7), 'caminho', 'caminho')
F(rect(905, YS_MURO_LESTE+8, 915, -7), 'caminho', 'caminho')  # caminho oeste do lote, prolongado na expansão (Proposta)
F(circ(536, 260, 44, 28), 'caminho', 'trevo')
F(circ(536, 260, 15, 20), 'grama', 'trevo')
F(rect(PX0, RY1, PX1, 476), 'caminho_prop', 'caminho_prop')
F(rect(205, 112, 505, 118), 'trilha', 'mercado')

# --- muralhas (aprovado). No noroeste a serra substitui o muro. ---
WT, WH = 7, 10
MTN_X = 186     # a serra ocupa o canto noroeste dentro dos muros até aqui
MTN_Y = 440     # e desce pela muralha oeste até aqui
segs = [((0, YS_MURO_ZEUS), (X_ZEUS_E, YS_MURO_ZEUS)),
        # recinto de Zeus (Proposta, 2/12/2026, GAM-24): muro sul em y=−360
        # a oeste da avenida; sobe no x=488 até o Portão sul (y=−210), sem
        # invadir as torres do portão. O Portão sul permanece livre.
        ((X_ZEUS_E, YS_MURO_ZEUS), (X_ZEUS_E, YS_MURO_LESTE - 12)),
        ((X_ZEUS_E, YS_MURO_LESTE - 12), (NX0 - 20, YS_MURO_LESTE - 12)),
        ((NX1, YS_MURO_LESTE), (XE, YS_MURO_LESTE)),
        ((XE, YS_MURO_LESTE), (XE, RY0-4)), ((XE, RY1+4), (XE, YN_MURO_E)),
        ((0, YS_MURO_ZEUS), (0, MTN_Y)),
        # muralha norte recuada (23/11/2026): praia, porto e farol do lado de fora
        ((MTN_X, YN_MURO_W), (PX0+8, YN_MURO_W)),          # até o jamb do portão do píer, a norte da fenda
        ((PX0+8, YN_MURO_W), (PX0+8, YN_MURO)),            # jamb oeste do portão do píer
        # vão do portão do píer: PX0+8 .. PX1+6 (caminho do Templo de Poseidon)
        ((PX1+6, YN_MURO), (NX0-8, YN_MURO)),
        # vão do portão do porto/farol: NX0-8 .. NX1+8 (eixo N–S)
        ((NX1+8, YN_MURO), (X_JOG, YN_MURO)),
        ((X_JOG, YN_MURO), (X_JOG, YN_MURO_E)),
        ((X_JOG, YN_MURO_E), (XE, YN_MURO_E))]
for (ax, ay), (bx, by) in segs:
    if ay == by: x0, x1 = min(ax, bx), max(ax, bx); poly = rect(x0, ay-WT/2, x1, ay+WT/2)
    else: y0, y1 = min(ay, by), max(ay, by); poly = rect(ax-WT/2, y0, ax+WT/2, y1)
    S(poly, 0, WH, '#8f8676', 'muros', 'muros')
    # 16/12/2026: as ameias de largura total saíram; o adarve (caminho em cima do muro) é desenhado mais abaixo.
# --- ADARVE: andar por cima das muralhas (pedido do Vinicyus em 16/12/2026: “Essas muralhas todas, deve permitir
# que os jogadores andem por cima deles.”). Desenho (largura, parapeito, passagens nas torres e escadas): PROPOSTA.
WALK_LINES = [LineString(sg) for sg in segs]
ADARVE_COR, ADARVE_BORDA = '#e8dab2', '#b59a62'
def corredor_torre(boxg, w=2.2):
    """Passagem do adarve atravessando uma torre/guarita no nível do muro (10–13 m)."""
    ls = [l.buffer(w, cap_style=3) for l in WALK_LINES if l.intersects(boxg)]
    return unary_union(ls).intersection(boxg) if ls else None
def torre_com_passagem(boxg, z0, z1, cor, place, zc0=WH, zc1=WH + 3.2):
    c = corredor_torre(boxg)
    if c is None or c.is_empty or not (z0 < zc0 < z1):
        SG(boxg, z0, z1, cor, 'muros', place); return
    SG(boxg, z0, zc0, cor, 'muros', place)
    SG(boxg.difference(c), zc0, min(zc1, z1), cor, 'muros', place)
    SG(c, zc0, zc0 + 0.15, ADARVE_COR, 'muros', 'adarve')   # piso do adarve dentro da torre
    if z1 > zc1: SG(boxg, zc1, z1, cor, 'muros', place)
TORRES_PORTAO = [(XE, RY0-12), (XE, RY1+12)]   # torres coladas ao Portão leste: o adarve termina nelas (há escada)
# torres comuns ao longo do muro (as dos cantos viraram GUARITAS, abaixo)
for (tx, ty) in [(XE, RY0-12), (XE, RY1+12), (400, YN_MURO), (0, 220), (260, YS_MURO_ZEUS), (X_ZEUS_E, YS_MURO_ZEUS), (335, YN_MURO), (800, YS_MURO_LESTE), (1000, YS_MURO_LESTE), (X_SUL_CASAS, YS_MURO_LESTE), (800, YN_MURO_E), (1000, YN_MURO_E), (XE, 120), (XE, 420), (XE, YS_MURO/2), (XE, (YS_MURO+YS_MURO_LESTE)/2), (0, YS_MURO/2), (0, (YS_MURO_ZEUS+YS_MURO)/2), (X_JOG, (YN_MURO+YN_MURO_E)/2)]:
    if (tx, ty) in TORRES_PORTAO: S(rect(tx-7, ty-7, tx+7, ty+7), 0, 15, '#857c6c', 'muros', 'muros')
    else: torre_com_passagem(box(tx-7, ty-7, tx+7, ty+7), 0, 15, '#857c6c', 'muros')
    S(rect(tx-8, ty-8, tx+8, ty+8), 15, 16.5, '#6f6759', 'muros', 'muros')
# --- GUARITAS dos cantos (aprovadas 16/11/2026). Para expandir a cidade, basta mudar/adicionar itens nesta lista. ---
GUARITAS = [  # (x, y, nome, cor do estandarte)
    (0, YS_MURO_ZEUS, 'Guarita sudoeste', '#2f5fa8'), (XE, YS_MURO_LESTE, 'Guarita sudeste', '#2f5fa8'), (XE, YN_MURO_E, 'Guarita nordeste', '#2f5fa8'),
    (0, MTN_Y, 'Guarita noroeste (oeste)', '#2f5fa8'),
    (168, YN_MURO_W, 'Guarita noroeste (norte)', '#2f5fa8')]  # no encontro muro/serra, a oeste da fenda (não sobrepõe a entrada)
GSTONE, GDARK, GTOP = '#8a8171', '#6f6759', '#a39a88'
def guarita(cx, cy, cor, place='guarita'):
    R = lambda r: rect(cx-r, cy-r, cx+r, cy+r)
    S(R(19), 0, 5, GDARK, 'muros', place)                       # base em talude
    torre_com_passagem(box(cx-17, cy-17, cx+17, cy+17), 5, 30, GSTONE, place)   # corpo (com passagem do adarve, 16/12/2026)
    S(R(17.6), 14, 15.2, GTOP, 'muros', place)                  # cinta de pedra
    for side in range(4):                                       # seteiras (frestas escuras) nas 4 faces
        for h0 in (9, 20):
            for off in (-7, 0, 7):
                if side == 0: q = rect(cx+off-0.8, cy-17.4, cx+off+0.8, cy-17)
                elif side == 1: q = rect(cx+off-0.8, cy+17, cx+off+0.8, cy+17.4)
                elif side == 2: q = rect(cx-17.4, cy+off-0.8, cx-17, cy+off+0.8)
                else: q = rect(cx+17, cy+off-0.8, cx+17.4, cy+off+0.8)
                S(q, h0, h0+3.6, '#2b2620', 'muros', place)
    S(R(21), 30, 32.5, GTOP, 'muros', place)                    # plataforma em balanço (mata-cães)
    for i in range(9):                                          # ameias da plataforma
        t = -21 + i*5.25
        for q in (rect(cx+t, cy-21, cx+t+2.6, cy-19), rect(cx+t, cy+19, cx+t+2.6, cy+21), rect(cx-21, cy+t, cx-19, cy+t+2.6), rect(cx+19, cy+t, cx+21, cy+t+2.6)):
            S(q, 32.5, 36, GSTONE, 'muros', place)
    S(R(9), 32.5, 42, '#efe6d4', 'muros', place)                # torreão central
    S(R(10.4), 42, 43.2, MARBLE, 'muros', place)
    for i in range(6):                                          # telhado em pirâmide (terracota)
        S(R(10.6-i*1.8), 43.2+i*2.2, 45.4+i*2.2, ROOF if i % 2 == 0 else ROOF2, 'muros', place)
    S(circ(cx, cy, 0.5, 6), 56, 70, '#4b3420', 'muros', place)  # mastro + estandarte
    S(rect(cx+0.5, cy-0.25, cx+8, cy+0.25), 63, 69, cor, 'muros', place)
    S(rect(cx+0.5, cy-0.27, cx+8, cy+0.27), 66, 66.8, '#d9b343', 'muros', place)
    for (dx, dy) in ((-17, -17), (17, -17), (-17, 17), (17, 17)):   # tochas nos cantos da plataforma
        S(circ(cx+dx, cy+dy, 0.5, 6), 36, 39.5, '#a8743a', 'muros', place)
        S(circ(cx+dx, cy+dy, 1.1, 8), 39.5, 40.3, '#a8743a', 'muros', place)
        S(circ(cx+dx, cy+dy, 0.8, 7), 40.3, 42.0, '#ff8a2a', 'muros', place)
        S(circ(cx+dx, cy+dy, 0.4, 6), 42.0, 43.0, '#ffd34d', 'muros', place)
    for (dx, dy) in ((0, -17.5), (0, 17.5), (-17.5, 0), (17.5, 0)):  # estandartes pendurados nas faces
        if abs(dx) > 0: q = rect(cx+dx-0.3*(1 if dx > 0 else -1), cy-2.5, cx+dx+0.3*(1 if dx > 0 else -1), cy+2.5)
        else: q = rect(cx-2.5, cy+dy-0.3*(1 if dy > 0 else -1), cx+2.5, cy+dy+0.3*(1 if dy > 0 else -1))
        S(q, 17, 28, cor, 'muros', place)
        S(q, 26.5, 27.5, '#d9b343', 'muros', place)
for gx_, gy_, gnome, gcor in GUARITAS:
    place = 'guarita_desabada' if (gx_, gy_) == (0, MTN_Y) else 'guarita'
    guarita(gx_, gy_, gcor, place=place)

def portao_norte(x0, x1, y, place):
    """Torres e verga de um portão na muralha norte, atravessável a pé."""
    for gx in (x0, x1):
        S(rect(gx-9, y-9, gx+9, y+9), 0, 18, '#e9e2d2', 'muros', place)
        S(rect(gx-10, y-10, gx+10, y+10), 18, 20, MARBLE, 'muros', place)
        S(circ(gx, y, 4, 10), 20, 23, '#d9b343', 'muros', place)
    S(rect(x0, y-6, x1, y+6), 15, 18.5, '#e9e2d2', 'muros', place)
    S(rect(x0, y-6, x1, y+6), 18.5, 19.2, '#d9b343', 'muros', place)

# Portão do píer (caminho do Templo de Poseidon) e portão do porto/farol (eixo N–S)
portao_norte(PX0+8, PX1+6, YN_MURO, 'pier')
portao_norte(NX0-8, NX1+8, YN_MURO, 'portoes')
portao_norte(NX0-8, NX1+8, YS_MURO_LESTE, 'portoes')  # Portão sul na avenida, y=−210, livre (traçado Proposta, 2/12/2026)

def dentro_da_muralha(x, y, margem=6):
    """Interior da cidade (muralha norte recuada; muralha sul expandida, 23/11/2026;
    recinto de Zeus a oeste da avenida até y=−360, Proposta 2/12/2026)."""
    if not (margem < x < XE - margem):
        return False
    y_sul = YS_MURO_ZEUS if x < X_ZEUS_E else YS_MURO_LESTE
    if y <= y_sul + margem:
        return False
    if x < X_JOG:
        return y < YN_MURO - margem
    return y < YN_MURO_E - margem
# adarve: piso claro em cima de cada trecho, parapeito com ameias do lado de fora e mureta do lado de dentro
ADARVE_SEGS = []
for (ax, ay), (bx, by) in segs:
    L_ = math.hypot(bx-ax, by-ay)
    if L_ < 4: continue
    ux, uy = (bx-ax)/L_, (by-ay)/L_; nx, ny = -uy, ux
    mx, my = (ax+bx)/2, (ay+by)/2
    out = -1 if dentro_da_muralha(mx + nx*(WT/2+6), my + ny*(WT/2+6), 0) else 1   # lado de fora (+n ou −n)
    def faixa(o0, o1, a=ax, b=ay, c=bx, d=by):
        return Polygon([(a+nx*o0, b+ny*o0), (c+nx*o0, d+ny*o0), (c+nx*o1, d+ny*o1), (a+nx*o1, b+ny*o1)])
    h = WT/2
    po = (out*h - out*1.2, out*h)            # parapeito externo (1,2 m)
    pi_ = (-out*h, -out*h + out*0.45)        # mureta interna (0,45 m)
    piso = (-out*h + out*0.45, out*h - out*1.2)
    SG(faixa(min(piso), max(piso)), WH, WH + 0.14, ADARVE_COR, 'muros', 'adarve')
    SG(faixa(min(pi_), max(pi_)), WH, WH + 0.7, '#7d7466', 'muros', 'muros')
    SG(faixa(min(po), max(po)), WH, WH + 1.1, '#7d7466', 'muros', 'muros')
    n = int(L_/5)
    for i in range(0, n, 2):
        t0, t1 = i/n, (i+0.6)/n
        q = faixa(min(po), max(po), ax+(bx-ax)*t0, ay+(by-ay)*t0, ax+(bx-ax)*t1, ay+(by-ay)*t1)
        SG(q, WH + 1.1, WH + 2.0, '#7d7466', 'muros', 'muros')
    # linha do caminho no meio do adarve (para ficar visível de longe)
    oc = (min(piso) + max(piso)) / 2
    SG(faixa(oc - 0.35, oc + 0.35), WH + 0.14, WH + 0.2, ADARVE_BORDA, 'muros', 'adarve')
    ADARVE_SEGS.append(((ax, ay), (bx, by)))
# escadas de acesso ao adarve, do lado de dentro, junto dos portões e das guaritas (aprovadas em 18/12/2026)
ESCADAS_MURO = []
def escada_muro(xt, yt, dx, dy, nx, ny, nome):
    """Topo em (xt, yt) na face interna do muro; desce 20 m na direção (dx, dy); largura 3 m para (nx, ny)."""
    for i in range(10):
        a0, a1 = 2.0*i, 2.0*(i+1)
        p0 = (xt + dx*a0, yt + dy*a0); p1 = (xt + dx*a1, yt + dy*a1)
        q = [p0, p1, (p1[0]+nx*3, p1[1]+ny*3), (p0[0]+nx*3, p0[1]+ny*3)]
        S(q, 0, WH - i*1.0, '#cbbd98' if i % 2 == 0 else '#bfb08a', 'muros', 'escada_muro')
    S([(xt, yt), (xt+dx*20, yt+dy*20), (xt+dx*20+nx*0.4, yt+dy*20+ny*0.4), (xt+nx*0.4, yt+ny*0.4)], 0, 0.01, '#cbbd98', 'muros', 'escada_muro')
    ESCADAS_MURO.append((xt + nx*1.5 + dx*10, yt + ny*1.5 + dy*10, nome))
h = WT/2
escada_muro(XE-h, RY0-19, 0, -1, -1, 0, 'Portão leste (sul)')
escada_muro(XE-h, RY1+19, 0, 1, -1, 0, 'Portão leste (norte)')
escada_muro(NX1+17, YS_MURO_LESTE+h, 1, 0, 0, 1, 'Portão sul (leste)')
escada_muro(X_ZEUS_E-h, YS_MURO_LESTE-12, 0, -1, -1, 0, 'Portão sul (oeste, muro do Templo de Zeus)')
escada_muro(PX0-2, YN_MURO_W-h, -1, 0, 0, -1, 'Portão do píer (oeste)')
escada_muro(PX1+15, YN_MURO-h, 1, 0, 0, -1, 'Portão do píer (leste)')
escada_muro(NX0-17, YN_MURO-h, -1, 0, 0, -1, 'Portão do porto (oeste)')
escada_muro(NX1+17, YN_MURO-h, 1, 0, 0, -1, 'Portão do porto (leste)')
escada_muro(XE-h, YS_MURO_LESTE+19, 0, 1, -1, 0, 'Guarita sudeste')
escada_muro(XE-19, YN_MURO_E-h, -1, 0, 0, -1, 'Guarita nordeste')
escada_muro(h, YS_MURO_ZEUS+19, 0, 1, 1, 0, 'Guarita sudoeste')
print('adarve: trechos', len(ADARVE_SEGS), 'escadas de acesso', len(ESCADAS_MURO))
for i in range(18):
    side = i % 3
    t = random.uniform(30, 500)
    t = random.uniform(30, XE-30) if side == 0 else t
    if side == 0 and t < X_ZEUS_E:
        x, y = (t, YS_MURO_ZEUS+7)
    elif side == 0:
        x, y = (t, YS_MURO_LESTE+7)
    else:
        x, y = {1: (XE-7, min(t, 540)), 2: (7, min(t, 420))}[side]
    if NX0-10 < x < NX1+10 and y < YS_MURO_LESTE+20: continue
    if x > XE-15 and RY0-15 < y < RY1+15: continue
    S(circ(x, y, 2.4, 6), 0, 1.4, '#9a958c', 'muros', 'pedras')

# --- PÍER e TEMPLO DE POSEIDON no mar ---
PC = (PX0+PX1)/2
PY0, PY1 = 470, 668
GOLD, BRONZE, PAT = '#d9b343', '#a8743a', '#4f8a8b'
S(rect(PX0, PY0, PX1, PY1), 0, 2.2, '#e8e0cd', 'predios', 'pier')
S(rect(PX0+8, PY0, PX1-8, PY1), 2.2, 2.35, '#d8c9a8', 'predios', 'pier')
for y in range(PY0+4, PY1, 12):
    for x in (PX0+2, PX1-2): S(circ(x, y, 2.2, 8), 0, 1.0, '#b9b09d', 'predios', 'pier')
for x in (PX0, PX1-1.6):
    S(rect(x, PY0, x+1.6, PY1), 2.2, 3.4, MARBLE, 'predios', 'pier')
k = 0
for y in range(PY0+18, PY1-6, 22):
    for x in (PX0+5, PX1-5):
        if k % 2 == 0:
            S(rect(x-2.4, y-2.4, x+2.4, y+2.4), 2.2, 4.2, '#cfc6b4', 'predios', 'pier')
            for j in range(5): S(rect(x-1.6+j*0.25, y-1.6+j*0.25, x+1.6-j*0.25, y+1.6-j*0.25), 4.2+j*2.4, 6.6+j*2.4, '#f1ebdc', 'predios', 'pier')
            S(rect(x-0.5, y-0.5, x+0.5, y+0.5), 16.2, 18, GOLD, 'predios', 'pier')
        else:
            S(rect(x-2.6, y-2.6, x+2.6, y+2.6), 2.2, 5.2, '#cfc6b4', 'predios', 'pier')
            S(circ(x, y, 1.5, 8), 5.2, 10.5, MARBLE, 'predios', 'pier')
            S(circ(x, y, 1.9, 8), 9.0, 10.8, MARBLE, 'predios', 'pier')
            S(circ(x, y, 0.9, 8), 10.8, 12.0, MARBLE, 'predios', 'pier')
        yb = y+11
        if yb < PY1-4:
            S(circ(x, yb, 0.6, 6), 2.2, 5.5, BRONZE, 'predios', 'pier')
            S(circ(x, yb, 1.4, 8), 5.5, 6.3, BRONZE, 'predios', 'pier')
            S(circ(x, yb, 1.0, 7), 6.3, 7.6, '#ff8a2a', 'predios', 'pier')
            S(circ(x, yb, 0.5, 6), 7.6, 8.6, '#ffd34d', 'predios', 'pier')
    k += 1
PLC = (PC, 760)
F(circ(PLC[0], PLC[1], 128, 16, math.pi/16), 'espuma2', 'pier')
F(circ(PLC[0], PLC[1], 118, 16, math.pi/16), 'espuma', 'pier')
for i, (r, h, c) in enumerate([(110, 1.0, '#b9b09d'), (106, 1.8, '#d8cfbd'), (102, 2.6, '#e8e0cd')]):
    S(circ(PLC[0], PLC[1], r, 16, math.pi/16), [0, 1.0, 1.8][i], h, c, 'predios', 'pier')
S(circ(PLC[0], PLC[1], 101, 16, math.pi/16), 2.6, 3.6, MARBLE, 'predios', 'pier', holes=[circ(PLC[0], PLC[1], 99.4, 16, math.pi/16)])
for a_ in range(8):
    ang = math.pi/8 + a_*math.pi/4
    x, y = PLC[0]+92*math.cos(ang), PLC[1]+92*math.sin(ang)
    if abs(x-PC) < 30 and y < PLC[1]: continue
    S(circ(x, y, 2.2, 8), 2.6, 4.0, '#cfc6b4', 'predios', 'pier')
    S(circ(x, y, 1.0, 8), 4.0, 9.0, BRONZE, 'predios', 'pier')
    S(circ(x, y, 2.6, 10), 9.0, 10.4, BRONZE, 'predios', 'pier')
    S(circ(x, y, 1.9, 8), 10.4, 12.4, '#ff8a2a', 'predios', 'pier')
    S(circ(x, y, 1.0, 6), 12.4, 14.0, '#ffd34d', 'predios', 'pier')
T0, T1, U0, U1 = PC-62, PC+62, 700, 832
for i in range(3):
    S(rect(T0-9+i*3, U0-9+i*3, T1+9-i*3, U1+9-i*3), 2.6+i*1.2, 3.8+i*1.2, ['#ddd5c3', '#e8e0cd', '#f1ebdc'][i], 'predios', 'templo')
TB = 6.2
for j in range(8):
    S(rect(PC-34, U0-9-(8-j)*2.6, PC+34, U0-9), 2.6, 2.6+(j+1)*0.45, '#f1ebdc', 'predios', 'templo')
for sx in (PC-38, PC+38):
    S(rect(sx-2.5, U0-26, sx+2.5, U0-21), 2.6, 4.6, '#cfc6b4', 'predios', 'templo')
    S(circ(sx, U0-23.5, 1.0, 8), 4.6, 10, GOLD, 'predios', 'templo')
    S(circ(sx, U0-23.5, 2.8, 10), 10, 11.4, GOLD, 'predios', 'templo')
    S(circ(sx, U0-23.5, 2.0, 8), 11.4, 13.6, '#ff8a2a', 'predios', 'templo')
    S(circ(sx, U0-23.5, 1.0, 6), 13.6, 15.4, '#ffd34d', 'predios', 'templo')
CH = 30
columns_rect(T0, U0, T1, U1, 8.2, 2.1, TB, TB+CH, 'templo')
columns_rect(T0+8, U0+8, T1-8, U0+8, 8.2, 1.9, TB, TB+CH, 'templo', sides='s')
S(rect(T0-3, U0-3, T1+3, U1+3), TB+CH, TB+CH+1.0, GOLD, 'predios', 'templo', holes=[rect(T0+3, U0+3, T1-3, U1-3)])
CX0, CX1, CY0, CY1 = T0+18, T1-18, U0+22, U1-16
S(rect(CX0, CY0, CX1, CY1), TB, TB+CH, '#f6f1e6', 'predios', 'templo', holes=[rect(CX0+4, CY0+4, CX1-4, CY1-4)])
S(rect(PC-9, CY0-0.5, PC+9, CY0+4.5), TB, TB+18, '#7a5a2e', 'predios', 'templo')
F(rect(CX0+4, CY0+4, CX1-4, CY1-4), 'patio', 'templo')
F(rect(PC-14, U0+40, PC+14, U1-40), 'agua', 'templo')
E0 = TB+CH+1.0
OPEN = rect(CX0+10, CY0+10, CX1-10, CY1-10)
S(rect(T0-3, U0-3, T1+3, U1+3), E0, E0+4.5, MARBLE, 'predios', 'templo', holes=[OPEN])
S(rect(T0-3.4, U0-3.4, T1+3.4, U1+3.4), E0+4.5, E0+5.3, GOLD, 'predios', 'templo', holes=[OPEN])
for i in range(5):
    a_ = 1+i*4.2
    S(rect(T0-3+a_, U0-3, T1+3-a_, U1+3), E0+5.3+i*2.4, E0+7.7+i*2.4, ROOF if i % 2 == 0 else ROOF2, 'predios', 'templo',
      holes=[OPEN] if T0-3+a_ < CX0+8 else None)
for (ya, yb) in ((U0-3.5, U0+3), (U1-3, U1+3.5)):
    for i in range(7):
        a_ = i*8.6
        S(rect(T0-3+a_, ya, T1+3-a_, yb), E0+5.3+i*2.0, E0+7.3+i*2.0, MARBLE if i < 6 else GOLD, 'predios', 'templo')
    for ax in (T0-1, T1+1):
        S(rect(ax-2, ya, ax+2, yb), E0+5.3, E0+9, GOLD, 'predios', 'templo')
    S(rect(PC-2.5, ya, PC+2.5, yb), E0+19.3, E0+23, GOLD, 'predios', 'templo')
sx, sy = PC, (CY0+CY1)/2 + 6
S(rect(sx-11, sy-11, sx+11, sy+11), TB, TB+6, '#ece4d2', 'predios', 'Poseidon')
S(rect(sx-11.6, sy-11.6, sx+11.6, sy+11.6), TB+6, TB+7, GOLD, 'predios', 'Poseidon')
S(rect(sx-9, sy-9, sx+9, sy+9), TB+7, TB+12, '#ece4d2', 'predios', 'Poseidon')
Z = TB+12
S(circ(sx, sy, 7.5, 12), Z, Z+16, PAT, 'predios', 'Poseidon')
S(circ(sx, sy, 6.5, 12), Z+16, Z+30, '#4a8384', 'predios', 'Poseidon')
S(circ(sx, sy, 8.6, 12), Z+28, Z+33, '#4a8384', 'predios', 'Poseidon')
S(circ(sx-8.4, sy, 2.4, 8), Z+18, Z+31, '#4a8384', 'predios', 'Poseidon')
S(circ(sx+9.0, sy, 2.4, 8), Z+30, Z+40, '#4a8384', 'predios', 'Poseidon')
S(circ(sx, sy, 3.0, 10), Z+33, Z+35, '#4a8384', 'predios', 'Poseidon')
S(circ(sx, sy, 4.4, 12), Z+35, Z+42, '#55908f', 'predios', 'Poseidon')
S(circ(sx, sy-0.8, 4.8, 12), Z+37, Z+40.5, '#3f7576', 'predios', 'Poseidon')
for i in range(5):
    a_ = 2*math.pi*i/5
    S(circ(sx+3.6*math.cos(a_), sy+3.6*math.sin(a_), 0.9, 6), Z+42, Z+44.5, GOLD, 'predios', 'Poseidon')
tx_ = sx+10.5
S(circ(tx_, sy, 1.2, 8), Z-6, Z+62, GOLD, 'predios', 'Poseidon')
S(rect(tx_-0.9, sy-6.5, tx_+0.9, sy+6.5), Z+60, Z+62, GOLD, 'predios', 'Poseidon')
for dy in (-5.6, 0, 5.6):
    S(circ(tx_, sy+dy, 0.95, 6), Z+62, Z+72 if dy == 0 else Z+70, GOLD, 'predios', 'Poseidon')
    S(circ(tx_, sy+dy, 1.5, 4), Z+70 if dy == 0 else Z+68, Z+71 if dy == 0 else Z+69, '#f3d36b', 'predios', 'Poseidon')

# --- mercado (prédio com tendas) ---
mx0, my0, mx1, my1 = 215, 122, 500, 224
S(rect(mx0, my0, mx1, my1), 0, 0.6, '#e2d6bc', 'predios', 'mercado')
F(rect(mx0, my0, mx1, my1), 'patio', 'mercado')
S(rect(mx0, my0, mx1, my1), 0.6, 9, WALL, 'predios', 'mercado', holes=[rect(mx0+5, my0+5, mx1-5, my1-5)])
S(rect(mx0-1, my0-1, mx1+1, my1+1), 9, 10.4, ROOF, 'predios', 'mercado', holes=[rect(mx0+9, my0+9, mx1-9, my1-9)])
S(rect(mx0+1, my0+1, mx1-1, my1-1), 10.4, 11.4, ROOF2, 'predios', 'mercado', holes=[rect(mx0+7, my0+7, mx1-7, my1-7)])
columns_rect(mx0+6, my1+3, mx1-6, my1+3, 8, 1.2, 0.6, 9, 'mercado', sides='s')
S(rect(mx0, my1, mx1, my1+5), 9, 10.4, ROOF, 'predios', 'mercado')
stalls = [('Émporos', 228, '#b8452f'), ('Chalkeús', 323, '#7a4a2b'), ('Allaxos', 418, '#d07a2a')]
for nm, sx0, col in stalls:
    S(rect(sx0, 196, sx0+62, 219), 0.6, 7, '#efe1c4', 'predios', nm)
    for i in range(3): S(rect(sx0-1+i*2, 194+i*3, sx0+63-i*2, 221-i*1), 7+i*0.9, 7.9+i*0.9, col if i % 2 == 0 else '#f6efe0', 'predios', nm)
tent_cols = ['#c75b39', '#e0a846', '#3f7f8f', '#a8463b', '#f1ece0', '#6b8f4e']
for row, ty in enumerate((130, 160)):
    for i in range(8):
        x = 228+i*32
        c = tent_cols[(i+row*2) % len(tent_cols)]
        S(rect(x, ty, x+22, ty+18), 0.6, 3.2, '#e9dcc0', 'predios', 'mercado')
        for kk in range(3): S(rect(x+kk*3, ty+kk*3, x+22-kk*3, ty+18-kk*3), 3.2+kk*1.1, 4.3+kk*1.1, c, 'predios', 'mercado')
S(circ(300, 188, 2.2, 8), 0.6, 2.2, '#8a5a32', 'predios', 'Atos')
# Bíblos: tenda no mercado, perto do Kápelos, na avenida principal (aprovado 21/11/2026); saiu da tenda de trás (sul)
S(rect(294, 196, 318, 219), 0.6, 3.6, '#e9dcc0', 'predios', 'Bíblos')
for kk in range(4):
    S(rect(294+kk*3, 196+kk*2.5, 318-kk*3, 219-kk*2.5), 3.6+kk*1.2, 4.8+kk*1.2, '#5a3f7a' if kk % 2 == 0 else '#e6d38a', 'predios', 'Bíblos')
# Kápelos e Ákis: lateral direita (leste) do mercado, perto do Allaxos, fora da pista principal
# (aprovado 23/11/2026; substitui o local na avenida, y 236..284). Não entram em NX0..NX1 (510..562)
# nem na pista RY0..RY1 (236..284). Não sobrepõem Allaxos (418..480, 196..219) nem as tendas do sul (até x=474).
# Atos permanece no corredor (300, 188), fora da pista.
S(rect(477, 176, 494, 194), 0.6, 3.2, '#e9dcc0', 'predios', 'Kápelos')
for kk in range(3):
    S(rect(477+kk*2.2, 176+kk*2.2, 494-kk*2.2, 194-kk*2.2), 3.2+kk*1.1, 4.3+kk*1.1, '#3d6b4f' if kk % 2 == 0 else '#e8d9a8', 'predios', 'Kápelos')
# Ákis (vendedor de flechas; não é a vocação Paladino): ao lado do Kápelos, mesma lateral, sem sobrepor.
S(rect(477, 154, 494, 172), 0.6, 3.2, '#e9dcc0', 'predios', 'Ákis')
for kk in range(3):
    S(rect(477+kk*2.2, 154+kk*2.2, 494-kk*2.2, 172-kk*2.2), 3.2+kk*1.1, 4.3+kk*1.1, '#7a3f2b' if kk % 2 == 0 else '#e8d9a8', 'predios', 'Ákis')

# --- biblioteca ---
bx0, by0, bx1, by1 = 284, 306, 488, 438
S(rect(bx0-8, by0-14, bx1+8, by1+8), 0, 2, '#e7dfcc', 'predios', 'biblioteca')
for i in range(2): S(rect(350, by0-14-i*2.5-2.5, 422, by0-14-i*2.5), 0, 1.5-i*0.6, '#e7dfcc', 'predios', 'biblioteca')
S(rect(bx0+8, by0+8, bx1-8, by1-8), 2, 16, WALL, 'predios', 'biblioteca')
columns_rect(bx0, by0, bx1, by1, 10, 1.6, 2, 16, 'biblioteca')
S(rect(bx0-2, by0-2, bx1+2, by1+2), 16, 18, MARBLE, 'predios', 'biblioteca')
S(rect(bx0+22, by0+20, bx1-22, by1-20), 18, 30, WALL, 'predios', 'biblioteca')
columns_rect(bx0+16, by0+14, bx1-16, by1-14, 10, 1.3, 18, 30, 'biblioteca')
S(rect(bx0+14, by0+12, bx1-14, by1-12), 30, 31.6, MARBLE, 'predios', 'biblioteca')
gable(bx0+14, by0+12, bx1-14, by1-12, 31.6, 'biblioteca', steps=6, rise=14)
S(rect(bx0-2, by0-2, bx1+2, by0+12), 18, 19, ROOF, 'predios', 'biblioteca')
S(rect(bx0-2, by1-12, bx1+2, by1+2), 18, 19, ROOF, 'predios', 'biblioteca')
S(rect(bx0-2, by0-2, bx0+14, by1+2), 18, 19, ROOF, 'predios', 'biblioteca')
S(rect(bx1-14, by0-2, bx1+2, by1+2), 18, 19, ROOF, 'predios', 'biblioteca')

# --- Torre de Hermes (23/11/2026): ocupa todo o quarteirão atrás dos comerciantes ---
# Lote aprovado: (213, 8, 500, 108), ao sul do mercado. 5 andares funcionais (missão aprovada).
# Forma e altura detalhadas: o Vinicyus ainda vai bolar; o volume abaixo é só ilustrativo (precisa ser bem alta).
# Folga: entrada do subsolo em (206, 60) a oeste; trilha e entrada (300, 115) a norte.
TX0, TY0, TX1, TY1 = 218.0, 12.0, 496.0, 104.0
hx, hy = (TX0 + TX1) / 2.0, (TY0 + TY1) / 2.0
S(rect(TX0-2, TY0-2, TX1+2, TY1+2), 0, 1.2, '#e7dfcc', 'predios', 'torre')
# pódio (andares 1 e 2) preenche o quarteirão; a torre central sobe os andares 3 a 5
TH = [(0.0, 1.2, 16.0), (3.0, 16.0, 30.0)]  # inset, z0, z1 do pódio
for inset, z0, z1 in TH:
    x0, y0, x1, y1 = TX0+inset, TY0+inset, TX1-inset, TY1-inset
    S(rect(x0, y0, x1, y1), z0, z1, WALL if inset < 1 else '#efe6d4', 'predios', 'torre')
    S(rect(x0-1.2, y0-1.2, x1+1.2, y1+1.2), z1, z1+1.6, MARBLE, 'predios', 'torre')
# vãos / janelas ilustrativas no pódio (fachadas norte e sul)
for z in (4.0, 19.0):
    for x in range(int(TX0+16), int(TX1-16), 22):
        S(rect(x, TY1-3.2, x+8, TY1-0.4), z, z+6.5, '#1c1a16', 'predios', 'torre')
        S(rect(x, TY0+0.4, x+8, TY0+3.2), z, z+6.5, '#1c1a16', 'predios', 'torre')
# porta norte (andar 1), de frente para o mercado
PXA, PXB = hx-6.0, hx+6.0
S(rect(PXA, TY1-4.0, PXB, TY1+0.2), 1.2, 8.5, '#1c1a16', 'predios', 'torre')
# escada / caminho até a trilha do mercado (y 112..118), sem encostar na entrada (300, 115)
for i in range(5):
    S(rect(PXA-1+i*0.3, 104+i*1.6, PXB+1-i*0.3, 104+i*1.6+2.0), 0, 0.28*(5-i), '#e7dfcc', 'predios', 'torre')
F(rect(hx-5.0, 104, hx+5.0, 118), 'trilha', 'torre')
# colunata da fachada norte
columns_rect(TX0+16, TY1+2.5, TX1-16, TY1+2.5, 14, 1.3, 1.2, 16.0, 'torre', sides='n')
# torre central (andares 3, 4 e 5) — bem alta, forma ilustrativa
TW, TD = 88.0, 58.0
TZ = [(0.0, 31.6, 50.0), (8.0, 50.0, 68.0), (16.0, 68.0, 86.0)]
for inset, z0, z1 in TZ:
    x0, y0 = hx-(TW/2-inset), hy-(TD/2-inset)
    x1, y1 = hx+(TW/2-inset), hy+(TD/2-inset)
    S(rect(x0, y0, x1, y1), z0, z1, WALL if inset < 1 else '#efe6d4', 'predios', 'torre')
    S(rect(x0-1.1, y0-1.1, x1+1.1, y1+1.1), z1, z1+1.5, MARBLE, 'predios', 'torre')
    for x in (x0+8, (x0+x1)/2-4, x1-16):
        S(rect(x, y1-2.8, x+8, y1-0.3), z0+3.0, z0+10.0, '#1c1a16', 'predios', 'torre')
# coroa / cúpula ilustrativa no 5º andar (recompensa)
S(circ(hx, hy, 14, 14), 87.5, 93.0, '#f6efe0', 'predios', 'torre')
for i in range(4):
    S(circ(hx, hy, 12-i*2.4, 12), 93.0+i*2.6, 95.6+i*2.6, '#d9b343', 'predios', 'torre')

# --- porto, barco, farol ---
for px in (418, 446, 474):
    S(rect(px, 462, px+12, 600), 0, 1.4, '#8a6240', 'predios', 'porto')
    for kk in range(14): S(circ(px+1, 462+kk*10, 0.8, 6), 0, 3, '#5d4128', 'predios', 'porto')
house(410, 466, 492, 500, 9, 'porto', wall='#d9c7a6', roof='#a0583a')
ang = math.radians(-8); bxc, byc = 560, 598
def rot(pts):
    return [(bxc+(x-bxc)*math.cos(ang)-(y-byc)*math.sin(ang), byc+(x-bxc)*math.sin(ang)+(y-byc)*math.cos(ang)) for x, y in pts]
S(rot([(522, 592), (588, 590), (602, 598), (588, 606), (522, 604), (518, 598)]), 0, 4.5, '#6b4a2e', 'predios', 'barco')
S(rot([(526, 593.5), (586, 592), (598, 598), (586, 604.5), (526, 602.5)]), 4.5, 5.2, '#8d6b45', 'predios', 'barco')
S(rot(rect(540, 594, 575, 602)), 5.2, 10, '#7a5838', 'predios', 'barco')
S(rot(rect(538, 593, 577, 603)), 10, 10.8, '#5b3f26', 'predios', 'barco')
S(rot(circ(560, 598, 0.9, 6)), 10.8, 24, '#4b3420', 'predios', 'barco')
S(rot(rect(556, 597, 572, 598.6)), 18, 20.5, '#cfc3a8', 'predios', 'barco')
S(rot(circ(589, 598, 2.4, 8)), 5.2, 6.4, '#e8d9b0', 'predios', 'barco')
# Farol: faixa de terra no canto leste da praia, avançando para o mar, com o farol
# no alto de uma colina na ponta (aprovado 23/11/2026). Fora dos muros; acesso a pé
# pela praia, por uma trilha que sobe a colina. 4 andares e os monstros não mudam.
# Traçado da faixa e da colina: ilustrativo.
FAROL_X, FAROL_Y = 1188.0, 695.0
H_COLINA = 18.0  # topo da colina, sob a base do farol
# contorno da faixa (da praia, y~530, até a ponta no mar)
FAIXA = [
    (1075, 528), (1140, 532), (1225, 538), (1240, 560),
    (1248, 610), (1240, 660), (1220, 710), (1195, 735),
    (1168, 738), (1148, 715), (1135, 660), (1120, 600),
    (1100, 555), (1075, 528),
]
F(FAIXA, 'areia', 'farol')
S(FAIXA, 0, 0.45, '#e6d3a3', 'predios', 'farol')
F(circ(1160, 620, 90, 16), 'espuma2', 'farol')
# colina: terraços que sobem até a ponta (ilustrativo)
for inset, z1, col in (
    (8,  4.0,  '#cbb889'),
    (18, 8.0,  '#c4a874'),
    (28, 12.0, '#b89560'),
    (38, 15.5, '#a98452'),
    (48, 18.0, '#9a7546'),
):
    xs = [p_[0] for p_ in FAIXA[:-1]]
    ys = [p_[1] for p_ in FAIXA[:-1]]
    cx = sum(xs)/len(xs) + 8
    cy = sum(ys)/len(ys) + 28  # o alto fica mais na ponta (norte)
    # encolhe em direção ao farol
    poly = []
    for x, y in FAIXA[:-1]:
        k = inset / 60.0
        poly.append((x + (FAROL_X - x)*k, y + (FAROL_Y - y)*k))
    poly.append(poly[0])
    S(poly, 0, z1, col, 'predios', 'farol')
# rochas na encosta da colina
for ox, oy, r, z0, z1, c in (
    (-18, -22, 5.5, 8, 14, '#8a8478'),
    (16, -14, 4.8, 10, 16, '#7d786e'),
    (-10, 12, 4.2, 12, 17, '#9a958c'),
    (12, 18, 3.6, 13, 17.2, '#6f6a62'),
    (-22, 4, 3.8, 9, 13.5, '#8f8a80'),
):
    S(circ(FAROL_X+ox, FAROL_Y+oy, r, 8), z0, z1, c, 'predios', 'farol')
# trilha pela praia subindo a colina (acesso a pé)
TRILHA_FAROL = [
    (1095, 530), (1110, 548), (1124, 575), (1136, 610),
    (1148, 640), (1162, 665), (1174, 682), (1184, 692),
]
for i in range(len(TRILHA_FAROL)-1):
    (ax, ay), (bx, by) = TRILHA_FAROL[i], TRILHA_FAROL[i+1]
    # altura da trilha acompanha a colina (0 na praia, H_COLINA no farol)
    t0 = i / (len(TRILHA_FAROL)-1)
    t1 = (i+1) / (len(TRILHA_FAROL)-1)
    z0, z1 = 0.2 + t0 * H_COLINA, 0.2 + t1 * H_COLINA
    # faixa de chão
    dx, dy = bx-ax, by-ay
    L_ = max(1.0, math.hypot(dx, dy))
    ux, uy = -dy/L_*2.2, dx/L_*2.2
    quad = [(ax+ux, ay+uy), (bx+ux, by+uy), (bx-ux, by-uy), (ax-ux, ay-uy), (ax+ux, ay+uy)]
    S(quad, min(z0, z1), max(z0, z1)+0.35, '#d9c39a', 'predios', 'farol')
fx, fy = FAROL_X, FAROL_Y
hz = H_COLINA
S(circ(fx, fy, 15, 12), hz, hz+2, '#9a9284', 'predios', 'farol')
for i in range(4):
    r = 11-i*1.6; b = hz+2+i*10
    S(circ(fx, fy, r, 12), b, b+9, '#f7f3ea' if i % 2 == 0 else '#c9553a', 'predios', 'farol')
    S(circ(fx, fy, r+1.3, 12), b+9, b+10, '#8f8676', 'predios', 'farol')
S(circ(fx, fy, 4.6, 12), hz+42, hz+47, '#ffd34d', 'predios', 'farol')
S(circ(fx, fy, 5.4, 12), hz+47, hz+49, '#8f8676', 'predios', 'farol')
S(circ(fx, fy, 3.0, 12), hz+49, hz+52, '#8f8676', 'predios', 'farol')
# Barreiro: beira do mar, junto ao farol (aprovado 21/11/2026); acompanhando o farol
# para a faixa de terra no canto leste (aprovado 23/11/2026).
brx, bry = 1228.0, 708.0
S(rect(brx-16, bry-10, brx+16, bry+10), 0, 0.4, '#c4a074', 'predios', 'barreiro')
F(rect(brx-16, bry-10, brx+16, bry+10), 'areia', 'barreiro')
for ox, oy, w, h in ((-10, -4, 8, 5), (-2, 1, 9, 6), (6, -5, 7, 5), (0, -8, 6, 4)):
    S(rect(brx+ox, bry+oy, brx+ox+w, bry+oy+h), 0, 0.7, '#a67c52', 'predios', 'barreiro')
    S(rect(brx+ox+1, bry+oy+1, brx+ox+w-1, bry+oy+h-1), 0.7, 1.1, '#8b5a2b', 'predios', 'barreiro')

# Blocos de pedra na entrada da montanha (aprovado 21/11/2026); Mineração 15
bpx, bpy = 186, 478
for ox, oy, w, h, z0, z1, c in (
    (-8, -5, 7, 6, 0, 2.4, '#8a8478'),
    (-1, -7, 8, 7, 0, 3.1, '#9a958c'),
    (1, -4, 6, 5, 0, 2.2, '#7d786e'),
    (-5, 2, 6, 5, 0, 1.8, '#8f8a80'),
    (0, 1, 6, 6, 0, 2.6, '#6f6a62'),
    (2, 3, 5, 4, 0, 1.6, '#a09b92'),
):
    S(rect(bpx+ox, bpy+oy, bpx+ox+w, bpy+oy+h), z0, z1, c, 'montanha', 'blocos_pedra')

# Lithos e Superlithos também na boca da montanha (aprovado 21/11/2026).
# Formas ilustrativas; quantidade e tamanho dos grupos pendentes.
# Lithos (pequeno, HP 20)
S(circ(176, 470, 1.6, 8), 0, 1.2, '#8a8478', 'montanha', 'bichos_pedra_montanha')
S(circ(176, 470, 1.3, 8), 1.2, 2.3, '#9a958c', 'montanha', 'bichos_pedra_montanha')
S(circ(176, 470.2, 0.8, 8), 2.3, 2.9, '#7d786e', 'montanha', 'bichos_pedra_montanha')
# Superlithos (grande, HP 45) — na boca, não no caminho de aproximação (sem monstros até a entrada)
S(circ(180, 484, 3.2, 8), 0, 2.4, '#6f6a62', 'montanha', 'bichos_pedra_montanha')
S(circ(180, 484, 2.6, 8), 2.4, 4.4, '#8a8478', 'montanha', 'bichos_pedra_montanha')
S(circ(180.2, 484.3, 1.5, 8), 4.4, 5.6, '#9a958c', 'montanha', 'bichos_pedra_montanha')

# --- subsolo: 6 entradas na superfície (PROPOSTA) ---
SUB = [(206, 60), (100, 338), (571, 120), (571, 330), (300, 115), (375, 464)]
for i, (x, y) in enumerate(SUB):
    S(circ(x, y, 4.5, 10), 0, 1.0, '#6c665c', 'subsolo', 'subsolo', holes=[circ(x, y, 3.0, 10)])
    S(rect(x-3.5, y+2.5, x+3.5, y+4.5), 1, 4.5, '#6c665c', 'subsolo', 'subsolo')
    F(circ(x, y, 3.0, 10), 'buraco', 'subsolo')
    for k in (-1.8, -0.6, 0.6, 1.8):   # grade do bueiro (esgoto)
        S(rect(x+k-0.2, y-2.9, x+k+0.2, y+2.9), 0.9, 1.1, '#3b3b3b', 'subsolo', 'subsolo')
# popups do adarve e das escadas de acesso (16/12/2026)
_AD = 'Adarve — caminho em cima das muralhas'
places['adarve'] = dict(L(_AD)) if _AD in loc else {'nome': _AD, 'status': 'Parcial / com ressalva', 'onde': '', 'oque': '', 'notas': ''}
places['adarve']['mapa'] = ('Piso claro com linha no meio em cima de todos os trechos da muralha (10 m de altura), parapeito com ameias do lado de fora, '
                            'mureta do lado de dentro e passagem pelas torres e guaritas. Desenho aprovado em 18/12/2026 (“pode voce montar ai”): ~5 m de largura útil, 11 escadas de acesso do lado de dentro, terminando nas torres antes dos vãos dos portões; o muro de pedra da encosta da montanha (fenda) fica de fora.')
places['escada_muro'] = {'nome': 'Escada de acesso ao adarve (muralha)', 'status': 'Aprovado', 'onde': 'Do lado de dentro da muralha: ' + '; '.join(n for _x, _y, n in ESCADAS_MURO) + '.',
                         'oque': 'Escada de 10 degraus (20 m) colada na face de dentro do muro, do chão até o adarve. Pedido do Vinicyus em 16/12/2026: “Essas muralhas todas, deve permitir que os jogadores andem por cima deles.”',
                         'notas': 'Posição e quantidade das escadas (11): aprovadas em 18/12/2026.', 'mapa': 'Aprovado em 18/12/2026.'}
