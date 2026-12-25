# ---------------- textos da planilha ----------------
wb = openpyxl.load_workbook(XLSX, data_only=True)
def rows(sheet, start):
    out = []
    for r in wb[sheet].iter_rows(min_row=start, values_only=True):
        if r and r[0]: out.append(r)
    return out
loc = {r[0]: r for r in rows('Cidade e Locais', 4)}
npc = {r[0]: r for r in rows('NPCs', 4)}
mis = rows('Missões', 4)
def L(key):
    r = loc[key]
    return {'nome': key, 'onde': r[1] or '', 'oque': r[2] or '', 'status': r[3] or '', 'notas': (r[4] if len(r) > 4 else '') or ''}
def N(key):
    r = npc[key]
    return {'nome': key, 'onde': r[2] or '', 'oque': ((r[1] or '') + '. ' + (r[3] or '')).strip(), 'status': r[4] or '', 'notas': (r[5] if len(r) > 5 else '') or ''}
places = {
 'visao': L('Cidade principal (visão geral)'),
 'templo': L('Templo / Templo de Poseidon'),
 'mercado': L('Mercado / prédio de comerciantes'),
 'biblioteca': L('Biblioteca'),
 'torre': L('Torre de Hermes'),
 'subsolo': L('Subsolo (antigo “esgoto”)'),
 'praia': L('Praia'), 'porto': L('Porto'), 'barco': L('Barco abandonado'), 'farol': dict(L('Farol'), nome='Pharos (farol)'), 'barreiro': L('Barreiro'),
 'templo_artemis': L('Templo de Ártemis'),
 'templo_comum': L('Templo'),
 'centro_treinamento': L('Centro de Treinamento'),
 'expansao_sul': L('Expansão da cidade para o sul'),
 'ala_fada': L('Ala da Fada'), 'ala_duende': L('Ala do Duende'), 'ala_coruja': L('Ala da Coruja'), 'ala_salamandra': L('Ala da Salamandra'),
 'montanha': L('Montanha'), 'kerasi': L('Árvores da cidade (Kerási)'),
 'pedras': L('Pedras nos muros da cidade'), 'muros': L('Muros altos / Kórax'), 'portoes': L('Portões / saídas'),
 'Émporos': N('Émporos'), 'Chalkeús': N('Chalkeús'), 'Allaxos': N('Allaxos'), 'Bíblos': N('Bíblos'), 'Kápelos': N('Kápelos'), 'Ákis': N('Ákis'), 'Atos': N('Atos'),
 'Clóris': N('Clóris'),
 'Dríos': N('Dríos'),
 'Selênia': N('Selênia'),
 'Píros': N('Píros'),
 'Poseidon': N('Poseidon'), 'Atena': N('Atena'), 'Hermes': N('Hermes'), 'Hades': N('Hades'),
}
places['Kápelos']['mapa'] = (
    'Aprovado em 23/11/2026: a barraca do Kápelos saiu da pista principal e foi para a lateral direita (leste) do mercado, '
    'perto do Allaxos, fora da pista, sem bloquear ruas nem as outras tendas. Continua em barraca própria '
    '(não numa tenda dos comerciantes principais). Ao lado, na mesma lateral, fica a tenda do Ákis, vendedor de flechas. '
    'O local anterior (avenida principal, no vão entre Émporos e Chalkeús) ficou sem essas barracas.'
)
places['Ákis']['mapa'] = (
    'Aprovado em 22/11/2026: este é o vendedor de flechas — não é a vocação Paladino. '
    'Aprovado em 23/11/2026: a tenda saiu da pista principal e foi para a lateral direita (leste) do mercado, '
    'perto do Allaxos, fora da pista, ao lado do Kápelos (que vende a Pharétra), sem sobrepor a barraca dele e sem bloquear ruas nem as outras tendas. '
    'Vende a Flecha Akída por 2 dracmas de bronze cada, sem pacote. A troca no Allaxos (1 Espinho de Echînos + 2 Penas de Kórax = 1 Flecha Akída) continua valendo. '
    'O Émporos paga 2 dracmas pela flecha, então não há lucro em revender. '
    'Aprovado em 26/11/2026: o nome definitivo do NPC é Ákis (substitui o nome provisório Paladino; não é a vocação Paladino).'
)
places['Bíblos']['mapa'] = 'Local aprovado em 21/11/2026: tenda no mercado, perto do Kápelos, na avenida principal. Saiu da tenda de trás (sul). Rótulo: Bíblos.'
places['barreiro']['mapa'] = (
    'Local aprovado em 21/11/2026: beira do mar, junto ao farol. Coleta de Argila com a Picareta (1 a 2 por clique; volta em 5 min). '
    'Aprovado em 23/11/2026: o Barreiro acompanha o farol na faixa de terra do canto leste da praia, fora dos muros, na beira do mar.'
)
places['praia']['mapa'] = (
    'Aprovado em 23/11/2026: a praia fica FORA dos muros, entre a muralha norte recuada e o mar. '
    'O farol, o porto (píeres e barco abandonado) e o Barreiro também ficam do lado de fora.'
)
places['porto']['mapa'] = (
    'Aprovado em 23/11/2026: o porto (píeres e barco abandonado) fica na praia, FORA dos muros, entre a muralha norte e o mar. '
    'O farol foi para o canto leste da praia (faixa de terra com colina).'
)
places['farol']['mapa'] = (
    'Nome oficial aprovado em 18/12/2026, palavras do Vinicyus: “pharos mesmo”: Pharos. '
    'Aprovado em 23/11/2026: o farol fica numa faixa de terra que avança para o mar, mais para o canto direito (leste) da praia, '
    'no alto de uma espécie de colina na ponta dessa faixa. Fica FORA dos muros e é acessível a pé pela praia, por uma trilha que sobe a colina. '
    'Os 4 andares e os monstros não mudam (térreo: 4 caranguejos + 3 Kórax a princípio; 2º e 3º: Superlithos; 4º: Glaux). '
    'O traçado da faixa e da colina no mapa é ilustrativo. '
    'Aprovado em 23/11/2026: a lâmpada do topo (4º andar) entra na 5ª missão de Atos — lâmpada do farol (ver o rótulo da missão).'
)
places['templo_comum']['mapa'] = 'Aprovado em 23/11/2026: local (quarteirão inteiro abaixo do Pátio dos Mineiros, à esquerda do mercado) e função (nascimento e renascimento dos jogadores). Aprovado em 25/11/2026: todos começam neste templo (nascem e renascem ali); o Templo de Poseidon deixa de ser o início dos jogadores. Aprovado em 1/12/2026: é um templo comum, com o nome simples “Templo”; não é mais o Templo de Zeus. O visual no mapa é Proposta. O destino do deus Zeus não foi definido.'
places['centro_treinamento']['mapa'] = 'Aprovado em 23/11/2026: fica no quarteirão cinza vizinho ao sul do Templo, entre o muro da montanha (oeste) e o mercado/Torre de Hermes (leste). Conteúdo a definir (o Vinicyus vai explicar depois); nada foi inventado.'
places['expansao_sul']['mapa'] = 'Aprovado em 23/11/2026: a muralha sul foi empurrada para dentro da área verde de árvores atrás da Torre de Hermes/mercado, criando novos quarteirões a definir. O tamanho exato da expansão (cerca de 140 m) e o traçado (rua no lugar da muralha antiga, quarteirões alinhados às colunas da cidade, Portão sul e guaritas sudoeste/sudeste acompanhando o muro) são Proposta.'
places['templo_artemis']['mapa'] = (
    'Aprovado em 23/11/2026: no quarteirão à direita do Centro de Guerreiros / Águia gigante, junto à muralha sul '
    '(o restante livre da metade direita do quarteirão grande). É um templo sobre árvores, onde os bichinhos companheiros '
    'aprendem habilidades (não é treinamento e não é campo de treino). Só entra quem tem a Bênção do Templo de Ártemis. '
    'Aprovado em 23/11/2026: dividido em 4 alas (Fada, Duende, Coruja e Salamandra); em cada sala há um Servo de Ártemis '
    '(nomes definitivos aprovados em 26/11/2026: Clóris na Ala da Fada, Dríos na Ala do Duende, Selênia na Ala da Coruja e Píros na Ala da Salamandra; '
    'função aprovada: receber a Semente de Ártemis para a 2ª habilidade; demais funções futuras em aberto). '
    'Ao entrar na sua sala pela primeira vez, o bichinho recebe a bênção de Ártemis e ganha a primeira habilidade. '
    'Efeitos visuais aprovados em 23/11/2026 (pólen rosa-lilás, cogumelos e folhas, luz de lua e penas, brasas e brilho laranja). '
    'Proposta: o traçado no mapa (bosque, 4 plataformas ligadas por pontes ao centro com a estátua, escada em espiral). '
    'Não inventar o conteúdo das alas nem as habilidades futuras.'
)
for _k in ('ala_fada', 'ala_duende', 'ala_coruja', 'ala_salamandra'):
    places[_k]['mapa'] = places['templo_artemis']['mapa']

