# Site 1.92 (rascunho): seletor "Ressarcimentos | Honorários e serviços" no módulo Ressarcimentos.
# Exige motor 0.72.0 (ação ressarcimentos.receitas). Cada troca: exatamente 1 ocorrência, senão PARA.
import sys, pathlib
p = pathlib.Path(sys.argv[1]); t = p.read_text(encoding='utf-8')
def troca(antigo, novo):
    global t
    n = t.count(antigo)
    if n != 1: sys.exit('PARAR: %d ocorrência(s) de: %s' % (n, antigo[:80]))
    t = t.replace(antigo, novo)

# 1. versão
troca("VERSAO_SITE = '1.92'", "VERSAO_SITE = '1.93'")
# 2. leitura nova não trava botões nem leva idCliente
troca("ressarcimentos.painel ressarcimentos.batimentoLer ", "ressarcimentos.painel ressarcimentos.receitas ressarcimentos.batimentoLer ")
# 3. estado
troca("verAcomp: 'abertos', aberto: null, confTodos: false, baixa: null,\n    nf: rsNovaNF()",
      "verAcomp: 'abertos', aberto: null, confTodos: false, baixa: null, vis: 'ress', rec: null, recMes: '',\n    nf: rsNovaNF()")
# 4. desenho
troca("  var h = '<div class=\"rs-topo\"><div class=\"abas\" role=\"tablist\" aria-label=\"Seções do módulo\">'",
      "  var h = rsHtmlVis();\n  if (RS.vis === 'rec') { el.innerHTML = h + rsHtmlReceitas(); return; }   // v1.92: honorários e serviços\n  h += '<div class=\"rs-topo\"><div class=\"abas\" role=\"tablist\" aria-label=\"Seções do módulo\">'")
# 5. clique
troca("  if (b.hasAttribute('data-rsaba')) {",
      "  if (b.hasAttribute('data-rsvis')) { if (!RS.ocupado && !RS.imp.salvando) rsIrVis(b.getAttribute('data-rsvis')); return; } // v1.92\n  if (b.hasAttribute('data-rsmes')) { RS.recMes = b.getAttribute('data-rsmes'); rsDesenhar(); return; } // v1.92\n  if (b.hasAttribute('data-rsaba')) {")
