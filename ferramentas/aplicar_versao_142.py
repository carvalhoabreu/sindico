#!/usr/bin/env python3
"""Site 1.142 (Migração da Manutenção · M6 · Fase B · lote 1 · passo 1): as consultas da Manutenção no banco acompanham as
regras v3.1 (leitura igual à visibilidade do motor). Além de "livre" e "só a própria empresa", o app passa a pedir o que foi
direcionado à pessoa (direcionadoUid) e, para Gestor, Líder e colega de posto da mesma empresa, o que foi direcionado a um posto
da empresa (direcionadoPostoEmpresaId, carimbo do servidor). O escopo vem do motor 1.15.0 (portal.banco); com motor mais antigo
as chaves novas não vêm e nada muda. Nada muda na tela: na Fase A o banco só atualiza o que o motor já mostrou.
Aplica sobre o site 1.141 (index e3a6ba867253); construído em 30/12 sobre a 1.137 como 1.138 e refeito sobre a 1.140 e a 1.141."""
import hashlib, pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
s = P.read_text(encoding='utf-8')
BASE = 'e3a6ba867253'
if hashlib.sha256(s.encode('utf-8')).hexdigest()[:12] != BASE:
    sys.exit('index.html não é o 1.141 esperado (' + BASE + '): pare e faça o rebase.')
def troca(velho, novo, n=1):
    global s
    if s.count(velho) != n: sys.exit('trecho esperado %dx, achado %dx: %s' % (n, s.count(velho), velho[:90]))
    s = s.replace(velho, novo)
troca("var VERSAO_SITE = '1.141';", "var VERSAO_SITE = '1.142';")
troca("/** Consultas do jeito que a regra do banco aceita: ambiente inteiro, ou por condomínio (livre / só a empresa / o que o posto vê). */",
      "/** Consultas do jeito que a regra do banco aceita: ambiente inteiro, ou por condomínio (livre / só a empresa / o que o posto vê).\n"
      " *  v1.142 (regras v3.1): soma o que foi direcionado à pessoa e o que foi direcionado a um posto da empresa dela. */")
troca("""  var add = function (cs, emp) {
    for (var i = 0; i < (cs || []).length; i += 10) {
      var l = cs.slice(i, i + 10), f = base();
      f.push(l.length === 1 ? F.where('condominioId', '==', l[0]) : F.where('condominioId', 'in', l));
      if (emp) f.push(F.where('empresaId', '==', emp));""",
"""  var add = function (cs, campo, valor) {
    for (var i = 0; i < (cs || []).length; i += 10) {
      var l = cs.slice(i, i + 10), f = base();
      f.push(l.length === 1 ? F.where('condominioId', '==', l[0]) : F.where('condominioId', 'in', l));
      if (campo) f.push(F.where(campo, '==', valor));""")
troca("  else { add(e.livres); if (e.empresaId) add(e.daEmpresa, e.empresaId); add(e.postoCondominios); }",
      "  else {\n    add(e.livres); if (e.empresaId) add(e.daEmpresa, 'empresaId', e.empresaId);\n"
      "    if (CNR.uid) add(e.direcionadas, 'direcionadoUid', CNR.uid); // v1.142: direcionada a mim, de qualquer empresa\n"
      "    add(e.postoCondominios);\n"
      "    if (e.empresaId) add(e.postoDirecionadas, 'direcionadoPostoEmpresaId', e.empresaId); // v1.142: direcionada a um posto da minha empresa\n  }")
P.write_text(s, encoding='utf-8')
(P.parent / 'versao.json').write_text('{"versao": "1.142", "obrigatoria": "1.136"}\n', encoding='utf-8')
print('ok · index.html sha256', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
