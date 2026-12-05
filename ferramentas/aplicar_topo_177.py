#!/usr/bin/env python3
# Site 1.77 · Passo 1 do novo topo de Tarefas: barra única de filtros (Condomínio, Empresa, Mais filtros).
# Uso: python3 aplicar_topo_177.py ENTRADA_index.html SAIDA_index.html   (base: site 1.76)
import sys, hashlib, re
ent, sai = sys.argv[1], sys.argv[2]
t = open(ent, encoding='utf-8').read()
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
assert "VERSAO_SITE = '1.76'" in t, 'base não é a 1.76 (VERSAO_SITE diferente); parar e refazer sobre a versão nova'
def uma(a, b, rot):
    global t
    assert t.count(a) == 1, 'trecho não encontrado exatamente uma vez: ' + rot + ' (' + str(t.count(a)) + ')'
    t = t.replace(a, b)

uma("VERSAO_SITE = '1.76'", "VERSAO_SITE = '1.77'", 'versão')
uma('<nav class="condos" id="condos" aria-label="Condomínios"></nav>', '<nav class="condos bf-host" id="condos" aria-label="Filtros da lista"></nav>', 'nav condos')

CSS = r'''
/* ---------- v1.77 (topo novo, passo 1): barra única de filtros ---------- */
.condos.bf-host{display:block;overflow:visible;margin:0;padding:0}
.condos.bf-host[hidden]{display:none}
.bf{display:flex;gap:.5em;align-items:stretch;width:100%}
.bf-sel{flex:1 1 0;min-width:0;min-height:max(2.75em,44px);display:flex;align-items:center;justify-content:space-between;gap:.5em;padding:.25em .9em .25em 1.1em;border-radius:999px;background:#fff;border:2px solid var(--linha);color:var(--azul);text-align:left;cursor:pointer}
.bf-sel .bf-t{display:flex;flex-direction:column;min-width:0;line-height:1.15}
.bf-sel small{font-size:.6875em;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--suave2)}
.bf-sel .bf-t span{font-size:.9375em;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.bf-sel .bf-t.filtrado span{color:var(--azul)}
.bf-ic{position:relative;flex:none;width:max(2.75em,44px);height:max(2.75em,44px);border-radius:50%;background:#fff;border:2px solid var(--linha);color:var(--azul);display:inline-flex;align-items:center;justify-content:center;cursor:pointer}
.bf-ic.ativo{border-color:var(--ouro)}
.bf-ic .bf-n{position:absolute;top:-.3em;right:-.3em;min-width:1.4em;height:1.4em;padding:0 .35em;border-radius:999px;background:var(--ouro);color:var(--azul);font-size:.75em;font-weight:700;display:inline-flex;align-items:center;justify-content:center}
.bf-ativos{display:flex;gap:.5em;flex-wrap:wrap;margin-top:.5em}
.bf-ativos .chip-op{display:inline-flex;align-items:center;gap:.4em;min-height:max(2.25em,36px)}
.bf-lista{padding:.5em 1em 1em;gap:.4em}
.bf-op{display:flex;align-items:center;justify-content:space-between;gap:.75em;width:100%;min-height:max(2.75em,44px);padding:0 1em;border-radius:.9em;background:#fff;border:1.5px solid var(--linha);color:var(--azul);font:600 .9375em Inter,system-ui,sans-serif;text-align:left;cursor:pointer}
.bf-op[aria-pressed="true"]{background:var(--azul);border-color:var(--azul);color:#fff}
.bf-op .n{min-width:1.5em;height:1.5em;padding:0 .4em;border-radius:999px;display:inline-flex;align-items:center;justify-content:center;font-size:.8125em;font-weight:700;background:var(--creme2);color:var(--azul)}
.bf-op[aria-pressed="true"] .n{background:var(--ouro)}
.bf-sec{font-size:.8125em;font-weight:600;color:var(--suave2);margin:.5em 0 0}
.bf-sec:first-child{margin-top:0}
'''
ancora = ".fil-emp .chips-linha{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}"
uma(ancora, ancora + CSS, 'css')

