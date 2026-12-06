#!/usr/bin/env python3
# Site 1.86: Chamar alguém + resposta em um toque + "Precisam de você" (follow-up que avisa, fase 2, etapa 2; motor 0.69.0+).
# (a) campo de follow-up: chip "Para: todos os envolvidos" + "Chamar alguém" (tarefas.chamaveis) → chips removíveis → citados
# (b) caixa "Pergunta de Fulano" no topo do follow-up, respostas rápidas em um toque, campo com voz → tarefas.observar {respondendo}
#     link do push ?t=ID&r=OBS-… abre a tarefa já na caixa
# (c) no follow-up: pergunta mostra quem foi chamado ("você" em destaque) e "Respondida por Fulano"; resposta mostra a pergunta
# (d) sininho: "PRECISAM DE VOCÊ" no topo com as perguntas (chamado:true), botão Responder; separada de ANDAMENTOS
# (e) tarefas.chamaveis na API_LEITURA
# Uso: python3 aplicar_chamar_186.py <index.html 1.85> <saida>
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
H185 = '16c0aa87'  # 8 primeiros do sha256 do 1.85 (commit 28173c8)
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
if not h.startswith(H185):
    print('AVISO: o index.html de entrada não é o 1.85 conhecido (' + h[:8] + '). As trocas conferem cada trecho.')

def um(a, b, n=1):
    global t
    assert t.count(a) == n, (a[:90], t.count(a))
    t = t.replace(a, b)

um("var VERSAO_SITE = '1.85';", "var VERSAO_SITE = '1.86';")

# (e) leitura
um("tarefas.pinOpcoes portal.visibilidade portal.visibilidadePrevia').split(' ')",
   "tarefas.pinOpcoes portal.visibilidade portal.visibilidadePrevia tarefas.chamaveis').split(' ')")

