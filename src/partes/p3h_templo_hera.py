# --- TEMPLO DE HERA (PROPOSTA de local no lote le2, 1/12/2026).
# Lote le2: (915, 8, 1162, 222). Missão/provação: a definir pelo Vinicyus (não bolar).
# Visual ilustrativo (proposta): salão com colunas, entrada ao norte, altar ao sul;
# acentos em ouro e verde (pavão). Não define a missão.
HX_LOT0, HY_LOT0, HX_LOT1, HY_LOT1 = 915.0, 8.0, 1162.0, 222.0
F(rect(HX_LOT0, HY_LOT0, HX_LOT1, HY_LOT1), 'patio', 'templo_hera')
HERA_GOLD, HERA_WHITE, HERA_STONE, HERA_TEAL = '#d9b343', '#f6f1e6', '#cfc6b4', '#2a6f6f'
# salão no centro do lote; entrada única ao norte (rumo à rua principal)
HX0, HY0, HX1, HY1 = 988.0, 80.0, 1089.0, 155.0
S(rect(HX0, HY0, HX1, HY1), 0, 0.6, HERA_STONE, 'predios', 'templo_hera')
CXH, CYH = (HX0 + HX1) / 2, (HY0 + HY1) / 2
# paredes com vão na fachada norte
for (x0, y0, x1, y1) in (
        (HX0, HY0, HX0 + 2.2, HY1),
        (HX1 - 2.2, HY0, HX1, HY1),
        (HX0, HY0, HX1, HY0 + 2.2),
        (HX0, HY1 - 2.2, CXH - 6, HY1),
        (CXH + 6, HY1 - 2.2, HX1, HY1),
):
    S(rect(x0, y0, x1, y1), 0.6, 16.0, HERA_WHITE, 'predios', 'templo_hera')
# colunas da fachada norte
FY = HY1 + 3.5
for x in (CXH - 28, CXH - 14, CXH, CXH + 14, CXH + 28):
    S(circ(x, FY, 2.4, 14), 0.6, 16.0, HERA_WHITE, 'predios', 'templo_hera')
    S(circ(x, FY, 2.9, 14), 16.0, 17.4, HERA_GOLD, 'predios', 'templo_hera')
# frontão e faixa verde
S(rect(CXH - 36, HY1 - 1, CXH + 36, FY + 4), 16.0, 17.6, HERA_GOLD, 'predios', 'templo_hera')
S(rect(CXH - 36, HY1 - 1, CXH + 36, FY + 4), 17.6, 18.2, HERA_TEAL, 'predios', 'templo_hera')
# telhado em duas águas (faixas)
S(rect(HX0 - 2, HY0 - 2, HX1 + 2, HY1 + 2), 16.0, 17.4, HERA_GOLD, 'predios', 'templo_hera')
S(rect(HX0 + 6, HY0 + 6, HX1 - 6, HY1 - 6), 17.4, 20.4, '#c9a23a', 'predios', 'templo_hera')
S(rect(HX0 + 18, HY0 + 16, HX1 - 18, HY1 - 16), 20.4, 22.8, HERA_TEAL, 'predios', 'templo_hera')
# altar ilustrativo ao sul (não define a missão)
S(rect(CXH - 7, HY0 + 6, CXH + 7, HY0 + 14), 0.6, 3.2, '#e8d8a8', 'predios', 'templo_hera')
S(circ(CXH, HY0 + 10, 2.0, 10), 3.2, 5.0, HERA_GOLD, 'predios', 'templo_hera')
S(rect(CXH - 0.4, HY0 + 9.6, CXH + 0.4, HY0 + 10.4), 5.0, 8.2, HERA_TEAL, 'predios', 'templo_hera')
# degraus da entrada norte
for i in range(3):
    S(rect(CXH - 8 + i * 0.6, HY1 + 4 + i * 2.2, CXH + 8 - i * 0.6, HY1 + 6 + i * 2.2),
      0, 0.45 + i * 0.35, HERA_STONE, 'predios', 'templo_hera')
