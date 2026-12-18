# Lago ao sul da montanha e rio que desagua no mar (18/12/2026, palavras do Vinicyus: “e esse azul, vai ser um rio que desagua no mar”
# e “com um laguinho ali do lado da montanha”). Existência e percurso geral aprovados; traçado exato, larguras e ponte: Proposta minha.
import numpy as np
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union
SERRA_LAGO = SERRA_BASE if 'SERRA_BASE' in globals() else SERRA
M = SERRA_LAGO
FL = FLORESTA
def cr(P, n=30, closed=False):
    P = list(P)
    P = ([P[-1]] + P + [P[0], P[1]]) if closed else ([P[0]] + P + [P[-1]])
    out = []
    for i in range(1, len(P)-2):
        p0, p1, p2, p3 = [np.array(p, float) for p in P[i-1:i+3]]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t*t, t*t*t
            out.append(tuple(0.5*((2*p1) + (-p0+p2)*t + (2*p0-5*p1+4*p2-p3)*t2 + (-p0+3*p1-3*p2+p3)*t3)))
    out.append(tuple(map(float, P[-2])))
    return out
foot = []
for x in range(-840, -39, 40):
    v = M.intersection(LineString([(x, -3000), (x, 3000)]))
    foot.append((x, v.bounds[1] + 12))
LAGO_PTS = foot + [(-20, -800), (60, -1000), (170, -1250), (330, -1500), (405, -1720), (420, -1900), (400, -2030),
                   (330, -2130), (180, -2200), (0, -2215), (-200, -2170), (-400, -2040), (-580, -1850), (-730, -1620),
                   (-830, -1400), (-860, -1200)]
LAGO = Polygon(cr(LAGO_PTS, closed=True)).buffer(0)
RIO_PTS = [(300, -2110), (470, -2110), (560, -2105), (760, -2060), (1000, -1980), (1250, -1880), (1450, -1790),
           (1650, -1660), (1800, -1470), (1900, -1340), (2050, -1290), (2250, -1265), (2450, -1240), (2620, -1140),
           (2760, -960), (2840, -720), (2860, -450), (2840, -180), (2870, 80), (2840, 330), (2800, 600)]
RIO_C = LineString(cr(RIO_PTS)).simplify(1.5)
def meia_largura(s):
    # s em metros ao longo do rio; 50 m de meia largura no corpo, alargando na foz
    L = RIO_C.length
    d_foz = L - s
    w = 50 + 6*np.sin(s/420.0)
    if d_foz < 420: w = w + 35*(1 - d_foz/420.0)**1.3
    return w

def rio_poly(linha, extra=0.0):
    L = linha.length
    ss = np.linspace(0, L, 500)
    left, right = [], []
    for s_ in ss:
        p = linha.interpolate(float(s_))
        p2 = linha.interpolate(min(L, float(s_) + 2)); p1 = linha.interpolate(max(0, float(s_) - 2))
        dx, dy = p2.x - p1.x, p2.y - p1.y; n = (dx*dx + dy*dy) ** 0.5
        nx, ny = -dy / n, dx / n
        w = float(meia_largura(s_)) + extra
        left.append((p.x + nx*w, p.y + ny*w)); right.append((p.x - nx*w, p.y - ny*w))
    return Polygon(left + right[::-1]).buffer(0)
RIO = rio_poly(RIO_C)
print('rio dentro floresta m2', round(RIO.intersection(FL).area), 'dist min floresta', round(RIO.distance(FL)))
print('lago x serra', round(LAGO.intersection(M).area))

# margem suave (tom mais claro) em volta do lago e do rio
MARGEM_LAGO = LAGO.buffer(9, join_style=1)
MARGEM_RIO = rio_poly(RIO_C, 8)
AGUA_TUDO = unary_union([LAGO, RIO])
MARGEM = unary_union([MARGEM_LAGO, MARGEM_RIO]).difference(M)   # a montanha cobre a margem norte do lago
FG(MARGEM, 'margem_agua', 'lago_sul')
FG(LAGO, 'agua', 'lago_sul')
FG(RIO, 'agua', 'rio_sul')
# recorta a faixa de areia e a água rasa na foz, para o rio desaguar direto no mar
_foz = RIO.buffer(2)
for _f in flats:
    if _f['properties'].get('k') in ('areia', 'raso') and _f['properties'].get('p') in ('praia', 'mar'):
        _rings = _f['geometry']['coordinates']
        _poly = Polygon([((c[0] / MX) + OX, (c[1] / MY) + OY) for c in _rings[0]]).buffer(0)
        if _poly.intersects(_foz) and _poly.bounds[2] > 2600 and _poly.bounds[0] < 2950:
            _novo = _poly.difference(_foz).buffer(0)
            _g = max(polys(_novo), key=lambda g: g.area)
            _f['geometry']['coordinates'] = [ring(list(_g.exterior.coords)[:-1])] + [ring(list(i.coords)[:-1]) for i in _g.interiors]
            print('foz: recortado', _f['properties']['k'])
# árvores soltas que cairiam dentro da água (o lago e o rio ficam fora da floresta)
_agua_arv = AGUA_TUDO.union(MARGEM).buffer(2)
_antes = len(solids); _fora = []
for _s in solids:
    if _s['properties'].get('k') == 'arvores':
        _c = _s['geometry']['coordinates'][0]
        _cx = sum((c[0] / MX) + OX for c in _c[:-1]) / (len(_c) - 1); _cy = sum((c[1] / MY) + OY for c in _c[:-1]) / (len(_c) - 1)
        if _agua_arv.contains(Point(_cx, _cy)):
            continue
    _fora.append(_s)
solids[:] = _fora
print('lago/rio: árvores soltas retiradas da água', _antes - len(solids))
# ponte simples no cruzamento com a estrada norte–sul (estrada x 510..562), por volta de y -2110. Visual: Proposta minha.
_ponte_y = RIO_C.intersection(LineString([(536, -3000), (536, 1000)]))
_py = _ponte_y.y if _ponte_y.geom_type == 'Point' else list(_ponte_y.geoms)[0].y
from shapely.geometry import MultiPoint
_corr = RIO.union(MARGEM).buffer(1).intersection(box(500, _py - 200, 572, _py + 200))
_by0, _by1 = _corr.bounds[1] - 8, _corr.bounds[3] + 8
_lat = RIO.intersection(LineString([(300, _py), (800, _py)]))
_bx0, _bx1 = 505, 567   # muretas só na largura da ponte
S(rect(508, _by0, 564, _by1), 0.3, 1.0, '#cdbf9f', 'ponte', 'ponte_rio_sul')          # tabuleiro: a estrada passa por cima
S(rect(_bx0, _by0, _bx1, _by0 + 3), 0.3, 2.0, '#8d8474', 'ponte', 'ponte_rio_sul')   # mureta sul
S(rect(_bx0, _by1 - 3, _bx1, _by1), 0.3, 2.0, '#8d8474', 'ponte', 'ponte_rio_sul')   # mureta norte
PONTE_RIO_Y = _py
print('lago: largura', round(LAGO.bounds[2] - LAGO.bounds[0]), 'm; sul em y', round(LAGO.bounds[1]), '; rio', round(RIO_C.length), 'm; ponte em y', round(_py), 'x', round(_bx0), round(_bx1))
