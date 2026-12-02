# Estábulos (2/12/2026).
# O local primeiro pensado (grama a oeste da avenida, ao sul de Apolo) passou
# ao Templo de Zeus (pedido GAM-24, 2/12/2026: “aqui vai ser o maior templo,
# o de Zeus”). Os estábulos ficam em OUTRO lugar, ainda dentro do muro: a
# leste da avenida, ao sul do bairro de casas (lote sul_estab_l, 580 a 905,
# y=−202 a −132), com o muro em YS_MURO_LESTE = −210. Visual e tamanhos:
# Proposta, estilo grego. O Portão sul permanece livre. Sem NPC novo e sem
# sistema de montaria (em aberto; ver Pendências).

P_EST = 'estabulos'

# ruas internas (Kerási em p4_serra_arvores)
# ('h'|'v', x0, y0, x1, y1)
ESTAB_RUAS = [
    # leste da avenida, ao sul do bairro de casas (sul_se / sul_le / sul_art)
    # verticais param no lado de dentro da rua sul (não encostam no muro)
    ('v', 662, YS_MURO_LESTE + 18, 680, -132),  # prolonga o caminho já existente
    ('v', 748, YS_MURO_LESTE + 18, 760, -132),
    ('v', 830, YS_MURO_LESTE + 18, 842, -132),
    ('h', 580, -142, 905, -132),
    ('h', 580, -172, 905, -162),
    ('h', 586, YS_MURO_LESTE + 8, 905, YS_MURO_LESTE + 18),  # rua sul, afasta da torre do portão
]

ESTAB_BLOCOS = []  # pegadas para não plantar árvore em cima (p4)


def _eb(x0, y0, x1, y1):
    ESTAB_BLOCOS.append((x0, y0, x1, y1))


for o, a, b, c, d in ESTAB_RUAS:
    F(rect(a, b, c, d), 'caminho', P_EST)

# calçada visual até a avenida, parando antes das torres do Portão sul
F(rect(562, -172, 580, -132), 'caminho', P_EST)

# quarteirões gramados por cima do lote cinza
for boxc in (
        (580, -162, 662, -142),
        (680, -162, 748, -142),
        (760, -162, 830, -142),
        (842, -162, 905, -142),
        (580, -192, 662, -172),
        (680, -192, 748, -172),
        (760, -192, 830, -172),
        (842, -192, 905, -172),
):
    F(rect(*boxc), 'grama', P_EST)

_WALL = '#fffef8'
_ROOF1 = '#c4643c'
_ROOF2 = '#b25534'
_WOOD = '#5a3a22'
_BLUE = '#2a5aaa'
_STONE = '#a59c8a'
_HAY = '#d2b36a'
_HAY2 = '#c4a45c'
_WATER = '#5aa0c8'
_SAND = '#d4c19a'


def _telhado_estab(x0, y0, x1, y1, h, place=P_EST, rise=0.7):
    """Telhado de terracota de pouca inclinação, com platibanda caiada e filete azul."""
    S(rect(x0 - 0.22, y0 - 0.22, x1 + 0.22, y1 + 0.22), h, h + 0.42, _WALL, 'predios', place)
    S(rect(x0 - 0.18, y0 - 0.18, x1 + 0.18, y1 + 0.18), h + 0.42, h + 0.58, _BLUE, 'predios', place)
    S(rect(x0 + 0.15, y0 + 0.15, x1 - 0.15, y1 - 0.15), h + 0.58, h + 0.58 + rise * 0.55, _ROOF1, 'predios', place)
    S(rect(x0 + 0.7, y0 + 0.7, x1 - 0.7, y1 - 0.7), h + 0.58 + rise * 0.55, h + 0.58 + rise, _ROOF2, 'predios', place)


def _coluna_peq(x, y, h0, h1, place=P_EST):
    S(circ(x, y, 0.32, 8), h0, h1 - 0.22, _WALL, 'predios', place)
    S(circ(x, y, 0.4, 8), h0, h0 + 0.18, _STONE, 'predios', place)
    S(circ(x, y, 0.36, 8), h1 - 0.22, h1 - 0.08, _BLUE, 'predios', place)
    S(circ(x, y, 0.42, 8), h1 - 0.08, h1, _WALL, 'predios', place)