# ---------------- CSS ----------------
um(".sn-pt.and{background:var(--azul)}\n", """.sn-pt.and{background:var(--azul)}
/* v1.86: chamar alguém, pergunta para você e resposta em um toque */
.chm-para{display:flex;flex-wrap:wrap;align-items:center;gap:.4em}
.chm-chip{display:inline-flex;align-items:center;gap:.35em;min-height:2.25em;padding:0 .75em;border-radius:999px;border:1px solid var(--linha);background:#fff;font-size:.8125em;color:var(--suave2);max-width:100%}
.chm-chip b{color:var(--azul);font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.chm-chip.sel{border-color:var(--ouro);background:var(--ouro-fundo);padding-right:.15em}
.chm-chip.sel button{width:2.75em;height:2.75em;margin:-.25em -.1em -.25em 0;border:none;background:none;border-radius:50%;display:flex;align-items:center;justify-content:center;padding:0;color:var(--azul)}
.chm-chip.sel button svg{width:.95em;height:.95em;stroke:currentColor}
.chm-bt{display:inline-flex;align-items:center;gap:.4em;min-height:2.75em;padding:0 .8em;border:none;background:none;border-radius:999px;font:inherit;font-size:.875em;font-weight:600;color:var(--azul);cursor:pointer}
.chm-bt:hover{background:var(--creme)}
.chm-bt svg{width:1.2em;height:1.2em;stroke:currentColor;flex:none}
.chm-perg{background:#fff;border:1.5px solid var(--ouro);border-radius:1em;padding:.9em 1em;display:flex;flex-direction:column;gap:.6em;scroll-margin:5em}
.chm-perg.foco{box-shadow:0 0 0 4px var(--ouro-fundo)}
@media (prefers-reduced-motion:no-preference){.chm-perg.foco{transition:box-shadow .2s ease}}
.chm-perg-cab{display:flex;align-items:center;flex-wrap:wrap;gap:.5em;font-size:.75em;color:var(--suave)}
.chm-para-voce{font-weight:600;color:#7A5A1E;border:1px solid var(--ouro);border-radius:999px;padding:.15em .7em}
.chm-perg-tx{font-size:1.0625em;font-weight:600;line-height:1.4;color:var(--azul);white-space:pre-wrap;overflow-wrap:anywhere}
.chm-perg-dica{font-size:.75em;color:var(--suave)}
.chm-rapidas{display:flex;flex-direction:column;gap:.5em}
.chm-rapida{min-height:3em;padding:.4em 1em;border:1px solid var(--linha);border-radius:1.5em;background:transparent;color:var(--azul);font:inherit;font-size:.9375em;text-align:center;cursor:pointer}
.chm-rapida:first-child{border-color:var(--ouro);font-weight:600}
.chm-rapida:hover{background:var(--creme)}
@media (min-width:1024px){.chm-rapidas{flex-direction:row;flex-wrap:wrap}.chm-rapida{flex:1 1 auto}}
.chm-perg .linha-campos textarea{flex:1;min-width:0}
@media (max-width:767px){.chm-perg .linha-campos{flex-wrap:wrap}.chm-perg .linha-campos textarea{flex:1 1 100%}.chm-perg .linha-campos .bt{flex:1}}
.obs-chm{display:flex;flex-wrap:wrap;gap:.3em .5em;font-size:.75em;color:var(--suave)}
.obs-chm b{font-weight:600;color:var(--azul)}
.obs-chm .voce{color:#7A5A1E;background:var(--ouro-fundo);border-radius:.4em;padding:0 .35em}
.obs-chm .resp-ok{color:var(--verde)}
.obs-chm .resp-ag{color:#7A5A1E}
.obs-respa{display:block;font-size:.75em;color:var(--suave);border-left:2px solid var(--ouro);padding-left:.5em;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.obs.perg .obs-caixa{background:#fff;border:1px solid var(--ouro)}
.chm-jan .jan-corpo{gap:.6em}
.chm-nota{margin:0;font-size:.8125em;line-height:1.45;color:var(--suave)}
.chm-lista{display:flex;flex-direction:column;gap:.45em;max-height:min(52vh,26em);overflow-y:auto;margin:0 -.25em;padding:0 .25em}
.chm-grupo{font-size:.6875em;letter-spacing:.1em;font-weight:600;color:var(--suave);padding:.6em .2em .1em;text-transform:uppercase}
.chm-p{display:flex;align-items:center;gap:.75em;width:100%;min-height:3.5em;padding:.45em .75em;border:1px solid var(--linha2);border-radius:.85em;background:#fff;color:var(--azul);text-align:left;font:inherit;cursor:pointer}
.chm-p[aria-checked="true"]{border-color:var(--ouro);box-shadow:0 0 0 1px var(--ouro)}
.chm-p .avatar{width:2.25em;height:2.25em;font-size:.8125em;flex:none}
.chm-p .tx{flex:1;min-width:0;display:flex;flex-direction:column}
.chm-p .tx b{font-size:.9375em;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.chm-p .tx small{font-size:.75em;color:var(--suave);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.chm-p .ok{width:1.4em;height:1.4em;flex:none;stroke:var(--azul);visibility:hidden}
.chm-p[aria-checked="true"] .ok{visibility:visible}
.chm-todos .avatar{background:#fff;color:var(--azul);border:1px solid var(--linha);display:flex;align-items:center;justify-content:center}
.chm-todos .avatar svg{width:1.35em;height:1.35em;stroke:currentColor}
.chm-ag{display:inline-block;margin-left:.4em;font-size:.6875em;font-weight:600;letter-spacing:.04em;color:var(--suave);border:1px solid var(--linha);border-radius:.4em;padding:0 .35em;vertical-align:middle}
.chm-busca{width:100%}
.chm-vazio{font-size:.875em;color:var(--suave);padding:.6em .2em}
.chm-rodape{display:flex;justify-content:flex-end;gap:.5em;padding-top:.3em}
.chm-rodape .bt{min-width:9em}
@media (min-width:768px){.janela.centro.chm-jan{width:28em}}
.chm-bt,.chm-rapida,.chm-p,.chm-rodape .bt,.chm-perg .bt,.chm-perg .mic{min-height:44px}
.chm-perg .mic,.chm-chip.sel button{min-width:44px;min-height:44px}
.sn-it.chm .sn-t::before{content:"Para você";display:inline-block;margin-right:.5em;font-size:.75em;font-weight:600;color:#7A5A1E;border:1px solid var(--ouro);border-radius:999px;padding:.05em .6em;vertical-align:.1em}
""")

# ---------------- (b)(c) detalhe: caixas de pergunta, marcas no follow-up e "Para:" ----------------
um("""  h += '<div class="bloco" style="gap:.75em"><span class="rotulo">Follow-up</span>';
  var obs = t.observacoes || [];""", """  h += '<div class="bloco" style="gap:.75em"><span class="rotulo">Follow-up</span>';
  h += chmCaixas(t); // v1.86: perguntas para quem abriu, no topo do follow-up
  var obs = t.observacoes || [];""")

