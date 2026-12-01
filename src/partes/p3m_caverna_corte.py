# Corte da caverna na boca da montanha (traçado PROPOSTA).
# Definido aqui para o p4 subtrair o relevo antes de desenhar o interior em p4c.
from shapely.geometry import Polygon, LineString, box, Point
from shapely.ops import unary_union
from shapely.prepared import prep

def _cbuf(pts, w):
    return LineString(pts).buffer(w / 2.0, cap_style=2, join_style=2)

# Boca nos blocos de pedra (186, 478), abrindo para leste (cidade).
# Corredor curto a oeste até a bifurcação; um ramo sobe (NO);
# o outro é a descida LONGA: pequeno salão do Lithobras no MEIO;
# no FUNDO, a Grande Entrada Esculpida (nome provisório) e o espaço interno grande.
CAV_ENTRADA = [(188, 478), (168, 478)]
CAV_FORK = Polygon([(168, 468), (168, 488), (150, 488), (150, 468)])
CAV_SOBE = [(158, 484), (145, 500), (128, 516)]
# Trecho da descida até o pequeno salão (leste do salão)
CAV_DESCE = [(158, 472), (140, 462), (115, 456), (96, 456)]
CAV_SALAO = (76, 449, 96, 463)  # 20 × 14 m — tamanho ilustrativo / proposta; no MEIO da descida
CAV_SALAO_CX = (CAV_SALAO[0] + CAV_SALAO[2]) / 2.0
CAV_SALAO_CY = (CAV_SALAO[1] + CAV_SALAO[3]) / 2.0
# Continuação longa da descida, do oeste do salão até o fundo (já no meio da montanha)
CAV_DESCE_FUNDO = [(72, 456), (40, 452), (10, 450), (-20, 455), (-50, 465), (-80, 475), (-108, 480)]
# Fachada da entrada esculpida, voltada para leste (quem desce chega de leste)
CAV_PORTAL_X = -122
CAV_PORTAL_Y = 480
# Espaço interno grande a oeste da fachada — tamanho ilustrativo / proposta (~64 × 48 m)
CAV_CAMARA = (-186, 456, -122, 504)
CAV_CAMARA_CX = (CAV_CAMARA[0] + CAV_CAMARA[2]) / 2.0
CAV_CAMARA_CY = (CAV_CAMARA[1] + CAV_CAMARA[3]) / 2.0
# Adro um pouco mais largo logo antes da fachada
CAV_ADRO = (-122, 468, -108, 492)
# Corredores de escavação saindo do salão do Lithobras (quantidade/direção/tamanho: Proposta).
# Não inventar para onde levam. Não atravessam a descida longa a oeste do salão.
CAV_CORR_N = [(86, 463), (92, 486), (86, 510)]
CAV_CORR_S = [(86, 449), (80, 436), (62, 430)]
CAV_CORR_NW = [(76, 461), (55, 478), (36, 500), (22, 512)]  # corredor mais profundo (proposta); no fim: monólito + porta inquebrável
CAV_CORREDORES = (CAV_CORR_N, CAV_CORR_S, CAV_CORR_NW)
# Fim do corredor mais profundo (proposta): monólito e porta inquebrável de metal
CAV_FIM_QUEST = (8, 502, 28, 524)
CAV_PORTA_X, CAV_PORTA_Y = 10.2, 513
CAV_MONOLITO_X, CAV_MONOLITO_Y = 20.5, 512
# Trilhos da boca até o salão (aprovado; traçado Proposta)
CAV_TRILHO = [(188, 478), (168, 478), (158, 472), (140, 462), (115, 456), (90, 456)]

CAVE_CUT = unary_union([
    _cbuf(CAV_ENTRADA, 16),
    CAV_FORK.buffer(3),
    _cbuf(CAV_SOBE, 12),
    _cbuf(CAV_DESCE, 12),
    box(CAV_SALAO[0] - 3, CAV_SALAO[1] - 3, CAV_SALAO[2] + 3, CAV_SALAO[3] + 3),
    _cbuf(CAV_DESCE_FUNDO, 14),
    box(CAV_ADRO[0] - 2, CAV_ADRO[1] - 2, CAV_ADRO[2] + 2, CAV_ADRO[3] + 2),
    box(CAV_CAMARA[0] - 4, CAV_CAMARA[1] - 4, CAV_CAMARA[2] + 4, CAV_CAMARA[3] + 4),
    _cbuf(CAV_CORR_N, 10),
    _cbuf(CAV_CORR_S, 10),
    _cbuf(CAV_CORR_NW, 10),
    box(CAV_FIM_QUEST[0] - 3, CAV_FIM_QUEST[1] - 3, CAV_FIM_QUEST[2] + 3, CAV_FIM_QUEST[3] + 3),
])


