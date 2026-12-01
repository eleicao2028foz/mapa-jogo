# Esconderijo dos goblins e descida com Kyras (a=-5).
# Conceito aprovado em 25/11/2026; o TRAÇADO, as quantidades de Kyras/goblins/sacos
# e a posição do saco especial no mapa são Proposta (não inventar o que está pendente).

A5 = -5
GX, GY = 0, MTN_Y          # guarita noroeste (oeste), colada na montanha
HX, HY, HR = -255.0, 290.0, 32.0   # salão central (Proposta)
RR = 13.0
# 6 salas redondas em braços; a do oeste (180°) é a salinha do fundo (saco especial).
# A entrada da descida chega pelo nordeste (~40°), sem sala nessa direção.
ROOM_ANG = (90, 150, 180, 225, 270, 330)
ARM_LEN = 18.0  # corredor entre a borda do salão e a borda da sala

# --- desabamento da montanha sobre a guarita (superfície; desenho Proposta) ---
def _rochedo(cx, cy, r, z0, z1, cor, seed=1):
    S(blob(cx, cy, r, r * 0.85, n=10, j=0.22, seed=seed), z0, z1, cor, 'predios', 'guarita_desabada')

_rochedo(-28, 442, 9.0, 0, 26, '#6a6558', 11)
_rochedo(-24, 452, 8.0, 4, 34, '#5a554c', 12)
_rochedo(-26, 430, 7.5, 2, 30, '#7a7568', 13)
_rochedo(-18, 444, 7.0, 16, 44, '#6a6558', 14)
_rochedo(-16, 434, 6.2, 18, 46, '#5a554c', 15)
_rochedo(-14, 450, 5.8, 22, 50, '#7a7568', 16)
_rochedo(-10, 440, 5.5, 28, 54, '#6a6558', 17)
_rochedo(-8, 447, 4.6, 36, 58, '#5a554c', 18)
_rochedo(-7, 434, 4.2, 38, 56, '#7a7568', 19)
_rochedo(-5, 441, 3.4, 44, 60, '#6a6558', 20)   # sobre o telhado
_rochedo(-12, 438, 3.0, 48, 57, '#4a453c', 21)
# pedras soltas na plataforma e na base (desabamento parcial, não enterra a guarita)
_rochedo(8, 452, 2.4, 32.5, 36.5, '#6a6558', 22)
_rochedo(-6, 424, 3.2, 0, 8, '#5a554c', 23)
_rochedo(6, 426, 2.2, 0, 5, '#7a7568', 24)
# massa maior sobre o lado oeste da plataforma e do telhado (cor contrastante com a torre e o telhado)
# umbral e terra, para o desabamento se ler no mapa
for cx, cy, r, z0, z1, cor, sd in (
    (-16, 440, 11.0, 22, 48, '#3a342c', 31),
    (-12, 448, 9.0, 28, 55, '#4a3c30', 32),
    (-12, 432, 8.5, 28, 52, '#5a4634', 33),
    (-7, 441, 9.0, 40, 66, '#3a342c', 34),
    (-5, 447, 7.0, 44, 68, '#4a3c30', 35),
    (-5, 434, 6.5, 44, 65, '#5a4634', 36),
    (1, 441, 5.5, 48, 66, '#3a342c', 37),
    (4, 446, 3.8, 50, 60, '#4a3c30', 38),
    (6, 436, 3.2, 48, 56, '#5a4634', 39),
):
    S(blob(cx, cy, r, r*0.82, n=11, j=0.25, seed=sd), z0, z1, cor, 'predios', 'guarita_desabada')
# boca escura no último andar, virada para oeste (entrada para a montanha)
S(rect(-12.5, 435.5, -6.5, 444.5), 40.0, 52.0, '#1a1610', 'predios', 'guarita_desabada')
S(rect(-11.0, 436.5, -7.0, 443.5), 41.0, 51.0, '#0c0a08', 'predios', 'guarita_desabada')