um("""    h += '<div class="obs' + (o.excluida ? ' excluida' : '') + (o.nova ? ' nova' : '') + '"><div class="avatar" aria-hidden="true">' + esc(iniciais(o.autor)) + '</div>' +
      '<div class="obs-caixa"><span class="obs-autor">' + esc(o.autor) + ' · ' + esc(quando(o.em)) + (o.nova ? '<b class="obs-novo">Novo</b>' : '') + '</span>' +
      '<span class="obs-texto">' + esc(o.texto) + '</span>' +""", """    h += '<div class="obs' + (o.excluida ? ' excluida' : '') + (o.nova ? ' nova' : '') + (o.pergunta && !o.excluida ? ' perg' : '') + '" data-obs="' + esc(o.id) + '"><div class="avatar" aria-hidden="true">' + esc(iniciais(o.autor)) + '</div>' +
      '<div class="obs-caixa"><span class="obs-autor">' + esc(o.autor) + ' · ' + esc(quando(o.em)) + (o.nova ? '<b class="obs-novo">Novo</b>' : '') + '</span>' +
      chmRespondeA(o, obs) + // v1.86
      '<span class="obs-texto">' + esc(o.texto) + '</span>' +
      chmMarcas(o) + // v1.86""")

um("""    h += '<div class="linha-campos">' + (pode.anexar ? '<button class="bt-clip" data-acao="clipObs\"""",
   """    h += chmPara(t); // v1.86: "Para: todos os envolvidos" + Chamar alguém
    h += '<div class="linha-campos">' + (pode.anexar ? '<button class="bt-clip" data-acao="clipObs\"""")

um("""  if ($('obsMic')) ligarMicrofone($('obsMic'), $('txtObs'), { max: 1000, rot: 'Ditar o follow-up' }); // v1.68
  carregarMiniaturas();""", """  if ($('obsMic')) ligarMicrofone($('obsMic'), $('txtObs'), { max: 1000, rot: 'Ditar o follow-up' }); // v1.68
  chmLigarCampos(); // v1.86
  carregarMiniaturas();""")

# envio com citados
um("""  el.disabled = true;
  api('tarefas.observar', { id: id, texto: texto }).then(function (r) {
    if (r.ignorado) return;
    el.disabled = false;
    if (!r.ok) { avisar(r.mensagem, true); return; }
    S.rascunhoObs[id] = '';""", """  el.disabled = true;
  var cit = chmEscolhidos(id), dObs = { id: id, texto: texto }; // v1.86: chamados vão em citados
  if (cit.length) dObs.citados = cit.map(function (p) { return p.email; });
  api('tarefas.observar', dObs).then(function (r) {
    if (r.ignorado) return;
    el.disabled = false;
    if (!r.ok) { avisar(r.mensagem, true); return; }
    S.rascunhoObs[id] = '';
    if (cit.length) { delete S.chmSel[id]; avisar(cit.length === 1 ? 'Pergunta enviada para ' + cit[0].nome.split(' ')[0] : 'Pergunta enviada para ' + cit.length + ' pessoas'); }""")

# rascunho da resposta
um("""  if (e.target.id === 'txtObs' && S.det) { S.rascunhoObs[S.det.id] = e.target.value; ajustarAltura(e.target); }
});""", """  if (e.target.id === 'txtObs' && S.det) { S.rascunhoObs[S.det.id] = e.target.value; ajustarAltura(e.target); }
  if (e.target.hasAttribute && e.target.hasAttribute('data-chm-txt')) { S.chmRasc[e.target.getAttribute('data-chm-txt')] = e.target.value; ajustarAltura(e.target); } // v1.86
  if (e.target.id === 'chmBusca') chmFiltrar(e.target.value); // v1.86
});""")
um("""  if (e.target.id === 'txtObs' && e.key === 'Enter' && !e.shiftKey && faixa() === 'computador') { e.preventDefault(); enviarObs(); }""",
   """  if (e.target.id === 'txtObs' && e.key === 'Enter' && !e.shiftKey && faixa() === 'computador') { e.preventDefault(); enviarObs(); }
  if (e.target.hasAttribute && e.target.hasAttribute('data-chm-txt') && e.key === 'Enter' && !e.shiftKey && faixa() === 'computador') { e.preventDefault(); var bR = document.querySelector('[data-chm="enviar"][data-obs="' + e.target.getAttribute('data-chm-txt') + '"]'); if (bR) bR.click(); } // v1.86""")

