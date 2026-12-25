# 25/12/2026 — Portão de saída ao sul da Cidade dos Goblins, caminho pelos 2 acampamentos de barracas
# até o pico nevado. Conteúdo aprovado pelo Vinicyus; traçado, posições e desenho: Proposta (ilustrativo).

ALTO = 'Superfície (0) · alto da montanha'

def _hz(x, y):
    return _zt(x, y)

PORTAO = (-168.0, 281.0)
# Traçado do print: sai do lado sul da paliçada, segue a encosta e continua até o pico nevado.
CAMINHO_ACAMP = [
    (-168.0, 279.0),
    (-166.0, 252.0),
    (-162.0, 224.0),
    (-157.0, 196.0),
    (-153.0, 164.0),
    (-149.0, 132.0),
    (-158.0, 104.0),
    (-188.0, 74.0),
    (-226.0, 46.0),
    (-262.0, 26.0),
    (-288.0, 16.0),
]
_faixa(CAMINHO_ACAMP, 3.8, '#cbb892', 'caminho_acampamentos_goblins', dz=0.4)

# Portão de saída: dois pilares e uma trave, na abertura sul.
_gz = _hz(*PORTAO) + 0.45
for _sx in (-4.2, 4.2):
    S(rect(PORTAO[0] + _sx - 1.1, PORTAO[1] - 1.1, PORTAO[0] + _sx + 1.1, PORTAO[1] + 1.1), _gz, _gz + 6.2, '#5a4632', 'montanha', 'portao_saida_cidade_goblins')
    S(rect(PORTAO[0] + _sx - 1.4, PORTAO[1] - 1.4, PORTAO[0] + _sx + 1.4, PORTAO[1] + 1.4), _gz + 6.2, _gz + 7.1, '#3f3226', 'montanha', 'portao_saida_cidade_goblins')
S(rect(PORTAO[0] - 5.4, PORTAO[1] - 0.7, PORTAO[0] + 5.4, PORTAO[1] + 0.7), _gz + 5.4, _gz + 6.4, '#4a3828', 'montanha', 'portao_saida_cidade_goblins')

def _barraca(x, y, place, cor='#c4a46a', teto='#8d6236'):
    z = _hz(x, y) + 0.3
    S(rect(x - 2.4, y - 1.8, x + 2.4, y + 1.8), z, z + 1.5, cor, 'montanha', place)
    S(rect(x - 2.8, y - 0.7, x + 2.8, y + 0.7), z + 1.5, z + 2.7, teto, 'montanha', place)
    S(rect(x - 2.2, y - 0.25, x + 2.2, y + 0.25), z + 2.7, z + 3.3, '#6e4a28', 'montanha', place)

def _cavaleiro(x, y, place):
    z = _hz(x, y) + 0.35
    S(rect(x - 2.2, y - 0.8, x + 2.0, y + 0.8), z + 0.4, z + 1.7, '#6b6258', 'montanha', place)
    S(circ(x + 2.2, y, 0.7, 6), z + 1.1, z + 2.2, '#5c554c', 'montanha', place)
    S(circ(x - 0.2, y, 0.6, 6), z + 1.7, z + 3.1, '#3d6b3a', 'montanha', place)

def _minerio_ferro(x, y, place, seed):
    z = _hz(x, y)
    r = 2.6
    SG(Polygon(blob(x, y, r, r * 0.8, n=9, j=0.2, seed=seed)), z, z + 2.4, '#4a4642', 'montanha', place)
    SG(Polygon(blob(x, y, r * 0.7, r * 0.55, n=8, j=0.2, seed=seed + 20)), z + 2.4, z + 3.3, '#5c5852', 'montanha', place)
    # veios metálicos (cinza claro), no lugar dos veios de lava
    SG(Polygon([(x - 1.5, y - 0.25), (x + 1.4, y + 0.15), (x + 1.3, y + 0.55), (x - 1.6, y + 0.15)]), z + 3.15, z + 3.45, '#c5c1b6', 'montanha', place)
    SG(Polygon([(x - 0.3, y - 1.2), (x + 0.25, y + 1.1), (x + 0.65, y + 1.0), (x + 0.1, y - 1.3)]), z + 3.15, z + 3.45, '#9ea3a8', 'montanha', place)

# 2 acampamentos de barracas, ao lado oeste do caminho (lado direito do traçado no print).
ACAMP1 = (-174.0, 194.0)
ACAMP2 = (-166.0, 128.0)
for _i, (_ax, _ay) in enumerate((ACAMP1, ACAMP2)):
    _place_c = 'acampamento_barracas_%d' % (_i + 1)
    _place_m = 'minerio_ferro_acampamento_%d' % (_i + 1)
    for _dx, _dy in ((-5.5, 3.5), (0.5, 5.0), (5.5, 2.5), (-3.0, -3.5), (3.5, -4.0)):
        _barraca(_ax + _dx, _ay + _dy, _place_c)
    _cavaleiro(_ax - 1.5, _ay + 0.5, 'mon_Goblin Cavaleiro de Lobo')
    _cavaleiro(_ax + 4.0, _ay - 1.0, 'mon_Goblin Cavaleiro de Lobo')
    for _k, (_dx, _dy) in enumerate(((-7.5, -1.0), (-6.0, -6.5), (7.0, -2.0))):
        _minerio_ferro(_ax + _dx, _ay + _dy, _place_m, 700 + _i * 10 + _k)

