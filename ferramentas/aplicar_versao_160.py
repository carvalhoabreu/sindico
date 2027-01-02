#!/usr/bin/env python3
"""Site 1.159 → 1.160 (Conversas em tela ampla no computador; cabeçalho mais baixo). SÓ ACRESCENTA um bloco de CSS no fim do
<style> e um de JS antes do iniciar(), e troca o número da versão. nav.json não muda. Arquivo novo: simbolo.png.
Uso: aplicar_versao_160.py <pasta do site na base> <pasta de saída>
REBASE: se outra sessão publicar antes, troque BASE/VERSAO_DE/VERSAO_PARA; as âncoras precisam casar 1 vez."""
import sys, hashlib, os, json, re
BASE, VERSAO_DE, VERSAO_PARA, OBRIGATORIA = '22c3456202c7', '1.159', '1.160', '1.136'
pasta, dst = sys.argv[1:]
aqui = os.path.dirname(os.path.abspath(__file__))
ler = lambda f: open(f, encoding='utf-8', newline='').read()
sha = lambda t: hashlib.sha256(t.encode()).hexdigest()[:12]
s, css, js = ler(os.path.join(pasta, 'index.html')), ler(os.path.join(aqui, 'conversas_160.css')).rstrip('\n'), ler(os.path.join(aqui, 'conversas_160.js')).rstrip('\n')
if sha(s) != BASE: sys.exit('index.html diferente da base ' + VERSAO_DE + ': ' + sha(s) + '. Refazer sobre o que está no ar.')
antes = s
def troca(t, a, c, nome):
    if t.count(a) != 1: sys.exit(f'troca "{nome}": casou {t.count(a)} vez(es), esperado 1')
    return t.replace(a, c)
V = "var VERSAO_SITE = '%s';"
s = troca(s, V % VERSAO_DE, V % VERSAO_PARA, 'versão')
s = troca(s, '\n</style>\n', '\n' + css + '\n</style>\n', 'CSS no fim do style')
s = troca(s, '\niniciar();\n', '\n' + js + '\n\niniciar();\n', 'JS antes do iniciar()')
if s.replace('\n' + js + '\n\niniciar();\n', '\niniciar();\n').replace('\n' + css + '\n</style>\n', '\n</style>\n').replace(V % VERSAO_PARA, V % VERSAO_DE) != antes: sys.exit('há diferença fora dos blocos acrescentados')
for proibido in ['gravar(', 'fetch(', "api('", 'BNG', 'BNC', 'localStorage', 'firebase']:
    if proibido in js: sys.exit('o bloco novo não pode usar: ' + proibido)
for v in re.findall(r'^var (\w+)|^function (\w+)', js, re.M):
    n = v[0] or v[1]
    if re.search(r'\b(?:var|function) ' + n + r'\b', antes): sys.exit('nome já existe na base: ' + n)
open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8', newline='').write(s)
open(os.path.join(dst, 'versao.json'), 'w').write(json.dumps({'versao': VERSAO_PARA, 'obrigatoria': OBRIGATORIA}) + '\n')
print('index', BASE, '→', sha(s), '| versao.json', VERSAO_PARA, '| css', sha(css), '| js', sha(js))