# clique delegado
um("""  var pnb = e.target.closest('[data-pin]'); if (pnb && !pnb.disabled) { e.preventDefault(); pinClique(pnb); return; } // v1.71""",
   """  var pnb = e.target.closest('[data-pin]'); if (pnb && !pnb.disabled) { e.preventDefault(); pinClique(pnb); return; } // v1.71
  var chb = e.target.closest('[data-chm]'); if (chb && !chb.disabled) { e.preventDefault(); chmClique(chb); return; } // v1.86""")

# abrir a tarefa já na caixa da pergunta
um("""    lerAlertasDa(id);
    if (S.abrirAnexarDepois === id)""", """    lerAlertasDa(id);
    chmIrPergunta(id); // v1.86
    if (S.abrirAnexarDepois === id)""")

# ---------------- link do push: ?t=ID&r=OBS-… ----------------
um("""    if (t) guardar('abrirT', String(t).slice(0, 40));""", """    if (t) guardar('abrirT', String(t).slice(0, 40));
    var rr = q.get('r'); if (t && rr) guardar('abrirR', String(rr).replace(/[^A-Za-z0-9-]/g, '').slice(0, 30)); // v1.86: Responder do push""")
um("""  if (S.condo !== 'todos') S.condo = cod;
  desenharCondos(); desenharLista();
  abrirTarefa(id);
}""", """  if (S.condo !== 'todos') S.condo = cod;
  desenharCondos(); desenharLista();
  var rObs = ler('abrirR'); guardar('abrirR', null); // v1.86
  if (rObs) S.irPergunta = { t: id, obs: rObs };
  abrirTarefa(id);
}""")

# ---------------- (d) sininho ----------------
um("""  // v1.85: avisos de andamento (motor 0.67.0), já agrupados por tarefa; saem ao abrir a tarefa
  ((S.dados && S.dados.andamentos) || []).forEach(function (a) {
    var k = 'n:' + a.id + ':' + (a.em || ''), t = porId[a.tarefa];
    if (oc[k] || (!comLidos && a.lido)) return;""", """  // v1.85: avisos de andamento (motor 0.67.0), já agrupados por tarefa; saem ao abrir a tarefa
  ((S.dados && S.dados.andamentos) || []).forEach(function (a) {
    var k = 'n:' + a.id + ':' + (a.em || ''), t = porId[a.tarefa];
    if (oc[k] || (!comLidos && a.lido)) return;
    if (a.chamado) { // v1.86 (motor 0.69.0): pergunta para a pessoa; sai quando alguém responde
      var pq = a.pergunta || {}, pr = a.previa || pq.texto || '';
      out.push({ k: k, via: 'an', id: a.id, fonte: a, lido: !!a.lido, pede: true, chm: true, urg: false,
        t: t ? t.titulo : 'Tarefa ' + a.tarefa, s: (t && t.condo ? nomeCondo(t.condo) + ' · ' : '') + (a.perguntou || a.autor || 'Alguém') + (pr ? ': “' + pr + '”' : ' fez uma pergunta'), h: haQuanto(a.em),
        acao: { rotulo: (a.acao && a.acao.rotulo) || 'Responder', attr: 'data-responder="' + esc(a.tarefa) + '|' + esc(pq.id || (a.acao && a.acao.obs) || '') + '"' } });
      return;
    }""")
um("""  var corpo = '<span class="sn-pt' + (i.urg ? ' urg' : i.and ? ' and' : (i.pede ? ' pede' : '')) + '" aria-hidden="true"></span>' +""",
   """  var corpo = '<span class="sn-pt' + (i.urg ? ' urg' : i.and ? ' and' : (i.pede ? ' pede' : '')) + '" aria-hidden="true"></span>' +""")
um("""  return i.acao ? '<div class="sn-it" role="button" tabindex="0" ' + i.acao.attr + '>' + corpo + '</div>' : '<div class="sn-it">' + corpo + '</div>';""",
   """  return i.acao ? '<div class="sn-it' + (i.chm ? ' chm' : '') + '" role="button" tabindex="0" ' + i.acao.attr + '>' + corpo + '</div>' : '<div class="sn-it">' + corpo + '</div>';""")
um("""  var pede = l.filter(function (i) { return i.pede && !i.and; }).sort(function (x, y) { return (y.urg ? 1 : 0) - (x.urg ? 1 : 0); }), info = l.filter(function (i) { return !i.pede; });""",
   """  var pede = l.filter(function (i) { return i.pede && !i.and; }).sort(function (x, y) { return ((y.chm ? 2 : 0) + (y.urg ? 1 : 0)) - ((x.chm ? 2 : 0) + (x.urg ? 1 : 0)); }), info = l.filter(function (i) { return !i.pede; }); // v1.86: perguntas primeiro""")