def _porta_madeira(cx, cy, face, w=1.35, h=2.4, d=0.32, place=P_EST):
    if face == 's':
        S(rect(cx - w / 2 - 0.14, cy - 0.12, cx + w / 2 + 0.14, cy + d + 0.04), 0, h + 0.16, _BLUE, 'predios', place)
        S(rect(cx - w / 2, cy - 0.08, cx + w / 2, cy + d), 0, h, _WOOD, 'predios', place)
    elif face == 'n':
        S(rect(cx - w / 2 - 0.14, cy - d - 0.04, cx + w / 2 + 0.14, cy + 0.12), 0, h + 0.16, _BLUE, 'predios', place)
        S(rect(cx - w / 2, cy - d, cx + w / 2, cy + 0.08), 0, h, _WOOD, 'predios', place)
    elif face == 'e':
        S(rect(cx - d - 0.04, cy - w / 2 - 0.14, cx + 0.12, cy + w / 2 + 0.14), 0, h + 0.16, _BLUE, 'predios', place)
        S(rect(cx - d, cy - w / 2, cx + 0.08, cy + w / 2), 0, h, _WOOD, 'predios', place)
    else:
        S(rect(cx - 0.12, cy - w / 2 - 0.14, cx + d + 0.04, cy + w / 2 + 0.14), 0, h + 0.16, _BLUE, 'predios', place)
        S(rect(cx - 0.08, cy - w / 2, cx + d, cy + w / 2), 0, h, _WOOD, 'predios', place)


def _janela_azul(cx, cy, face, place=P_EST, z0=2.2, z1=3.3):
    ww, wd = 0.7, 0.14
    if face == 's':
        S(rect(cx - ww / 2 - 0.1, cy - 0.08, cx + ww / 2 + 0.1, cy + wd + 0.04), z0 - 0.1, z1 + 0.1, _BLUE, 'predios', place)
        S(rect(cx - ww / 2, cy - 0.04, cx + ww / 2, cy + wd), z0, z1, '#2b2620', 'predios', place)
    elif face == 'n':
        S(rect(cx - ww / 2 - 0.1, cy - wd - 0.04, cx + ww / 2 + 0.1, cy + 0.08), z0 - 0.1, z1 + 0.1, _BLUE, 'predios', place)
        S(rect(cx - ww / 2, cy - wd, cx + ww / 2, cy + 0.04), z0, z1, '#2b2620', 'predios', place)
    elif face == 'e':
        S(rect(cx - wd - 0.04, cy - ww / 2 - 0.1, cx + 0.08, cy + ww / 2 + 0.1), z0 - 0.1, z1 + 0.1, _BLUE, 'predios', place)
        S(rect(cx - wd, cy - ww / 2, cx + 0.04, cy + ww / 2), z0, z1, '#2b2620', 'predios', place)
    else:
        S(rect(cx - 0.08, cy - ww / 2 - 0.1, cx + wd + 0.04, cy + ww / 2 + 0.1), z0 - 0.1, z1 + 0.1, _BLUE, 'predios', place)
        S(rect(cx - 0.04, cy - ww / 2, cx + wd, cy + ww / 2), z0, z1, '#2b2620', 'predios', place)


def _establo(x0, y0, x1, y1, doors='s', place=P_EST, h=5.2):
    """Bloco de baias: paredes caiadas, portas de madeira, pórtico com coluninhas."""
    _eb(x0, y0, x1, y1)
    S(rect(x0, y0, x1, y1), 0, h, _WALL, 'predios', place)
    S(rect(x0 - 0.08, y0 - 0.08, x1 + 0.08, y1 + 0.08), 0, 0.42, _BLUE, 'predios', place)
    _telhado_estab(x0, y0, x1, y1, h, place)
    # portas das baias a cada ~4 m na fachada
    if doors in ('s', 'n'):
        face_y = y0 if doors == 's' else y1
        back_y = y1 if doors == 's' else y0
        back_face = 'n' if doors == 's' else 's'
        span, x = x1 - x0, x0 + 2.2
        while x < x1 - 2.0:
            _porta_madeira(x, face_y, doors, place=place)
            x += 4.0
        # pórtico
        off = -1.15 if doors == 's' else 1.15
        px = x0 + 2.0
        while px < x1 - 1.5:
            _coluna_peq(px, face_y + off, 0, 3.15, place)
            px += 4.0
        # janelas no fundo
        x = x0 + 3.0
        while x < x1 - 2.0:
            _janela_azul(x, back_y, back_face, place=place)
            x += 5.0
    else:
        face_x = x1 if doors == 'e' else x0
        back_x = x0 if doors == 'e' else x1
        back_face = 'w' if doors == 'e' else 'e'
        y = y0 + 2.2
        while y < y1 - 2.0:
            _porta_madeira(face_x, y, doors, place=place)
            y += 4.0
        off = 1.15 if doors == 'e' else -1.15
        py = y0 + 2.0
        while py < y1 - 1.5:
            _coluna_peq(face_x + off, py, 0, 3.15, place)
            py += 4.0
        y = y0 + 3.0
        while y < y1 - 2.0:
            _janela_azul(back_x, y, back_face, place=place)
            y += 5.0