places['muros']['mapa'] = (
    'Aprovado em 23/11/2026: o trecho norte da muralha foi recuado para o lado da cidade, entre a praia e os prédios/labirinto, '
    'ligado às muralhas e guaritas leste e oeste, sem buracos. A praia, o porto e o farol ficam do lado de fora, entre o muro e o mar. '
    'Há portões no muro norte: um no caminho do píer do Templo de Poseidon e um no eixo que leva ao porto/farol. '
    'O Templo de Poseidon e o píer no mar não foram movidos. Aprovado em 23/11/2026: a muralha sul foi empurrada para a área verde ao sul da cidade, criando novos quarteirões a definir; o tamanho e o traçado no mapa são Proposta.'
)
places['portoes']['mapa'] = (
    'Aprovado: saídas sul e leste. Aprovado em 23/11/2026: também há portões na muralha norte para o jogador sair à praia '
    '(um no caminho do píer do Templo de Poseidon e um perto do porto/farol, no eixo norte–sul). Aprovado em 23/11/2026: o Portão sul acompanhou a muralha sul empurrada para a área verde; a posição exata no mapa é Proposta.'
)
places['templo']['nome'] = 'Templo de Poseidon'
places['templo']['mapa'] = 'Local aprovado em 16/11/2026: no mar, sobre um píer ao norte da praia. A arquitetura desenhada (colunatas, frontões, braseiros, plataforma) é ilustrativa.'
places['mercado']['nome'] = 'Mercado (prédio dos comerciantes)'
places['subsolo']['nome'] = 'Entrada do subsolo'
places['subsolo']['mapa'] = 'PROPOSTA: as 6 entradas existem (aprovado), mas as posições neste mapa são só sugestão. Use o botão "Subsolo" para ver os andares −1 e −2.'
places['torre']['mapa'] = (
    'Aprovado em 23/11/2026: a Torre de Hermes ocupa todo o quarteirão atrás dos comerciantes '
    '(o lote ao sul do mercado, entre a trilha do mercado e a muralha sul). A posição ao sul dos comerciantes já era aprovada. '
    '5 andares funcionais (missão aprovada). A forma e a altura detalhadas o Vinicyus ainda vai bolar; '
    'o volume desenhado no mapa é ilustrativo (precisa ser bem alta).'
)
places['montanha']['mapa'] = 'Serra contínua no noroeste, aprovada em 16/11/2026. O relevo desenhado (alturas, picos) é ilustrativo. Aprovado em 23/11/2026: um muro de pedra fecha a rampa escura da encosta, com uma fenda estreita (entrada dos jogadores) e um caminho entre rochedos (pelo menos 50 m, sem monstros) até a boca. Aprovado: na boca, Lithos e Superlithos (continuam nos locais atuais; só a partir da entrada). Logo depois da boca o caminho se divide: um sobe (trilha da subida) e o outro é uma descida longa, com Lithos e Superlithos. No meio da descida, o pequeno salão do Lithobras. No fundo, já dentro da montanha, a Grande Entrada Esculpida (nome provisório) — lugar bem grande; o que existe lá dentro e para onde leva ficam pendentes. Traçado: Proposta.'
places['montanha']['nome'] = 'Serra do noroeste (Montanha)'
places['kerasi']['nome'] = 'Kerási — clique e colha 2 a 4'
places['kerasi']['mapa'] = 'Colha 2 a 4 · volta em 5 min. Kerási alimenta por 30 s (0,5 oz). Pelo menos uma árvore em cada esquina (aprovado 16/11/2026); posições exatas ilustrativas.'
places['pedras']['mapa'] = 'Montinhos cinzas ao pé do muro: espaçamento ilustrativo.'
places['blocos_pedra'] = L('Blocos de pedra')
places['blocos_pedra']['mapa'] = (
    'Local aprovado em 21/11/2026: na entrada da montanha (serra do noroeste). Mineração de Pedras com a Picareta a partir do nível 15 de Mineração. '
    'Rótulo: “Blocos de pedra (mineração de Pedras, Mineração 15)”. Nesta boca também aparecem Lithos e Superlithos '
    '(continuam nos locais atuais e ao longo da descida longa). Aprovado em 23/11/2026: os monstros só começam a aparecer a partir desta entrada; '
    'o caminho entre rochedos que leva até aqui não tem monstros. Logo depois da boca o caminho se divide. Quantidade e grupos pendentes. O traçado da caverna é Proposta.'
)
places['guarita'] = L('Guaritas dos cantos da muralha')
places['guarita']['mapa'] = 'Aparência ilustrativa. No noroeste, onde a muralha encontra a serra, ficam nas duas pontas do muro. Aprovado em 23/11/2026: a guarita nordeste e a guarita noroeste (norte) acompanharam o recuo da muralha norte.'
places['centro_guerreiros'] = L('Centro de Guerreiros')
places['centro_guerreiros']['mapa'] = (
    'Aprovado em 23/11/2026: o Centro de Guerreiros (centro dos jogadores) cresce e ocupa pelo menos '
    'os dois quarteirões vazios ao lado da Águia gigante: o quarteirão pequeno logo abaixo da Águia '
    'e a metade esquerda (primeira metade, até mais ou menos o meio) do quarteirão grande à direita dele, '
    'entre a rua do labirinto / caminho principal (norte) e a muralha sul. '
    'O conjunto fica a leste do trevo, ao sul do caminho principal, a sudeste dos comerciantes e da biblioteca '
    '(a biblioteca fica a noroeste, do outro lado da rua). O Labirinto de Dédalo fica ao norte, do outro lado do caminho principal. '
    'Aprovado desde 21/11/2026: o salão de gavetas no térreo, o museu no 2º andar e as estátuas de monstros no 3º andar (ver os outros rótulos). '
    'Aprovado em 18/12/2026 (substitui a decisão de 21/11/2026 do 4º andar com a águia gigante como NPC de viagens): o Centro de Guerreiros passa a ter 3 andares (térreo: salão de gavetas; 2º andar: museu; 3º andar: estátuas de monstros). Não existe 4º andar; acima do 3º andar fica apenas o teto. A Águia gigante deixa de ser NPC e não faz viagens: é apenas uma estátua decorativa de enfeite no teto do prédio. '
    'Aprovado em 18/12/2026 (“por enquanto sim”): a forma das alas e o visual do Centro de Guerreiros no mapa 3D; o interior do acréscimo não inventa salas nem conteúdo novo. O telhado de duas águas é só visual (Proposta minha).'
)
places['salao_gavetas'] = L('Salão de armazenamento')
places['salao_gavetas']['nome'] = 'Salão de gavetas'
places['salao_gavetas']['mapa'] = (
    'Aprovado: salão bem grande, com fileiras de estantes baixas de madeira escura e gavetas numeradas. '
    'A gaveta abre sozinha quando o personagem chega perto e clica; não tem chave, porque cada gaveta reconhece o próprio personagem. '
    'Comporta pelo menos 40 personagens ao mesmo tempo mexendo nos seus equipamentos. '
    'Capacidade inicial de 50 itens por personagem, ampliável no futuro com custo (custo e tamanho da ampliação pendentes). '
    'Definido por mim a pedido do Vinicyus em 21/11/2026: interior 32 × 26 m (32 × 26 quadrados; 1 quadrado = 1 metro); '
    '4 fileiras de estantes no sentido leste–oeste; 12 estantes por fileira (2 m de frente × 1 m de profundidade); '
    '2 gavetas de 1 m por estante (96 gavetas físicas, com folga para 40 personagens); '
    'corredores de 4 m entre as fileiras e nas laterais leste e oeste; faixas de circulação norte e sul de 5 m; '
    'duas entradas de 3 m na fachada norte, de frente para o caminho principal. '
    'Regra sugerida (referência: o depot do Tibia, em que qualquer locker abre o depósito do próprio personagem): '
    'a gaveta é individual e vinculada ao personagem; ela não precisa existir fisicamente para cada jogador do servidor, porque qualquer gaveta livre abre a do personagem. '
    'O salão continua no térreo do núcleo. A ocupação dos quarteirões do Centro foi aprovada em 23/11/2026; a forma das alas é ilustrativa.'
)
places['museu_armaduras'] = L('Museu de armaduras e armas')
places['museu_armaduras']['nome'] = 'Museu de armaduras e armas (conteúdo futuro)'
places['museu_armaduras']['mapa'] = (
    'Aprovado: o 2º andar do Centro de Guerreiros é uma exposição, como um museu de armaduras e armas, montada no futuro. '
    'O jogador visita e vê expostas armas (e armaduras) bem mais fortes; abaixo de cada item há uma plaquinha com a descrição do item e uma dica enigmática de onde mais ou menos ele pode encontrar aquela arma. '
    'Aprovado em 18/12/2026: os itens e as dicas do museu do 2º andar serão definidos e preenchidos ao longo do jogo, conforme forem criados os itens fortes do futuro (igual à neve). Os pedestais desenhados no mapa são só ilustrativos, sem item definido. '
    'Aprovado em 23/11/2026: o local do Centro de Guerreiros (este andar fica nesse prédio).'
)
places['estatuas_monstros'] = L('Estátuas de monstros do 3º andar')
places['estatuas_monstros']['nome'] = 'Estátuas de monstros (conteúdo futuro)'
places['estatuas_monstros']['mapa'] = (
    'Aprovado: o 3º andar do Centro de Guerreiros tem estátuas de monstros mais fortes que aparecerão no futuro e que o jogador poderá encontrar. '
    'Aprovado em 18/12/2026: os monstros das estátuas do 3º andar serão definidos e preenchidos ao longo do jogo, conforme forem criados os monstros fortes do futuro (igual à neve). As formas desenhadas no mapa são só ilustrativas, sem monstro definido. '
    'Aprovado em 23/11/2026: o local do Centro de Guerreiros (este andar fica nesse prédio).'
)
places['aguia_gigante'] = N('Águia gigante')
places['Águia gigante'] = places['aguia_gigante']
places['aguia_gigante']['nome'] = 'Águia gigante (estátua decorativa no teto)'
places['aguia_gigante']['status'] = 'Aprovado'
places['aguia_gigante']['mapa'] = (
    'Aprovado em 18/12/2026 (substitui a decisão de 21/11/2026 do 4º andar com a águia gigante como NPC de viagens): '
    'o Centro de Guerreiros passa a ter 3 andares (térreo: salão de gavetas; 2º andar: museu; 3º andar: estátuas de monstros). '
    'Não existe 4º andar; acima do 3º andar fica apenas o teto. A Águia gigante deixa de ser NPC e não faz viagens: '
    'é apenas uma estátua decorativa de enfeite no teto do prédio. '
    'No mapa, o 4º andar afunilado foi removido e a águia ficou como estátua sobre o telhado. O telhado de duas águas é só visual (Proposta minha).'
)
places['bichos_pedra_montanha'] = {
    'nome': 'Lithos e Superlithos (entrada da montanha)',
    'status': 'Aprovado',
    'onde': 'Boca (entrada) da montanha, serra do noroeste, junto aos blocos de pedra (186, 478 no mapa); também ao longo da descida longa depois da bifurcação. Aprovado em 23/11/2026: só a partir desta entrada; o caminho entre rochedos até a boca não tem monstros.',
    'oque': 'Aparecem aqui e ao longo da descida longa os bichos de pedra já criados: Lithos (pequeno, HP 20) e Superlithos (grande, HP 45). Eles continuam também nos locais atuais: Lithos no subsolo −1 e Superlithos no 2º e 3º andares do farol.',
    'notas': 'Aprovado em 21/11/2026 e 22/11/2026. Quantidade e tamanho dos grupos ficam pendentes. As formas desenhadas no mapa são só ilustrativas, sem quantidade definida.',
    'mapa': 'Aprovado: também nesta entrada e ao longo da descida longa. Sem sair do subsolo −1 (Lithos) nem do 2º e 3º andares do farol (Superlithos). Pendente: quantidade e tamanho dos grupos.',
}

