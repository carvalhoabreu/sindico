#!/usr/bin/env python3
"""Site 1.135 (Migração da Manutenção · M6 · Fase A, correção): na abertura na hora, o banco novo só ATUALIZA ou TIRA
tarefas que o motor já mostrou à pessoa; tarefa que só o banco tem não entra (entra quando o motor confirmar).
Motivo: 28/12, um posto de Equipe local via 1 tarefa aberta no motor e 3 no banco (a regra do banco ainda não iguala a
visibilidade do motor para Equipe local). Aplica sobre o site 1.134 (index.html sha256 começa por 4ebb5cd8a827)."""
import hashlib, pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
s = P.read_text(encoding='utf-8')
BASE = '4ebb5cd8a827'
if hashlib.sha256(s.encode('utf-8')).hexdigest()[:12] != BASE:
    sys.exit('index.html não é o 1.134 esperado (' + BASE + '): pare e faça o rebase.')
def troca(velho, novo, n=1):
    global s
    if s.count(velho) != n: sys.exit('trecho esperado %dx, achado %dx: %s' % (n, s.count(velho), velho[:90]))
    s = s.replace(velho, novo)
troca("var VERSAO_SITE = '1.134';", "var VERSAO_SITE = '1.135';")
a = s.index("  var cat = ((S.dados.catalogo || []).filter(function (c) { return norm(c.nome) === 'MANUTENCAO'; })[0]) || { nome: 'Manutenção' };\n  Object.keys(ban).forEach(function (id) {")
b = s.index("  S.dados.tarefas = nova;\n  desenhar();\n  return Object.keys(ban).length;", a)
s = s[:a] + ("  // v1.135: tarefa que só o banco tem NÃO entra (o motor decide quem vê o quê até o corte); só conta, para o desempenho\n"
             "  FA.extras = Object.keys(ban).filter(function (id) { return !vistos[id]; }).length;\n") + s[b:]
troca("/** Troca, na tela guardada, as tarefas de Manutenção pelas abertas do banco. Devolve quantas vieram do banco. */",
      "/** Troca, na tela guardada, as tarefas de Manutenção pelas abertas do banco. Devolve quantas vieram do banco.\n *  v1.135: só atualiza (título, descrição, urgência) ou tira (concluída) o que o motor já mostrou; nada a mais. */")
troca("    cnrLog('ok', Math.round(dspAgora() - FA.t0), 'fa:inst;ms:' + msInst + ';banco:' + n);",
      "    cnrLog('ok', Math.round(dspAgora() - FA.t0), 'fa:inst;ms:' + msInst + ';banco:' + n + ';extras:' + (FA.extras || 0)); // v1.135")
P.write_text(s, encoding='utf-8')
j = (P.parent / 'versao.json')
j.write_text('{"versao": "1.135", "obrigatoria": "1.132"}\n', encoding='utf-8')
print('ok · index.html sha256', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