# --- andar −5: caminho longo + esconderijo (traçado Proposta) ---
PATH = [
    (-10, 440), (-28, 434), (-52, 422), (-80, 402),
    (-108, 380), (-138, 358), (-170, 338), (-202, 318),
    (-228, 304), (-242, 296),
]
tun = LineString(PATH).buffer(6.5, cap_style=2, join_style=2)
hall = Polygon(circ(HX, HY, HR, n=28))
rooms = []
room_xy = []
for ang in ROOM_ANG:
    rad = math.radians(ang)
    d = HR + ARM_LEN + RR
    rx, ry = HX + d * math.cos(rad), HY + d * math.sin(rad)
    room_xy.append((rx, ry, ang))
    rooms.append(Polygon(circ(rx, ry, RR, n=20)))
arms = []
for rx, ry, ang in room_xy:
    arms.append(LineString([(HX, HY), (rx, ry)]).buffer(4.2, cap_style=2, join_style=2))
floor = unary_union([tun, hall] + rooms + arms).buffer(0)
walls = floor.buffer(4.2, join_style=2).difference(floor)
FG(floor, 'sub-piso', 'esconderijo_goblins', a=A5)
SG(walls, 0, 7.0, '#5a5248', 'sub-paredes', 'esconderijo_goblins', a=A5)
SG(walls.buffer(-1.2).intersection(walls), 7.0, 7.5, '#4a433b', 'sub-paredes', 'esconderijo_goblins', a=A5)

# degraus ilustrativos no começo da descida (saindo da guarita)
for i, (x, y) in enumerate(PATH[:6]):
    if i == 5:
        break
    x1, y1 = PATH[i + 1]
    seg = LineString([(x, y), (x1, y1)]).buffer(6.0, cap_style=2)
    SG(seg, 0, 0.35 + i * 0.08, '#7a7266' if i % 2 == 0 else '#6e675c', 'sub-escadas', 'caminho_kyras', a=A5)

# zonas (posições Proposta)
z_kyra = tun.difference(hall.buffer(8)).buffer(-1.5)
FG(z_kyra, 'sub-zona', 'mon_Kyra', color='#4a3028', a=A5)
FG(hall.buffer(-2), 'sub-zona', 'esconderijo_goblins', color='#5a4a32', a=A5)
# fundeiros mais nas salas (mantêm distância); lanceiros no salão e braços
for rx, ry, ang in room_xy:
    tag = 'saco_especial_goblins' if ang == 180 else 'esconderijo_goblins'
    FG(Polygon(circ(rx, ry, RR - 1.5, n=16)), 'sub-zona', tag if ang == 180 else 'mon_Goblin Fundeiro',
       color='#c9a034' if ang == 180 else '#3a5a34', a=A5)

# figuras ilustrativas
def _kyra(x, y, z=1.8):
    S(circ(x, y, 0.42, 6), z, z + 0.55, '#2a2420', 'sub-paredes', 'mon_Kyra', a=A5)
    S(rect(x - 1.55, y - 0.14, x - 0.25, y + 0.14), z + 0.15, z + 0.38, '#3a3028', 'sub-paredes', 'mon_Kyra', a=A5)
    S(rect(x + 0.25, y - 0.14, x + 1.55, y + 0.14), z + 0.15, z + 0.38, '#3a3028', 'sub-paredes', 'mon_Kyra', a=A5)

def _gob_l(x, y):
    S(circ(x, y, 0.55, 6), 0, 1.15, '#3d6b3a', 'sub-paredes', 'mon_Goblin Lanceiro', a=A5)
    S(circ(x, y, 0.34, 6), 1.15, 1.58, '#4a7a42', 'sub-paredes', 'mon_Goblin Lanceiro', a=A5)
    S(rect(x + 0.35, y - 0.07, x + 1.85, y + 0.07), 0.85, 1.02, '#c8c0a8', 'sub-paredes', 'mon_Goblin Lanceiro', a=A5)