places['interior_entrada_montanha'] = L('Bifurcação na boca da montanha')
places['interior_entrada_montanha']['nome'] = 'Bifurcação na boca da montanha'
places['interior_entrada_montanha']['mapa'] = (
    'Aprovado: logo depois da boca da caverna, o caminho se divide em dois: um sobe a montanha e o outro desce. '
    'O outro lado da bifurcação é a descida longa até a entrada esculpida. O conteúdo da subida está no popup do Caminho que sobe (aprovado em 23/11/2026). A descida é longa, com Lithos e Superlithos ao longo dela. '
    'No meio da descida fica o pequeno salão do Lithobras (vida 80, defesa 5, XP 60, velocidade 150; golpes de perto e arremesso de pedras a até 4 quadrados). '
    'No fundo, já dentro da montanha, há a Grande Entrada Esculpida (nome provisório): um lugar bem grande, de pedra esculpida, entalhada na rocha. '
    'Da boca até o salão há trilhos de mina com carrinhos abandonados. '
    'Pendente: quantidade e grupos de Lithos e Superlithos; o que existe dentro da Grande Entrada Esculpida e para onde ela leva; o nome definitivo dessa entrada. '
    'Proposta: o traçado desenhado (bifurcação, descida longa, pequeno salão, trilhos e entrada esculpida).'
)
places['caminho_sobe_montanha'] = L('Caminho que sobe na montanha')
places['caminho_sobe_montanha']['mapa'] = (
    'Aprovado em 23/11/2026: a subida sai da bifurcação (o outro lado é a descida longa até a entrada esculpida). '
    'É uma trilha um pouco longa que sobe para os pontos mais altos da montanha, com árvores, pedras e grama, '
    'e com Hera Viva (a planta do Labirinto de Dédalo) espalhada pelo caminho. '
    'No início da subida há alguns Karkinos (o caranguejo de 20 de vida) e Arachnídions. '
    'A trilha tem pelo menos 6 vertentes (desvios). Uma delas deixa de ser sem saída e leva em direção à margem do mar, no alto, '
    'contornando a montanha pelo lado do mar (beirada alta, com o mar bem abaixo); nesse caminho ficam Glaux espalhadas. '
    'No fim do caminho há uma entrada de caverna mediana, à beira-mar, que dá para dentro de uma caverna. O interior dessa caverna está em aberto. '
    'As outras vertentes continuam sem saída e, nelas, perto das árvores, ficam os Arachnos. '
    'A trilha termina num local verde no alto, acima do nível do mar, com grama e algumas plantas. '
    'No fim da trilha há uma parede de gelo congelada, cercada de rochas: por enquanto ela não quebra e não dá passagem; quebrar no futuro é ideia, não pendência. '
    'Ao lado da parede há um altar de pedra coberto de neve (não é baú): o jogador clica e recebe as Luvas Cheirís (armadura 1, 8 oz, vocação Qualquer, sem set), uma vez por personagem; ninguém dá a quest. Nível mínimo 6 (aprovado). '
    'Pendente: o conteúdo do local verde, além da paisagem; o interior da caverna à beira-mar; as adagas especiais. Aprovado: o Talismã Arachnos (pedra mágica especial do Mago; troca no Allaxos). Aprovado: o personagem tem um espaço de equipamento para Luvas (as Luvas Cheirís se equipam nele; a posição na tela, se for desenhada, fica como Proposta). '
    'Proposta: as quantidades de cada monstro e o traçado exato da trilha e das vertentes (o desenho no mapa é ilustrativo).'
)
places['vertentes_subida_montanha'] = L('Vertentes da subida da montanha')
places['vertentes_subida_montanha']['mapa'] = (
    'Aprovado em 23/11/2026: a trilha da subida tem pelo menos 6 vertentes (desvios). '
    'Uma delas deixa de ser sem saída e leva em direção à margem do mar, no alto, contornando a montanha pelo lado do mar '
    '(beirada alta, com o mar bem abaixo); nesse caminho ficam Glaux espalhadas. No fim há uma entrada de caverna mediana, à beira-mar. '
    'O interior da caverna está em aberto. As outras vertentes continuam sem saída e, nelas, perto das árvores, ficam os Arachnos. '
    'Proposta: o traçado exato e as quantidades de monstros (o desenho no mapa é ilustrativo).'
)
places['caminho_vertente_mar'] = L('Caminho da vertente ao mar (subida da montanha)')
places['caminho_vertente_mar']['mapa'] = (
    'Aprovado em 23/11/2026: uma das vertentes da subida deixa de ser sem saída e leva em direção à margem do mar, lá no alto, com o mar bem abaixo. '
    'O caminho vai contornando a montanha pelo lado do mar (beirada alta). Nesse caminho ficam Glaux espalhadas. '
    'No fim há uma entrada de caverna mediana, à beira-mar, que dá para dentro de uma caverna. '
    'Aprovado: no interior, um salão com 3 Megaglaux e, depois do salão, uma estátua de coruja no fundo da caverna, na parede do fundo (local confirmado). Pendente: o restante do interior dessa caverna (não inventar). '
    'Proposta: o traçado exato e as quantidades de Glaux (o desenho no mapa é ilustrativo).'
)
places['entrada_caverna_mar'] = L('Entrada de caverna à beira-mar (caminho da vertente)')
places['entrada_caverna_mar']['mapa'] = (
    'Aprovado em 23/11/2026: no fim do caminho que contorna a montanha há uma entrada de caverna mediana, à beira-mar, que dá para dentro de uma caverna. '
    'Aprovado: no interior há um salão com 3 Megaglaux (quantidade aprovada; o traçado do salão é Proposta) e, depois do salão, uma estátua de coruja no fundo da caverna, na parede do fundo (quest do Escudo Glaux; local confirmado). Pendente: o restante do interior dessa caverna (não inventar mais salas). '
    'Proposta: a posição e a aparência desenhadas no mapa.'
)
places['salao_megaglaux'] = L('Salão dos Megaglaux (caverna à beira-mar)')
places['salao_megaglaux']['mapa'] = (
    'Aprovado em 23/11/2026: no interior da caverna à beira-mar (fim do caminho da vertente) há um salão com 3 Megaglaux. '
    'A quantidade 3 no salão é aprovada. Depois do salão, no fundo da caverna, na parede do fundo, fica a Estátua de coruja (quest do Escudo Glaux; local confirmado). O restante do interior da caverna continua em aberto (não inventar). '
    'Proposta: o traçado e o tamanho do salão (o desenho no mapa é ilustrativo).'
)
places['estatua_coruja_mar'] = L('Estátua de coruja (caverna à beira-mar)')
places['estatua_coruja_mar']['mapa'] = (
    'Aprovado em 23/11/2026: na caverna à beira-mar, no fundo, depois do salão das 3 Megaglaux, na parede do fundo, há uma estátua de coruja. '
    'Ninguém dá a quest (nem deus nem NPC): o jogador acha a estátua e clica. Nível mínimo 6 (aprovado). '
    'Com Level 6 ou mais, o clique entrega o Escudo Glaux (defesa 5, 35 oz, vocação Qualquer, sem set; primeiro escudo depois dos iniciais Pídio e Pelte), uma vez por personagem. '
    'Descrição: “Escudo redondo de bronze com uma coruja gravada, de olhos abertos que parecem vigiar quem se aproxima.” '
    'Aprovado: o Escudo Glaux pode ser melhorado no Chalkeús (1 Escudo Glaux + 100 Penas de Glaux + 100 Gotas de Sophía + 10.000 dracmas) e vira o Escudo Glaux Refinado, que dá +8% de mana ao personagem (sempre sobre a mana base; ex.: nível 1, mana base 50 → +4). '
    'Exceção à regra das peças forjadas (item de quest), como o Elmo Alado. '
    'Aprovado em 23/11/2026: o local fica no fundo da caverna, depois do salão das 3 Megaglaux, na parede do fundo (local confirmado). A aparência da estátua no mapa é ilustrativa. '
    'Aprovado em 23/11/2026: abaixo do level 6 o clique mostra “Volte quando for mais forte.” e não entrega o escudo (regra geral das quests de clique). '
    'Aprovado em 23/11/2026: o Escudo Glaux Refinado tem defesa 8, peso 35 oz, vocação Qualquer e a descrição “Escudo redondo de bronze polido com uma coruja gravada, de olhos que brilham suaves e parecem guardar a sabedoria de quem o carrega.”.'
)
places['topo_verde_montanha'] = L('Local verde no alto da subida da montanha')
places['topo_verde_montanha']['mapa'] = (
    'Aprovado em 23/11/2026: a trilha termina num local verde no alto, acima do nível do mar, com grama e algumas plantas. '
    'Pendente: o conteúdo desse local, além da paisagem (não inventar). '
    'Proposta: o traçado desenhado no mapa.'
)
places['parede_gelo_montanha'] = L('Parede de ferro no fim da subida da montanha' if 'Parede de ferro no fim da subida da montanha' in loc else 'Parede de gelo no fim da subida da montanha')  # 25/12/2026: parede passou a ser de ferro
places['parede_gelo_montanha']['mapa'] = (
    'Aprovado em 23/11/2026: no fim da trilha da subida há uma parede de gelo congelada, cercada de rochas. '
    'Por enquanto ela não quebra e não dá passagem. No futuro o jogador poderá quebrá-la, mas a mecânica ainda será criada: '
    'é ideia futura, igual à porta inquebrável, e não uma pendência. '
    'Proposta: a posição (no fim da trilha principal; a relação com o campo verde não foi definida) e a aparência desenhada no mapa.'
)
places['altar_neve_montanha'] = L('Altar de pedra coberto de neve (subida da montanha)')
places['altar_neve_montanha']['mapa'] = (
    'Aprovado em 23/11/2026: ao lado da parede de gelo, no fim da trilha da subida, há um altar de pedra coberto de neve (não é baú). '
    'Ninguém dá a quest (nem deus nem NPC): o jogador só encontra o altar e clica. Nível mínimo 6 (aprovado). '
    'Com Level 6 ou mais, o clique entrega as Luvas Cheirís (armadura 1, 8 oz, vocação Qualquer, sem set), uma vez por personagem. '
    'Descrição: “Luvas de couro grosso, frias ao toque, firmes para segurar o que outras mãos não conseguem.” '
    'Com as luvas equipadas, o jogador pode usar adagas especiais, punhais especiais de duas mãos e pedras mágicas especiais; sem elas, não pode. '
    'As luvas evitam o dano de veneno que os Punhais Arachnos, a Faca Arachnos e o Talismã Arachnos causam no próprio jogador (5 de dano de veneno a cada segundo) enquanto ele os usa; sem as luvas, o uso é permitido, mas esse dano acontece. '
    'Aprovado: o personagem tem um espaço de equipamento para Luvas; as Luvas Cheirís se equipam nele (a posição na tela, se for desenhada, fica como Proposta). Aprovado: o Talismã Arachnos (pedra mágica especial do Mago; troca no Allaxos; 2 oz; descrição “Talismã verde de pedra lavrada que, preso à varinha, escorre veneno a cada feitiço.”; no máximo 30 ataques; sem as luvas, o Mago leva 5 de veneno por segundo). Aprovado em 25/11/2026: não pode ser retirado da varinha depois de colocado; só sai quando acabar (quando os 30 ataques terminam; o talismã some e a varinha volta ao normal). Pendente: as adagas especiais. Já aprovados também: os Punhais Arachnos do Knight e a Faca Arachnos do Paladino (1 mão, 3 oz, descrição “Faca leve de presa escura, equilibrada para voar e voltar à mão.”). '
    'Aprovado em 23/11/2026: abaixo do Level 6 o clique mostra “Volte quando for mais forte.” e não entrega as luvas (o mesmo padrão do monólito). Proposta: a posição e a aparência desenhadas no mapa.'
)
places['caminho_desce_montanha'] = L('Caminho que desce na montanha')
places['caminho_desce_montanha']['mapa'] = (
    'Aprovado: a descida é longa e, ao longo dela, aparecem Lithos (pequeno, HP 20) e Superlithos (grande, HP 45). '
    'No meio da descida fica o pequeno salão do Lithobras. No fundo, já dentro da montanha, está a Grande Entrada Esculpida (nome provisório). '
    'Lithos e Superlithos continuam também nos locais atuais (Lithos no subsolo −1; Superlithos no 2º e 3º andares do farol) e na boca da montanha. '
    'Pendente: quantidade e tamanho dos grupos. As formas desenhadas são só ilustrativas. '
    'Proposta: o traçado desta descida longa no mapa.'
)
places['salao_pedra_montanha'] = L('Pequeno salão da montanha')
places['salao_pedra_montanha']['mapa'] = (
    'Aprovado: o pequeno salão fica no meio da descida longa, antes do fundo (antes da Grande Entrada Esculpida). '
    'Lá está o Lithobras, bicho de pedra de quatro braços, o mais forte do jogo até agora, um pouco maior que o Superlithos. '
    'Vida 80, defesa 5, XP 60, velocidade 150; golpes de perto e arremesso de pedras a até 4 quadrados. O Lithobras aparece neste salão e também nos corredores de escavação que saem daqui. '
    'Loot já aprovado: 2..15 dracmas e a Bota Hóplon (armadura 1; só cai do Lithobras; não é forjada pelo Chalkeús). '
    'Chance de drop da bota 2% é Proposta (não aprovada). Aprovado em 25/11/2026: intervalo 2 s. Pendente / em aberto no monstro: armadura, dano, XP, Poder, velocidade (texto antigo; depois foram aprovados e, em 17/12/2026, o Poder virou Rank: o Lithobras é rank E). '
    'Proposta: o traçado e o tamanho do salão desenhados no mapa.'
)
places['lithobras'] = {
    'nome': 'Lithobras',
    'status': 'Parcial / com ressalva',
    'onde': 'Pequeno salão no meio da descida longa da montanha (depois da bifurcação, antes da Grande Entrada Esculpida no fundo) e também nos corredores de escavação de mina que saem desse salão. O traçado é Proposta.',
    'oque': 'Aprovado: bicho de pedra de quatro braços, o mais forte do jogo até agora, um pouco maior que o Superlithos. Nome Lithobras. Vida 80, defesa 5, rank E (atualizado em 17/12/2026; antes: Poder 2), XP 60, velocidade 150. Dano aprovado: 5..20 de perto e 10..30 no arremesso de pedra, os dois físicos (escudo e armadura reduzem). Dá golpes de perto e arremessa pedras a até 4 quadrados (1 quadrado = 1 metro). Loot: 2..15 dracmas, a Bota Hóplon (armadura 1; só cai do Lithobras, por enquanto o único lugar; vem pronta, não é forjada pelo Chalkeús) e o Braço de Pedra.',
    'notas': 'Aprovado em 22/11/2026 o nome, vida, defesa, o dano (5..20 / 10..30), o loot (2..15 dracmas, Bota Hóplon e Braço de pedra) e a presença nos corredores. Atualizado em 17/12/2026: rank E (antes, aprovado em 23/11/2026: Poder 2; o Laço de Cipó trava o Lithobras por 0,8 s); XP 60; velocidade de movimento 150. Proposta (não aprovada): golpe de perto quando está colado, arremesso a 2..4 quadrados; chance de drop da bota 2%. Aprovado em 25/11/2026: intervalo 2 s. Em aberto no monstro: armadura. O Braço de pedra ainda não tem nome final, atributos, chance nem uso (é material do próximo set). A forma desenhada é só ilustrativa.',
    'mapa': (
        'Aprovado: Lithobras. Quatro braços, um pouco maior que o Superlithos, o mais forte do jogo até agora. '
        'Vida 80, defesa 5, rank E (atualizado em 17/12/2026; antes: Poder 2), XP 60, velocidade 150; dano 5..20 de perto e 10..30 no arremesso (os dois físicos). O Laço de Cipó o trava por 0,8 s. Golpes de perto e arremesso de pedras a até 4 quadrados. Fica no pequeno salão, no meio da descida, e também nos corredores de escavação que saem do salão. '
        'Loot: 2..15 dracmas, a Bota Hóplon (armadura 1; só cai do Lithobras; não é forjada pelo Chalkeús; vem pronta, só como drop) e o Braço de Pedra. '
        'Chance de drop da bota 2% é Proposta (não aprovada). Também é Proposta: golpe de perto quando está colado, arremesso a 2..4 quadrados. Aprovado em 25/11/2026: intervalo 2 s. Pendente / em aberto no monstro: armadura. '
        'Proposta: o traçado do salão e dos corredores. A forma desenhada é só ilustrativa.'
    ),
}
places['grande_entrada_esculpida'] = L('Grande Entrada Esculpida (nome provisório)')
places['grande_entrada_esculpida']['nome'] = 'Grande Entrada Esculpida (nome provisório)'
places['grande_entrada_esculpida']['mapa'] = (
    'Aprovado: no fundo da descida longa há uma grande entrada de pedra esculpida, entalhada nas paredes da rocha, no meio da montanha. '
    'É um lugar bem grande, já dentro da montanha. '
    'O nome “Grande Entrada Esculpida” é descritivo e provisório: nenhum nome foi aprovado. '
    'Pendente: o que existe lá dentro e para onde a entrada leva; o nome definitivo. '
    'Proposta: o traçado, o tamanho e a aparência desenhados no mapa (colunas e relevos ilustrativos). '
    'O pequeno salão do Lithobras fica no caminho, no meio da descida, antes deste fundo (decisão de 22/11/2026).'
)

