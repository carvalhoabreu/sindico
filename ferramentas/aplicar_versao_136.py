#!/usr/bin/env python3
"""Site 1.136 (Migração da Manutenção · M6 · Fase A, correção 2): na abertura na hora, o banco novo só ATUALIZA
(título, descrição, urgência) o que o motor já mostrou. Tarefa que a consulta do banco não trouxe FICA como o motor
mostrou; só sai se o banco confirmar, lendo a própria tarefa, que ela não está mais aberta (concluída). Leitura
recusada ou tarefa ausente no banco = fica. Motivo: 29/12, um operador da SJC via 11 abertas no motor e 6 no banco
(a regra do banco ainda não iguala "casa" e direcionadas). Aplica sobre o site 1.135 (index c8ebbd45e4ad).
Modo novo BN_FASEA = 'mostrar2': só a 1.136+ mostra primeiro; aparelhos ainda na 1.132–1.135 continuam só comparando até atualizar."""
import hashlib, pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
s = P.read_text(encoding='utf-8')
BASE = 'c8ebbd45e4ad'
if hashlib.sha256(s.encode('utf-8')).hexdigest()[:12] != BASE:
    sys.exit('index.html não é o 1.135 esperado (' + BASE + '): pare e faça o rebase.')
def troca(velho, novo, n=1):
    global s
    if s.count(velho) != n: sys.exit('trecho esperado %dx, achado %dx: %s' % (n, s.count(velho), velho[:90]))
    s = s.replace(velho, novo)
troca("var VERSAO_SITE = '1.135';", "var VERSAO_SITE = '1.136';")
troca("    var b = ban[t.id]; if (!b) return; // concluída ou fora da vista: some\n",
      "    var b = ban[t.id]; if (!b) { faltam.push(t.id); nova.push(t); return; } // v1.136: a consulta não trouxe → fica como o motor mostrou (só sai se o banco confirmar concluída)\n")
troca("  var ban = {}, vistos = {}, nova = [], condos = {};\n  docs.forEach(function (d) { var x = d.data(); ban[x.codigo || d.id] = x; });",
      "  var ban = {}, vistos = {}, nova = [], condos = {}, faltam = [];\n  docs.forEach(function (d) { var x = d.data(); ban[x.codigo || d.id] = x; });")
troca("  S.dados.tarefas = nova;\n  desenhar();\n  return Object.keys(ban).length;\n}",
      "  S.dados.tarefas = nova;\n  desenhar();\n  FA.faltam = faltam.length;\n  if (faltam.length) faConfirmarSumidas(faltam);\n  return Object.keys(ban).length;\n}\n"
      "/** v1.136: para cada tarefa que a consulta não trouxe, lê a própria tarefa no banco; sai da tela só se ela existir e não estiver aberta. */\n"
      "function faConfirmarSumidas(ids) {\n"
      "  var F = CNR.F, sair = {}, n = 0;\n"
      "  Promise.all(ids.slice(0, 40).map(function (id) {\n"
      "    return F.getDoc(F.doc(CNR.db, 'tarefas', id)).then(function (d) { if (d.exists() && d.data().status && d.data().status !== 'aberta') { sair[id] = 1; n++; } }).catch(function () {});\n"
      "  })).then(function () {\n"
      "    FA.concluidas = n;\n"
      "    if (!n || !S.dados || !S.dados.__inst) return;\n"
      "    S.dados.tarefas = S.dados.tarefas.filter(function (t) { return !sair[t.id]; });\n"
      "    desenhar();\n"
      "  });\n"
      "}")
troca(" *  v1.135: só atualiza (título, descrição, urgência) ou tira (concluída) o que o motor já mostrou; nada a mais. */",
      " *  v1.135: nada a mais. v1.136: só atualiza (título, descrição, urgência); tira apenas o que o banco confirma concluído. */")
troca("';banco:' + n + ';extras:' + (FA.extras || 0)); // v1.135",
      "';banco:' + n + ';extras:' + (FA.extras || 0) + ';faltam:' + (FA.faltam || 0)); // v1.135 · v1.136")
troca("  try { if (!c || c.fasea !== 'mostrar' || !S.dados", "  try { if (!c || !faMostra(c) || !S.dados")
troca("  var c = faCfgLer(); if (!c || c.fasea !== 'mostrar' || !c.escopo) return false;", "  var c = faCfgLer(); if (!c || !faMostra(c) || !c.escopo) return false;")
troca("function faModoMostrar() { var c = faCfgLer(); return !!(c && c.fasea === 'mostrar' &&", "/** v1.136: 'mostrar2' só é entendido a partir da 1.136 (as 1.132–1.135 ignoram e seguem comparando); 'mostrar' vale também. */\nfunction faMostra(c) { return !!c && /^mostrar/.test(String(c.fasea || '')); }\nfunction faModoMostrar() { var c = faCfgLer(); return !!(c && faMostra(c) &&")
P.write_text(s, encoding='utf-8')
(P.parent / 'versao.json').write_text('{"versao": "1.136", "obrigatoria": "1.136"}\n', encoding='utf-8')
print('ok · index.html sha256', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