# --- funções novas no lugar de desenharCondos / desenharCondosConc
i = t.index('function desenharCondos() {'); j = t.index('function tarefasVisiveis() {')
assert 'function desenharCondosConc() {' in t[i:j] and j - i < 4500, 'região inesperada'
JS = r'''/* ---------- v1.77 (topo novo, passo 1): barra única de filtros ----------
   Condomínio e Empresa viram dois seletores; Agenda e "Agrupar por" vão para "Mais filtros".
   Os filtros continuam os mesmos (S.condo, S.filtroEmp, S.filtroAgd, agrupar): só o desenho muda. */
var BF_IC = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/></svg>';
function bfPrecisaMais() { return S.visao !== 'concluidas' && (htmlFiltroAgd() !== '' || catAssuntos(S.cat).length > 0); }
function desenharCondos() {
  var conc = S.visao === 'concluidas';
  var condos = condosAlfa(conc ? condosConcluidas() : (S.dados.condos || []));
  if (!conc && condos.length <= 1) S.condo = condos[0] ? condos[0].codigo : 'todos';
  if (S.filtroEmp && empresasDaCat().indexOf(S.filtroEmp) < 0) S.filtroEmp = '';
  var sel = function (tipo, rot, valor, filtrado, aria) {
    return '<button type="button" class="bf-sel" data-bf="' + tipo + '" aria-haspopup="dialog" aria-label="' + esc(aria + ': ' + valor + '. Tocar para mudar') + '"><span class="bf-t' + (filtrado ? ' filtrado' : '') + '"><small>' + rot + '</small><span>' + esc(valor) + '</span></span>' + IC.chevBaixo + '</button>';
  };
  var h = '', ativos = '';
  if (condos.length > 1) h += sel('condo', 'Condomínio', S.condo === 'todos' ? 'Todos' : nomeCondo(S.condo), S.condo !== 'todos', 'Condomínio');
  if (!conc && empresasDaCat().length >= 2) h += sel('emp', 'Empresa', filtroEmpAtivo() ? S.filtroEmp : 'Todas', filtroEmpAtivo(), 'Empresa');
  if (bfPrecisaMais()) {
    var temAgd = htmlFiltroAgd() !== '', porAss = modoAssunto(), nAt = (temAgd && S.filtroAgd ? 1 : 0) + (porAss ? 1 : 0);
    h += '<button type="button" class="bf-ic' + (nAt ? ' ativo' : '') + '" data-bf="mais" aria-haspopup="dialog" aria-label="Mais filtros' + (nAt ? ' (' + nAt + (nAt === 1 ? ' ativo' : ' ativos') + ')' : '') + '" title="Mais filtros">' + BF_IC + (nAt ? '<span class="bf-n" aria-hidden="true">' + nAt + '</span>' : '') + '</button>';
    if (temAgd && S.filtroAgd) ativos += '<button type="button" class="chip-op on" data-fil-agd="" aria-label="Tirar o filtro: ' + (S.filtroAgd === 'ag' ? 'Agendadas' : 'Sem agendamento') + '">' + (S.filtroAgd === 'ag' ? 'Agendadas' : 'Sem agendamento') + ' <span aria-hidden="true">×</span></button>';
    if (porAss) ativos += '<button type="button" class="chip-op on" data-agrupar="condo" aria-label="Tirar o agrupamento por assunto">Por assunto <span aria-hidden="true">×</span></button>';
  }
  $('condos').hidden = !h;
  $('condos').innerHTML = h ? '<div class="bf">' + h + '</div>' + (ativos ? '<div class="bf-ativos">' + ativos + '</div>' : '') : '';
}
function bfFecha(b) { if (b && b.closest && b.closest('.janela.bf')) fecharCamadas(); }
function abrirFiltro(tipo) {
  var conc = S.visao === 'concluidas', titulo = '', sub = conc ? 'Tarefas concluídas' : 'Tarefas abertas', corpo = '';
  var op = function (attr, val, nome, ativo, n) {
    return '<button type="button" class="bf-op" ' + attr + '="' + esc(val) + '" aria-pressed="' + !!ativo + '"><span>' + esc(nome) + '</span>' + (n == null ? '' : '<span class="n">' + n + '</span>') + '</button>';
  };
  if (tipo === 'condo') {
    titulo = 'Condomínio';
    var condos = condosAlfa(conc ? condosConcluidas() : (S.dados.condos || []));
    var naCat = (S.dados.tarefas || []).filter(function (t) { return !faixaAtiva() || t.categoria === S.cat; });
    var h = op('data-condo', 'todos', 'Todos os condomínios', S.condo === 'todos', conc ? null : naCat.length);
    condos.forEach(function (c) { h += op('data-condo', c.codigo, c.nome, S.condo === c.codigo, conc ? null : naCat.filter(function (t) { return t.condo === c.codigo; }).length); });
    corpo = '<div class="jan-corpo bf-lista">' + h + '</div>';
  } else if (tipo === 'emp') {
    titulo = 'Empresa';
    var h2 = op('data-fil-emp', '', 'Todas as empresas', !filtroEmpAtivo());
    empresasDaCat().forEach(function (e) { h2 += op('data-fil-emp', e, e, S.filtroEmp === e); });
    corpo = '<div class="jan-corpo bf-lista">' + h2 + '</div>';
  } else {
    titulo = 'Mais filtros';
    var h3 = '';
    if (htmlFiltroAgd() !== '') h3 += '<p class="bf-sec">Agenda</p>' + op('data-fil-agd', '', 'Todas', !S.filtroAgd) + op('data-fil-agd', 'ag', 'Agendadas', S.filtroAgd === 'ag') + op('data-fil-agd', 'sem', 'Sem agendamento', S.filtroAgd === 'sem');
    if (catAssuntos(S.cat).length) h3 += '<p class="bf-sec">Agrupar por</p>' + op('data-agrupar', 'condo', 'Condomínio', !modoAssunto()) + op('data-agrupar', 'assunto', 'Assunto', modoAssunto());
    corpo = '<div class="jan-corpo bf-lista">' + h3 + '</div>';
  }
  abrirJanela(titulo, sub, corpo, 'centro bf');
}

'''
t = t[:i] + JS + t[j:]