places['trilhos_mina'] = L('Trilhos da mina abandonada')
places['trilhos_mina']['mapa'] = (
    'Aprovado: da boca da caverna até o salão do Lithobras há trilhos de mina com carrinhos abandonados (alguns tombados, alguns parados, com minério). '
    'Os mineiros humanos da cidade (não os Durfs) abandonaram a escavação ao chegar ao salão. '
    'Proposta: o traçado dos trilhos, a posição dos carrinhos, as escoras de madeira e a picareta caída no chão. '
    'Pendente: nada além do traçado (as escoras e a picareta já estão marcadas como Proposta).'
)
places['corredores_mina_lithobras'] = L('Corredores de escavação de mina (salão do Lithobras)')
places['corredores_mina_lithobras']['mapa'] = (
    'Aprovado: a partir do salão do Lithobras (o mesmo salão no meio da descida; o Vinicyus chamou de “salão grande”) saem corredores de escavação de mina com trilhos de carrinho, continuando a mina abandonada. '
    'Pelos corredores se espalham cerca de 20 monstros de pedra (Lithobras e Superlithos misturados). '
    'Aprovado também: no fim do corredor mais profundo, perto da porta inquebrável de metal, está o monólito de pedra esculpida da quest da montanha. A porta fica fechada por enquanto e não tem nada atrás (ideia para o futuro, não é pendência). Pendente: a quantidade, a direção e o tamanho dos corredores. A quantidade exata e a distribuição dos cerca de 20 monstros. '
    'Proposta: três corredores estreitos; uns 8 Lithobras e uns 12 Superlithos ilustrativos; o traçado desenhado no mapa.'
)
places['monolito_montanha'] = L('Monólito de pedra esculpida (quest da montanha)')
places['monolito_montanha']['mapa'] = (
    'Aprovado em 22/11/2026: no fim do corredor mais profundo, perto da porta inquebrável de metal, há um monólito de pedra esculpida com uma fenda no centro. '
    'Ninguém dá essa quest (nem deus nem NPC): o jogador encontra o monólito e clica. '
    'Level 6 (nível mínimo 6, aprovado). Com Level 6 ou mais, o clique entrega a Clava Rópalon (primeira clava do jogo), uma vez só por personagem, com um clique só e sem mecânica extra (sem chave, enigma ou luta). '
    'Abaixo do Level 6 o clique não entrega a clava e mostra a mensagem “Volte quando for mais forte.” '
    'Clava Rópalon: ataque 11, 38 oz, uma mão (usa-se com escudo), vocação Qualquer. Cada golpe que causa dano tem 10% de chance de atordoar o inimigo por 1 s (sem andar e sem atacar; não acumula). A regra do stun é deste jogo, não do Tibia. '
    'Correção de 22/11/2026: esta quest não usa baú; no lugar dele está este monólito. '
    'A porta inquebrável, ao lado, fica fechada por enquanto e não tem nada atrás; não abre. O Vinicyus vai definir o que há nela no futuro (é só uma ideia, não uma pendência). A quest do monólito não tem mais pendência. '
    'Proposta: o traçado do corredor e a posição desenhados no mapa.'
)
places['porta_inquebravel_montanha'] = L('Porta inquebrável de metal (quest da montanha)')
places['porta_inquebravel_montanha']['mapa'] = (
    'Aprovado em 22/11/2026: no fim do corredor mais profundo há uma porta inquebrável de metal, perto do monólito de pedra esculpida. '
    'Por enquanto a porta fica fechada e não tem nada atrás; no mapa ela continua sem abrir. O Vinicyus vai definir o que há nela no futuro — é só uma ideia, não uma pendência. '
    'Proposta: o traçado e a aparência desenhados no mapa.'
)
places['caminho'] = {'nome': 'Caminho principal'

, 'status': 'Aprovado', 'onde': 'Em frente aos comerciantes, seguindo para o leste até o trevo', 'oque': 'O caminho passa pelos comerciantes e chega a um trevo (norte, leste, sul). Largura dobrada no mapa (16/11/2026).', 'notas': 'Da aba Cidade e Locais (visão geral). Com o templo no mar, o trecho do píer até aqui é proposta.'}
places['caminho_prop'] = {'nome': 'Caminho do píer até os comerciantes', 'status': 'Proposta', 'onde': 'Do píer do templo, pela praia, passando a oeste da biblioteca, até o caminho dos comerciantes', 'oque': 'Novo trecho necessário porque o templo foi para o mar (16/11/2026). O Vinicyus ainda não definiu o traçado.', 'notas': 'Pendência registrada na planilha.', 'mapa': 'PROPOSTA: traçado sugerido, não aprovado.'}
places['pier'] = {'nome': 'Píer do Templo de Poseidon', 'status': 'Aprovado', 'onde': 'Sai da praia, ao norte, atravessa a muralha por um portão e chega a uma plataforma no mar', 'oque': 'Píer largo de pedra com estátuas, obeliscos e braseiros, terminando na plataforma do templo.', 'notas': 'Templo no mar sobre um píer: decisão de 16/11/2026. O píer e o templo no mar não foram movidos no recuo da muralha norte (23/11/2026); o portão acompanha o novo muro.', 'mapa': 'A existência e o local (mar ao norte da praia) estão aprovados; a forma, a largura e a decoração são ilustrativas. O portão da muralha norte no caminho do píer foi recuado junto com o muro (23/11/2026).'}
places['trevo'] = {'nome': 'Trevo', 'status': 'Aprovado', 'onde': 'Fim do caminho principal, a leste dos comerciantes', 'oque': 'Opções: para cima (norte, até a praia), frente (leste, portão leste) e baixo (sul, portão sul).', 'notas': 'Da aba Cidade e Locais (visão geral). O desenho redondo é ilustrativo.'}
places['lote'] = {'nome': 'Área a definir', 'status': 'A definir', 'onde': '', 'oque': 'Lote neutro: o conteúdo desta área ainda não foi decidido.', 'notas': 'Áreas cinzas do mapa v1. O antigo lugar do templo, no oeste, também ficou a definir (16/11/2026).'}
places['fora'] = {'nome': 'Fora da cidade', 'status': 'A definir', 'onde': 'Além dos portões sul e leste', 'oque': 'O que tem do lado de fora ainda não foi definido. Árvores e campo são só ilustração.', 'notas': ''}
places['mar'] = {'nome': 'Mar', 'status': 'Aprovado', 'onde': 'Norte', 'oque': 'Mar ao norte da praia, com o templo no píer, o porto e o barco abandonado.', 'notas': ''}
def mtext(prefix):
    out = []
    for m in mis:
        if str(m[0]).startswith(prefix):
            rep = m[5] if len(m) > 5 and m[5] else "Não (uma vez por personagem)"
            out.append(f"{m[0]} (nível {m[2]}): {m[3]} Recompensa: {m[4]} {rep}.")
    return out
