#!/usr/bin/env python3
"""Site 1.146 (Conversas): Números e Ajustes na base do menu do módulo, Conversas em janela separada no computador e aviso de fechamento
sozinho. Precisa do motor 1.18.0. Troca os dois blocos do módulo (conversas_145 por conversas_146). Aplica sobre o site 1.145."""
import hashlib, pathlib, sys
F = pathlib.Path(__file__).resolve().parent
P = F.parent / 'index.html'
s = P.read_text(encoding='utf-8')
BASE = 'da0bff644503'
if hashlib.sha256(s.encode('utf-8')).hexdigest()[:12] != BASE:
    sys.exit('index.html não é o 1.145 esperado (' + BASE + '): pare e faça o rebase.')
def troca(velho, novo, n=1):
    global s
    if s.count(velho) != n: sys.exit('trecho esperado %dx, achado %dx: %s' % (n, s.count(velho), velho[:90]))
    s = s.replace(velho, novo)
ler = lambda n: (F / n).read_text(encoding='utf-8').strip()
troca("var VERSAO_SITE = '1.145';", "var VERSAO_SITE = '1.146';")
troca(ler('conversas_145.css'), ler('conversas_146.css'))
ico = s[s.index("var ICO_CONVERSAS = "):s.index("function temConversas()")]  # o 1.144 pôs o ícone do menu dentro do bloco
com = lambda n: ler(n).replace("function temConversas()", ico + "function temConversas()", 1)
troca(com('conversas_145.js'), com('conversas_146.js'))
troca("('conversas.pagina conversas.ficha conversas.inicio ", "('conversas.numeros conversas.pagina conversas.ficha conversas.inicio ")
P.write_text(s, encoding='utf-8')
(P.parent / 'versao.json').write_text('{"versao": "1.146", "obrigatoria": "1.136"}\n', encoding='utf-8')
print('ok · index.html sha256', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
