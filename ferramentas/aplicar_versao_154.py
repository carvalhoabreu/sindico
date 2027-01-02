#!/usr/bin/env python3
"""Site 1.153 → 1.154 (Navegação nova · N1d, preparação: medir, Criar direto, Roteiro). SÓ ACRESCENTA um bloco de JS antes do iniciar(),
troca o número da versão e, na privacidade.html, uma frase e a data. O nav.json não muda. Confere que o resto é a base byte a byte.
Uso: aplicar_versao_154.py <pasta do site na base> <nav2_154.js> <pasta de saída>
REBASE: se outra sessão publicar antes, troque BASE/BASE_PRIV/VERSAO_DE/VERSAO_PARA; as âncoras precisam casar 1 vez."""
import sys, hashlib, os, json, re
BASE, BASE_PRIV, VERSAO_DE, VERSAO_PARA, OBRIGATORIA = 'e990dee94963', '9999a7721b92', '1.153', '1.154', '1.136'
DATA_DE, DATA_PARA = '11 de dezembro de 2026', '1 de janeiro de 2027'
FRASE = (' O aplicativo também conta quantos toques e quanto tempo leva para abrir uma tarefa, e se ela foi concluída ou abandonada, '
         'junto do tipo de perfil. Não registra o que foi escrito nem em que você tocou.')
pasta, fjs, dst = sys.argv[1:]
ler = lambda f: open(f, encoding='utf-8').read()
sha = lambda t: hashlib.sha256(t.encode()).hexdigest()[:12]
s, p, js = ler(os.path.join(pasta, 'index.html')), ler(os.path.join(pasta, 'privacidade.html')), ler(fjs).rstrip('\n')
if sha(s) != BASE: sys.exit('index.html diferente da base ' + VERSAO_DE + ': ' + sha(s) + '. Refazer sobre o que está no ar.')
if sha(p) != BASE_PRIV: sys.exit('privacidade.html diferente da base: ' + sha(p))
antes, pantes = s, p
def troca(t, a, c, nome):
    if t.count(a) != 1: sys.exit(f'troca "{nome}": casou {t.count(a)} vez(es), esperado 1')
    return t.replace(a, c)
V = "var VERSAO_SITE = '%s';"
s = troca(s, V % VERSAO_DE, V % VERSAO_PARA, 'versão')
s = troca(s, "\niniciar();\n", "\n" + js + "\n\niniciar();\n", 'JS antes do iniciar()')
if s.replace("\n" + js + "\n\niniciar();\n", "\niniciar();\n").replace(V % VERSAO_PARA, V % VERSAO_DE) != antes: sys.exit('há diferença fora do bloco acrescentado')
fim = 'nem localização. Os registros detalhados'
p = troca(p, fim, 'nem localização.' + FRASE + ' Os registros detalhados', 'frase da privacidade')
p = troca(p, 'Última atualização: ' + DATA_DE, 'Última atualização: ' + DATA_PARA, 'data da privacidade')
if p.replace(FRASE, '').replace(DATA_PARA, DATA_DE) != pantes: sys.exit('privacidade: há diferença além da frase e da data')
for proibido in ['gravar(', 'fetch(', 'CNR.', 'BNG', 'BNC', 'enviarObs', 'firebase', 'XMLHttpRequest', 'localStorage', 'sendBeacon', '.email', '.titulo', '.descricao', '.condo', 'api(\'']:
    if proibido in js: sys.exit('o bloco novo não pode usar: ' + proibido)
for v in re.findall(r'^var (\w+)|^function (\w+)', js, re.M):
    n = v[0] or v[1]
    if re.search(r'\b(?:var|function) ' + n + r'\b', antes): sys.exit('nome já existe na base: ' + n)
os.makedirs(os.path.join(dst, 'ferramentas'), exist_ok=True)
grava = lambda f, t: open(os.path.join(dst, f), 'w', encoding='utf-8').write(t)
grava('index.html', s); grava('privacidade.html', p)
grava('versao.json', json.dumps({'versao': VERSAO_PARA, 'obrigatoria': OBRIGATORIA}) + '\n')
print('index', BASE, '→', sha(s), '| privacidade', BASE_PRIV, '→', sha(p), '| versao.json', VERSAO_PARA, '| bloco', sha(js), len(js.splitlines()), 'linhas')