places['Atos']['missoes'] = mtext('1ª missão de Atos') + mtext('2ª missão de Atos') + mtext('3ª missão de Atos') + mtext('4ª missão de Atos') + mtext('5ª missão de Atos') + mtext('6ª missão de Atos')
places['farol']['missoes'] = mtext('5ª missão de Atos')
places['templo_artemis']['missoes'] = mtext('5ª missão de Atos') + mtext('6ª missão de Atos')
places['barco']['missoes'] = mtext('Primeira quest do barco')
places['biblioteca']['missoes'] = mtext('Quest da Atena')
places['torre']['missoes'] = mtext('Torre de Hermes —')
places['templo']['missoes'] = ['Nível 3: o jogador é chamado; ao clicar na estátua de Poseidon recebe direto a primeira magia (Sanation, Astrum ou Duplicarum). Abaixo do nível 3 a estátua diz “Volte quando for mais forte” (regra geral das estátuas, 20/11/2026). Missões dos deuses em revisão; quem fala com o jogador é o guia companheiro que ele escolhe (Fada, Duende, Coruja ou Salamandra).']
# monstros (para as zonas do subsolo e o Códex)
mon_ws = wb['Monstros']
MON_H = [c for c in next(mon_ws.iter_rows(min_row=4, max_row=4, values_only=True))]
MON = {}
for r in mon_ws.iter_rows(min_row=5, values_only=True):
    if r and r[0]: MON[r[0]] = {MON_H[i]: r[i] for i in range(len(MON_H)) if MON_H[i] and r[i] not in (None, '')}