# --- Subida da montanha (conteúdo aprovado 23/11/2026; traçado e quantidades: PROPOSTA) ---
# Sai da bifurcação; o outro lado é a descida longa. Trilha de superfície (NÃO entra no CAVE_CUT),
# até um local verde no alto. Pelo menos 6 vertentes: uma deixa de ser sem saída e leva ao mar
# (contorna a montanha pela beirada alta, lado do mar). No fim há uma entrada de caverna mediana
# à beira-mar; o interior está em aberto. Traçado: PROPOSTA.
SUBIDA_TRILHA = [
    (158, 484), (145, 500), (128, 516),
    (100, 528), (72, 536), (42, 542), (12, 544),
    (-20, 542), (-55, 540), (-95, 538), (-135, 536),
    (-175, 532), (-205, 522), (-225, 500), (-238, 460),
    (-248, 415), (-254, 375), (-258, 342),
]
# Vertentes que continuam sem saída (Arachnos perto das árvores). A antiga 4ª (saída em -175,532)
# passou a ser o caminho ao mar (SUBIDA_CAMINHO_MAR).
SUBIDA_VERTENTES = [
    [(72, 536), (88, 554), (98, 568)],
    [(12, 544), (2, 556), (-6, 566)],
    [(-95, 538), (-110, 554), (-122, 568)],
    [(-225, 500), (-252, 508), (-276, 512)],
    [(-248, 415), (-272, 404), (-296, 394)],
]
# Caminho aprovado 23/11/2026: sai da vertente em (-175, 532), vai à margem do mar no alto
# e contorna a montanha pelo lado do mar (beirada alta, mar bem abaixo). Traçado exato: PROPOSTA.
# No fim (aprovado 23/11/2026): entrada de caverna mediana, à beira-mar, que dá para uma caverna.
# Interior da caverna: em aberto (não inventar). Posição exata da boca: PROPOSTA.
SUBIDA_CAMINHO_MAR = [
    (-175, 532), (-198, 546), (-218, 556),
    (-250, 558), (-290, 560), (-340, 559),
    (-390, 557), (-440, 555), (-490, 552),
    (-530, 550), (-542, 550),
]
# Centro da boca, voltada para o norte (o mar). Recesso curto até o salão dos Megaglaux.
SUBIDA_ENTRADA_MAR = (-550.0, 548.0)
SUBIDA_ENTRADA_MAR_RECESSO = [(-550.0, 548.0), (-550.0, 542.0)]
# Salão no interior (aprovado 23/11/2026): 3 Megaglaux. Traçado do salão: PROPOSTA.
# O restante do interior da caverna continua em aberto (não inventar mais salas).
SUBIDA_SALAO_MAR = (-561.0, 492.0, -539.0, 514.0)  # 22 × 22 m, mais para o interior (serra mais alta, para haver teto)
SUBIDA_SALAO_MAR_CX = (SUBIDA_SALAO_MAR[0] + SUBIDA_SALAO_MAR[2]) / 2.0
SUBIDA_SALAO_MAR_CY = (SUBIDA_SALAO_MAR[1] + SUBIDA_SALAO_MAR[3]) / 2.0
SUBIDA_CORR_SALAO_MAR = [(-550.0, 542.0), (-550.0, 514.0)]
# Estátua de coruja (aprovada 23/11/2026): no fundo da caverna, depois do salão,
# na parede do fundo (local confirmado 23/11/2026). O nicho desenhado é ilustrativo.
SUBIDA_ESTATUA_ALC = (-561.0, 480.0, -547.0, 492.0)  # nicho ao sul do salão, no fundo
SUBIDA_ESTATUA_CORUJA = (-554.0, 483.2)  # encostada na parede do fundo (face interna y=482)
# centro x, y, raio do local verde no alto (acima do nível do mar)
SUBIDA_TOPO = (-268.0, 328.0, 16.0)
# Fim da trilha principal: parede de gelo e altar ao lado.
# A posição em relação ao campo verde não foi definida; fica no fim da trilha (PROPOSTA).
SUBIDA_PAREDE_GELO = (-258.0, 335.0)
SUBIDA_ALTAR = (-249.5, 336.5)