um("""  if (pede.length) h += '<div class="sn-sec">PRECISA DE VOCÊ</div>' + pede.map(sinoLinha).join('');""",
   """  if (pede.length) h += '<div class="sn-sec">PRECISAM DE VOCÊ</div>' + pede.map(sinoLinha).join('');""")
um("""      var ba = e.target.closest('[data-andamento]'); // v1.85""", """      var brs = e.target.closest('[data-responder]'); // v1.86
      if (brs) { fecharCamadas(); var pr2 = brs.getAttribute('data-responder').split('|'); abrirPergunta(pr2[0], pr2[1]); return; }
      var ba = e.target.closest('[data-andamento]'); // v1.85""")
# abrir a tarefa tira o aviso de andamento, não a pergunta
um("""  S.dados.andamentos = S.dados.andamentos.filter(function (a) { return a.tarefa !== idTarefa; });""",
   """  S.dados.andamentos = S.dados.andamentos.filter(function (a) { return a.tarefa !== idTarefa || a.chamado; }); // v1.86: a pergunta fica até ser respondida""")

# ---------------- funções novas ----------------
um("""/* ================= Sininho (v1.32) ================= */""", r"""/* ================= v1.86: Chamar alguém + resposta em um toque (motor 0.69.0) =================
   Quem escreve o follow-up pode chamar pessoas que enxergam a tarefa (tarefas.chamaveis): elas vão em citados e recebem
   o aviso forte. Quem foi chamado vê "Pergunta de Fulano" no topo do follow-up, responde com um toque (respostas rápidas
   em Configurações) ou escreve/dita; a resposta vai com respondendo e a caixa some na hora. Nomes, empresas e papéis vêm
   do motor (nada fixo da empresa). */
var CHM_IC = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M19 8v6M16 11h6"/></svg>';
var CHM_OK = '<svg class="ok" viewBox="0 0 24 24" fill="none" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
var CHM_TODOS = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.2a4.5 4.5 0 0 1 5 4.8"/></svg>';
var CHM_X = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M18 6L6 18M6 6l12 12"/></svg>';
S.chmSel = {}; S.chmRasc = {}; S.chmCache = {}; S.chmJan = null; S.irPergunta = null;
function chmEscolhidos(id) { return S.chmSel[id] || []; }
function chmNome(n) { return String(n || '').trim().split(/\s+/).map(function (w, i) { var l = w.toLowerCase(); return i && /^(de|da|do|dos|das|e)$/.test(l) ? l : l.charAt(0).toUpperCase() + l.slice(1); }).join(' '); }
function chmPapelTx(p, t) { return [rotEmp(p.empresa, t && t.condo) ? nomeEmpresaCurto(rotEmp(p.empresa, t && t.condo)) : '', p.papel || ''].filter(Boolean).join(' · '); }
/** Caixa "Pergunta de Fulano" para cada pergunta em aberto para quem abriu a tarefa. */
function chmCaixas(t) {
  var ps = t.perguntas || [], ch = t.chamar || {};
  if (!ps.length || !(t.pode && t.pode.observar)) return '';
  var rap = (ch.respostasRapidas || []).slice(0, 6);
  return ps.map(function (p) {
    var k = 'chmTx-' + p.id.replace(/[^A-Za-z0-9-]/g, '');
    return '<section class="chm-perg" id="perg-' + esc(p.id) + '" aria-label="Pergunta de ' + esc(p.autor) + '">' +
      '<div class="chm-perg-cab"><span class="chm-para-voce">Para você</span><span>Pergunta de <b>' + esc(p.autor) + '</b>' + (p.em ? ' · ' + esc(quando(p.em)) : '') + '</span></div>' +
      '<div class="chm-perg-tx">' + esc(p.texto) + '</div>' +
      (rap.length ? '<div class="chm-perg-dica">Responda com um toque ou escreva abaixo.</div><div class="chm-rapidas">' +
        rap.map(function (r) { return '<button type="button" class="chm-rapida" data-chm="rapida" data-obs="' + esc(p.id) + '" data-tx="' + esc(r) + '">' + esc(r) + '</button>'; }).join('') + '</div>' : '') +
      '<div class="linha-campos"><label class="sr" for="' + k + '">Responder a ' + esc(p.autor) + '</label>' +
      '<textarea class="campo" id="' + k + '" data-chm-txt="' + esc(p.id) + '" rows="1" maxlength="1000" placeholder="Escreva ou dite a resposta" style="resize:none">' + esc(S.chmRasc[p.id] || '') + '</textarea>' +
      (temMicro() ? '<button type="button" class="mic" data-chm-mic="' + esc(p.id) + '" aria-label="Ditar a resposta">' + IC.mic + '</button>' : '') +
      '<button class="bt claro" data-chm="enviar" data-obs="' + esc(p.id) + '">Responder</button></div></section>';
  }).join('');
}
/** Na pergunta: quem foi chamado ("você" em destaque) e se já foi respondida. */
function chmMarcas(o) {
  if (!o.chamados || !o.chamados.length || o.excluida) return '';
  var nomes = o.chamados.map(function (c) { return c.voce ? '<b class="voce">você</b>' : '<b>' + esc(c.nome) + '</b>'; });
  var p = o.pergunta || {};
  return '<span class="obs-chm"><span>Chamou ' + solListaE(nomes) + '</span>' +
    (p.respondida ? '<span class="resp-ok">· Respondida por ' + esc(p.respondidaPor) + '</span>' : '<span class="resp-ag">· Aguardando resposta</span>') + '</span>';
}
/** Na resposta: a que pergunta responde. */
function chmRespondeA(o, obs) {
  if (!o.respondeA) return '';
  var q = (obs || []).filter(function (x) { return x.id === o.respondeA; })[0];
  var tx = q ? String(q.texto || '').replace(/\s+/g, ' ') : '';
  return '<span class="obs-respa">Responde à pergunta' + (q ? ' de ' + esc(String(q.autor).split(' ')[0]) + (tx ? ': “' + esc(tx.length > 70 ? tx.slice(0, 70) + '…' : tx) + '”' : '') : '') + '</span>';
}
/** "Para: todos os envolvidos" (ou os escolhidos) + "Chamar alguém". */
function chmPara(t) {
  var ch = t.chamar || {}, pode = t.pode || {};
  if (!ch.ligado || !pode.observar) return '';
  var sel = chmEscolhidos(t.id);
  var h = '<div class="chm-para" role="group" aria-label="Para quem vai o aviso">';
  if (!sel.length) h += '<span class="chm-chip">Para: <b>todos os envolvidos</b></span>';
  else h += sel.map(function (p, i) {
    return '<span class="chm-chip sel">' + (i ? '' : 'Para: ') + '<b>' + esc(p.nome) + '</b><button type="button" data-chm="tirar" data-email="' + esc(p.email) + '" aria-label="Tirar ' + esc(p.nome) + '">' + CHM_X + '</button></span>';
  }).join('');
  if (pode.chamar) h += '<button type="button" class="chm-bt" data-chm="abrir">' + CHM_IC + '<span>Chamar alguém</span></button>';
  return h + '</div>';
}
function chmLigarCampos() {
  Array.prototype.forEach.call(document.querySelectorAll('#detalhe [data-chm-txt]'), function (c) {
    ajustarAltura(c);
    var m = document.querySelector('#detalhe [data-chm-mic="' + c.getAttribute('data-chm-txt') + '"]');
    if (m) ligarMicrofone(m, c, { max: 1000, rot: 'Ditar a resposta' });
  });
}
function chmClique(b) {
  var a = b.getAttribute('data-chm'), t = S.det;
  if (a === 'abrir') { if (t) chmAbrir(t); return; }
  if (a === 'tirar') { if (!t) return; var em = b.getAttribute('data-email'); S.chmSel[t.id] = chmEscolhidos(t.id).filter(function (p) { return p.email !== em; }); chmRedesenharPara(); return; }
  if (a === 'rapida') { chmResponder(b.getAttribute('data-obs'), b.getAttribute('data-tx'), b); return; }
  if (a === 'enviar') {
    var obs = b.getAttribute('data-obs'), c = document.querySelector('#detalhe [data-chm-txt="' + obs + '"]');
    var tx = c ? c.value.trim() : '';
    if (!tx) { if (c) c.focus(); avisar('Escreva a resposta ou toque numa das opções.'); return; }
    chmResponder(obs, tx, b); return;
  }
  if (a === 'pessoa') { chmAlternar(b); return; }
  if (a === 'todos') { if (S.chmJan) { S.chmJan.sel = []; chmDesenharLista(); } return; }
  if (a === 'pronto') { chmConfirmar(); return; }
}
/** Troca só o "Para:" (sem redesenhar o detalhe: o que já foi digitado continua no campo). */
function chmRedesenharPara() {
  var el = document.querySelector('#detalhe .chm-para'); if (!el || !S.det) return;
  var tmp = document.createElement('div'); tmp.innerHTML = chmPara(S.det);
  if (tmp.firstChild) el.replaceWith(tmp.firstChild);
}
/** Menu pequeno com quem enxerga a tarefa (envolvidos primeiro). */
function chmAbrir(t) {
  var id = t.id;
  S.chmJan = { id: id, sel: chmEscolhidos(id).slice(), pessoas: null, busca: '' };
  abrirJanela('Chamar alguém', t.titulo, '<div class="jan-corpo"><p class="chm-nota">Todos continuam vendo a mensagem. Quem você escolher recebe um aviso com destaque e o botão para responder.</p>' +
    '<div id="chmCorpo"><div class="carregando">Buscando quem enxerga esta tarefa…</div></div></div>', 'centro', function (raiz) { raiz.classList.add('chm-jan'); });
  var c = S.chmCache[id];
  var usar = function (r) {
    if (!S.chmJan || S.chmJan.id !== id || !$('chmCorpo')) return;
    if (!r || !r.ok) { $('chmCorpo').innerHTML = '<p class="chm-vazio">' + esc((r && r.mensagem) || 'Não foi possível buscar agora. Tente de novo.') + '</p>'; return; }
    if (!r.ligado || r.pode === false) { $('chmCorpo').innerHTML = '<p class="chm-vazio">Chamar alguém não está disponível nesta tarefa.</p>'; return; }
    S.chmCache[id] = { r: r, em: Date.now() };
    S.chmJan.pessoas = r.pessoas || [];
    chmDesenharLista(true);
  };
  if (c && Date.now() - c.em < 120000) { usar(c.r); return; }
  api('tarefas.chamaveis', { id: id }).then(usar, function () { usar(null); });
}
function chmDesenharLista(primeira) {
  var J = S.chmJan, corpo = $('chmCorpo'); if (!J || !corpo || !J.pessoas) return;
  var t = S.det, ps = J.pessoas;
  if (!ps.length) { corpo.innerHTML = '<p class="chm-vazio">Ninguém mais enxerga esta tarefa por enquanto.</p><div class="chm-rodape"><button class="bt claro" data-acao="fecharJan">Fechar</button></div>'; return; }
  var b = J.busca ? agdN(J.busca) : '';
  var vis = ps.filter(function (p) { return !b || agdN(p.nome + ' ' + p.empresa + ' ' + p.papel + ' ' + rotEmp(p.empresa, t && t.condo)).indexOf(b) >= 0; });
  var marc = {}; J.sel.forEach(function (p) { marc[p.email] = 1; });
  var linha = function (p) {
    return '<button type="button" class="chm-p" role="checkbox" aria-checked="' + !!marc[p.email] + '" data-chm="pessoa" data-email="' + esc(p.email) + '">' +
      '<span class="avatar" aria-hidden="true">' + esc(iniciais(chmNome(p.nome))) + '</span><span class="tx"><b>' + esc(chmNome(p.nome)) + (p.agente ? '<span class="chm-ag">agente</span>' : '') + '</b><small>' + esc(chmPapelTx(p, t)) + '</small></span>' + CHM_OK + '</button>';
  };
  var env = vis.filter(function (p) { return p.envolvido; }), out = vis.filter(function (p) { return !p.envolvido; });
  var h = '';
  if (primeira || !$('chmBusca')) {
    h += (ps.length > 8 ? '<label class="sr" for="chmBusca">Buscar pessoa</label><input class="campo chm-busca" id="chmBusca" type="search" data-semmic placeholder="Buscar por nome, empresa ou papel" autocomplete="off" value="' + esc(J.busca) + '">' : '') +
      '<div class="chm-lista" id="chmLista" role="group" aria-label="Pessoas"></div><p class="chm-nota">Só aparecem pessoas que enxergam esta tarefa.</p>' +
      '<div class="chm-rodape"><button class="bt" data-chm="pronto" id="chmPronto"></button></div>';
    corpo.innerHTML = h;
  }
  var l = '<button type="button" class="chm-p chm-todos" role="checkbox" aria-checked="' + !J.sel.length + '" data-chm="todos"><span class="avatar" aria-hidden="true">' + CHM_TODOS + '</span><span class="tx"><b>Todos os envolvidos</b><small>Aviso comum para todo mundo</small></span>' + CHM_OK + '</button>';
  if (env.length) l += '<div class="chm-grupo">Envolvidos</div>' + env.map(linha).join('');
  if (out.length) l += '<div class="chm-grupo">' + (env.length ? 'Também enxergam a tarefa' : 'Enxergam a tarefa') + '</div>' + out.map(linha).join('');
  if (!vis.length) l += '<p class="chm-vazio">Ninguém com esse nome.</p>';
  $('chmLista').innerHTML = l;
  var n = J.sel.length;
  $('chmPronto').textContent = !n ? 'Mandar para todos' : n === 1 ? 'Chamar ' + J.sel[0].nome.split(' ')[0] : 'Chamar ' + n + ' pessoas';
}
function chmFiltrar(v) { if (!S.chmJan) return; S.chmJan.busca = v || ''; chmDesenharLista(false); }
function chmAlternar(b) {
  var J = S.chmJan; if (!J || !J.pessoas) return;
  var em = b.getAttribute('data-email'), ja = J.sel.some(function (p) { return p.email === em; });
  if (ja) J.sel = J.sel.filter(function (p) { return p.email !== em; });
  else { var p = J.pessoas.filter(function (x) { return x.email === em; })[0]; if (p) J.sel.push({ email: p.email, nome: chmNome(p.nome) }); }
  chmDesenharLista(false);
}
function chmConfirmar() {
  var J = S.chmJan; if (!J) return;
  S.chmSel[J.id] = J.sel.slice();
  S.chmJan = null; fecharCamadas();
  chmRedesenharPara();
  var c = $('txtObs'); if (c && J.sel.length) { try { c.focus({ preventScroll: true }); } catch (e) { c.focus(); } }
}
/** Responde a uma pergunta (um toque ou texto). A caixa some assim que o motor confirma. */
function chmResponder(idObs, texto, bt) {
  var t = S.det; if (!t || !texto) return;
  var id = t.id;
  api('tarefas.observar', { id: id, texto: String(texto).slice(0, 1000), respondendo: idObs }).then(function (r) {
    if (r.ignorado) return;
    if (!r.ok) { avisar(r.mensagem, true); return; }
    delete S.chmRasc[idObs];
    chmTirarPergunta(id, idObs);
    if (S.det && S.det.id === id) {
      (S.det.observacoes || []).forEach(function (o) { if (o.id === idObs && o.pergunta) { o.pergunta.respondida = true; o.pergunta.respondidaPor = 'você'; } });
      if (r.observacao) S.det.observacoes = (S.det.observacoes || []).concat([r.observacao]);
      desenharDetalhe();
    }
    avisar('Resposta enviada');
    recarregar();
  });
}
/** Tira a pergunta da tela na hora (caixa no detalhe e item no sininho). */
function chmTirarPergunta(idTarefa, idObs) {
  if (S.det && S.det.id === idTarefa) S.det.perguntas = (S.det.perguntas || []).filter(function (p) { return p.id !== idObs; });
  if (S.dados && S.dados.andamentos) {
    var n0 = S.dados.andamentos.length;
    S.dados.andamentos = S.dados.andamentos.filter(function (a) { return !(a.chamado && a.tarefa === idTarefa && ((a.pergunta && a.pergunta.id) === idObs || (a.acao && a.acao.obs) === idObs)); });
    if (S.dados.andamentos.length !== n0) desenharSino();
  }
}
/** Sininho "Responder" e link do push: abre a tarefa já na caixa da pergunta. */
function abrirPergunta(idTarefa, idObs) { S.irPergunta = { t: idTarefa, obs: idObs }; abrirTarefa(idTarefa); }
function chmIrPergunta(id) {
  var ir = S.irPergunta; if (!ir || ir.t !== id) return;
  S.irPergunta = null;
  var cx = ir.obs ? document.getElementById('perg-' + ir.obs) : document.querySelector('#detalhe .chm-perg');
  if (cx) {
    try { cx.scrollIntoView({ block: 'center' }); } catch (e) {}
    cx.classList.add('foco'); setTimeout(function () { cx.classList.remove('foco'); }, 1600);
    if (faixa() === 'computador') { var c = cx.querySelector('textarea'); if (c) try { c.focus({ preventScroll: true }); } catch (e) {} }
    return;
  }
  // já respondida (ou não é mais para esta pessoa): mostra a pergunta no follow-up
  chmTirarPergunta(id, ir.obs);
  var o = ir.obs ? document.querySelector('#detalhe [data-obs="' + ir.obs + '"]') : null;
  if (o) try { o.scrollIntoView({ block: 'center' }); } catch (e) {}
  if (ir.obs) avisar('Esta pergunta já foi respondida.');
}

/* ================= Sininho (v1.32) ================= */""")

open(dst, 'w', encoding='utf-8').write(t)
print('ok', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16], len(t.encode('utf-8')))