# 6. funções novas (antes do Painel)
troca("function rsPassaFiltro(l) {",
r"""/* ---------- v1.92: visão Honorários e serviços (motor 0.72.0, ressarcimentos.receitas) ----------
   Honorário e serviço são receita da empresa: ficam fora do painel, do acompanhamento e do batimento de Ressarcimentos. */
var RS_REC = { HONORARIO: { rot: 'Honorários', cor: '#2B5BA8', vazio: 'Nenhum honorário neste mês.' }, SERVICO: { rot: 'Serviços', cor: '#7A5C27', vazio: 'Nenhum serviço lançado neste mês.' } };
function rsHtmlVis() {
  return '<div class="rs-vis" role="group" aria-label="Visão do módulo">' +
    '<button data-rsvis="ress" aria-pressed="' + (RS.vis !== 'rec') + '">Ressarcimentos</button>' +
    '<button data-rsvis="rec" aria-pressed="' + (RS.vis === 'rec') + '">Honorários e serviços</button></div>';
}
function rsIrVis(v) {
  RS.vis = v === 'rec' ? 'rec' : 'ress'; RS.aberto = null; RS.baixa = null;
  if (RS.vis === 'rec') { rsDesenhar(); rsCarregarReceitas(); } else rsIrAba(RS.aba);   // voltar recarrega os dados de Ressarcimentos
  var c = $('rs'); if (c) c.scrollTop = 0;
}
function rsCarregarReceitas() {
  return api('ressarcimentos.receitas').then(function (r) {
    if (!RS) return;
    RS.rec = r.ok ? r : { erro: r.mensagem };
    if (RS.vis === 'rec' && $('rs')) rsDesenhar();
  });
}
function rsMesRot(m) { var p = String(m).split('-'); return p[1] + '/' + p[0]; }
function rsHtmlReceitas() {
  var a = RS.rec;
  if (!a) return '<p class="vazio">Carregando…</p>';
  if (a.erro) return '<p class="vazio">' + esc(a.erro) + '</p>';
  var meses = {}; a.itens.forEach(function (l) { meses[String(l.data).slice(0, 7)] = 1; });
  var lista = Object.keys(meses).sort().reverse();
  if (!lista.length) return '<p class="vazio">Nenhum honorário ou serviço lançado ainda.</p>';
  if (!RS.recMes || !meses[RS.recMes]) RS.recMes = lista[0];
  var h = '<nav class="rs-chips" aria-label="Mês">' + lista.map(function (m) {
    return '<button class="chip" data-rsmes="' + esc(m) + '" aria-pressed="' + (RS.recMes === m) + '">' + esc(rsMesRot(m)) + '</button>';
  }).join('') + '</nav>';
  var ordem = ['HONORARIO', 'SERVICO'].concat((a.tipos || []).filter(function (t) { return !RS_REC[t]; }));
  ordem.forEach(function (t) {
    var inf = RS_REC[t] || { rot: t.charAt(0) + t.slice(1).toLowerCase(), cor: '#9AA3B2', vazio: 'Nada neste mês.' };
    var its = a.itens.filter(function (l) { return l.tipo === t && String(l.data).slice(0, 7) === RS.recMes; });
    h += '<div class="rs-cx"><h2 class="rs-h2"><span class="rs-pt" style="background:' + inf.cor + '"></span>' + esc(inf.rot) + '</h2>';
    if (!its.length) { h += '<p class="vazio">' + esc(inf.vazio) + '</p></div>'; return; }
    var tot = 0, rec = 0, nRec = 0, custo = 0, temCusto = false;
    its.forEach(function (l) {
      tot += l.valor;
      if (l.situacao === 'CONCLUÍDO') { rec += l.valor; nRec++; }
      if (l.custo != null) { custo += l.custo; temCusto = true; }
    });
    var abr = tot - rec;
    h += '<div class="rs-grade3 nums rec">' +
      '<div class="rs-num"><span class="rotulo">Total</span><b>' + rsMoeda(tot) + '</b><small>' + its.length + (its.length === 1 ? ' lançamento' : ' lançamentos') + '</small></div>' +
      '<div class="rs-num"><span class="rotulo">Recebido</span><b class="verde">' + rsMoeda(rec) + '</b><small>' + nRec + ' de ' + its.length + '</small></div>' +
      '<div class="rs-num"><span class="rotulo">A receber</span><b>' + rsMoeda(abr) + '</b><small>' + (its.length - nRec) + (its.length - nRec === 1 ? ' item' : ' itens') + '</small></div></div>';
    if (temCusto) h += '<p class="rs-lucro">Custo ' + esc(rsMoeda(custo)) + ' · Lucro <b>' + esc(rsMoeda(tot - custo)) + '</b></p>';
    its.sort(function (x, y) { return rsNomeCondo(x.codigo) < rsNomeCondo(y.codigo) ? -1 : 1; });
    h += its.map(function (l) {
      var ok = l.situacao === 'CONCLUÍDO';
      return '<div class="rs-venc"><span><b>' + esc(rsNomeCondo(l.codigo)) + '</b><small>' + esc([l.descricao, l.numDoc].filter(Boolean).join(' · ')) + '</small></span>' +
        '<span class="dir"><b>' + esc(rsMoeda(l.valor)) + '</b><small class="' + (ok ? 'rs-ok' : '') + '">' + (ok ? 'Recebido' + (l.recebidoEm ? ' em ' + esc(rsData(l.recebidoEm)) : '') : 'A receber') + '</small></span></div>';
    }).join('') + '</div>';
  });
  return h;
}

function rsPassaFiltro(l) {""")
# 7. CSS
troca(".rs-chips{display:flex;flex-wrap:wrap;gap:.5em}",
".rs-chips{display:flex;flex-wrap:wrap;gap:.5em}\n" +
".rs-vis{display:flex;gap:.25em;background:#fff;border:1px solid var(--linha2);border-radius:999px;padding:.25em;align-self:flex-start;margin:0 0 .75em;max-width:100%}\n" +
".rs-vis button{min-height:44px;padding:0 1.1em;border-radius:999px;border:0;background:transparent;color:var(--azul);font-weight:600;font-size:.9em;font-family:inherit}\n" +
".rs-vis button[aria-pressed=\"true\"]{background:var(--azul);color:#fff}\n" +
".rs-pt{display:inline-block;width:.7em;height:.7em;border-radius:50%;margin-right:.6em;vertical-align:baseline}\n" +
".rs-lucro{margin:0;font-size:.875em;color:var(--suave)}.rs-lucro b{color:var(--azul)}\n" +
".rs-venc .dir small.rs-ok{color:#1F7A4F}\n" +
".rs-vis+.rs-chips .chip,.rs-chips .chip{min-height:44px}\n" +
".rs-venc .dir b{white-space:nowrap}\n" +
"@media (max-width:767px){.rs-vis{display:flex;width:100%}.rs-vis button{flex:1;padding:0 .5em}.rs-grade3.nums.rec{grid-template-columns:repeat(2,minmax(0,1fr))}.rs-grade3.nums.rec .rs-num:first-child{grid-column:1/-1}.rs-grade3.nums.rec .rs-num b{white-space:nowrap}}")
p.write_text(t, encoding='utf-8'); print('ok 1.93')
