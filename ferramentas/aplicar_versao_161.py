#!/usr/bin/env python3
"""Site 1.160 → 1.161: o cabeçalho mais baixo da 1.160 passa a valer para todos, e não só para quem usa a navegação nova. SÓ troca
seletores do bloco CSS da v1.160 (e o comentário dele) e o número da versão. Conversas em tela ampla segue só com a navegação nova.
Uso: aplicar_versao_161.py <pasta do site na base> <pasta de saída>   REBASE: trocar BASE/VERSAO_DE/VERSAO_PARA."""
import sys, hashlib, os, json
BASE, VERSAO_DE, VERSAO_PARA, OBRIGATORIA = '0507de2413a3', '1.160', '1.161', '1.136'
pasta, dst = sys.argv[1:]
s = open(os.path.join(pasta, 'index.html'), encoding='utf-8', newline='').read()
sha = lambda t: hashlib.sha256(t.encode()).hexdigest()[:12]
if sha(s) != BASE: sys.exit('index.html diferente da base ' + VERSAO_DE + ': ' + sha(s) + '. Refazer sobre o que está no ar.')
i = s.index('/* ---------- v1.160: Conversas em tela ampla'); f = s.index('\nbody.cnl .topo{display:none}', i)
b = antes = s[i:f]
for de, para, n in [('body.nav2:not(.cnl) .topo', 'body:not(.cnl) .topo', 3), ('  body.nav2 .topo', '  body .topo', 3),
                    ('   Tudo depende de body.nav2 (navegação nova): desligada, nada muda.\n', '', 1),
                    ('1) Cabeçalho mais baixo em todos os módulos (computador e celular), com toque de 44 px em tela de toque.', '1) Cabeçalho mais baixo em todos os módulos (computador e celular), com toque de 44 px. Para todos desde a v1.161.', 1),
                    ('2) Em Conversas, no computador (body.cnl),', '2) Só com a navegação nova: em Conversas, no computador (body.cnl),', 1)]:
    if b.count(de) != n: sys.exit(f'"{de[:40]}" casou {b.count(de)} vez(es), esperado {n}')
    b = b.replace(de, para)
V = "var VERSAO_SITE = '%s';"
if s.count(V % VERSAO_DE) != 1: sys.exit('versão não encontrada')
s = (s[:i] + b + s[f:]).replace(V % VERSAO_DE, V % VERSAO_PARA)
open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8', newline='').write(s)
open(os.path.join(dst, 'versao.json'), 'w').write(json.dumps({'versao': VERSAO_PARA, 'obrigatoria': OBRIGATORIA}) + '\n')
print('index', BASE, '→', sha(s)); print(b)