def _gob_f(x, y):
    S(circ(x, y, 0.50, 6), 0, 1.05, '#4a5a38', 'sub-paredes', 'mon_Goblin Fundeiro', a=A5)
    S(circ(x, y, 0.32, 6), 1.05, 1.45, '#5a6a42', 'sub-paredes', 'mon_Goblin Fundeiro', a=A5)
    S(circ(x + 0.55, y, 0.18, 5), 0.7, 1.05, '#8a8278', 'sub-paredes', 'mon_Goblin Fundeiro', a=A5)

def _saco(x, y, special=False):
    pl = 'saco_especial_goblins' if special else 'sacos_goblins'
    c, c2, r = ('#c9a034', '#e8d070', 1.25) if special else ('#8a6a3a', '#6a4e28', 0.65)
    S(circ(x, y, r, 7), 0, r * 1.25, c, 'sub-paredes', pl, a=A5)
    S(circ(x, y, r * 0.38, 5), r * 1.15, r * 1.5, c2, 'sub-paredes', pl, a=A5)

# Kyras ao longo do caminho (quantidade ilustrativa / Proposta)
ls = LineString(PATH)
KYRA_FR = (0.08, 0.16, 0.22, 0.30, 0.36, 0.44, 0.50, 0.58, 0.64, 0.72, 0.78, 0.86, 0.92)
for i, fr in enumerate(KYRA_FR):
    p = ls.interpolate(fr * ls.length)
    # desloca para os lados, alternando
    p2 = ls.interpolate(min(ls.length, (fr + 0.01) * ls.length))
    dx, dy = p2.x - p.x, p2.y - p.y
    L_ = math.hypot(dx, dy) or 1
    s = 1 if i % 2 == 0 else -1
    _kyra(p.x + s * (-dy / L_) * 3.2, p.y + s * (dx / L_) * 3.2, 1.4 + (i % 3) * 0.5)

# goblins ilustrativos (Proposta)
for x, y in ((HX - 8, HY + 6), (HX + 10, HY + 4), (HX - 4, HY - 12), (HX + 6, HY - 8),
             (HX - 16, HY + 2), (HX + 2, HY + 16)):
    _gob_l(x, y)
# um lanceiro na entrada de algumas salas
for rx, ry, ang in room_xy[::2]:
    rad = math.radians(ang)
    _gob_l(rx - math.cos(rad) * 8, ry - math.sin(rad) * 8)
# fundeiros nas salas (mantêm distância)
for rx, ry, ang in room_xy:
    rad = math.radians(ang)
    _gob_f(rx + math.cos(rad) * 4.5, ry + math.sin(rad) * 4.5)
    if ang in (90, 225, 330):
        _gob_f(rx - 3.5, ry + 2.5)

# muitos sacos imóveis espalhados (Proposta); um especial na sala oeste
rnd = random.Random(25)
n_sacos = 0
for g in [hall] + rooms:
    minx, miny, maxx, maxy = g.bounds
    for _ in range(28 if g is hall else 10):
        x = rnd.uniform(minx + 1.5, maxx - 1.5)
        y = rnd.uniform(miny + 1.5, maxy - 1.5)
        if not g.buffer(-2.0).contains(Point(x, y)):
            continue
        # não cobrir o centro do salão nem o saco especial
        if math.hypot(x - HX, y - HY) < 6:
            continue
        _saco(x, y)
        n_sacos += 1
# saco especial: sala do fundo (oeste, 180°)
bx, by, _ = next(r for r in room_xy if r[2] == 180)
_saco(bx - 4.0, by, special=True)