# Marco no pico nevado (destino; conteúdo A definir)
PICO = (-288.0, 16.0)
_pz = _hz(*PICO)
S(circ(PICO[0], PICO[1], 1.3, 8), _pz, _pz + 3.2, '#d8d4cc', 'montanha', 'pico_nevado_montanha')
S(circ(PICO[0], PICO[1], 0.7, 8), _pz + 3.2, _pz + 4.4, '#b9b4aa', 'montanha', 'pico_nevado_montanha')

_LAVA = ('Mesmo contexto da Pedra de Lava: 1 unidade por clique na rocha, instantâneo; a partir de Mineração 14, 10% de chance de sair 2; a rocha volta em 5 minutos; exige Mineração 16; minerar não exige as Luvas Cheirís. '
         'A diferença é o item extraído: sai Minério de Ferro (o mesmo item das 5 unidades da Parede de ferro), e não Pedra de Lava.')
_CAMP = ('Aprovado em 25/12/2026 pelo Vinicyus: acampamento de barracas (não é uma aldeia), guardado por Goblins Cavaleiros de Lobo (goblins montados em lobos), com veios/rochas de Minério de Ferro para minerar. '
         + _LAVA + ' Quantidade de barracas, de cavaleiros e de rochas, e o desenho: Proposta (ilustrativo).')

places['portao_saida_cidade_goblins'] = {
    'nome': 'Portão de saída da Cidade dos Goblins',
    'status': 'Aprovado',
    'andar': ALTO,
    'onde': 'Na paliçada da Cidade dos Goblins, no lado sul, de onde parte o caminho do traçado feito pelo Vinicyus ao longo da encosta da montanha.',
    'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: a Cidade dos Goblins tem um portão de saída nesse lado da paliçada, de onde sai um caminho que segue pela encosta da montanha, passa por 2 acampamentos de barracas e continua até o pico nevado.',
    'mapa': 'Lado sul e aparência do portão: Proposta (ilustrativo), seguindo o lado de onde parte o traçado vermelho do print. A mini fortaleza continua sendo a entrada principal, no lado oeste.',
}
places['caminho_acampamentos_goblins'] = {
    'nome': 'Caminho do portão de saída até o pico nevado',
    'status': 'Aprovado',
    'andar': ALTO,
    'onde': 'Sai do portão de saída ao sul da Cidade dos Goblins e acompanha a borda/encosta da montanha, passando pelos 2 acampamentos de barracas, até o pico nevado.',
    'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: há um caminho saindo do portão da Cidade dos Goblins, no traçado que ele desenhou. Ao longo dele há 2 acampamentos de barracas. O caminho continua subindo até o ponto mais alto, o pico nevado, cujo conteúdo ainda será definido.',
    'mapa': 'Traçado desenhado: Proposta (ilustrativo), acompanhando o traçado vermelho do print e a continuação até o pico.',
}
places['acampamento_barracas_1'] = {
    'nome': 'Acampamento de barracas 1',
    'status': 'Aprovado',
    'andar': ALTO,
    'onde': 'No caminho que sai do portão sul da Cidade dos Goblins, no primeiro círculo do traçado.',
    'oque': _CAMP,
    'mapa': 'Posição ao lado oeste do caminho: Proposta (ilustrativo), no primeiro círculo vermelho do print.',
}
places['acampamento_barracas_2'] = {
    'nome': 'Acampamento de barracas 2',
    'status': 'Aprovado',
    'andar': ALTO,
    'onde': 'Mais adiante no mesmo caminho, no segundo círculo do traçado, antes da subida final ao pico nevado.',
    'oque': _CAMP,
    'mapa': 'Posição ao lado oeste do caminho: Proposta (ilustrativo), no segundo círculo vermelho do print.',
}
for _i in (1, 2):
    places['minerio_ferro_acampamento_%d' % _i] = {
        'nome': 'Minério de Ferro — acampamento de barracas %d' % _i,
        'status': 'Aprovado',
        'andar': ALTO,
        'onde': 'No acampamento de barracas %d, ao longo do caminho que sai do portão sul da Cidade dos Goblins.' % _i,
        'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: nesses acampamentos há minério de ferro para minerar, no mesmo contexto da Pedra de Lava (o tempo e as regras), só que sai Minério de Ferro. ' + _LAVA,
        'mapa': 'Rochas desenhadas com veios metálicos claros: Proposta (ilustrativo). Quantidade de rochas: Proposta.',
    }
