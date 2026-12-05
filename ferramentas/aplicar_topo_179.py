#!/usr/bin/env python3
# Site 1.79 · Passo 3 do novo topo de Tarefas: Agenda da equipe em janela sobre as tarefas + resumo da visita.
# Uso: python3 aplicar_topo_179.py ENTRADA_index.html SAIDA_index.html   (base: site 1.78, sha256 e76fc0f420816f20...)
import sys, hashlib
ent, sai = sys.argv[1], sys.argv[2]
t = open(ent, encoding='utf-8').read()
assert "VERSAO_SITE = '1.78'" in t, 'base não é a 1.78; parar e refazer sobre a versão nova'
def uma(a, b, rot):
    global t
    assert t.count(a) == 1, 'trecho não encontrado exatamente uma vez: ' + rot + ' (' + str(t.count(a)) + ')'
    t = t.replace(a, b)
uma("VERSAO_SITE = '1.78'", "VERSAO_SITE = '1.79'", 'versão')

CSS = r'''
/* ---------- v1.79 (topo novo, passo 3): Agenda da equipe em janela ---------- */
.bt-agd{position:relative}
.bt-agd .bt-n{position:absolute;top:-.3em;right:-.3em;min-width:1.4em;height:1.4em;padding:0 .35em;border-radius:999px;background:var(--ouro);color:var(--azul);font-size:.75em;font-weight:700;display:inline-flex;align-items:center;justify-content:center;border:2px solid var(--creme,#F8F4EC)}
.janela.agw-jan{width:34em}
.agw{padding:.25em 1.1em 1.1em;display:flex;flex-direction:column;gap:.85em;overflow-y:auto;max-height:calc(92vh - 5em)}
.agw-esc{font-size:.8125em;color:var(--suave);margin:0}
.agw-nav{display:flex;align-items:center;gap:.5em}
.agw-seta{flex:none;width:max(2.75em,44px);height:max(2.75em,44px);border-radius:50%;border:1.5px solid var(--linha);background:#fff;display:inline-flex;align-items:center;justify-content:center;cursor:pointer}
.agw-seta:hover{border-color:var(--ouro)}
.agw-dia{flex:1;text-align:center;font-family:Lora,Georgia,serif;font-weight:600;font-size:1.0625em;color:var(--azul)}
.agw-dia small{display:block;font-family:Inter,system-ui,sans-serif;font-size:.7647em;font-weight:500;color:var(--suave)}
.agw-hoje{flex:none;min-height:max(2.75em,44px);padding:0 .9em;border-radius:999px;border:1.5px solid var(--linha);background:#fff;color:var(--azul);font-weight:600;font-size:.875em;cursor:pointer}
.agw-chips{display:flex;gap:.5em;flex-wrap:wrap}
.agw-chip{min-height:max(2.75em,44px);padding:0 1em;border-radius:999px;border:1.5px solid var(--linha);background:#fff;color:var(--azul);font-weight:600;font-size:.875em;cursor:pointer}
.agw-chip[aria-pressed="true"]{background:var(--azul);border-color:var(--azul);color:#fff}
.agw-lista{display:flex;flex-direction:column;gap:.6em}
.agw-vis{display:flex;align-items:center;gap:.8em;width:100%;min-height:56px;padding:.6em .8em;border:1px solid var(--linha);border-radius:.8em;background:var(--creme);color:var(--texto);text-align:left;cursor:pointer}
.agw-vis:hover{background:var(--creme2)}
.agw-hora{flex:none;font-weight:700;color:var(--azul);min-width:3.2em}
.agw-hora small{display:block;font-weight:500;color:var(--suave);font-size:.75em}
.agw-corpo{flex:1;min-width:0;display:flex;flex-direction:column;gap:.15em}
.agw-corpo b{color:var(--azul);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.agw-corpo small{color:var(--suave);font-size:.8125em}
.agw-urg{color:#8A2B2B;font-weight:700}
.agw-st{flex:none;font-size:.75em;font-weight:600;color:var(--azul);background:#fff;border:1px solid var(--linha);border-radius:999px;padding:.2em .7em}
.agw-vazio{text-align:center;color:var(--suave);padding:1.4em .5em;margin:0}
.agw-rod{display:flex;gap:.6em;flex-wrap:wrap}
.agw-bt{flex:1 1 auto;min-height:max(2.75em,44px);padding:0 1.1em;border-radius:999px;border:1.5px solid var(--linha);background:#fff;color:var(--azul);font-weight:600;font-size:.9375em;display:inline-flex;align-items:center;justify-content:center;gap:.45em;cursor:pointer}
.agw-bt.principal{border-color:var(--ouro)}
.agw-bt:hover{background:var(--creme2)}
.agw-res h3{font-family:Lora,Georgia,serif;font-size:1.25em;color:var(--azul);margin:.1em 0 .1em}
.agw-res dl{display:grid;grid-template-columns:auto 1fr;gap:.35em .9em;margin:.3em 0}
.agw-res dt{color:var(--suave);font-size:.8125em}.agw-res dd{margin:0;color:var(--texto)}
.agw-tar{display:flex;align-items:center;justify-content:space-between;gap:.6em;width:100%;min-height:max(2.75em,44px);padding:.5em .8em;border:1px solid var(--linha);border-radius:.8em;background:#fff;color:var(--azul);text-align:left;font-weight:600;cursor:pointer}
.agw-tar[disabled]{opacity:.6;cursor:default}
'''
uma("@media (max-width:440px){.cats .cat-b .ci{display:none}.cats .cat-b{padding:0 .5em}}\n",
    "@media (max-width:440px){.cats .cat-b .ci{display:none}.cats .cat-b{padding:0 .5em}}\n" + CSS, 'css')

