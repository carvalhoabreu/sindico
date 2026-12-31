#!/usr/bin/env python3
"""Site 1.145 (Conversas, etapa 1 do atendimento): disposição da prévia aprovada em 31/12/2026, respostas prontas, linha do tempo, notas do
contato, salvar anexos, levar para a tarefa, exportar em PDF, enviar mais tarde, urgências, reações e ligação registrada. Precisa do motor
1.17.0. Troca os dois blocos do módulo (conversas_144 por conversas_145). Aplica sobre o site 1.144."""
import hashlib, pathlib, sys
F = pathlib.Path(__file__).resolve().parent
P = F.parent / 'index.html'
s = P.read_text(encoding='utf-8')
BASE = '38431996f77e'
if hashlib.sha256(s.encode('utf-8')).hexdigest()[:12] != BASE:
    sys.exit('index.html não é o 1.144 esperado (' + BASE + '): pare e faça o rebase.')
def troca(velho, novo, n=1):
    global s
    if s.count(velho) != n: sys.exit('trecho esperado %dx, achado %dx: %s' % (n, s.count(velho), velho[:90]))
    s = s.replace(velho, novo)
ler = lambda n: (F / n).read_text(encoding='utf-8').strip()
troca("var VERSAO_SITE = '1.144';", "var VERSAO_SITE = '1.145';")
troca(ler('conversas_144.css'), ler('conversas_145.css'))
ico = s[s.index("var ICO_CONVERSAS = "):s.index("function temConversas()")]  # o 1.144 pôs o ícone do menu dentro do bloco
com = lambda n: ler(n).replace("function temConversas()", ico + "function temConversas()", 1)
troca(com('conversas_144.js'), com('conversas_145.js'))
troca("('conversas.inicio conversas.mudancas conversas.abrir ", "('conversas.pagina conversas.ficha conversas.inicio conversas.mudancas conversas.abrir ")
P.write_text(s, encoding='utf-8')
(P.parent / 'versao.json').write_text('{"versao": "1.145", "obrigatoria": "1.136"}\n', encoding='utf-8')
print('ok · index.html sha256', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
