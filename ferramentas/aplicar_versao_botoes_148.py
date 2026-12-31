#!/usr/bin/env python3
"""Site 1.148: botões menores no app todo, no tamanho do Conversas (28 px no computador, 34 px no celular e no tablet, com a área de
toque estendida). Só estilo: não muda motor, permissão nem dado. Aplica sobre o site 1.147."""
import hashlib, pathlib, sys
F = pathlib.Path(__file__).resolve().parent
P = F.parent / 'index.html'
s = P.read_text(encoding='utf-8')
BASE = '9da2115d4250'
if hashlib.sha256(s.encode('utf-8')).hexdigest()[:12] != BASE:
    sys.exit('index.html não é o 1.147 esperado (' + BASE + '): pare e faça o rebase.')
velho = "var VERSAO_SITE = '1.147';"
if s.count(velho) != 1: sys.exit('versão não encontrada')
s = s.replace(velho, "var VERSAO_SITE = '1.148';")
urg = 'data-acao="fecharJan">Cancelar</button><button class="bt urgencia ativa" id="btConfUrg">'
if s.count('<button class="bt claro" ' + urg) != 1: sys.exit('janela de urgência não encontrada')
s = s.replace('<button class="bt claro" ' + urg, '<button class="bt claro bt-cheio" ' + urg.replace('urgencia ativa"', 'urgencia ativa bt-cheio"'))  # ação final da janela continua grande
i = s.index('</style>')
s = s[:i] + (F / 'botoes_148.css').read_text(encoding='utf-8').strip() + '\n' + s[i:]
P.write_text(s, encoding='utf-8')
(P.parent / 'versao.json').write_text('{"versao": "1.148", "obrigatoria": "1.136"}\n', encoding='utf-8')
print('ok · index.html sha256', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