def _palheiro(x0, y0, x1, y1, door='s', place=P_EST, h=7.6):
    """Celeiro/palheiro mais alto, porta grande, fardos de feno do lado de fora."""
    _eb(x0, y0, x1, y1)
    S(rect(x0, y0, x1, y1), 0, h, _WALL, 'predios', place)
    S(rect(x0 - 0.08, y0 - 0.08, x1 + 0.08, y1 + 0.08), 0, 0.42, _BLUE, 'predios', place)
    _telhado_estab(x0, y0, x1, y1, h, place, rise=0.95)
    # porta grande
    if door == 's':
        cx, cy = (x0 + x1) / 2, y0
        S(rect(cx - 2.1, cy - 0.16, cx + 2.1, cy + 0.4), 0, 4.4, _BLUE, 'predios', place)
        S(rect(cx - 1.9, cy - 0.1, cx + 1.9, cy + 0.32), 0, 4.2, _WOOD, 'predios', place)
        S(rect(cx - 0.06, cy - 0.1, cx + 0.06, cy + 0.32), 0, 4.2, '#3d2414', 'predios', place)
        # vão do palheiro (feno visível)
        S(rect(cx - 1.1, cy - 0.06, cx + 1.1, cy + 0.2), 5.1, 6.5, _HAY, 'predios', place)
        S(rect(cx - 1.22, cy - 0.1, cx + 1.22, cy + 0.24), 5.0, 5.15, _BLUE, 'predios', place)
        S(rect(cx - 1.22, cy - 0.1, cx + 1.22, cy + 0.24), 6.5, 6.65, _BLUE, 'predios', place)
        _coluna_peq(cx - 2.6, cy - 1.15, 0, 3.3, place)
        _coluna_peq(cx + 2.6, cy - 1.15, 0, 3.3, place)
    # fardos do lado de fora (sul)
    for i, dx in enumerate((-6.5, -4.6, -2.8, 3.0, 4.8, 6.6)):
        _fardo((x0 + x1) / 2 + dx, y0 - 2.2 - (i % 2) * 1.3, place)


def _fardo(x, y, place=P_EST):
    S(circ(x, y, 0.72, 8), 0, 1.05, _HAY, 'predios', place)
    S(circ(x, y, 0.64, 8), 1.05, 1.85, _HAY2, 'predios', place)
    S(circ(x, y, 0.55, 8), 1.85, 2.35, _HAY, 'predios', place)


def _bebedouro(x0, y0, x1, y1, place=P_EST):
    _eb(x0 - 0.2, y0 - 0.2, x1 + 0.2, y1 + 0.2)
    S(rect(x0, y0, x1, y1), 0, 0.85, _STONE, 'predios', place)
    S(rect(x0 + 0.22, y0 + 0.22, x1 - 0.22, y1 - 0.22), 0.5, 0.74, _WATER, 'predios', place)
    # borda
    S(rect(x0, y0, x1, y1), 0.85, 1.02, _WALL, 'predios', place)
    S(rect(x0 + 0.18, y0 + 0.18, x1 - 0.18, y1 - 0.18), 0.85, 1.02, _WATER, 'predios', place)