DROPS = {}
for r in wb['Drops e Loot'].iter_rows(min_row=5, values_only=True):
    if r and r[0] and r[1]:
        DROPS.setdefault(r[0], []).append(f"{r[1]}: {r[2]} ({r[3]}; {str(r[4]).replace('.', ',')} oz) — {r[5]}")
def monplace(nome, extra):
    m = MON.get(nome, {})
    det = ' · '.join(f"{k}: {m[k]}" for k in ('HP', 'Defesa', 'Armadura', 'Dano', 'Tipo de dano', 'Intervalo', 'Alcance', 'XP') if k in m)
    return {'nome': nome, 'status': m.get('Status', ''), 'onde': m.get('Local', ''), 'oque': det + ('. ' + str(m['Outras regras']) if m.get('Outras regras') else ''), 'notas': m.get('Notas', '') or '', 'mapa': extra, 'loot': DROPS.get(nome, [])}

places['mon_Arachnos'] = monplace(
    'Arachnos',
    'Evolução do Arachnídion, nas vertentes (desvios sem saída) da subida da montanha, perto das árvores. '
    'Aprovado em 23/11/2026: um único ataque, mágico, sempre 20 de dano; 25% de chance de envenenar; '
    'se envenenar, combo 20 em t=2 s, 20 em t=4 s e 40 em t=8 s (total 100 com o golpe inicial); o veneno não acumula; '
    'loot 5 a 15 dracmas e presas. '
    'Aprovado em 23/11/2026: vida 55, defesa 3, armadura 1 e XP 55. '
    'Aprovado: velocidade 160. Aprovado em 25/11/2026: Presa de Arachnos 1..2, 20%, 0,2 oz e a descrição; chance 80% dos 5..15 dracmas. Atualizado em 17/12/2026: rank E (antes, aprovado em 26/11/2026: Poder 2, pela regra geral de classificação). '
    'Aprovado em 25/11/2026: intervalo 2 s (regra geral). Em aberto: alcance. '
    'Quantidades e traçado no mapa: Proposta. '
    'Aprovado em 23/11/2026: também espalhado pelo labirinto subterrâneo do Labirinto de Dédalo (quantidades pela regra geral, depois; posições: Proposta).'
)