# --- Empresa, Agenda e Agrupar por saem da lista (agora ficam na barra)
uma("function htmlFiltroEmp() { return htmlFiltroEmp0() + htmlFiltroAgd(); } // v1.58: + filtro da Agenda", "function htmlFiltroEmp() { return ''; } // v1.77: Empresa e Agenda ficam na barra de filtros (desenharCondos)", 'htmlFiltroEmp')
uma("function htmlAgrupar() {\n  if (S.visao === 'concluidas' || !catAssuntos(S.cat).length) return '';", "function htmlAgrupar() { return ''; } // v1.77: \"Agrupar por\" fica em Mais filtros\nfunction htmlAgrupar0() {\n  if (S.visao === 'concluidas' || !catAssuntos(S.cat).length) return '';", 'htmlAgrupar')
# a barra é redesenhada a cada desenho da lista de abertas (a categoria muda as empresas)
uma("  if (S.visao === 'concluidas') { carregarConcluidas(); return; }\n  var vis = tarefasVisiveis();\n  if (modoAssunto() && !S.ordem)", "  if (S.visao === 'concluidas') { carregarConcluidas(); return; }\n  desenharCondos(); // v1.77: a barra de filtros acompanha categoria, empresa e agenda\n  var vis = tarefasVisiveis();\n  if (modoAssunto() && !S.ordem)", 'desenharLista')

# --- cliques
uma("  if (b.hasAttribute('data-condo')) { S.condo = b.getAttribute('data-condo'); desenharCondos(); desenharLista(); return; }",
    "  if (b.hasAttribute('data-bf')) { abrirFiltro(b.getAttribute('data-bf')); return; } // v1.77\n  if (b.hasAttribute('data-condo')) { bfFecha(b); S.condo = b.getAttribute('data-condo'); desenharCondos(); desenharLista(); return; }", 'clique condo')
uma("  if (b.hasAttribute('data-agrupar')) { guardarLocal('agrupar', b.getAttribute('data-agrupar')); desenharLista(); return; } // v1.62",
    "  if (b.hasAttribute('data-agrupar')) { bfFecha(b); guardarLocal('agrupar', b.getAttribute('data-agrupar')); desenharLista(); return; } // v1.62", 'clique agrupar')
uma("  if (b.hasAttribute('data-fil-agd')) { S.filtroAgd = b.getAttribute('data-fil-agd'); desenharLista(); return; } // v1.58",
    "  if (b.hasAttribute('data-fil-agd')) { bfFecha(b); S.filtroAgd = b.getAttribute('data-fil-agd'); desenharLista(); return; } // v1.58", 'clique agd')
uma("  if (b.hasAttribute('data-fil-emp')) { S.filtroEmp = b.getAttribute('data-fil-emp'); desenharLista(); return; } // v1.56 (SUG-0021)",
    "  if (b.hasAttribute('data-fil-emp')) { bfFecha(b); S.filtroEmp = b.getAttribute('data-fil-emp'); desenharLista(); return; } // v1.56 (SUG-0021)", 'clique emp')
open(sai, 'w', encoding='utf-8').write(t)
print('base sha256', h[:16], '→ saída', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16], len(t.encode('utf-8')), 'bytes')
