#!/usr/bin/env python3
# Site 1.80 · E3a: "Minhas tarefas" do funcionário = Roteiro do dia (agenda.meuDia) com Ciente, Não consigo e Cheguei.
# Precisa do motor 0.63.0 (agenda.ciente / agenda.naoConsigo / agenda.cheguei) + migrar63; sem a migração o roteiro só lê.
# Uso: python3 aplicar_roteiro_180.py ENTRADA_index.html SAIDA_index.html
# Base: site 1.79 (commit b69230b), sha256 49a9277cca60eae7a58a3e2883d253f4bae7e0538769c746b5d4aaabc2826538.
# Se a base for outra (outra sessão publicou), o script para: refazer sobre a versão nova, com o número seguinte.
import sys, hashlib
BASE_SHA = '49a9277cca60eae7a58a3e2883d253f4bae7e0538769c746b5d4aaabc2826538'
ent, sai = sys.argv[1], sys.argv[2]
raw = open(ent, 'rb').read()
sha = hashlib.sha256(raw).hexdigest()
if sha != BASE_SHA:
    sys.exit('PAROU: a entrada não é a 1.79 esperada (sha256 ' + sha[:16] + '…). Refazer sobre a versão nova.')
t = raw.decode('utf-8')
assert "VERSAO_SITE = '1.79'" in t, 'base não é a 1.79'
def uma(a, b, rot):
    global t
    assert t.count(a) == 1, 'trecho não encontrado exatamente uma vez: ' + rot + ' (' + str(t.count(a)) + ')'
    t = t.replace(a, b)

uma("VERSAO_SITE = '1.79'", "VERSAO_SITE = '1.80'", 'versão')

# ---------- HTML: abas Roteiro | Todas (acima das categorias) e a área do roteiro (no lugar da lista, dentro de .area)
uma('      <div id="faixaPin"></div>\n      <nav class="cats" id="cats" aria-label="Categorias" hidden></nav>',
    '      <div id="faixaPin"></div>\n      <nav class="rot-abas" id="rotAbas" aria-label="Ver" hidden></nav>\n      <nav class="cats" id="cats" aria-label="Categorias" hidden></nav>', 'html abas')
uma('      <div class="area">\n        <div class="lista" id="lista">',
    '      <div class="area">\n        <section class="rot" id="roteiro" aria-label="Meu roteiro" hidden></section>\n        <div class="lista" id="lista">', 'html roteiro')