# rótulos do andar −5
SL('Entrada ↓ da guarita desabada', -12, 440, 'guarita_desabada', A5, '7ª missão de Atos · nível 10')
SL('Caminho que desce (Kyras)', -108, 380, 'caminho_kyras', A5, 'muitos Kyras · quantidade proposta')
SL('Kyra', -80, 406, 'mon_Kyra', A5, 'morcego · tira sangue')
SL('Kyra', -170, 342, 'mon_Kyra', A5, 'ilustrativo')
SL('Esconderijo dos goblins', HX, HY + 2, 'esconderijo_goblins', A5, 'salão redondo + 6 salas · traçado proposta')
SL('Goblin Lanceiro', HX - 8, HY + 10, 'mon_Goblin Lanceiro', A5, 'corpo a corpo')
SL('Goblin Fundeiro', room_xy[0][0], room_xy[0][1] + 2, 'mon_Goblin Fundeiro', A5, 'fenda · alcança 4 SQM e foge')
SL('Saco especial (1× por personagem)', bx - 4.0, by + 6.5, 'saco_especial_goblins', A5, '1000 dracmas + 2 Selos + 5 Pox Média + 5 Mana Média')
SL('Sacos (imóveis, não abrem)', HX + 14, HY - 6, 'sacos_goblins', A5, 'só o especial da salinha abre')

# cartões
places['guarita_desabada'] = L('Guarita desabada (entrada da montanha)')
places['guarita_desabada']['mapa'] = (
    'Confirmado em 25/11/2026 pelo Vinicyus: guarita noroeste (oeste), em (0, 440), a que fica colada na montanha (não é a Torre de Hermes). '
    'O desabamento da rocha sobre a guarita e a boca no último andar são Proposta no desenho.'
)
places['caminho_kyras'] = L('Caminho que desce pela montanha (Kyras)')
places['caminho_kyras']['mapa'] = 'Traçado no andar −5 (Esconderijo goblins): Proposta. Quantidade de Kyras no mapa: ilustrativa (Proposta).'
places['esconderijo_goblins'] = L('Esconderijo dos goblins')
places['esconderijo_goblins']['mapa'] = (
    'Salão redondo central, 6 salas redondas ligadas como braços, e a posição do saco especial (sala oeste, ao fundo): Proposta. '
    'Sacos e goblins no mapa são ilustrativos. Andar −5 do subsolo.'
)
places['mon_Kyra'] = monplace('Kyra', 'No caminho que desce pela montanha (andar −5). Quantidade e posições no mapa: Proposta (ilustrativo).')
places['mon_Goblin Lanceiro'] = monplace('Goblin Lanceiro', 'No esconderijo dos goblins (andar −5). Quantidade e posições no mapa: Proposta (ilustrativo).')
places['mon_Goblin Fundeiro'] = monplace('Goblin Fundeiro', 'No esconderijo dos goblins (andar −5). Quantidade e posições no mapa: Proposta (ilustrativo). Mantém 4 SQM e foge quando o jogador chega perto.')
places['sacos_goblins'] = {
    'nome': 'Sacos do esconderijo dos goblins',
    'status': 'Parcial / com ressalva',
    'onde': 'Espalhados pelo esconderijo dos goblins (salão e salas).',
    'oque': 'Aprovado em 25/11/2026: muitos sacos imóveis (roubos dos goblins). Aprovado em 26/11/2026: só o saco especial da salinha pode ser aberto; todos os outros sacos espalhados pela caverna não podem ser abertos (e continuam sem poder ser movidos).',
    'mapa': 'Quantidade e posições: Proposta (ilustrativo).',
}
places['saco_especial_goblins'] = {
    'nome': 'Saco especial do esconderijo dos goblins',
    'status': 'Aprovado',
    'onde': 'Uma das salinhas do fundo do esconderijo (no mapa: sala oeste; posição Proposta).',
    'oque': 'Aprovado em 25/11/2026: ao abrir, uma vez por personagem, dá 1000 dracmas, 2 Selos de Dionísio, 5 Pox Média e 5 Mana Média. Aprovado em 26/11/2026: é o único saco que pode ser aberto.',
    'mapa': 'Colocado na sala redonda mais a oeste (ao fundo). Posição: Proposta.',
}
