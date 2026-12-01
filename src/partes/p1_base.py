# Gera data.js do mapa 3D da cidade inicial (coordenadas locais fictícias, 1 unidade = 1 m)
import json, math, random, base64, openpyxl
random.seed(7)
OUT = '/workspace/jogo/mapa3d/data.js'
XLSX = '/workspace/jogo/design_jogo.xlsx'
MX, MY = 1/111320.0, 1/110574.0
OX, OY = 335, 275  # centro da cidade -> lon/lat 0,0
def ll(x, y): return [round((x-OX)*MX, 8), round((y-OY)*MY, 8)]
def ring(pts):
    r = [ll(x, y) for x, y in pts]; r.append(r[0]); return r
def rect(x0, y0, x1, y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def circ(cx, cy, r, n=8, rot=0.0):
    return [(cx+r*math.cos(rot+2*math.pi*i/n), cy+r*math.sin(rot+2*math.pi*i/n)) for i in range(n)]
def blob(cx, cy, rx, ry, n=22, j=0.18, seed=1):
    rnd = random.Random(seed)
    return [(cx+rx*(1+rnd.uniform(-j,j))*math.cos(2*math.pi*i/n), cy+ry*(1+rnd.uniform(-j,j))*math.sin(2*math.pi*i/n)) for i in range(n)]

from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union
from shapely.prepared import prep

# ---------------- geometria ----------------
solids = []   # fill-extrusion
flats = []    # fill / line
def S(poly, base, top, color, layer, place, holes=None, a=0):
    g = [ring(poly)] + ([ring(h) for h in holes] if holes else [])
    p = {'b': round(base, 2), 't': round(top, 2), 'c': color, 'k': layer, 'p': place}
    if a: p['a'] = a
    solids.append({'type': 'Feature', 'properties': p, 'geometry': {'type': 'Polygon', 'coordinates': g}})
def F(poly, kind, place, holes=None, color=None, a=0):
    g = [ring(poly)] + ([ring(h) for h in holes] if holes else [])
    p = {'k': kind, 'p': place}
    if color: p['c'] = color
    if a: p['a'] = a
    flats.append({'type': 'Feature', 'properties': p, 'geometry': {'type': 'Polygon', 'coordinates': g}})
def polys(geom):
    if geom.is_empty: return []
    if isinstance(geom, Polygon): return [geom]
    return [g for g in getattr(geom, 'geoms', []) if isinstance(g, Polygon) and not g.is_empty]
def SG(geom, base, top, color, layer, place, a=0):
    for g in polys(geom):
        S(list(g.exterior.coords)[:-1], base, top, color, layer, place, holes=[list(i.coords)[:-1] for i in g.interiors], a=a)
def FG(geom, kind, place, color=None, a=0):
    for g in polys(geom):
        F(list(g.exterior.coords)[:-1], kind, place, holes=[list(i.coords)[:-1] for i in g.interiors], color=color, a=a)
WALL, ROOF, ROOF2, STONE, MARBLE = '#f3eee2', '#c4643c', '#b25534', '#a59c8a', '#fbf8f1'
def gable(x0, y0, x1, y1, h, place, color=ROOF, steps=4, rise=5.0, layer='predios', axis=None):
    w, d = x1-x0, y1-y0
    ax = axis or ('x' if w >= d else 'y')  # cumeeira ao longo do eixo maior
    for i in range(steps):
        f = i/steps*0.5
        c = color if i % 2 == 0 else ROOF2
        if ax == 'x': S(rect(x0-0.6, y0+d*f-0.6*(i == 0), x1+0.6, y1-d*f+0.6*(i == 0)), h+rise*i/steps, h+rise*(i+1)/steps, c, layer, place)
        else: S(rect(x0+w*f-0.6*(i == 0), y0-0.6, x1-w*f+0.6*(i == 0), y1+0.6), h+rise*i/steps, h+rise*(i+1)/steps, c, layer, place)
def house(x0, y0, x1, y1, h, place, wall=WALL, roof=ROOF, layer='predios', rise=None):
    S(rect(x0, y0, x1, y1), 0, h, wall, layer, place)
    gable(x0, y0, x1, y1, h, place, roof, rise=rise or min(x1-x0, y1-y0)*0.35, layer=layer)
def columns_rect(x0, y0, x1, y1, sp, r, base, top, place, layer='predios', sides='nsew', color=MARBLE):
    def line(ax, ay, bx, by):
        n = max(1, int(math.hypot(bx-ax, by-ay)/sp))
        for i in range(n+1):
            t = i/n; S(circ(ax+(bx-ax)*t, ay+(by-ay)*t, r, 8), base, top, color, layer, place)
    if 's' in sides: line(x0, y0, x1, y0)
    if 'n' in sides: line(x0, y1, x1, y1)
    if 'w' in sides: line(x0, y0, x0, y1)
    if 'e' in sides: line(x1, y0, x1, y1)