places['mon_Megaglaux'] = monplace(
    'Megaglaux',
    'Evolução do Glaux; coruja grande. Aprovado em 23/11/2026: 3 no salão no interior da caverna à beira-mar '
    '(fim do caminho da vertente). A quantidade 3 no salão é aprovada; o restante do interior da caverna continua em aberto. '
    'Aprovado: vida 100, defesa 3, armadura 1, rank E (atualizado em 17/12/2026; antes: Poder 3, e o Laço de Cipó não travava; agora, rank E, o Laço o trava por 0,8 s), velocidade 150, XP 90. '
    'Ataque a cada 2 s (intervalo aprovado): dano físico de perto 25..50 (o mais forte do jogo até agora); '
    'com 30% de chance, no lugar desse golpe, lança Rajada de Vento (mágica) em cone frontal, na direção em que está olhando: '
    'alcance 4 quadrados, larguras 1, 3, 5, 5; quem está atrás ou dos lados não é atingido. '
    'Aprovado em 23/11/2026: o dano 25..39 é o da Rajada de Vento. '
    'Loot aprovado: 10..25 dracmas; 40% de 1..3 Penas de Glaux; 30% de 1..2 Gotas de Sophía; Elmo Alado 2%. '
    'Proposta: o traçado do salão no mapa é ilustrativo.'
)


