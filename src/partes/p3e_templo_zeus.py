# --- TEMPLO DE ZEUS (aprovado 23/11/2026: local = quarteirão cinza inteiro abaixo do Pátio dos Mineiros,
# à esquerda do mercado e da rua principal; nome e deus aprovados; função: os jogadores nascem ali na
# primeira vez e renascem toda vez que morrem). Visual: PROPOSTA (ilustrativo).
ZX0, ZY0, ZX1, ZY1 = 8.0, 140.0, 200.0, 330.0
F(rect(ZX0, ZY0, ZX1, ZY1), 'patio', 'templo_zeus')
ZCX, ZCY = (ZX0 + ZX1) / 2, (ZY0 + ZY1) / 2
# plataforma em degraus
for i in range(3):
    S(rect(ZX0+16+i*4, ZY0+18+i*4, ZX1-16-i*4, ZY1-18-i*4), i*1.1, (i+1)*1.1, ['#ddd5c3', '#e8e0cd', '#f1ebdc'][i], 'predios', 'templo_zeus')
TB_Z = 3.3
TX0, TY0, TX1, TY1 = ZX0+30, ZY0+32, ZX1-30, ZY1-32
CH_Z = 16.0
columns_rect(TX0, TY0, TX1, TY1, 8.0, 1.6, TB_Z, TB_Z+CH_Z, 'templo_zeus')
# cela interna
S(rect(TX0+12, TY0+14, TX1-12, TY1-14), TB_Z, TB_Z+CH_Z-1, WALL, 'predios', 'templo_zeus', holes=[rect(TX0+14, TY0+16, TX1-14, TY1-16)])
# entablamento e telhado em duas águas (escalonado)
S(rect(TX0-2, TY0-2, TX1+2, TY1+2), TB_Z+CH_Z, TB_Z+CH_Z+1.6, MARBLE, 'predios', 'templo_zeus')
S(rect(TX0-2.3, TY0-2.3, TX1+2.3, TY1+2.3), TB_Z+CH_Z+1.6, TB_Z+CH_Z+2.2, '#d9b343', 'predios', 'templo_zeus')
w = (TX1 - TX0) / 2
for i in range(7):
    a = i * w / 7
    S(rect(TX0-2+a, TY0-2, TX1+2-a, TY1+2), TB_Z+CH_Z+2.2+i*1.3, TB_Z+CH_Z+3.5+i*1.3, ROOF if i % 2 == 0 else ROOF2, 'predios', 'templo_zeus')
# escadaria para o leste (rua do mercado / caminho principal)
for i in range(4):
    S(rect(ZX1-16+i*3, ZCY-16, ZX1-13+i*3, ZCY+16), 0, 3.3-i*0.8, '#e7dfcc', 'predios', 'templo_zeus')
# estátua de Zeus com raio (ilustrativa) no centro
S(circ(ZCX, ZCY, 3.0, 10), TB_Z, TB_Z+1.2, '#cfc6b4', 'predios', 'templo_zeus')
S(circ(ZCX, ZCY, 1.6, 10), TB_Z+1.2, TB_Z+9.0, '#f6f1e6', 'predios', 'templo_zeus')
S(circ(ZCX, ZCY, 1.0, 8), TB_Z+9.0, TB_Z+11.0, '#f1ebdc', 'predios', 'templo_zeus')
for k in range(4):
    S(rect(ZCX+1.4+k*0.5, ZCY-0.25, ZCX+1.9+k*0.5, ZCY+0.25), TB_Z+7.0+k*1.0, TB_Z+8.2+k*1.0, '#ffd34d', 'predios', 'templo_zeus')
# braseiros nos cantos da plataforma
for bx, by in ((ZX0+22, ZY0+24), (ZX1-22, ZY0+24), (ZX0+22, ZY1-24), (ZX1-22, ZY1-24)):
    S(circ(bx, by, 1.0, 8), 3.3, 6.5, '#d9b343', 'predios', 'templo_zeus')
    S(circ(bx, by, 1.6, 8), 6.5, 7.3, '#ff8a2a', 'efeito', 'templo_zeus')
