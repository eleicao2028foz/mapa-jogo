# --- Phótios, o mágico que ensina a Luz / Lux (aprovado em 17/12/2026) ---
# Parado no centro da praça redonda do caminho central (o trevo, centro 536, 260; ilha de grama de raio 15 m).
# Visual aprovado em 18/12/2026: mistura de bobo da corte com mágico
# (substitui a proposta anterior de túnica azul, chapéu pontudo e cajado):
# gorro de bobo da corte com pontas coloridas e guizos, roupa xadrez colorida,
# capa de mágico e cajado mágico com ponta brilhante.
import math as _m
PHX, PHY = 536.0, 260.0
def _pie(cx, cy, r0, r1, a0, a1, n=4):
    pts = [(cx + r1*_m.cos(_m.radians(a0 + (a1-a0)*i/n)), cy + r1*_m.sin(_m.radians(a0 + (a1-a0)*i/n))) for i in range(n+1)]
    if r0 <= 0.001:
        return [(cx, cy)] + pts
    return pts + [(cx + r0*_m.cos(_m.radians(a1 - (a1-a0)*i/n)), cy + r0*_m.sin(_m.radians(a1 - (a1-a0)*i/n))) for i in range(n+1)]
_JP = ['#d62828', '#f2c230', '#2a9d4a', '#7b3fb5']   # vermelho, amarelo, verde, roxo
S(circ(PHX, PHY, 1.1, 14), 0, 0.25, '#b9ad92', 'predios', 'photios')                 # base de pedra
# sapatos de bobo (pontas viradas)
S(rect(PHX - 0.55, PHY - 0.75, PHX - 0.1, PHY + 0.05), 0.25, 0.45, '#7b3fb5', 'predios', 'photios')
S(rect(PHX + 0.1, PHY - 0.75, PHX + 0.55, PHY + 0.05), 0.25, 0.45, '#d62828', 'predios', 'photios')
# capa de mágico nas costas (norte), roxo escuro com barra dourada
S(rect(PHX - 0.85, PHY + 0.45, PHX + 0.85, PHY + 0.62), 0.55, 2.45, '#3b1f6b', 'predios', 'photios')
S(rect(PHX - 0.85, PHY + 0.44, PHX + 0.85, PHY + 0.63), 0.55, 0.72, '#f2c230', 'predios', 'photios')
# roupa xadrez de bobo da corte: 6 gomos × 4 faixas alternadas
for _b in range(4):
    _z0 = 0.45 + _b * 0.46
    for _k in range(6):
        S(_pie(PHX, PHY, 0, 0.78, 60*_k, 60*(_k+1)), _z0, _z0 + 0.46, _JP[(_k + _b) % 4], 'predios', 'photios')
# gola larga de bobo (babado) em gomos alternados
for _k in range(8):
    S(_pie(PHX, PHY, 0.3, 0.95, 45*_k, 45*(_k+1)), 2.29, 2.42, '#f4efe2' if _k % 2 == 0 else '#d62828', 'predios', 'photios')
# braços: mangas xadrez
S(rect(PHX - 0.98, PHY - 0.2, PHX - 0.72, PHY + 0.2), 1.75, 2.25, '#2a9d4a', 'predios', 'photios')
S(rect(PHX - 0.98, PHY - 0.2, PHX - 0.72, PHY + 0.2), 1.25, 1.75, '#f2c230', 'predios', 'photios')
S(rect(PHX + 0.72, PHY - 0.2, PHX + 0.98, PHY + 0.2), 1.75, 2.25, '#7b3fb5', 'predios', 'photios')
S(rect(PHX + 0.72, PHY - 0.2, PHX + 0.98, PHY + 0.2), 1.25, 1.75, '#d62828', 'predios', 'photios')
# cabeça
S(circ(PHX, PHY, 0.34, 10), 2.42, 3.05, '#e8c9a0', 'predios', 'photios')
# gorro de bobo da corte: faixa, copa em gomos coloridos e 3 pontas caídas com guizos
S(circ(PHX, PHY, 0.42, 12), 2.98, 3.18, '#f2c230', 'predios', 'photios')
for _k in range(6):
    S(_pie(PHX, PHY, 0, 0.38, 60*_k, 60*(_k+1)), 3.18, 3.55 - 0.04*_k % 0.1, _JP[_k % 4], 'predios', 'photios')
_pontas = [(200, '#d62828'), (90, '#7b3fb5'), (-20, '#2a9d4a')]
for _ang, _cor in _pontas:
    _ax, _ay = _m.cos(_m.radians(_ang)), _m.sin(_m.radians(_ang))
    for _i in range(5):
        _t = _i / 4
        _px, _py = PHX + _ax * (0.2 + 1.0*_t), PHY + _ay * (0.2 + 1.0*_t)
        _pz = 3.55 + 0.35*_m.sin(_m.pi*_t) - 0.55*_t
        S(circ(_px, _py, 0.2 - 0.13*_t, 8), _pz - 0.16, _pz + 0.16, _cor, 'predios', 'photios')
    _bx, _by = PHX + _ax * 1.25, PHY + _ay * 1.25
    S(circ(_bx, _by, 0.13, 8), 2.82, 3.08, '#ffd34d', 'predios', 'photios')   # guizo
# cajado mágico (à direita), com ponta brilhante e estrela
S(rect(PHX + 0.98, PHY - 0.07, PHX + 1.12, PHY + 0.07), 0.25, 4.3, '#5a3a8a', 'predios', 'photios')
S(circ(PHX + 1.05, PHY, 0.16, 8), 4.1, 4.3, '#f2c230', 'predios', 'photios')
S(circ(PHX + 1.05, PHY, 0.28, 10), 4.3, 4.8, '#6fe3ff', 'predios', 'photios')
S(circ(PHX + 1.05, PHY, 0.14, 8), 4.8, 5.05, '#fff6b0', 'predios', 'photios')
places['photios'] = {'nome': 'Phótios', 'status': 'Aprovado',
    'onde': 'Parado no centro da praça redonda do caminho central (o trevo), entre o templo com “!” à esquerda (Biblioteca de Atena), o labirinto de sebes à direita (Labirinto de Dédalo) e a Águia gigante embaixo à direita (Centro de Guerreiros).',
    'oque': 'Aprovado em 17/12/2026: mágico que ensina a magia Luz / Lux (palavra Lux; Todas; nível 1; Magic Level mínimo 0; mana 20; luz ao redor do jogador com alcance de cerca de 5 m por 5 minutos) por 10 dracmas; basta conversar com ele. Fala: “Dez dracmas e eu te ensino a acender a luz no escuro.”',
    'mapa': 'Rótulo “Phótios” no centro da praça, na ilha de grama, sem tapar o caminho. Visual aprovado em 18/12/2026: mistura de bobo da corte com mágico (substitui a proposta anterior de túnica azul, chapéu pontudo e cajado). Modelo: gorro de bobo da corte com três pontas coloridas e guizos dourados, roupa xadrez colorida (vermelho, amarelo, verde e roxo) com gola de babado, capa roxa de mágico com barra dourada e cajado mágico roxo com ponta brilhante azul-clara.'}