places['muro_encosta_montanha'] = L('Muro de pedra da encosta da montanha')
places['muro_encosta_montanha']['mapa'] = (
    'Aprovado em 23/11/2026: um muro de pedra fecha a encosta da rampa escura '
    '(entre a guarita noroeste do lado oeste, a guarita norte e a ponte-portão do píer). '
    'A rampa escura fica bloqueada pelo muro. O muro não bloqueia a ponte nem a rua. '
    'Há uma fenda estreita, como uma rachadura, que é a entrada dos jogadores. Aprovado em 23/11/2026: os trilhos do Pátio dos Mineiros passam ao lado desta fenda (vão baixo no muro), não pela rachadura dos jogadores. '
    'Proposta: a posição e a forma exatas desenhadas no mapa (o recorte segue o print do Vinicyus).'
)
places['fenda_muro_montanha'] = L('Fenda da entrada da montanha')
places['fenda_muro_montanha']['mapa'] = (
    'Aprovado em 23/11/2026: no muro de pedra que fecha a encosta há uma fenda estreita, como uma rachadura, '
    'que é a entrada dos jogadores. Depois da fenda vem o caminho entre rochedos até a entrada da montanha. '
    'Proposta: a posição e a largura exatas desenhadas no mapa.'
)
places['caminho_rochedo_montanha'] = L('Caminho entre rochedos (antes da entrada da montanha)')
places['caminho_rochedo_montanha']['mapa'] = (
    'Aprovado em 23/11/2026: depois da fenda do muro, um caminho entre rochedos (paredes altas de rocha dos dois lados), '
    'sinuoso, com pelo menos 50 quadrados (1 quadrado = 1 m), SEM monstros, até a entrada da montanha. '
    'Só a partir da entrada da montanha (boca, blocos de pedra) os monstros começam a aparecer. '
    'O traçado desenhado no mapa é Proposta (ilustrativo); o comprimento exato é preenchido na geração do mapa.'
)

places['patio_mineiros'] = {'nome': 'Pátio dos Mineiros', 'status': 'Aprovado', 'onde': 'Quarteirão vazio em frente ao muro da fenda/encosta, entre a guarita oeste e a ponte (lote a oeste da rua do píer, ao sul do muro).', 'oque': 'Aprovado em 23/11/2026: só cenário, sem NPC e sem função. Trilhos vêm da mina abandonada, descem pelo caminho entre os rochedos, passam ao lado da fenda do muro e terminam no pátio; alguns carrinhos de minério parados; galpão de descarga de madeira com montes de argila, pedra e minério; balança grande de pesar minério; pequeno forno de fundição com fumaça; caixotes, picaretas encostadas e lampiões. A disposição desenhada é ilustrativa (Proposta). Os trilhos não passam pela fenda estreita dos jogadores: entram por um vão baixo ao lado dela, para não bloquear a passagem.', 'mapa': 'Aprovado em 23/11/2026: só cenário, sem NPC e sem função. Trilhos da mina abandonada descem pelo caminho entre rochedos, passam ao lado da fenda (vão baixo no muro; a rachadura dos jogadores fica livre) e terminam aqui. Carrinhos parados, galpão de descarga com montes de argila, pedra e minério, balança grande, forno de fundição com fumaça, caixotes, picaretas e lampiões. Traçado e disposição: Proposta.'}

# 18/12/2026: lago e rio (palavras do Vinicyus: “e esse azul, vai ser um rio que desagua no mar” e “com um laguinho ali do lado da montanha”)
places['lago_sul'] = {'nome': 'Lago ao sul da montanha (sem nome definido)', 'status': 'Parcial / com ressalva',
  'onde': 'Ao sul da montanha, encostado no pé sul dela, entre a montanha e o lado oeste da estrada norte–sul.',
  'oque': 'Laguinho definido pelo Vinicyus em 18/12/2026: “com um laguinho ali do lado da montanha”. Dele sai o rio que desagua no mar.',
  'mapa': 'Nome, tamanho e contorno exato: Proposta minha. No mapa: cerca de 1,3 km de largura, do pé sul da montanha até y ≈ −2217.'}
places['rio_sul'] = {'nome': 'Rio (sem nome definido)', 'status': 'Parcial / com ressalva',
  'onde': 'Sai da ponta sudeste do lago, cruza a estrada norte–sul, segue para leste ao sul da cidade, contorna por fora o sul e o leste da Floresta do leste e desagua no mar.',
  'oque': 'Rio definido pelo Vinicyus em 18/12/2026: “e esse azul, vai ser um rio que desagua no mar”.',
  'mapa': 'Nome, traçado exato e largura: Proposta minha. No mapa: cerca de 4,4 km, largura de ~90 a 110 m, ~160 m na foz.'}
places['ponte_rio_sul'] = {'nome': 'Ponte sobre o rio (proposta)', 'status': 'Proposta',
  'onde': 'Na estrada norte–sul, onde o rio cruza a estrada, por volta de y −2108.',
  'oque': 'Ponte simples para a estrada passar por cima do rio. Só visual.',
  'mapa': 'Proposta minha.'}
