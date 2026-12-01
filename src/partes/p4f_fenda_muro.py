# Muro de pedra na encosta, fenda estreita e caminho entre rochedos (aprovado 23/11/2026).
# Traçado ilustrativo / Proposta. Não bloqueia a ponte do píer nem a rua (x >= 210).
# Sem monstros neste caminho; eles só aparecem a partir da entrada da montanha (boca).

from shapely.geometry import LineString, box, Point

STONE, STONE2, STONE3 = '#8a8174', '#6f6759', '#9a9284'
FLOOR = '#7a7064'
ROCK = '#5a554c'
ROCK2 = '#6a655c'

mx, esp = MURO_ENCOSTA_X, MURO_ENCOSTA_ESP
y0, y1 = MURO_ENCOSTA_Y0, MURO_ENCOSTA_Y1
fy, fw = FENDA_Y, FENDA_LARGURA
x0, x1 = mx - esp / 2.0, mx + esp / 2.0
# muro alto de pedra, em trechos (norte da fenda; entre fenda e vão dos trilhos; sul do vão)
# A fenda (rachadura) é a entrada dos jogadores. Os trilhos passam num vão baixo AO LADO, não pela fenda.
WH_MURO = 11.2
ty, tw, th = TRILHO_FENDA_Y, TRILHO_FENDA_LARGURA, TRILHO_FENDA_H
segs_muro = (
    (y0, ty - tw / 2.0),
    (ty + tw / 2.0, fy - fw / 2.0),
    (fy + fw / 2.0, y1),
)
for ya, yb in segs_muro:
    if yb <= ya + 0.2:
        continue
    S(rect(x0, ya, x1, yb), 0, WH_MURO, STONE, 'montanha', 'muro_encosta_montanha')
    S(rect(x0 - 0.4, ya, x1 + 0.4, yb), WH_MURO, WH_MURO + 1.3, STONE2, 'montanha', 'muro_encosta_montanha')
    # coroamento irregular (bloco a bloco)
    y = ya + 0.4
    while y < yb - 1.2:
        w = 1.6 + ((int(y * 10) % 7) * 0.15)
        h = 1.1 + ((int(y * 3) % 5) * 0.25)
        S(rect(x0 - 0.2, y, x1 + 0.2, min(yb, y + w)), WH_MURO + 1.3, WH_MURO + 1.3 + h,
          STONE if int(y) % 2 == 0 else STONE3, 'montanha', 'muro_encosta_montanha')
        y += w + 0.25
# lintel do vão dos trilhos (baixo, ao lado da fenda; não é porta de jogador)
S(rect(x0, ty - tw / 2.0, x1, ty + tw / 2.0), th, WH_MURO, STONE, 'montanha', 'muro_encosta_montanha')
S(rect(x0 - 0.4, ty - tw / 2.0 - 0.15, x1 + 0.4, ty + tw / 2.0 + 0.15), WH_MURO, WH_MURO + 1.3, STONE2, 'montanha', 'muro_encosta_montanha')
S(rect(x0 - 0.2, ty - tw / 2.0, x1 + 0.2, ty + tw / 2.0), 0, 0.25, FLOOR, 'montanha', 'patio_mineiros')
# faces / juntas da muralha
for y in range(int(y0) + 2, int(y1), 4):
    if fy - fw / 2.0 - 0.6 < y < fy + fw / 2.0 + 0.6:
        continue
    if ty - tw / 2.0 - 0.4 < y < ty + tw / 2.0 + 0.4:
        continue
    S(rect(x1 - 0.25, y, x1 + 0.15, y + 2.2), 2.0, 8.5, '#2b2620', 'montanha', 'muro_encosta_montanha')
    S(rect(x0 - 0.15, y + 1, x0 + 0.25, y + 3.0), 2.0, 8.5, '#2b2620', 'montanha', 'muro_encosta_montanha')

