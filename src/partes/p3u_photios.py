# --- Phótios, o mágico que ensina a Luz / Lux (aprovado em 17/12/2026) ---
# Parado no centro da praça redonda do caminho central (o trevo, centro 536, 260; ilha de grama de raio 15 m).
# Modelo simples de mago (visual: Proposta): túnica azul, chapéu pontudo e cajado.
PHX, PHY = 536.0, 260.0
S(circ(PHX, PHY, 1.1, 14), 0, 0.25, '#b9ad92', 'predios', 'photios')                 # base de pedra
S(circ(PHX, PHY, 0.75, 14), 0.25, 2.3, '#2f4f9a', 'predios', 'photios')              # túnica
S(circ(PHX, PHY, 0.5, 12), 2.3, 2.9, '#2f4f9a', 'predios', 'photios')                # ombros
S(circ(PHX, PHY, 0.33, 10), 2.9, 3.5, '#e8c9a0', 'predios', 'photios')               # cabeça
S(circ(PHX, PHY, 0.62, 12), 3.45, 3.6, '#233a78', 'predios', 'photios')              # aba do chapéu
S(circ(PHX, PHY, 0.36, 10), 3.6, 4.3, '#233a78', 'predios', 'photios')               # chapéu pontudo
S(circ(PHX, PHY, 0.14, 8), 4.3, 4.8, '#233a78', 'predios', 'photios')
S(rect(PHX + 0.85, PHY - 0.07, PHX + 0.99, PHY + 0.07), 0.25, 4.6, '#7a5230', 'predios', 'photios')   # cajado
S(circ(PHX + 0.92, PHY, 0.2, 8), 4.6, 5.0, '#ffd34d', 'predios', 'photios')          # ponta do cajado
places['photios'] = {'nome': 'Phótios', 'status': 'Aprovado',
    'onde': 'Parado no centro da praça redonda do caminho central (o trevo), entre o templo com “!” à esquerda (Biblioteca de Atena), o labirinto de sebes à direita (Labirinto de Dédalo) e a Águia gigante embaixo à direita (Centro de Guerreiros).',
    'oque': 'Aprovado em 17/12/2026: mágico que ensina a magia Luz / Lux (palavra Lux; Todas; nível 1; Magic Level mínimo 0; mana 20; luz ao redor do jogador com alcance de cerca de 5 m por 5 minutos) por 10 dracmas; basta conversar com ele. Fala: “Dez dracmas e eu te ensino a acender a luz no escuro.”',
    'mapa': 'Rótulo “Phótios” no centro da praça, na ilha de grama, sem tapar o caminho. Modelo simples de mago (túnica azul, chapéu pontudo e cajado): visual Proposta.'}
