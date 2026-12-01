# --- CENTRO DE TREINAMENTO (local 23/11/2026; funções aprovadas 24/11/2026; LAYOUT = PROPOSTA) ---
# Zona sem PvP (magias liberadas), enche vida e mana, treino com o bichinho, Guerreiros Sparrings
# espalhados (quantidade ilustrativa), barraca de comidas (NPC: nome Pendente).
CTX0, CTY0, CTX1, CTY1 = 8.0, 8.0, 200.0, 125.0
F(rect(CTX0, CTY0, CTX1, CTY1), 'patio', 'centro_treinamento')
# campo de treino (areia) com borda de pedra baixa
FX0, FY0, FX1, FY1 = 22.0, 20.0, 160.0, 113.0
S(rect(FX0 - 1.5, FY0 - 1.5, FX1 + 1.5, FY1 + 1.5), 0, 0.5, '#bfb39a', 'predios', 'centro_treinamento',
  holes=[rect(FX0, FY0, FX1, FY1)])
S(rect(FX0, FY0, FX1, FY1), 0, 0.08, '#d9c48f', 'predios', 'campo_treino')
# indicação de zona segura: faixa azul no contorno + 4 marcos com escudo
S(rect(CTX0 + 2, CTY0 + 2, CTX1 - 2, CTY1 - 2), 0, 0.12, '#4a90d9', 'predios', 'zona_segura_centro',
  holes=[rect(CTX0 + 4, CTY0 + 4, CTX1 - 4, CTY1 - 4)])
for (mx, my) in ((14, 14), (194, 14), (14, 119), (194, 119)):
    S(circ(mx, my, 0.8, 8), 0, 4.0, '#e8e0cd', 'predios', 'zona_segura_centro')
    S(circ(mx, my, 1.4, 10), 4.0, 4.4, '#4a90d9', 'predios', 'zona_segura_centro')
    S(circ(mx, my, 0.9, 10), 4.4, 5.6, '#7fb8f0', 'predios', 'zona_segura_centro')

def sparring(x, y, cor):
    """Guerreiro sparring ilustrativo (sets: Pendente; cor só diferencia)."""
    S(circ(x, y, 1.3, 10), 0, 0.3, '#8a7a60', 'predios', 'sparrings')
    S(rect(x - 0.35, y - 0.25, x + 0.35, y + 0.25), 0.3, 1.4, '#6a5a44', 'predios', 'sparrings')
    S(rect(x - 0.6, y - 0.35, x + 0.6, y + 0.35), 1.4, 2.6, cor, 'predios', 'sparrings')
    S(circ(x, y, 0.36, 8), 2.6, 3.3, cor, 'predios', 'sparrings')
    S(rect(x - 1.05, y - 0.5, x - 0.75, y + 0.5), 1.2, 2.5, '#c9a24a', 'predios', 'sparrings')  # escudo
    S(rect(x + 0.7, y - 0.08, x + 0.85, y + 0.08), 1.3, 3.4, '#b8b8b8', 'predios', 'sparrings')  # espada

SPARRINGS = []
CORES = ['#8c3b2e', '#4a5a7a', '#5a7a4a', '#7a6a3a', '#5a4a6a', '#9a9a9a']
k = 0
for j, y in enumerate((34.0, 56.0, 78.0, 100.0)):
    for i, x in enumerate((40.0, 68.0, 96.0, 124.0, 148.0)):
        if (i + j) % 2 == 0:
            xx = x + (6 if j % 2 else 0)
            sparring(xx, y, CORES[k % len(CORES)]); SPARRINGS.append((xx, y)); k += 1
# área de treino com o bichinho (gramado com marcos)
F(rect(166, 70, 196, 113), 'grama', 'treino_bichinho')
for (px, py) in ((172, 78), (190, 78), (172, 106), (190, 106)):
    S(circ(px, py, 0.5, 8), 0, 1.6, '#c5a35a', 'predios', 'treino_bichinho')
# barraca de comida (toldo listrado) + balcão + NPC ilustrativo
BX, BY = 181.0, 40.0
S(rect(BX - 7, BY - 5, BX + 7, BY + 5), 0, 0.3, '#a89070', 'predios', 'barraca_comidas')
S(rect(BX - 6, BY - 4.5, BX + 6, BY - 3.0), 0.3, 1.3, '#7a5a3a', 'predios', 'barraca_comidas')  # balcão
for (px, py) in ((BX - 6.5, BY - 4.5), (BX + 6.5, BY - 4.5), (BX - 6.5, BY + 4.5), (BX + 6.5, BY + 4.5)):
    S(circ(px, py, 0.25, 6), 0.3, 4.2, '#5a3a22', 'predios', 'barraca_comidas')
for s in range(6):
    S(rect(BX - 7 + s * 14 / 6, BY - 5.4, BX - 7 + (s + 1) * 14 / 6, BY + 5.4), 4.2, 4.7,
      '#c84a3a' if s % 2 == 0 else '#f1ebdc', 'predios', 'barraca_comidas')
S(rect(BX - 0.4, BY - 2.2, BX + 0.4, BY - 1.6), 0.3, 1.6, '#3a5a8a', 'predios', 'barraca_comidas')
S(circ(BX, BY - 1.9, 0.3, 8), 1.6, 2.1, '#e8d5c0', 'predios', 'barraca_comidas')
