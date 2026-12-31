#!/usr/bin/env python3
"""Site 1.147 sobre o 1.146 (commit 05663c8, index sha256 a8c57f975b2b…), com conferência de hash.
Migração da Manutenção · M6 · Fase B · lote 1 · passo 2 · ação 1: o follow-up simples grava direto no banco (canário de gravação).
Uso: aplicar_versao_147.py <index.html 1.146> <bng_147.js> <pasta de saída>   (gera index.html e versao.json)"""
import sys, hashlib, os, json
src, bloco, dst = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding='utf-8').read()
h = hashlib.sha256(s.encode()).hexdigest()
if h[:12] != 'a8c57f975b2b': sys.exit('index.html diferente da base 1.146 conferida: ' + h[:12] + '. Refazer sobre o que está no ar.')
bng = open(bloco, encoding='utf-8').read()
def troca(a, c, nome, vezes=1):
    global s
    if s.count(a) != vezes: sys.exit(f'troca "{nome}": casou {s.count(a)} vez(es), esperado {vezes}')
    s = s.replace(a, c)

troca("var VERSAO_SITE = '1.146';", "var VERSAO_SITE = '1.147';", 'versão')

# portal.banco diz o que a pessoa já grava direto no banco; ao conectar, termina o que ficou guardado no aparelho
troca("    CNR.grupo = r.grupo !== false; CNR.fasea = r.fasea || ''; CNR.escopo = r.escopo || { livres: 'todos', daEmpresa: [], postoCondominios: [] }; CNR.nomes = r.nomes || {}; // v1.132\n",
      "    CNR.grupo = r.grupo !== false; CNR.fasea = r.fasea || ''; CNR.escopo = r.escopo || { livres: 'todos', daEmpresa: [], postoCondominios: [] }; CNR.nomes = r.nomes || {}; // v1.132\n"
      "    CNR.gravar = Array.isArray(r.gravar) ? r.gravar : []; CNR.gravarEm = Date.now(); // v1.147: canário de gravação (M6 Fase B)\n", 'gravar no canário')
troca("    return cnrConectar().then(function () { CNR.estado = 'pronto'; cnrComparar(true); });\n",
      "    return cnrConectar().then(function () { CNR.estado = 'pronto'; cnrComparar(true); try { bngRetomar(); } catch (e) {} }); // v1.147: retoma o follow-up guardado\n", 'retomar ao conectar')

# envio do follow-up: caminho novo quando pode; o caminho de hoje vira enviarObsMotor (sem mudar nada nele)
troca("""  if (!texto) { el.focus(); return; }
  el.disabled = true;
  var cit = chmEscolhidos(id), dObs = { id: id, texto: texto }; // v1.86: chamados vão em citados
  if (cit.length) dObs.citados = cit.map(function (p) { return p.email; });
  api('tarefas.observar', dObs).then(function (r) {
    if (r.ignorado) return;
    el.disabled = false;
""", """  if (!texto) { el.focus(); return; }
  var cit = chmEscolhidos(id); // v1.86: chamados vão em citados
  // v1.147 (M6 Fase B): follow-up simples (sem clipe e sem chamados), em Manutenção, de quem está no canário de gravação → direto no banco
  if (!clip && !cit.length && bngPode(S.det)) { bngComentar(id, texto); return; }
  enviarObsMotor(id, texto, clip, cit);
}
/* O caminho de hoje (motor → planilha), como sempre foi. v1.147: separado de enviarObs para servir de volta ao caminho novo. */
function enviarObsMotor(id, texto, clip, cit) {
  var el = $('txtObs') || { disabled: false };
  el.disabled = true;
  var dObs = { id: id, texto: texto };
  if (cit.length) dObs.citados = cit.map(function (p) { return p.email; });
  api('tarefas.observar', dObs).then(function (r) {
    if (r.ignorado) return;
    el.disabled = false;
""", 'enviarObs')

# tela da tarefa: junta os follow-ups deste aparelho que o motor ainda não mostrou
troca("  var obs = t.observacoes || [];\n  if (!obs.length) h += '<span class=\"cartao-meta\">Nenhum follow-up ainda.</span>';\n",
      "  var obs = bngLista(t); // v1.147: + os gravados no banco por este aparelho que o motor ainda não mostrou\n  if (!obs.length) h += '<span class=\"cartao-meta\">Nenhum follow-up ainda.</span>';\n", 'lista de follow-ups')
troca("""    h += '<div class="obs' + (o.excluida ? ' excluida' : '') + (o.nova ? ' nova' : '') + (o.pergunta && !o.excluida ? ' perg'""",
      """    h += '<div class="obs' + (o.bng && o.bng !== 'enviado' ? ' bng-env' : '') + (o.excluida ? ' excluida' : '') + (o.nova ? ' nova' : '') + (o.pergunta && !o.excluida ? ' perg'""", 'classe do follow-up guardado')
troca("""      (o.excluida ? '<span class="obs-aviso">Excluída por ' + esc(o.excluidaPor) + ' · ' + esc(quando(o.excluidaEm)) + '</span>' : '') +
      (o.podeExcluir ? '<button class="obs-excluir" data-excluirobs=\"""",
      """      (o.excluida ? '<span class="obs-aviso">Excluída por ' + esc(o.excluidaPor) + ' · ' + esc(quando(o.excluidaEm)) + '</span>' : '') +
      (o.bng ? bngSelo(o) : '') + // v1.147
      (o.podeExcluir ? '<button class="obs-excluir" data-excluirobs=\"""", 'selo do follow-up guardado')
troca(".obs-aviso{font-size:.75em}\n",
      ".obs-aviso{font-size:.75em}\n"
      ".obs.bng-env .obs-texto{opacity:.7}.bng-est.falhou{color:var(--vinho)}.bng-acoes{display:flex;gap:1.25em;flex-wrap:wrap}.bng-acoes .bt-link{min-height:2.75rem;padding:.4em 0} /* v1.147 */\n", 'estilo')

# sair apaga o que ficou guardado; "há texto não salvo" e "gravando" enxergam o follow-up a caminho
troca("  try { localStorage.removeItem(FA.k); localStorage.removeItem(FA.kc); if (CNR.auth && CNR.A) CNR.A.signOut(CNR.auth); } catch (e) {} // v1.132\n",
      "  try { localStorage.removeItem(FA.k); localStorage.removeItem(FA.kc); if (CNR.auth && CNR.A) CNR.A.signOut(CNR.auth); } catch (e) {} // v1.132\n"
      "  try { bngApagarTudo(); CNR.gravar = []; } catch (e) {} // v1.147\n", 'sair')
troca("    var r = S.rascunhoObs || {}; for (var k in r) if (String(r[k] || '').trim()) return true;\n",
      "    var r = S.rascunhoObs || {}; for (var k in r) if (String(r[k] || '').trim()) return true;\n"
      "    if (bngTemEnviando()) return true; // v1.147: follow-up ainda a caminho do banco\n", 'texto não salvo')

# o bloco novo entra antes das travas do corte
m = "/* ================= v1.123 (Migração da Manutenção · M6): travas do dia do corte ================="
if s.count(m) != 1: sys.exit('marca do bloco v1.123 não achada')
s = s.replace(m, bng + m)
os.makedirs(dst, exist_ok=True)
open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(s)
open(os.path.join(dst, 'versao.json'), 'w', encoding='utf-8').write('{"versao": "1.147", "obrigatoria": "1.136"}\n')
print('index.html 1.147 · sha256', hashlib.sha256(s.encode()).hexdigest()[:12], '·', len(s.encode()), 'bytes (base', h[:12] + ')')