# rachadura: vão estreito, um pouco torto, não é porta formal
# piso na fenda
S(rect(x0 - 0.3, fy - fw / 2.0, x1 + 0.3, fy + fw / 2.0), 0, 0.35, FLOOR, 'montanha', 'fenda_muro_montanha')
# lábios irregulares da rachadura (pedras quebradas)
for side, ox in ((-1, x0), (1, x1 - 0.5)):
    for k, dz in enumerate((0.0, 2.8, 5.8, 8.4)):
        oy = -0.35 + (k % 2) * 0.25 * side
        S(rect(ox, fy - fw / 2.0 + oy, ox + 0.5, fy + fw / 2.0 + oy),
          dz, min(WH_MURO, dz + 3.2), STONE2, 'montanha', 'fenda_muro_montanha')
# teto da fenda mais baixo, como fenda na pedra (não um arco de porta)
S(rect(x0, fy - fw / 2.0 - 0.15, x1, fy + fw / 2.0 + 0.15), 7.6, WH_MURO + 1.3, STONE2, 'montanha', 'fenda_muro_montanha')

# caminho entre rochedos: piso + paredes altas dos dois lados
ls = LineString(CAMINHO_ROCHEDO)
piso = ls.buffer(2.4, cap_style=2, join_style=2)
for g in polys(piso):
    S(list(g.exterior.coords)[:-1], 0, 0.4, FLOOR, 'montanha', 'caminho_rochedo_montanha')
# paredes de rocha (cânion)
shell = ls.buffer(3.5, cap_style=2, join_style=2).difference(ls.buffer(2.45, cap_style=2, join_style=2))
# não tapar a fenda nem a boca
shell = shell.difference(box(x0 - 0.5, fy - 2.0, x1 + 1.5, fy + 2.0))
# folga também no vão dos trilhos, ao lado da fenda
shell = shell.difference(box(x0 - 1.2, ty - tw / 2.0 - 1.2, x1 + 1.8, ty + tw / 2.0 + 1.2))
shell = shell.difference(Point(188, 478).buffer(5.0))
for g in polys(shell):
    h = 8.5 + (abs(g.centroid.x + g.centroid.y) % 5) * 0.5
    S(list(g.exterior.coords)[:-1], 0.4, 0.4 + h, ROCK if int(g.centroid.x) % 2 == 0 else ROCK2,
      'montanha', 'caminho_rochedo_montanha')
# pedras soltas / rochedos extras nas bordas (ilustrativo)
for i, (x, y) in enumerate(CAMINHO_ROCHEDO[1:-1]):
    side = 1 if i % 2 == 0 else -1
    # deslocar perpendicular simples alternado
    if i + 1 < len(CAMINHO_ROCHEDO):
        x2, y2 = CAMINHO_ROCHEDO[i + 1]
        dx, dy = x2 - x, y2 - y
        lng = (dx * dx + dy * dy) ** 0.5 or 1
        nx, ny = -dy / lng, dx / lng
        rx, ry = x + nx * side * 4.2, y + ny * side * 4.2
        r = 1.6 + (i % 3) * 0.4
        hh = 5.5 + (i % 4) * 0.8
        S(circ(rx, ry, r, 8), 0, hh * 0.55, ROCK, 'montanha', 'caminho_rochedo_montanha')
        S(circ(rx, ry, r * 0.75, 8), hh * 0.55, hh, ROCK2, 'montanha', 'caminho_rochedo_montanha')

print('muro da encosta + fenda + caminho entre rochedos:',
      round(CAMINHO_ROCHEDO_LEN, 1), 'm (mínimo aprovado: 50 m); fenda em',
      (round(FENDA_X, 1), FENDA_Y), 'largura', FENDA_LARGURA, 'm')

if 'places' in dir() and 'caminho_rochedo_montanha' in places:
    places['caminho_rochedo_montanha']['mapa'] = (
        places['caminho_rochedo_montanha']['mapa'].rsplit('o comprimento exato', 1)[0]
        + f'O traçado ilustrativo mede {CAMINHO_ROCHEDO_LEN:.1f} m (mínimo aprovado: 50 m).'
    )