JS = r'''
/* ================= v1.79 (topo novo, passo 3): Agenda da equipe em janela sobre as tarefas ================= */
var AGW = { dia: '', pessoa: '', r: null, tk: 0, carr: false, erro: '', semEmp: false, vis: '', hojeN: null, hojeT: 0 };
function agwEmpresa() { return filtroEmpAtivo() ? S.filtroEmp : ''; }
function agwCondo() { return S.condo && S.condo !== 'todos' ? S.condo : ''; }
function agwSelo() { // contagem das visitas de hoje no botão redondo (busca no máximo a cada 2 minutos)
  var bt = document.querySelector('#cats .bt-agd'); if (!bt) return;
  var pinta = function () {
    var b = document.querySelector('#cats .bt-agd'); if (!b) return;
    var n = AGW.hojeN || 0, s = b.querySelector('.bt-n');
    if (s) s.remove();
    if (n > 0) { var e = document.createElement('span'); e.className = 'bt-n'; e.textContent = n; b.appendChild(e); }
    b.setAttribute('aria-label', 'Agenda da equipe' + (n > 0 ? ': ' + n + (n === 1 ? ' visita hoje' : ' visitas hoje') : ''));
  };
  if (AGW.hojeN !== null) pinta();
  if (Date.now() - AGW.hojeT < 120000) return;
  AGW.hojeT = Date.now();
  api('agenda.dia', { dia: agdHoje() }).then(function (r) { if (r && r.ok) { AGW.hojeN = (r.visitas || []).length; pinta(); } });
}
function agwAbrir() {
  if (!agdPlaneja()) return;
  AGW.dia = agdHoje(); AGW.pessoa = ''; AGW.r = null; AGW.vis = ''; AGW.erro = ''; AGW.semEmp = false;
  abrirJanela('Agenda da equipe', 'Visitas do dia', '<div class="agw" id="agw"></div>', 'centro agw-jan', function (raiz) {
    raiz.addEventListener('click', agwClique);
    agwCarregar();
  });
}
function agwCarregar() {
  var tk = ++AGW.tk, emp = agwEmpresa(), a = agdSite() || {};
  AGW.vis = ''; AGW.erro = '';
  if (emp && !(a.planeja || []).some(function (e) { return agdN(e) === agdN(emp); })) { AGW.semEmp = true; AGW.r = null; AGW.carr = false; agwDesenhar(); return; }
  AGW.semEmp = false; AGW.carr = true; agwDesenhar();
  var d = { dia: AGW.dia }; if (emp) d.empresa = emp; if (agwCondo()) d.condo = agwCondo();
  api('agenda.dia', d).then(function (r) {
    if (tk !== AGW.tk) return;
    AGW.carr = false;
    if (!r || !r.ok) { AGW.erro = (r && r.mensagem) || 'Não foi possível carregar o dia.'; AGW.r = null; } else AGW.r = r;
    agwDesenhar();
  });
}
function agwVisitas() { var v = (AGW.r && AGW.r.visitas) || []; return AGW.pessoa ? v.filter(function (x) { return x.responsavel === AGW.pessoa; }) : v; }
function agwEscopo() {
  var emp = agwEmpresa(), c = agwCondo();
  return (emp || 'Todas as empresas') + ' · ' + (c ? nomeCondo(c) : 'Todos os condomínios');
}
function agwVisHtml(v) {
  var nt = (v.tarefas || []).length, urg = (v.tarefas || []).some(function (x) { return x.urgente && !x.concluida; });
  return '<button type="button" class="agw-vis" data-agw="vis" data-id="' + esc(v.id) + '" aria-label="' + esc('Visita ' + v.hora + ', ' + (v.condoNome || nomeCondo(v.condo)) + ', ' + (v.responsavelNome || v.responsavel)) + '">' +
    '<span class="agw-hora">' + esc(v.hora) + '<small>até ' + esc(v.fim) + '</small></span>' +
    '<span class="agw-corpo"><b>' + esc(v.condoNome || nomeCondo(v.condo)) + '</b><small>' + esc(v.responsavelNome || v.responsavel) + ' · ' + agPlural(nt, 'tarefa', 'tarefas') + (urg ? ' · <span class="agw-urg">Urgente</span>' : '') + '</small></span>' +
    '<span class="agw-st">' + esc(v.status) + '</span></button>';
}
function agwDesenhar() {
  var el = $('agw'); if (!el) return;
  var h = '';
  if (AGW.vis) { el.innerHTML = agwResumoHtml(); return; }
  h += '<p class="agw-esc">' + esc(agwEscopo()) + '</p>';
  var hoje = agdHoje();
  h += '<div class="agw-nav"><button type="button" class="agw-seta" data-agw="ant" aria-label="Dia anterior">' + IC.voltar + '</button>' +
    '<div class="agw-dia">' + esc(agRotulo(AGW.dia)) + '</div>' +
    '<button type="button" class="agw-seta" data-agw="prox" aria-label="Próximo dia">' + IC.chevD + '</button>' +
    (AGW.dia !== hoje ? '<button type="button" class="agw-hoje" data-agw="hoje">Hoje</button>' : '') + '</div>';
  if (AGW.semEmp) {
    h += '<p class="agw-vazio">A agenda desta empresa ainda não está ligada.</p><div class="agw-rod"><button type="button" class="agw-bt principal" data-agw="todasEmp">Ver todas as empresas</button></div>';
    el.innerHTML = h; return;
  }
  if (AGW.carr) h += '<p class="agw-vazio">Carregando…</p>';
  else if (AGW.erro) h += '<p class="agw-vazio">' + esc(AGW.erro) + '</p>';
  else {
    var todas = (AGW.r && AGW.r.visitas) || [], pess = [], vistos = {};
    todas.forEach(function (v) { if (!vistos[v.responsavel]) { vistos[v.responsavel] = 1; pess.push([v.responsavel, v.responsavelNome || v.responsavel]); } });
    if (pess.length > 1) h += '<div class="agw-chips" role="group" aria-label="Pessoas"><button type="button" class="agw-chip" data-agw="pessoa" data-p="" aria-pressed="' + (!AGW.pessoa) + '">Equipe</button>' +
      pess.map(function (p) { return '<button type="button" class="agw-chip" data-agw="pessoa" data-p="' + esc(p[0]) + '" aria-pressed="' + (AGW.pessoa === p[0]) + '">' + esc(p[1]) + '</button>'; }).join('') + '</div>';
    var vs = agwVisitas();
    h += vs.length ? '<div class="agw-lista">' + vs.map(agwVisHtml).join('') + '</div>' : '<p class="agw-vazio">Nenhuma visita neste dia.</p>';
  }
  h += '<div class="agw-rod"><button type="button" class="agw-bt" data-agw="completa">' + AGD_IC.replace('width="14" height="14"', 'width="18" height="18"') + 'Abrir agenda completa</button></div>';
  el.innerHTML = h;
}
function agwResumoHtml() {
  var v = ((AGW.r && AGW.r.visitas) || []).filter(function (x) { return x.id === AGW.vis; })[0];
  if (!v) return '<p class="agw-vazio">Esta visita não está mais na agenda.</p><div class="agw-rod"><button type="button" class="agw-bt" data-agw="voltar">Voltar</button></div>';
  var tars = v.tarefas || [], urg = tars.some(function (x) { return x.urgente && !x.concluida; });
  var h = '<div class="agw-res"><button type="button" class="agw-seta" data-agw="voltar" aria-label="Voltar para a lista">' + IC.voltar + '</button>' +
    '<h3>' + esc(v.condoNome || nomeCondo(v.condo)) + '</h3>' +
    '<dl><dt>Quando</dt><dd>' + esc(agRotulo(v.dia) + ', ' + v.hora + ' às ' + v.fim) + '</dd>' +
    '<dt>Quem vai</dt><dd>' + esc(v.responsavelNome || v.responsavel) + ' · ' + esc(v.empresa) + '</dd>' +
    '<dt>Situação</dt><dd>' + esc(v.status) + (urg ? ' · <span class="agw-urg">Urgente</span>' : '') + '</dd>' +
    (v.observacao ? '<dt>Recado</dt><dd>' + esc(v.observacao) + '</dd>' : '') + '</dl></div>' +
    '<div class="agw-lista"><b>' + (tars.length === 1 ? 'Tarefa da visita' : 'Tarefas da visita') + '</b>' + tars.map(function (x) {
      return x.concluida ? '<button type="button" class="agw-tar" disabled><span>Tarefa concluída</span></button>' :
        '<button type="button" class="agw-tar" data-agw="tarefa" data-id="' + esc(x.id) + '"><span>' + esc(x.titulo || x.id) + (x.urgente ? ' · <span class="agw-urg">Urgente</span>' : '') + '</span>' + IC.chevD + '</button>';
    }).join('') + '</div>' +
    '<div class="agw-rod">' + (tars.length === 1 && !tars[0].concluida ? '<button type="button" class="agw-bt principal" data-agw="tarefa" data-id="' + esc(tars[0].id) + '">Abrir tarefa</button>' : '') +
    '<button type="button" class="agw-bt" data-agw="naAgenda" data-id="' + esc(v.id) + '">' + AGD_IC.replace('width="14" height="14"', 'width="18" height="18"') + 'Ver na agenda</button></div>';
  return h;
}
function agwClique(e) {
  var b = e.target.closest('[data-agw]'); if (!b) return;
  var a = b.getAttribute('data-agw'), id = b.getAttribute('data-id');
  if (a === 'ant') { AGW.dia = agdMais(AGW.dia, -1); agwCarregar(); }
  else if (a === 'prox') { AGW.dia = agdMais(AGW.dia, 1); agwCarregar(); }
  else if (a === 'hoje') { AGW.dia = agdHoje(); agwCarregar(); }
  else if (a === 'pessoa') { AGW.pessoa = b.getAttribute('data-p') || ''; agwDesenhar(); }
  else if (a === 'vis') { AGW.vis = id; agwDesenhar(); var r = $('agw'); if (r) r.scrollTop = 0; }
  else if (a === 'voltar') { AGW.vis = ''; agwDesenhar(); }
  else if (a === 'todasEmp') { S.filtroEmp = ''; try { desenharCondos(); desenharLista(); } catch (x) {} agwCarregar(); }
  else if (a === 'tarefa') { fecharCamadas(); abrirTarefa(id); }
  else if (a === 'naAgenda') {
    var v = ((AGW.r && AGW.r.visitas) || []).filter(function (x) { return x.id === id; })[0];
    if (v) { AG.empresa = v.empresa; AG.dia = v.dia; AG.dados = null; }
    fecharCamadas(); ir('agenda');
  }
  else if (a === 'completa') { fecharCamadas(); ir('agenda'); }
}

'''
uma("/* ================= Agenda da equipe, etapa 2b (v1.59): Planejar o dia ================= */",
    JS + "/* ================= Agenda da equipe, etapa 2b (v1.59): Planejar o dia ================= */", 'js janela')

# botão redondo abre a janela (e mostra o selo)
uma('class="bt-agd" data-acao="agenda" aria-label="Agenda da equipe"', 'class="bt-agd" data-acao="agJanela" aria-label="Agenda da equipe"', 'botão -> janela')
uma("  var rolo = $('catsRolo');\n", "  try { agwSelo(); } catch (e) {}\n  var rolo = $('catsRolo');\n", 'selo')
uma("    case 'agenda': fecharCamadas(); ir('agenda'); break; // v1.59",
    "    case 'agenda': fecharCamadas(); ir('agenda'); break; // v1.59\n    case 'agJanela': agwAbrir(); break; // v1.79: Agenda da equipe em janela", 'acao')
open(sai, 'w', encoding='utf-8').write(t)
print('ok', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16], len(t.encode('utf-8')), 'bytes')
