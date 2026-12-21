# 21/12/2026 — aprovado pelo Vinicyus: ponte bem grande de madeira rústica cruzando o rio na margem leste
# (entre a 3ª e a 4ª torre) e 8 torres de vigia de madeira rústica na margem da Floresta do leste,
# com 1 Goblin Arqueiro (Rank D) em cima de cada torre. Posições seguem as marcas dele no mapa (posição exata: Proposta).
import math as _mtp
import numpy as _nptp
from shapely.geometry import LineString as _LS, Point as _PT
from shapely.ops import unary_union as _uu

def _cr_pt(P, n=30):
    P = [P[0]] + list(P) + [P[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = [_nptp.array(q, float) for q in P[i-1:i+3]]
        for t in _nptp.linspace(0, 1, n, endpoint=False):
            t2, t3 = t*t, t*t*t
            out.append(tuple(0.5*((2*p1) + (-p0+p2)*t + (2*p0-5*p1+4*p2-p3)*t2 + (-p0+3*p1-3*p2+p3)*t3)))
    out.append(tuple(map(float, P[-2]))); return out
_RP_PT = [(300, -2110), (470, -2110), (560, -2105), (760, -2060), (1000, -1980), (1250, -1880), (1450, -1790),
          (1650, -1660), (1800, -1470), (1900, -1340), (2050, -1290), (2250, -1265), (2450, -1240), (2620, -1140),
          (2760, -960), (2840, -720), (2860, -450), (2840, -180), (2870, 80), (2840, 330), (2800, 600)]
_C_PT = _LS(_cr_pt(_RP_PT)).simplify(1.5)
_L_PT = _C_PT.length

def _frame_pt(s):
    p = _C_PT.interpolate(s); p2 = _C_PT.interpolate(min(_L_PT, s + 2)); p1 = _C_PT.interpolate(max(0, s - 2))
    dx, dy = p2.x - p1.x, p2.y - p1.y; n = math.hypot(dx, dy)
    tx, ty = dx / n, dy / n
    nx, ny = -ty, tx
    d_foz = _L_PT - s
    w = 50 + 6*math.sin(s/420.0)
    if d_foz < 420: w = w + 35*(1 - d_foz/420.0)**1.3
    A = _PT(p.x + nx*(w + 8), p.y + ny*(w + 8)); B = _PT(p.x - nx*(w + 8), p.y - ny*(w + 8))
    ref = _PT(2000, -400)
    if A.distance(ref) <= B.distance(ref):
        return p, (tx, ty), (nx, ny), w
    return p, (tx, ty), (-nx, -ny), w

def _na_margem(s, dentro=13.0):
    p, t, nrm, w = _frame_pt(s)
    return (p.x + nrm[0]*(w + 8 + dentro), p.y + nrm[1]*(w + 8 + dentro)), t

_S_TORRES = [4260, 4050, 3830, 3570, 3120, 2760, 2400, 2090]
_S_PONTE = 3700
TORRES_VIGIA = []
for _i, _s in enumerate(_S_TORRES, 1):
    _pos, _t = _na_margem(_s)
    TORRES_VIGIA.append((_i, _pos, _t))

_pp, _pt_, _pn, _pw = _frame_pt(_S_PONTE)
_bx0 = (_pp.x + _pn[0]*(_pw + 22), _pp.y + _pn[1]*(_pw + 22))
_bx1 = (_pp.x - _pn[0]*(_pw + 22), _pp.y - _pn[1]*(_pw + 22))
PONTE_GRANDE = (_bx0, _bx1)
_eixo = _LS([_bx0, _bx1])
_vx, _vy = -(_bx1[1]-_bx0[1])/_eixo.length, (_bx1[0]-_bx0[0])/_eixo.length

def _rot_rect(cx, cy, hx, hy, ux, uy):
    vx, vy = -uy, ux
    return [(cx + ux*hx + vx*hy, cy + uy*hx + vy*hy), (cx + ux*hx - vx*hy, cy + uy*hx - vy*hy),
            (cx - ux*hx - vx*hy, cy - uy*hx - vy*hy), (cx - ux*hx + vx*hy, cy - uy*hx + vy*hy)]

_limpar = [_PT(*t[1]).buffer(15) for t in TORRES_VIGIA]
_limpar.append(_eixo.buffer(17, cap_style=2))
_limpar.append(_PT(*_bx0).buffer(22))
_limpar_u = _uu(_limpar).buffer(0)
_antes_pt = len(solids); _keep = []
for _sld in solids:
    if _sld['properties'].get('k') == 'arvores' and _sld['properties'].get('p') == 'floresta':
        _c = _sld['geometry']['coordinates'][0]
        _cx = sum((c[0]/MX) + OX for c in _c[:-1]) / (len(_c) - 1); _cy = sum((c[1]/MY) + OY for c in _c[:-1]) / (len(_c) - 1)
        if _limpar_u.contains(_PT(_cx, _cy)):
            continue
    _keep.append(_sld)
solids[:] = _keep
_removidas_pt = _antes_pt - len(solids)

for _i, _pos, _t in TORRES_VIGIA:
    FG(_PT(*_pos).buffer(11, 16), 'trilha', 'torres_vigia')
FG(_PT(*_bx0).buffer(20, 20), 'trilha', 'ponte_grande_madeira')

def _torre(i, pos, t):
    x, y = pos
    ux, uy = t
    vx, vy = -uy, ux
    a = 3.1
    H = 13.0
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = x + ux*a*sx + vx*a*sy, y + uy*a*sx + vy*a*sy
            S(circ(px, py, 0.75, 8), 0, H + 0.3, '#52361f', 'predios', 'torres_vigia')
    for z0 in (3.6, 7.4, 11.0):
        S(_rot_rect(x, y, a + 0.8, a + 0.8, ux, uy), z0, z0 + 0.45, '#6b4726', 'predios', 'torres_vigia')
    for (z0, z1) in ((0.6, 3.6), (4.0, 7.4), (7.8, 11.0)):
        for side in (-1, 1):
            cx, cy = x + vx*a*side, y + vy*a*side
            for d in (-1, 1):
                seg = _LS([(cx - ux*a*d, cy - uy*a*d), (cx + ux*a*d, cy + uy*a*d)])
                SG(seg.buffer(0.22, cap_style=2), z0, z1, '#7a5330', 'predios', 'torres_vigia')
            cx, cy = x + ux*a*side, y + uy*a*side
            for d in (-1, 1):
                seg = _LS([(cx - vx*a*d, cy - vy*a*d), (cx + vx*a*d, cy + vy*a*d)])
                SG(seg.buffer(0.22, cap_style=2), z0, z1, '#7a5330', 'predios', 'torres_vigia')
    S(_rot_rect(x, y, a + 1.9, a + 1.9, ux, uy), H, H + 0.6, '#9a6b3c', 'predios', 'torres_vigia')
    R = a + 1.7
    for k in range(20):
        ang = 2*math.pi*k/20
        lx, ly = math.cos(ang), math.sin(ang)
        if lx*ux + ly*uy < -0.85:
            continue
        px, py = x + lx*R, y + ly*R
        S(circ(px, py, 0.36, 6), H + 0.6, H + 2.3 + (0.5 if k % 2 == 0 else 0), '#6a4525', 'predios', 'torres_vigia')
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = x + ux*(a+1.2)*sx + vx*(a+1.2)*sy, y + uy*(a+1.2)*sx + vy*(a+1.2)*sy
            S(circ(px, py, 0.32, 6), H + 0.6, H + 4.6, '#5e3d20', 'predios', 'torres_vigia')
    for k, (rr, c) in enumerate(((a + 2.6, '#b08a45'), (a + 1.6, '#c09a52'), (a + 0.7, '#a57f3c'))):
        S(circ(x, y, rr, 8, k*0.3), H + 4.5 + k*0.8, H + 5.3 + k*0.8, c, 'predios', 'torres_vigia')
    bx, by = x - ux*(a + 1.6), y - uy*(a + 1.6)
    ex, ey = x - ux*(a + 8.5), y - uy*(a + 8.5)
    passos = 9
    for k in range(passos):
        f0, f1 = k/passos, (k+1)/passos
        sx0, sy0 = ex + (bx-ex)*f0, ey + (by-ey)*f0
        sx1, sy1 = ex + (bx-ex)*f1, ey + (by-ey)*f1
        SG(_LS([(sx0, sy0), (sx1, sy1)]).buffer(1.0, cap_style=2), H*f0, H*f1 + 0.3, '#8a5f35', 'predios', 'torres_vigia')
    # Goblin Arqueiro no topo (1 por torre)
    gx, gy = x + ux*0.8, y + uy*0.8
    S(circ(gx, gy, 0.75, 8), H + 0.6, H + 2.1, '#5f8f3a', 'predios', 'torres_vigia')
    S(circ(gx, gy, 0.5, 8), H + 2.1, H + 2.9, '#78a84a', 'predios', 'torres_vigia')
    arco = _LS([(gx + ux*0.8 + vx*1.0, gy + uy*0.8 + vy*1.0), (gx + ux*1.3, gy + uy*1.3), (gx + ux*0.8 - vx*1.0, gy + uy*0.8 - vy*1.0)])
    SG(arco.buffer(0.14, cap_style=2), H + 1.0, H + 2.6, '#4a2f18', 'predios', 'torres_vigia')

for _i, _pos, _t in TORRES_VIGIA:
    _torre(_i, _pos, _t)

_LARG = 18.0
_nb = 16
def _deck_z(f):
    return 5.0 + 2.2*math.sin(math.pi*f)
for k in range(1, _nb, 2):
    f = k/_nb
    cx, cy = _bx0[0] + (_bx1[0]-_bx0[0])*f, _bx0[1] + (_bx1[1]-_bx0[1])*f
    for side in (-1, 1):
        px, py = cx + _vx*(_LARG/2 - 1.2)*side, cy + _vy*(_LARG/2 - 1.2)*side
        S(circ(px, py, 1.5, 8), -1.0, _deck_z(f) - 0.6, '#4f331c', 'ponte', 'ponte_grande_madeira')
    SG(_LS([(cx + _vx*_LARG/2, cy + _vy*_LARG/2), (cx - _vx*_LARG/2, cy - _vy*_LARG/2)]).buffer(0.8, cap_style=2), _deck_z(f) - 1.4, _deck_z(f) - 0.5, '#5e3d20', 'ponte', 'ponte_grande_madeira')
for k in range(_nb):
    f0, f1 = k/_nb, (k+1)/_nb
    a0 = (_bx0[0] + (_bx1[0]-_bx0[0])*f0, _bx0[1] + (_bx1[1]-_bx0[1])*f0)
    a1 = (_bx0[0] + (_bx1[0]-_bx0[0])*f1, _bx0[1] + (_bx1[1]-_bx0[1])*f1)
    z = (_deck_z(f0) + _deck_z(f1))/2
    SG(_LS([a0, a1]).buffer(_LARG/2, cap_style=2), z - 0.7, z, '#8a5a30' if k % 2 == 0 else '#94643a', 'ponte', 'ponte_grande_madeira')
    for side in (-1, 1):
        r0 = (a0[0] + _vx*(_LARG/2 - 0.4)*side, a0[1] + _vy*(_LARG/2 - 0.4)*side)
        r1 = (a1[0] + _vx*(_LARG/2 - 0.4)*side, a1[1] + _vy*(_LARG/2 - 0.4)*side)
        SG(_LS([r0, r1]).buffer(0.35, cap_style=2), z + 1.2, z + 1.6, '#6b4726', 'ponte', 'ponte_grande_madeira')
        SG(_LS([r0, r1]).buffer(0.18, cap_style=2), z + 0.5, z + 0.8, '#7a5330', 'ponte', 'ponte_grande_madeira')
        if k % 2 == 0:
            S(circ(r0[0], r0[1], 0.45, 6), z, z + 1.9, '#5e3d20', 'ponte', 'ponte_grande_madeira')
for (hx, hy), f in ((_bx0, 0.0), (_bx1, 1.0)):
    z = _deck_z(f)
    for side in (-1, 1):
        px, py = hx + _vx*(_LARG/2 + 1.2)*side, hy + _vy*(_LARG/2 + 1.2)*side
        S(circ(px, py, 1.3, 8), 0, z + 9.0, '#52361f', 'ponte', 'ponte_grande_madeira')
        S(circ(px, py, 1.7, 8), z + 6.2, z + 7.4, '#b8a98f', 'ponte', 'ponte_grande_madeira')
        S(circ(px, py, 0.8, 6), z + 9.0, z + 10.2, '#e8741f', 'efeito', 'ponte_grande_madeira')
    SG(_LS([(hx + _vx*(_LARG/2 + 1.2), hy + _vy*(_LARG/2 + 1.2)), (hx - _vx*(_LARG/2 + 1.2), hy - _vy*(_LARG/2 + 1.2))]).buffer(0.9, cap_style=2), z + 7.6, z + 9.0, '#6b4726', 'ponte', 'ponte_grande_madeira')

print('ponte grande e torres: torres', [(i, round(p[0]), round(p[1])) for i, p, t in TORRES_VIGIA],
      'ponte', (round(_bx0[0]), round(_bx0[1])), (round(_bx1[0]), round(_bx1[1])), 'centro', (round(_pp.x), round(_pp.y)),
      'arvores removidas', _removidas_pt)

places['ponte_grande_madeira'] = {
    'nome': 'Ponte grande de madeira (rio, Floresta do leste)', 'status': 'Parcial / com ressalva',
    'onde': 'Cruza o rio no meio do trecho leste, entre a 3ª e a 4ª torre de vigia, ligando a margem da Floresta do leste à margem leste do rio.',
    'oque': 'Aprovado em 21/12/2026: ponte bem grande de madeira rústica (“a ponte vai ser de madeira também”), larga e imponente. O que existe do outro lado do rio não foi definido.',
    'notas': 'Local marcado pelo Vinicyus com um risco marrom no mapa 3D. Posição exata, medidas e visual: Proposta minha.',
    'mapa': 'Visual Proposta: tabuleiro largo de pranchões com leve arco, grandes troncos cravados no rio, guarda-corpos de troncos e pórticos com totens e tochas nas duas cabeceiras.',
}
places['torres_vigia'] = {
    'nome': '8 torres de vigia de madeira rústica (Goblin Arqueiro)', 'status': 'Parcial / com ressalva',
    'onde': 'Margem do rio na borda da Floresta do leste: 5 ao longo da margem leste (de norte a sul; a 3ª logo ao norte da ponte e a 4ª logo ao sul) e 3 ao longo da margem sul, indo para oeste.',
    'oque': 'Aprovado em 21/12/2026: 8 torres de vigia de madeira rústica, com 1 Goblin Arqueiro (Rank D) em cima de cada torre (8 no total).',
    'notas': 'Locais marcados pelo Vinicyus com 8 marcas roxas no mapa 3D. Posições exatas e visual: Proposta minha.',
    'mapa': 'Visual Proposta: 4 troncos com travessas em X, plataforma elevada com paliçada, cobertura rústica, escada de acesso e um Goblin Arqueiro com arco no topo.',
}