CSS = r'''
/* ---------- v1.80 (E3a): Roteiro do funcionário (Minhas tarefas) ---------- */
.rot-abas{display:flex;align-items:flex-end;gap:.25em;margin:0 0 .25em;border-bottom:1px solid var(--linha)}
.rot-aba{position:relative;min-height:max(2.75em,44px);padding:0 .9em;display:inline-flex;align-items:center;gap:.45em;border:0;border-bottom:3px solid transparent;background:transparent;color:var(--suave);font-weight:600;font-size:.9375em;margin-bottom:-1px;cursor:pointer}
.rot-aba[aria-pressed="true"]{color:var(--azul);border-bottom-color:var(--ouro);font-weight:700}
.rot-aba .n{min-width:1.5em;height:1.5em;padding:0 .4em;border-radius:999px;display:inline-flex;align-items:center;justify-content:center;font-size:.8125em;font-weight:700;background:var(--creme2);color:var(--azul)}
.rot-aba[aria-pressed="true"] .n{background:var(--ouro);color:var(--azul)}
body.rot-on #cats,body.rot-on #condos,body.rot-on #altVisao,body.rot-on .area>.lista{display:none!important}
.rot{flex:1 1 24em;min-width:0;display:flex;flex-direction:column;gap:1em}
.rot[hidden]{display:none}
.rot-dia{font-family:Lora,Georgia,serif;font-weight:600;font-size:1.0625em;color:var(--azul);margin:.4em 0 0;display:flex;align-items:baseline;gap:.5em}
.rot-dia small{font-family:Inter,system-ui,sans-serif;font-size:.8125em;font-weight:500;color:var(--suave)}
.rot-vis{background:#fff;border:1px solid var(--linha);border-radius:1em;padding:1em;display:flex;flex-direction:column;gap:.8em;box-shadow:0 2px 10px rgba(15,38,70,.05)}
.rot-vis.st-nao{background:var(--creme)}
.rot-top{display:flex;align-items:flex-start;gap:.8em}
.rot-hora{flex:none;font-weight:700;color:var(--azul);font-size:1.0625em;min-width:3.4em}
.rot-hora small{display:block;font-weight:500;color:var(--suave);font-size:.75em}
.rot-tit{flex:1;min-width:0;display:flex;flex-direction:column;gap:.1em}
.rot-tit b{color:var(--azul);font-size:1.0625em;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rot-tit small{color:var(--suave);font-size:.8125em}
.rot-st{flex:none;font-size:.75em;font-weight:700;border-radius:999px;padding:.25em .75em;border:1px solid var(--linha);background:#fff;color:var(--azul);white-space:nowrap}
.rot-st.st-nova{border-color:var(--ouro);background:var(--ouro-fundo)}
.rot-st.st-ok{background:var(--azul);border-color:var(--azul);color:#fff}
.rot-st.st-nao{background:var(--vinho-fundo);border-color:var(--vinho-fundo);color:var(--vinho)}
.rot-tars{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:.5em}
.rot-tar{display:flex;align-items:center;gap:.6em;width:100%;min-height:max(2.75em,44px);padding:.5em .8em;border:1px solid var(--linha2);border-radius:.75em;background:var(--creme);color:var(--texto);text-align:left;font-weight:600;font-size:.9375em;cursor:pointer}
.rot-tar:hover{background:var(--creme2)}
.rot-tar span{flex:1;min-width:0}
.rot-tar em{flex:none;font-style:normal;font-size:.75em;font-weight:700;color:var(--vinho)}
.rot-tar .seta{flex:none;color:var(--suave)}
.rot-tar.feita{color:var(--suave);font-weight:500}
.rot-nota{margin:0;font-size:.875em;color:var(--suave2);line-height:1.45}
.rot-acoes{display:flex;gap:.6em;flex-wrap:wrap}
.rot-bt{flex:1 1 9em;min-height:max(2.75em,48px);padding:0 .8em;white-space:nowrap;border-radius:999px;border:1.5px solid var(--linha);background:#fff;color:var(--azul);font-weight:700;font-size:.9375em;display:inline-flex;align-items:center;justify-content:center;gap:.45em;cursor:pointer}
.rot-bt.rot-pri{border-color:var(--ouro);border-width:2px}
.rot-bt:hover{background:var(--creme2)}
.rot-bt svg{width:18px;height:18px}
.rot-vazio{background:#fff;border:1px dashed var(--linha);border-radius:1em;padding:1.6em 1.2em;text-align:center;color:var(--suave);display:flex;flex-direction:column;align-items:center;gap:.8em}
.rot-vazio b{font-family:Lora,Georgia,serif;color:var(--azul);font-size:1.0625em}
.rot-rod{display:flex;align-items:center;justify-content:center;gap:.4em;margin:.2em 0 .6em;font-size:.8125em;color:var(--suave)}
.rot-rod svg{width:14px;height:14px}
.rot-car{color:var(--suave);padding:1.2em .2em}
.jan-nc{padding:.25em 1.1em 1.1em;display:flex;flex-direction:column;gap:.9em}
.jan-nc .chips-nc{display:flex;flex-direction:column;gap:.5em}
.jan-nc .chip-nc{min-height:max(2.75em,48px);padding:0 1em;border-radius:.8em;border:1.5px solid var(--linha);background:#fff;color:var(--azul);font-weight:600;font-size:.9375em;text-align:left;cursor:pointer}
.jan-nc .chip-nc[aria-checked="true"]{border-color:var(--azul);background:var(--azul);color:#fff}
.jan-nc .nc-aviso{margin:0;font-size:.875em;color:var(--suave2)}
@media (min-width:1024px){.rot{flex:0 1 clamp(22em,40vw,32.5em);max-width:clamp(22em,40vw,32.5em)}}
@media (prefers-reduced-motion:no-preference){.rot-vis{transition:box-shadow .15s ease}}
'''
uma("@media (max-width:440px){.cats .cat-b .ci{display:none}.cats .cat-b{padding:0 .5em}}\n",
    "@media (max-width:440px){.cats .cat-b .ci{display:none}.cats .cat-b{padding:0 .5em}}\n" + CSS, 'css')

