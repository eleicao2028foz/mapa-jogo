# --- TEMPLO DE APOLO (aprovado 25/11/2026: local, colunas, lira, cúpula, salão com 1 entrada e altar oposto). Forma: PROPOSTA ---
AX0, AY0, AX1, AY1 = 8.0, -132.0, 355.0, -7.0
F(rect(AX0, AY0, AX1, AY1), 'patio', 'templo_apolo')
GOLD, WHITE, STONE = '#d9b343', '#f6f1e6', '#cfc6b4'
# salão grande (paredes com miolo aberto para ver o interior); entrada única ao norte (rua), altar ao sul
HX0, HY0, HX1, HY1 = AX0 + 30, AY0 + 10, AX1 - 30, AY1 - 30
S(rect(HX0, HY0, HX1, HY1), 0, 0.6, STONE, 'predios', 'templo_apolo')
CXA = (HX0 + HX1) / 2
for (x0, y0, x1, y1) in ((HX0, HY0, HX0 + 2, HY1), (HX1 - 2, HY0, HX1, HY1), (HX0, HY0, HX1, HY0 + 2),
                         (HX0, HY1 - 2, CXA - 4, HY1), (CXA + 4, HY1 - 2, HX1, HY1)):
    S(rect(x0, y0, x1, y1), 0.6, 18.0, '#efe6d2', 'predios', 'templo_apolo')
# cúpula dourada (anéis escalonados) sobre o centro do salão
CYA = (HY0 + HY1) / 2
for i, r in enumerate((44, 39, 32, 23, 12)):
    S(circ(CXA, CYA, r, 32), 18.0 + i * 3.6, 21.6 + i * 3.6, GOLD if i else '#c9a23a', 'predios', 'templo_apolo',
      holes=[circ(CXA, CYA, r - 5, 32)] if i < 2 else None)
# fachada norte: 4 colunas brancas com topo dourado
FY = HY1 + 12
for k in range(4):
    x = CXA - 36 + k * 24
    S(circ(x, FY, 3.0, 14), 0.6, 20.0, WHITE, 'predios', 'templo_apolo')
    S(circ(x, FY, 3.8, 14), 20.0, 22.0, GOLD, 'predios', 'templo_apolo')
S(rect(CXA - 42, HY1 - 1, CXA + 42, FY + 5), 22.0, 24.0, GOLD, 'predios', 'templo_apolo')
S(rect(CXA - 42, HY1 - 1, CXA + 42, FY + 5), 0, 0.6, STONE, 'predios', 'templo_apolo')
# lira gigante de pedra na fachada (sobre o frontão)
LZ = 24.0
S(rect(CXA - 10, FY - 0.6, CXA + 10, FY + 0.6), LZ, LZ + 1.2, '#bdb3a0', 'predios', 'templo_apolo')
for dx in (-9.0, 9.0):
    for j in range(5):
        S(rect(CXA + dx * (1 + j * 0.08) - 0.6, FY - 0.6, CXA + dx * (1 + j * 0.08) + 0.6, FY + 0.6), LZ + 1.2 + j * 3.2, LZ + 4.4 + j * 3.2, '#bdb3a0', 'predios', 'templo_apolo')
S(rect(CXA - 12, FY - 0.6, CXA + 12, FY + 0.6), LZ + 17.2, LZ + 18.6, '#bdb3a0', 'predios', 'templo_apolo')
for dx in (-4.8, -1.6, 1.6, 4.8):
    S(rect(CXA + dx - 0.12, FY - 0.15, CXA + dx + 0.12, FY + 0.15), LZ + 1.2, LZ + 17.2, '#e8e0cd', 'predios', 'templo_apolo')
# altar de Apolo no lado exatamente oposto à entrada (sul)
S(rect(CXA - 7, HY0 + 5, CXA + 7, HY0 + 12), 0.6, 3.0, '#e8d8a8', 'predios', 'templo_apolo')
S(circ(CXA, HY0 + 8.5, 2.0, 10), 3.0, 4.6, GOLD, 'predios', 'templo_apolo')