places['pico_nevado_montanha'] = {
    'nome': 'Pico nevado — destino do caminho (A definir)',
    'status': 'Pendente',
    'andar': ALTO,
    'onde': 'No ponto mais alto da montanha, o pico nevado ao sul, acima dos 2 acampamentos de barracas no print.',
    'oque': 'Aprovado em 25/12/2026 pelo Vinicyus: o caminho que sai do portão da Cidade dos Goblins e passa pelos 2 acampamentos de barracas continua subindo até este pico nevado. O conteúdo do pico ainda vai ser definido por ele: A definir.',
    'mapa': 'Pico identificado pelo círculo vermelho do print. Marco desenhado: Proposta (ilustrativo).',
}
if 'cidade_goblins' in places:
    places['cidade_goblins']['oque'] = places['cidade_goblins'].get('oque', '') + ' Aprovado em 25/12/2026: há um portão de saída no lado sul da paliçada, de onde sai um caminho pela encosta, com 2 acampamentos de barracas guardados por Goblins Cavaleiros de Lobo e com mineração de Minério de Ferro, seguindo até o pico nevado (conteúdo do pico: A definir).'
if 'mon_Goblin Cavaleiro de Lobo' in places:
    places['mon_Goblin Cavaleiro de Lobo']['onde'] = 'Cidade dos Goblins, na planície no topo da montanha, e nos 2 acampamentos de barracas do caminho que sai do portão sul até o pico nevado.'

def _lab(t, x, y, p, s, sub):
    data['labels'].append({'t': t, 'll': ll(x, y), 'p': p, 's': s, 'sub': sub})

_lab('Portão de saída', -168, 274, 'portao_saida_cidade_goblins', 'ok', ALTO + ' · lado sul da paliçada')
_lab('Caminho dos acampamentos', -150, 230, 'caminho_acampamentos_goblins', 'ok', ALTO + ' · até o pico nevado')
_lab('Acampamento de barracas 1', -186, 198, 'acampamento_barracas_1', 'ok', ALTO + ' · Goblins Cavaleiros de Lobo · Minério de Ferro')
_lab('Minério de Ferro', -184, 186, 'minerio_ferro_acampamento_1', 'ok', ALTO + ' · Mineração 16 · mesmo contexto da Pedra de Lava')
_lab('Acampamento de barracas 2', -178, 132, 'acampamento_barracas_2', 'ok', ALTO + ' · Goblins Cavaleiros de Lobo · Minério de Ferro')
_lab('Minério de Ferro', -176, 120, 'minerio_ferro_acampamento_2', 'ok', ALTO + ' · Mineração 16 · mesmo contexto da Pedra de Lava')
_lab('Pico nevado (A definir)', -288, 28, 'pico_nevado_montanha', 'def', ALTO + ' · destino do caminho · conteúdo A definir')

# bearing 180: norte para baixo, para a vista ficar parecida com o print (sul para cima).
tgt('portao_saida_cidade_goblins', -168, 276, 18.2, pitch=55, bearing=180)
tgt('caminho_acampamentos_goblins', -170, 180, 16.6, pitch=52, bearing=180)
tgt('acampamento_barracas_1', -174, 194, 18.0, pitch=55, bearing=180)
tgt('acampamento_barracas_2', -166, 128, 18.0, pitch=55, bearing=180)
tgt('minerio_ferro_acampamento_1', -180, 190, 18.6, pitch=58, bearing=180)
tgt('minerio_ferro_acampamento_2', -172, 124, 18.6, pitch=58, bearing=180)
tgt('pico_nevado_montanha', -288, 16, 16.8, pitch=50, bearing=180)

def _passo(n, x, y, txt, ramo, p):
    return {'n': n, 'll': ll(x, y), 't': txt, 'andar': ALTO, 'ramo': ramo, 'p': p}

data['trajeto'].extend([
    _passo('14', -168, 268, 'Portão de saída · lado sul da Cidade dos Goblins', 'ferro', 'portao_saida_cidade_goblins'),
    _passo('15', -168, 194, 'Acampamento de barracas 1', 'ferro', 'acampamento_barracas_1'),
    _passo('16', -158, 128, 'Acampamento de barracas 2', 'ferro', 'acampamento_barracas_2'),
    _passo('17', -280, 22, 'Pico nevado · destino do caminho (A definir)', 'ferro', 'pico_nevado_montanha'),
])
data['rotas']['features'].append({
    'type': 'Feature',
    'properties': {'ramo': 'ferro'},
    'geometry': {'type': 'LineString', 'coordinates': [ll(*p) for p in CAMINHO_ACAMP]},
})

with open(OUT, 'w') as f:
    f.write('window.CIDADE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('p8 acampamentos: portão sul, caminho, 2 acampamentos, pico nevado')