JS = r'''
/* ================= v1.80 (E3a): Minhas tarefas do funcionário = Roteiro do dia =================
   Quem tem a Agenda ligada e não planeja (funcionário) abre direto no Roteiro: visitas por horário (agenda.meuDia, hoje até 7 dias),
   um cartão por visita com o próximo passo (Ciente e Não consigo; no dia, Cheguei). Tocar numa tarefa abre a tarefa normal (é lá que
   ela é concluída). Regras do Jurídico: sem GPS (Cheguei = um toque), sem telefone, endereço ou foto, motivo só da lista, o pedido
   vai sempre ao gestor e o funcionário só vê o próprio roteiro. As gravações passam por gravar() (trava, idCliente, rede lenta). */
var ROT = { aba: '', r: null, carr: false, erro: '', tk: 0, t: 0, ligado: false };
var ROT_IC = {
  ok: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
  pin: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>',
  nao: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M9 14l-4-4 4-4"/><path d="M5 10h9a5 5 0 0 1 0 10h-2"/></svg>',
  cad: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
};
function rotAtivo() { var a = agdSite(); return !!(a && !agdPlaneja()); }
function rotN(x) { return agdN(x); }
function rotHojeN() {
  if (!ROT.r) return null;
  var h = ROT.r.hoje || agdHoje();
  return (ROT.r.visitas || []).filter(function (v) { return v.dia === h && rotN(v.status) !== 'NAO CONSIGO' && rotN(v.status) !== 'ENCERRADA'; }).length;
}
/* Chamado a cada desenhar(): mostra ou esconde as abas e o roteiro; carrega o roteiro uma vez (e de novo ao voltar à aba depois de 1 min). */
function rotSincronizar() {
  var abas = $('rotAbas'), area = $('roteiro'); if (!abas || !area) return;
  if (!rotAtivo()) { abas.hidden = true; area.hidden = true; document.body.classList.remove('rot-on'); return; }
  if (!ROT.ligado) {
    ROT.ligado = true;
    abas.addEventListener('click', rotClique); area.addEventListener('click', rotClique);
    if (!ROT.aba) ROT.aba = (ler('abrirT') || /[?&]t=/.test(location.search)) ? 'todas' : 'roteiro'; // link direto para uma tarefa abre a tarefa
  }
  if (!ROT.aba) ROT.aba = 'roteiro';
  var naRot = ROT.aba === 'roteiro';
  document.body.classList.toggle('rot-on', naRot);
  abas.hidden = false; area.hidden = !naRot;
  rotAbas();
  if (naRot && !ROT.carr && (!ROT.r || Date.now() - ROT.t > 60000)) rotCarregar(); else if (naRot) rotDesenhar();
}
function rotAbas() {
  var n = rotHojeN();
  $('rotAbas').innerHTML =
    '<button type="button" class="rot-aba" data-rot="aba" data-aba="roteiro" aria-pressed="' + (ROT.aba === 'roteiro') + '"' +
      ' aria-label="Roteiro' + (n ? ': ' + n + (n === 1 ? ' visita hoje' : ' visitas hoje') : '') + '"><span>Roteiro</span>' + (n ? '<span class="n" aria-hidden="true">' + n + '</span>' : '') + '</button>' +
    '<button type="button" class="rot-aba" data-rot="aba" data-aba="todas" aria-pressed="' + (ROT.aba === 'todas') + '"><span>Todas</span></button>';
}
function rotCarregar() {
  var tk = ++ROT.tk; ROT.carr = true; ROT.erro = '';
  if (!ROT.r) $('roteiro').innerHTML = '<p class="rot-car" role="status">Carregando o seu roteiro…</p>';
  api('agenda.meuDia', { dias: 7 }).then(function (r) {
    if (tk !== ROT.tk) return;
    ROT.carr = false;
    if (r && r.ok) { ROT.r = r; ROT.t = Date.now(); } else ROT.erro = (r && r.mensagem) || 'Não foi possível carregar o roteiro.';
    rotAbas(); rotDesenhar();
  }, function () { if (tk !== ROT.tk) return; ROT.carr = false; ROT.erro = 'Não foi possível carregar o roteiro.'; rotDesenhar(); });
}
function rotStatus(v) {
  var s = rotN(v.status);
  if (s === 'PUBLICADA') return '<span class="rot-st st-nova">Nova</span>';
  if (s === 'CIENTE') return '<span class="rot-st">Ciente</span>';
  if (s === 'CHEGOU') return '<span class="rot-st st-ok">Chegou' + (v.chegouEm ? ' ' + esc(v.chegouEm) : '') + '</span>';
  if (s === 'NAO CONSIGO') return '<span class="rot-st st-nao">Devolvida</span>';
  return '<span class="rot-st">' + esc(v.status) + '</span>';
}
function rotCartao(v) {
  var s = rotN(v.status), a = v.acoes || {}, tars = v.tarefas || [];
  var h = '<article class="rot-vis' + (s === 'NAO CONSIGO' ? ' st-nao' : '') + '" data-id="' + esc(v.id) + '">' +
    '<div class="rot-top"><span class="rot-hora">' + esc(v.hora) + '<small>até ' + esc(v.fim) + '</small></span>' +
    '<div class="rot-tit"><b>' + esc(v.condoNome || v.condo) + '</b><small>' + (tars.length ? agPlural(tars.length, 'tarefa', 'tarefas') : 'sem tarefas') + '</small></div>' + rotStatus(v) + '</div>';
  if (tars.length) h += '<ul class="rot-tars">' + tars.map(function (x) {
    return '<li><button type="button" class="rot-tar' + (x.concluida ? ' feita' : '') + '" data-rot="tarefa" data-t="' + esc(x.id) + '"' + (x.concluida ? ' aria-label="' + esc((x.titulo || 'Tarefa') + ': concluída') + '"' : '') + '>' +
      '<span>' + esc(x.titulo || (x.concluida ? 'Tarefa concluída' : 'Tarefa ' + x.id)) + '</span>' + (x.concluida ? '<em style="color:var(--suave)">Concluída</em>' : (x.urgente ? '<em>Urgente</em>' : '')) +
      '<span class="seta" aria-hidden="true">›</span></button></li>';
  }).join('') + '</ul>';
  var bts = [];
  if (a.ciente) {
    bts.push('<button type="button" class="rot-bt rot-pri" data-rot="ciente" data-id="' + esc(v.id) + '">' + ROT_IC.ok + '<span>Ciente</span></button>');
    bts.push('<button type="button" class="rot-bt" data-rot="nao" data-id="' + esc(v.id) + '">' + ROT_IC.nao + '<span>Não consigo</span></button>');
  } else if (a.cheguei) {
    bts.push('<button type="button" class="rot-bt rot-pri" data-rot="cheguei" data-id="' + esc(v.id) + '">' + ROT_IC.pin + '<span>Cheguei</span></button>');
    if (a.naoConsigo) bts.push('<button type="button" class="rot-bt" data-rot="nao" data-id="' + esc(v.id) + '">' + ROT_IC.nao + '<span>Não consigo</span></button>');
  } else if (a.naoConsigo) {
    h += '<p class="rot-nota">O Cheguei aparece no dia da visita.</p>';
    bts.push('<button type="button" class="rot-bt" data-rot="nao" data-id="' + esc(v.id) + '">' + ROT_IC.nao + '<span>Não consigo</span></button>');
  }
  if (s === 'CHEGOU') h += '<p class="rot-nota">Chegada registrada' + (v.chegouEm ? ' às ' + esc(v.chegouEm) : '') + (v.chegouPeloLider ? ' pelo Líder do condomínio' : '') + '. Abra cada tarefa para concluir.</p>';
  if (s === 'NAO CONSIGO') h += '<p class="rot-nota">' + (v.motivo ? 'Motivo: ' + esc(v.motivo) + '. ' : '') + 'A visita voltou ao gestor da empresa, que decide.</p>';
  if (bts.length) h += '<div class="rot-acoes">' + bts.join('') + '</div>';
  return h + '</article>';
}
function rotDesenhar() {
  var el = $('roteiro'); if (!el || el.hidden) return;
  var rod = '<p class="rot-rod">' + ROT_IC.cad + 'Você vê só o seu roteiro</p>';
  if (ROT.erro && !ROT.r) {
    el.innerHTML = '<div class="rot-vazio" role="alert"><b>Não deu para abrir o roteiro</b><span>' + esc(ROT.erro) + '</span>' +
      '<button type="button" class="rot-bt rot-pri" data-rot="recarregar" style="flex:none">Tentar de novo</button></div>' + rod;
    return;
  }
  if (!ROT.r) return;
  var vs = ROT.r.visitas || [];
  if (!vs.length) {
    el.innerHTML = '<div class="rot-vazio"><b>Nenhuma visita no seu roteiro</b><span>Quando o gestor marcar uma visita para você nos próximos 7 dias, ela aparece aqui.</span>' +
      '<button type="button" class="rot-bt" data-rot="aba" data-aba="todas" style="flex:none">Ver todas as tarefas</button></div>' + rod;
    return;
  }
  var h = '', dia = '';
  vs.forEach(function (v) {
    if (v.dia !== dia) {
      dia = v.dia;
      var r = agdRotuloDia(dia), dt = AGD_SEM[new Date(dia + 'T12:00:00Z').getUTCDay()] + ' ' + agdDiaBr(dia);
      h += '<h2 class="rot-dia">' + (r === 'hoje' ? 'Hoje' : r === 'amanhã' ? 'Amanhã' : esc(dt)) + (r === 'hoje' || r === 'amanhã' ? ' <small>' + esc(dt) + '</small>' : '') + '</h2>';
    }
    h += rotCartao(v);
  });
  el.innerHTML = h + rod;
}
function rotTrocar(v) {
  var vs = (ROT.r && ROT.r.visitas) || [];
  for (var i = 0; i < vs.length; i++) if (vs[i].id === v.id) { vs[i] = v; break; }
  rotAbas(); rotDesenhar();
}
function rotGravar(acao, dados, msgOk) {
  return api(acao, dados).then(function (r) {
    if (!r || r.ignorado) return r;
    if (r.ok && r.visita) { rotTrocar(r.visita); if (msgOk) avisar(msgOk); }
    else if (r.codigo === 'NAO_ENCONTRADA' || r.codigo === 'VALIDACAO') { avisar(r.mensagem, true); rotCarregar(); }
    else if (!r.ok && r.codigo !== 'REDE' && r.codigo !== 'EM_CURSO') avisar(r.mensagem, true);
    return r;
  });
}
function rotNaoConsigo(id) {
  var v = ((ROT.r && ROT.r.visitas) || []).filter(function (x) { return x.id === id; })[0]; if (!v) return;
  var ms = (ROT.r && ROT.r.motivos) || ['Outra visita', 'Falta material', 'Indisponível'];
  var html = '<div class="jan-corpo jan-nc"><p class="nc-aviso" style="margin:0;font-weight:600;color:var(--azul)">' + esc((v.condoNome || v.condo) + ' · ' + agRotulo(v.dia) + ' · ' + v.hora) + '</p>' +
    '<div class="chips-nc" role="radiogroup" aria-label="Motivo">' + ms.map(function (m) {
      return '<button type="button" class="chip-nc" role="radio" aria-checked="false" data-m="' + esc(m) + '">' + esc(m) + '</button>';
    }).join('') + '</div>' +
    '<p class="nc-aviso">O pedido vai ao gestor da empresa, que decide.</p>' +
    '<div class="rot-acoes"><button type="button" class="rot-bt rot-pri" data-nc="enviar" disabled><span>Devolver ao gestor</span></button>' +
    '<button type="button" class="rot-bt" data-acao="fecharJan"><span>Cancelar</span></button></div></div>';
  abrirJanela('Não consigo ir', 'Escolha o motivo', html, 'centro', function (raiz) {
    var esc1 = '';
    raiz.addEventListener('click', function (e) {
      var c = e.target.closest('[data-m]');
      if (c) { esc1 = c.getAttribute('data-m'); Array.prototype.forEach.call(raiz.querySelectorAll('[data-m]'), function (b) { b.setAttribute('aria-checked', String(b === c)); }); raiz.querySelector('[data-nc="enviar"]').disabled = false; return; }
      if (e.target.closest('[data-nc="enviar"]') && esc1) {
        rotGravar('agenda.naoConsigo', { id: id, motivo: esc1 }, 'Visita devolvida ao gestor').then(function (r) { if (r && r.ok) fecharCamadas(); });
      }
    });
  });
}
function rotClique(e) {
  var b = e.target.closest('[data-rot]'); if (!b) return;
  var a = b.getAttribute('data-rot');
  if (a === 'aba') { var nova = b.getAttribute('data-aba'); if (nova === ROT.aba) return; ROT.aba = nova; rotSincronizar(); window.scrollTo({ top: 0 }); return; }
  if (a === 'recarregar') { ROT.r = null; rotCarregar(); return; }
  if (a === 'tarefa') { abrirTarefa(b.getAttribute('data-t')); return; }
  if (a === 'ciente') { rotGravar('agenda.ciente', { id: b.getAttribute('data-id') }, 'Ciente registrado'); return; }
  if (a === 'cheguei') { rotGravar('agenda.cheguei', { id: b.getAttribute('data-id') }, 'Chegada registrada'); return; }
  if (a === 'nao') { rotNaoConsigo(b.getAttribute('data-id')); return; }
}
'''
uma("/* ================= v1.79 (topo novo, passo 3): Agenda da equipe em janela sobre as tarefas ================= */",
    JS.strip('\n') + "\n\n/* ================= v1.79 (topo novo, passo 3): Agenda da equipe em janela sobre as tarefas ================= */", 'js')

# ---------- ganchos
uma("  desenharLista();\n  if (S.selId && !S.det) abrirTarefa(S.selId, true);",
    "  desenharLista();\n  try { rotSincronizar(); } catch (e) {} // v1.80: roteiro do funcionário\n  if (S.selId && !S.det) abrirTarefa(S.selId, true);", 'gancho desenhar')
uma("function inicioTarefas() {\n  if (!S.dados) return;\n  if (S.selId) fecharDetalhe();",
    "function inicioTarefas() {\n  if (!S.dados) return;\n  if (S.selId) fecharDetalhe();\n  if (rotAtivo() && ROT.aba !== 'roteiro') { ROT.aba = 'roteiro'; try { rotSincronizar(); } catch (e) {} } // v1.80: o início do funcionário é o roteiro", 'gancho inicio')

open(sai, 'w', encoding='utf-8').write(t)
print('ok', hashlib.sha256(t.encode('utf-8')).hexdigest(), len(t.encode('utf-8')))