def _subida_poly():
    parts = [LineString(SUBIDA_TRILHA).buffer(5.5, cap_style=2, join_style=2)]
    for v in SUBIDA_VERTENTES:
        parts.append(LineString(v).buffer(5.0, cap_style=2, join_style=2))
    parts.append(LineString(SUBIDA_CAMINHO_MAR).buffer(5.2, cap_style=2, join_style=2))
    parts.append(Point(*SUBIDA_ENTRADA_MAR).buffer(12.0))
    parts.append(Point(SUBIDA_ENTRADA_MAR[0], SUBIDA_ENTRADA_MAR[1] + 4.0).buffer(10.0))
    parts.append(LineString(SUBIDA_ENTRADA_MAR_RECESSO).buffer(5.0, cap_style=2, join_style=2))
    parts.append(box(*SUBIDA_SALAO_MAR).buffer(2.0))
    parts.append(LineString(SUBIDA_CORR_SALAO_MAR).buffer(4.5, cap_style=2, join_style=2))
    parts.append(box(*SUBIDA_ESTATUA_ALC).buffer(2.0))
    cx, cy, r = SUBIDA_TOPO
    parts.append(Point(cx, cy).buffer(r + 4.0))
    parts.append(Point(*SUBIDA_PAREDE_GELO).buffer(8.0))
    parts.append(Point(*SUBIDA_ALTAR).buffer(5.0))
    return unary_union(parts)

SUBIDA_POLY = _subida_poly()
SUBIDA_BLOCK_P = prep(SUBIDA_POLY)
# Recorte só da parede e do altar no terraço de cima (90–96 m), para o gelo não ficar engolido pelo volume do terraço.
# Não entra no CAVE_CUT e não corta a trilha inteira.
SUBIDA_GELO_CUT = unary_union([
    Point(*SUBIDA_PAREDE_GELO).buffer(8.0),
    Point(*SUBIDA_ALTAR).buffer(5.0),
])
# Nicho da boca à beira-mar (não entra no CAVE_CUT).
SUBIDA_ENTRADA_MAR_CUT = unary_union([
    Point(*SUBIDA_ENTRADA_MAR).buffer(9.0),
    Point(SUBIDA_ENTRADA_MAR[0], SUBIDA_ENTRADA_MAR[1] + 3.5).buffer(8.0),
    LineString(SUBIDA_ENTRADA_MAR_RECESSO).buffer(5.0, cap_style=2, join_style=2),
])
# Recorte do salão: só os terraços que ocupariam o volume interno (6–18 m), para ficar teto.
# Não entra no CAVE_CUT.
SUBIDA_SALAO_MAR_CUT = unary_union([
    box(*SUBIDA_SALAO_MAR).buffer(1.0),
    LineString(SUBIDA_CORR_SALAO_MAR).buffer(4.0, cap_style=2, join_style=2),
])
# Nicho da estátua (não entra no CAVE_CUT). Local confirmado: parede do fundo.
SUBIDA_ESTATUA_CORUJA_CUT = box(*SUBIDA_ESTATUA_ALC).buffer(1.0)


# --- Muro da encosta + fenda + caminho entre rochedos (aprovado 23/11/2026) ---
# Fecha a rampa escura da encosta (entre a guarita oeste, a guarita norte / marcador
# e a ponte-portão do píer). Não bloqueia a ponte nem a rua do píer.
# Fenda estreita (rachadura) = entrada dos jogadores.
# Depois da fenda: caminho sinuoso entre rochedos altos, pelo menos 50 m (1 quadrado = 1 m),
# SEM monstros, até a entrada da montanha (boca, 188, 478). Monstros só a partir da boca.
# Traçado do muro e do caminho: Proposta (ilustrativo).
MURO_ENCOSTA_X = 200.5          # linha N–S na face leste da encosta, a oeste da rua (210)
MURO_ENCOSTA_Y0 = 436.0         # acima do quarteirão nw (topo em 428)
MURO_ENCOSTA_Y1 = 526.0         # abaixo da guarita norte (desce até ~531) e da ponte do píer (~543)
MURO_ENCOSTA_ESP = 4.6
FENDA_Y = 457.0
FENDA_LARGURA = 1.4             # rachadura estreita (entrada dos jogadores)
FENDA_X = MURO_ENCOSTA_X        # centro da fenda no muro
# vão baixo dos trilhos, AO LADO da fenda (não passa pela rachadura dos jogadores)
TRILHO_FENDA_Y = 453.0
TRILHO_FENDA_LARGURA = 2.0
TRILHO_FENDA_H = 1.4            # lintel baixo: não é uma segunda entrada de jogador
CAMINHO_ROCHEDO = [
    (203.0, 457.0),   # fenda, lado da cidade
    (196.0, 457.0),   # atravessa o muro
    (188.0, 448.0),
    (176.0, 442.0),
    (164.0, 448.0),
    (160.0, 460.0),
    (170.0, 468.0),
    (180.0, 472.0),
    (188.0, 478.0),   # entrada da montanha (boca)
]
CAMINHO_ROCHEDO_LEN = LineString(CAMINHO_ROCHEDO).length
CAMINHO_ROCHEDO_CUT = LineString(CAMINHO_ROCHEDO).buffer(3.6, cap_style=2, join_style=2)
