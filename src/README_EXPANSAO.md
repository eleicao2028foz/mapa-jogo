# Mapa 3D da cidade inicial — como o código está organizado

Gerar os dados: `python3 src/gerar_dados.py` (lê /workspace/jogo/design_jogo.xlsx e escreve data.js).
Testar e refazer as capturas: `python3 src/testar.py` (Chromium headless, servidor local e file://).

As partes em `src/partes/` rodam em ordem e dividem as variáveis:
- p1_base.py: coordenadas (1 unidade = 1 m) e funções de geometria (S = volume, F = chão, SG/FG = shapely).
- p2_textos.py: textos das abas (Cidade e Locais, NPCs, Missões, Monstros, Drops) para os popups.
- p3_superficie.py: **CONFIG da cidade** (XE = muralha leste, YN = muralha norte, lotes, ruas, GUARITAS),
  muralhas, píer e templo, mercado, biblioteca, torre, porto, farol, entradas do subsolo.
- p3b_labirinto.py: Labirinto de Dédalo (gerador com semente fixa + verificação de caminho) e o Labirinto −1.
- p4_serra_arvores.py: serra do noroeste (relevo em terraços) e árvores.
- p5_subsolo.py: andares −1 e −2 (túneis, salões, água, escadas, zonas de monstros).
- p6_codex_saida.py: rótulos, alvos de "Ver no mapa", dados do Códex (missões, itens etc.) e data.js.

Para expandir a cidade: mude XE/YN e as listas LOTES, GUARITAS e SUB em p3; um bairro novo pode virar
um arquivo novo (ex.: p3c_bairro_x.py), que roda automaticamente na ordem alfabética.
No app (app.js), novas camadas usam a propriedade `k` (tipo) e `a` (andar: 0 superfície, −1, −2, −3 = Labirinto −1).
