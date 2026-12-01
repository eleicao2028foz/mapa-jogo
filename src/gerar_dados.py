# Gera data.js do mapa 3D da cidade inicial (v3). Partes em src/partes/, executadas em ordem.
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'partes')
G = {'__name__': '__main__'}
for f in sorted(os.listdir(D)):
    if f.endswith('.py'):
        exec(compile(open(os.path.join(D, f), encoding='utf-8').read(), f, 'exec'), G)