def _cercado(x0, y0, x1, y1, gate='s', place=P_EST):
    """Cercado de muro baixo caiado, com portão de madeira."""
    _eb(x0, y0, x1, y1)
    F(rect(x0, y0, x1, y1), 'grama', place)
    t, h = 0.38, 1.22
    gap = 2.4
    # quatro lados, com vão no portão
    # sul
    if gate == 's':
        cx = (x0 + x1) / 2
        S(rect(x0, y0, cx - gap / 2, y0 + t), 0, h, _WALL, 'predios', place)
        S(rect(cx + gap / 2, y0, x1, y0 + t), 0, h, _WALL, 'predios', place)
        S(rect(cx - gap / 2 - 0.2, y0 - 0.15, cx - gap / 2 + 0.25, y0 + t + 0.15), 0, h + 0.35, _WOOD, 'predios', place)
        S(rect(cx + gap / 2 - 0.25, y0 - 0.15, cx + gap / 2 + 0.2, y0 + t + 0.15), 0, h + 0.35, _WOOD, 'predios', place)
        S(rect(cx - gap / 2, y0 + 0.08, cx + gap / 2, y0 + t - 0.08), 0.35, 0.55, _WOOD, 'predios', place)
        S(rect(cx - gap / 2, y0 + 0.08, cx + gap / 2, y0 + t - 0.08), 0.8, 1.0, _WOOD, 'predios', place)
    else:
        S(rect(x0, y0, x1, y0 + t), 0, h, _WALL, 'predios', place)
    S(rect(x0, y1 - t, x1, y1), 0, h, _WALL, 'predios', place)
    S(rect(x0, y0, x0 + t, y1), 0, h, _WALL, 'predios', place)
    S(rect(x1 - t, y0, x1, y1), 0, h, _WALL, 'predios', place)
    # filete azul no topo
    S(rect(x0 - 0.04, y0 - 0.04, x1 + 0.04, y0 + t + 0.04), h, h + 0.12, _BLUE, 'predios', place)
    S(rect(x0 - 0.04, y1 - t - 0.04, x1 + 0.04, y1 + 0.04), h, h + 0.12, _BLUE, 'predios', place)
    S(rect(x0 - 0.04, y0 - 0.04, x0 + t + 0.04, y1 + 0.04), h, h + 0.12, _BLUE, 'predios', place)
    S(rect(x1 - t - 0.04, y0 - 0.04, x1 + 0.04, y1 + 0.04), h, h + 0.12, _BLUE, 'predios', place)


def _pista(x0, y0, x1, y1, place=P_EST):
    """Pista de areia para adestramento, cercada."""
    _eb(x0, y0, x1, y1)
    F(rect(x0, y0, x1, y1), 'grama', place)
    S(rect(x0 + 0.5, y0 + 0.5, x1 - 0.5, y1 - 0.5), 0, 0.18, _SAND, 'predios', place)
    t, h = 0.35, 1.05
    # cerca baixa com vão a sul
    cx = (x0 + x1) / 2
    gap = 3.0
    S(rect(x0, y0, cx - gap / 2, y0 + t), 0, h, _WALL, 'predios', place)
    S(rect(cx + gap / 2, y0, x1, y0 + t), 0, h, _WALL, 'predios', place)
    S(rect(x0, y1 - t, x1, y1), 0, h, _WALL, 'predios', place)
    S(rect(x0, y0, x0 + t, y1), 0, h, _WALL, 'predios', place)
    S(rect(x1 - t, y0, x1, y1), 0, h, _WALL, 'predios', place)
    S(rect(x0 - 0.04, y0 - 0.04, x1 + 0.04, y0 + t + 0.04), h, h + 0.12, _BLUE, 'predios', place)
    S(rect(x0 - 0.04, y1 - t - 0.04, x1 + 0.04, y1 + 0.04), h, h + 0.12, _BLUE, 'predios', place)
    S(rect(x0 - 0.04, y0 - 0.04, x0 + t + 0.04, y1 + 0.04), h, h + 0.12, _BLUE, 'predios', place)
    S(rect(x1 - t - 0.04, y0 - 0.04, x1 + 0.04, y1 + 0.04), h, h + 0.12, _BLUE, 'predios', place)
    # bebedouro no meio
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    _bebedouro(mx - 3.2, my - 0.7, mx + 3.2, my + 0.7, place)


def _cavalo(x, y, facing='e', cor='#6b3a1f', place=P_EST):
    """Cavalo ilustrativo (visual Proposta) — corpo baixo, pernas, pescoço e cabeça."""
    crina = '#1c1410' if cor.lower() not in ('#2a221c', '#1a1410', '#1c1410') else '#0d0b09'
    if facing in ('e', 'w'):
        sx = 1 if facing == 'e' else -1
        S(rect(x - 1.05, y - 0.36, x + 1.05, y + 0.36), 0.9, 1.85, cor, 'predios', place)
        for dx in (-0.72, 0.68):
            for dy in (-0.3, 0.3):
                S(rect(x + dx - 0.09, y + dy - 0.09, x + dx + 0.09, y + dy + 0.09), 0, 0.95, cor, 'predios', place)
        S(rect(x + sx * 0.95, y - 0.2, x + sx * 1.5, y + 0.2), 1.45, 2.35, cor, 'predios', place)
        S(rect(x + sx * 1.3, y - 0.16, x + sx * 2.0, y + 0.16), 2.05, 2.5, cor, 'predios', place)
        S(rect(x - sx * 1.1, y - 0.08, x - sx * 1.55, y + 0.08), 1.15, 1.9, crina, 'predios', place)
        S(rect(x + sx * 0.85, y - 0.07, x + sx * 1.45, y + 0.07), 2.22, 2.55, crina, 'predios', place)
    else:
        sy = 1 if facing == 'n' else -1
        S(rect(x - 0.36, y - 1.05, x + 0.36, y + 1.05), 0.9, 1.85, cor, 'predios', place)
        for dy in (-0.72, 0.68):
            for dx in (-0.3, 0.3):
                S(rect(x + dx - 0.09, y + dy - 0.09, x + dx + 0.09, y + dy + 0.09), 0, 0.95, cor, 'predios', place)
        S(rect(x - 0.2, y + sy * 0.95, x + 0.2, y + sy * 1.5), 1.45, 2.35, cor, 'predios', place)
        S(rect(x - 0.16, y + sy * 1.3, x + 0.16, y + sy * 2.0), 2.05, 2.5, cor, 'predios', place)
        S(rect(x - 0.08, y - sy * 1.1, x + 0.08, y - sy * 1.55), 1.15, 1.9, crina, 'predios', place)
        S(rect(x - 0.07, y + sy * 0.85, x + 0.07, y + sy * 1.45), 2.22, 2.55, crina, 'predios', place)


# ===== campus leste (principal), ao sul do bairro, a leste da avenida =====
# fileira norte: casinha do tratador + baias + palheiro
# casinha do tratador (sem NPC): casa grega média, porta para o sul
casa_jogador(584, -158, 596, -144, 'med', 's', P_EST, i=7)
_eb(584, -158, 596, -144)
_vaso(582.6, -159.2, P_EST)
_vaso(597.4, -159.2, P_EST)

_establo(604, -158, 656, -144, 's')          # baias oeste
_establo(686, -158, 742, -144, 's')          # baias centro
_palheiro(766, -158, 824, -144, 's')         # palheiro
_establo(848, -158, 899, -144, 's')          # baias leste

# fileira sul: cercados, pista, bebedouros
_cercado(586, -190, 624, -174, 's')
_cercado(630, -190, 656, -174, 's')
_cercado(686, -190, 742, -174, 's')
_pista(766, -190, 824, -174)
_cercado(848, -190, 899, -174, 's')

_bebedouro(612, -170.6, 628, -168.8)
_bebedouro(704, -170.6, 724, -168.8)
_bebedouro(864, -170.6, 884, -168.8)

# cavalos ilustrativos (Proposta)
_cavalo(600, -181, 'e', '#6b3a1f')
_cavalo(612, -183, 'w', '#f2efe6')
_cavalo(640, -181, 'e', '#2a221c')
_cavalo(700, -182, 'w', '#8a4a28')
_cavalo(718, -180, 'e', '#6b3a1f')
_cavalo(790, -181, 'n', '#c4a074')   # na pista
_cavalo(804, -183, 'e', '#2a221c')
_cavalo(862, -181, 'w', '#f2efe6')
_cavalo(880, -183, 'e', '#6b3a1f')
_cavalo(636, -150, 'e', '#8a4a28')   # no pátio das baias
_cavalo(718, -150, 'w', '#f2efe6')

# oliveiras e vasos no campus leste
for x, y, s in ((600, -165, 11), (650, -166, 17), (710, -165, 21),
                (800, -166, 13), (870, -165, 19), (590, -178, 15),
                (890, -178, 23)):
    _olive_baixa(x, y, P_EST, seed=s)
for x, y in ((604, -160.4), (656, -160.4), (686, -160.4), (742, -160.4),
             (848, -160.4), (899, -160.4)):
    _vaso(x, y, P_EST)

# lampiões nas esquinas das ruas (mesmo modelo do bairro)
_lamp_e = []
for o, a, b, c, d in ESTAB_RUAS:
    if o == 'h':
        for x in (a + 2.5, (a + c) / 2, c - 2.5):
            _lamp_e += [(x, b - 1.3), (x, d + 1.3)]
    else:
        for y in (b + 2.5, (b + d) / 2, d - 2.5):
            _lamp_e += [(a - 1.3, y), (c + 1.3, y)]
_seen_e = set()
for x, y in _lamp_e:
    key = (round(x, 1), round(y, 1))
    if key in _seen_e:
        continue
    _seen_e.add(key)
    if any(a - 0.6 < x < c + 0.6 and b - 0.6 < y < d + 0.6 for a, b, c, d in ESTAB_BLOCOS):
        continue
    # não plantar em cima da avenida / torres do portão
    if 492 < x < 580 and y < YS_MURO_LESTE + 22:
        continue
    _lampiao_casa(x, y, P_EST)

print('estábulos: blocos', len(ESTAB_BLOCOS), 'ruas', len(ESTAB_RUAS), '(visual Proposta; sem NPC)')
