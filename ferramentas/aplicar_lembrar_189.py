#!/usr/bin/env python3
# Site 1.89: follow-up que avisa, FASE 3, ETAPA 2 (telas do motor 0.70.0+; no ar 0.71.0).
# (a) "Avisos desta tarefa": chave com sino no topo do follow-up para quem só enxerga (pode.avisos) → tarefas.avisos {id, ligar}
#     pelo gravar() (idCliente); quem é envolvido (avisosMotivo = 'envolvido') vê só "Você recebe os avisos desta tarefa".
# (b) "Pergunta sem resposta" (item semResposta do motor): desenho próprio no sininho (quem perguntou, quem foi chamado, há quanto
#     tempo, "Ver pergunta" abre a tarefa e rola até a pergunta), logo depois das perguntas para a pessoa; não sai ao abrir a tarefa
#     (tocar marca como visto; sai só com a resposta). No follow-up: "Aguardando resposta há N h" e destaque quando atrasada.
# (c) Configurações: a seção com os parâmetros dos andamentos aparece agrupada por parte (chave do parâmetro), com rótulo curto;
#     texto longo vira campo de várias linhas.
# Uso: python3 aplicar_lembrar_189.py <index.html 1.88> <saida>
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
H188 = '827df1e6'  # 8 primeiros do sha256 do 1.88 (commit 5210a43)
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
if not h.startswith(H188):
    print('AVISO: o index.html de entrada não é o 1.88 conhecido (' + h[:8] + '). As trocas conferem cada trecho.')

def um(a, b, n=1):
    global t
    assert t.count(a) == n, (a[:90], t.count(a))
    t = t.replace(a, b)

um("var VERSAO_SITE = '1.88';", "var VERSAO_SITE = '1.89';")

# ---------------- CSS ----------------
A_CSS = '.sn-it.chm .sn-t::before{content:"Para você";'
assert t.count(A_CSS) == 1
i = t.index(A_CSS); j = t.index('\n', i) + 1
t = t[:j] + """/* v1.89: avisos desta tarefa, pergunta sem resposta (fase 3) */
.avs-sw .avs-ic{width:1.35em;height:1.35em;stroke:var(--azul);flex:none}
.avs-sw[aria-checked="true"]{border-color:var(--ouro);background:#FFFCF6}
.avs-sw{min-height:44px}
.avs-linha{display:flex;align-items:center;gap:.5em;margin:0;font-size:.8125em;color:var(--suave)}
.avs-linha svg{width:1.1em;height:1.1em;stroke:currentColor;flex:none}
.obs{scroll-margin:5em}
.obs.foco .obs-caixa{box-shadow:0 0 0 4px var(--ouro-fundo)}
@media (prefers-reduced-motion:no-preference){.obs .obs-caixa{transition:box-shadow .2s ease}}
.obs.perg.atr .obs-caixa{border-color:var(--vinho)}
.obs-chm .resp-ag.atr{color:var(--vinho);background:var(--vinho-fundo);border-radius:.4em;padding:0 .4em;font-weight:600}
.sn-pt.semr{background:#fff;border:2px solid var(--vinho);width:.6em;height:.6em;margin-top:.5em}
.sn-tag{display:inline-block;margin-right:.5em;font-size:.75em;font-weight:600;color:var(--vinho);background:var(--vinho-fundo);border-radius:999px;padding:.05em .6em;vertical-align:.1em}
.sn-it.semr.visto .sn-t{font-weight:500}
.cf-parte{display:flex;flex-direction:column;gap:.1em;margin:1em 0 .4em}
.cf-parte:first-child{margin-top:.2em}
.cf-parte-t{font-size:.875em;font-weight:600;color:var(--azul)}
.cf-parte-d{font-size:.75em;color:var(--suave)}
""" + t[j:]

# ---------------- detalhe: chave no topo do follow-up; pergunta atrasada ----------------
um("""  h += '<div class="bloco" style="gap:.75em"><span class="rotulo">Follow-up</span>';
  h += chmCaixas(t); // v1.86""", """  h += '<div class="bloco" style="gap:.75em"><span class="rotulo">Follow-up</span>';
  h += avsHtml(t, pend); // v1.89: "Avisos desta tarefa"
  h += chmCaixas(t); // v1.86""")
um("""(o.pergunta && !o.excluida ? ' perg' : '') + '" data-obs=""",
   """(o.pergunta && !o.excluida ? ' perg' + (o.pergunta.atrasada && !o.pergunta.respondida ? ' atr' : '') : '') + '" data-obs=""")
um("""(p.respondida ? '<span class="resp-ok">· Respondida por ' + esc(p.respondidaPor) + '</span>' : '<span class="resp-ag">· Aguardando resposta</span>') + '</span>';""",
   """(p.respondida ? '<span class="resp-ok">· Respondida por ' + esc(p.respondidaPor) + '</span>' : chmEspera(p)) + '</span>';
}
/** v1.89: "Aguardando resposta há N h" (pergunta.horas do motor 0.70.0+); destaque quando passou do prazo (pergunta.atrasada). */
function chmEspera(p) {
  if (typeof p.horas !== 'number') return '<span class="resp-ag">· Aguardando resposta</span>';
  return '<span class="resp-ag' + (p.atrasada ? ' atr' : '') + '">' + (p.atrasada ? '' : '· ') + 'Aguardando resposta ' + esc(srHa(p.horas)) + (p.atrasada ? ' · passou do prazo' : '') + '</span>';""")

# a abertura da tarefa rola até a pergunta vinda de "Ver pergunta"
um("""    chmIrPergunta(id); // v1.86
""", """    chmIrPergunta(id); // v1.86
    srIrPergunta(id); // v1.89
""")

# respondida: tira também a "Pergunta sem resposta" dela
um("""return !(a.chamado && a.tarefa === idTarefa && ((a.pergunta && a.pergunta.id) === idObs""",
   """return !((a.chamado || a.semResposta) && a.tarefa === idTarefa && ((a.pergunta && a.pergunta.id) === idObs""")
# abrir a tarefa não tira a "Pergunta sem resposta"
um("""return a.tarefa !== idTarefa || a.chamado; }); // v1.86: a pergunta fica até ser respondida""",
   """return a.tarefa !== idTarefa || a.chamado || a.semResposta; }); // v1.86/v1.89: pergunta e "sem resposta" ficam até a resposta""")

# ---------------- sininho ----------------
um("""    var k = 'n:' + a.id + ':' + (a.em || ''), t = porId[a.tarefa];
    if (oc[k] || (!comLidos && a.lido)) return;
""", """    var k = 'n:' + a.id + ':' + (a.em || ''), t = porId[a.tarefa];
    if (a.semResposta) { // v1.89 (motor 0.70.0): fica listada até a resposta, mesmo depois de vista
      if (oc[k]) return;
      var sq = a.pergunta || {}, sc = (a.chamados && a.chamados.length ? a.chamados : String(a.autor || '').split(/,\\s*/)).filter(Boolean);
      var squem = sc.length > 2 ? sc.slice(0, 2).join(', ') + ' e mais ' + (sc.length - 2) : sc.join(' e ');
      var spv = a.previa || sq.texto || '';
      out.push({ k: k, via: 'an', id: a.id, fonte: a, lido: !!a.lido, pede: true, sr: true, urg: false, tag: 'Sem resposta ' + srHa(a.horas),
        t: t ? t.titulo : 'Tarefa ' + a.tarefa,
        s: (t && t.condo ? nomeCondo(t.condo) + ' · ' : '') + (a.minha ? 'Sua pergunta para ' + (squem || 'a equipe') : (a.perguntou || 'Alguém') + ' perguntou a ' + (squem || 'alguém')) + (spv ? ': “' + spv + '”' : ''), h: '',
        acao: { rotulo: (a.acao && a.acao.rotulo) || 'Ver pergunta', attr: 'data-semresp="' + esc(a.tarefa) + '|' + esc(sq.id || (a.acao && a.acao.obs) || '') + '|' + esc(a.id) + '"' } });
      return;
    }
    if (oc[k] || (!comLidos && a.lido)) return;
""")
um("""  var corpo = '<span class="sn-pt' + (i.urg ? ' urg' : i.and ? ' and' : (i.pede ? ' pede' : '')) + '" aria-hidden="true"></span>' +
    '<div class="sn-cx"><div class="sn-t">' + esc(i.t) + '</div>'""",
   """  var corpo = '<span class="sn-pt' + (i.sr ? ' semr' : i.urg ? ' urg' : i.and ? ' and' : (i.pede ? ' pede' : '')) + '" aria-hidden="true"></span>' +
    '<div class="sn-cx"><div class="sn-t">' + (i.tag ? '<span class="sn-tag">' + esc(i.tag) + '</span>' : '') + esc(i.t) + '</div>'""")
um("""'<div class="sn-it' + (i.chm ? ' chm' : '') + '" role="button\"""",
   """'<div class="sn-it' + (i.chm ? ' chm' : i.sr ? ' semr' + (i.lido ? ' visto' : '') : '') + '" role="button\"""")
um("""return ((y.chm ? 2 : 0) + (y.urg ? 1 : 0)) - ((x.chm ? 2 : 0) + (x.urg ? 1 : 0)); }), info""",
   """return ((y.chm ? 4 : 0) + (y.sr ? 2 : 0) + (y.urg ? 1 : 0)) - ((x.chm ? 4 : 0) + (x.sr ? 2 : 0) + (x.urg ? 1 : 0)); }), info""")
um("""      var brs = e.target.closest('[data-responder]'); // v1.86""",
   """      var bsr = e.target.closest('[data-semresp]'); // v1.89
      if (bsr) { fecharCamadas(); var ps3 = bsr.getAttribute('data-semresp').split('|'); abrirSemResposta(ps3[0], ps3[1], ps3[2]); return; }
      var brs = e.target.closest('[data-responder]'); // v1.86""")

# ---------------- funções novas ----------------
um("""
/* ================= Sininho (v1.32) ================= */""", """
/* ================= v1.89: Avisos desta tarefa + Pergunta sem resposta (follow-up que avisa, fase 3; motor 0.70.0+) =================
   Quem só enxerga a tarefa liga ou desliga os avisos dela (tarefas.avisos, escrita com idCliente); quem participa vê só a linha
   informativa. "Pergunta sem resposta" (andamentos com semResposta) vai para quem perguntou e o síndico depois do prazo:
   desenho próprio, "Ver pergunta" abre a tarefa na pergunta e marca como visto; sai do sininho só com a resposta. */
var AVS_SINO = '<svg class="avs-ic" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>';
function srHa(h) {
  h = Math.max(0, Math.floor(Number(h) || 0));
  return h < 1 ? 'há menos de 1 h' : h < 48 ? 'há ' + h + ' h' : 'há ' + Math.floor(h / 24) + ' dias';
}
function avsHtml(t, pend) {
  if (!t || !pend) return '';
  if (t.avisosMotivo === 'envolvido') return '<p class="avs-linha" id="avsBloco">' + AVS_SINO + '<span>Você recebe os avisos desta tarefa.</span></p>';
  if (!(t.pode && t.pode.avisos)) return '';
  var on = !!t.avisosLigados;
  return '<button type="button" class="vis-sw avs-sw" id="avsBloco" role="switch" aria-checked="' + on + '" data-avs="' + (on ? 'desligar' : 'ligar') + '">' + AVS_SINO +
    '<span class="tx"><b>Avisos desta tarefa</b><small>' + (on ? 'Ligado: os andamentos desta tarefa chegam no seu sininho.' : 'Ligue para receber no sininho os andamentos desta tarefa.') + '</small></span>' +
    '<span class="pf-sw" aria-hidden="true" aria-checked="' + on + '"></span></button>';
}
function avsClique(b) {
  var t = S.det; if (!t) return;
  var id = t.id, ligar = b.getAttribute('data-avs') === 'ligar';
  api('tarefas.avisos', { id: id, ligar: ligar }).then(function (r) {
    if (r.ignorado) return;
    if (!r.ok) { avisar(r.mensagem, true); return; }
    if (S.det && S.det.id === id) {
      S.det.avisosLigados = !!r.avisosLigados; S.det.avisosMotivo = r.avisosLigados ? 'ligou' : '';
      var el = $('avsBloco'); if (el) el.outerHTML = avsHtml(S.det, true);
    }
    if (!r.avisosLigados) andTirar(id); // o motor tira o aviso de andamento desta tarefa
    avisar(r.avisosLigados ? 'Avisos ligados para esta tarefa' : 'Avisos desligados para esta tarefa');
  });
}
/** Sininho "Ver pergunta": marca como vista (o item continua até a resposta) e abre a tarefa na pergunta. */
function abrirSemResposta(idTarefa, idObs, idPsr) {
  var it = ((S.dados && S.dados.andamentos) || []).filter(function (a) { return a.id === idPsr; })[0];
  if (it && !it.lido && idPsr) { it.lido = true; desenharSino(); api('tarefas.lerAlertas', { ids: [idPsr] }); }
  S.irSemResp = { t: idTarefa, obs: idObs };
  abrirTarefa(idTarefa);
}
function srIrPergunta(id) {
  var ir = S.irSemResp; if (!ir || ir.t !== id) return;
  S.irSemResp = null;
  var o = ((S.det && S.det.observacoes) || []).filter(function (x) { return x.id === ir.obs; })[0];
  var el = ir.obs ? document.querySelector('#detalhe [data-obs="' + ir.obs + '"]') : null;
  if (el) {
    try { el.scrollIntoView({ block: 'center' }); } catch (e) {}
    el.classList.add('foco'); setTimeout(function () { el.classList.remove('foco'); }, 1600);
  }
  if (!o || o.excluida || (o.pergunta && o.pergunta.respondida)) {
    srTirar(id, ir.obs);
    avisar(o && !o.excluida ? 'Esta pergunta já foi respondida.' : 'Esta pergunta não está mais no follow-up.');
  }
}
function srTirar(idTarefa, idObs) {
  if (!S.dados || !S.dados.andamentos) return;
  var n0 = S.dados.andamentos.length;
  S.dados.andamentos = S.dados.andamentos.filter(function (a) { return !(a.semResposta && a.tarefa === idTarefa && (a.pergunta && a.pergunta.id) === idObs); });
  if (S.dados.andamentos.length !== n0) desenharSino();
}

/* ================= Sininho (v1.32) ================= */""")

# clique da chave
um("""  var chb = e.target.closest('[data-chm]'); if (chb && !chb.disabled) { e.preventDefault(); chmClique(chb); return; } // v1.86""",
   """  var chb = e.target.closest('[data-chm]'); if (chb && !chb.disabled) { e.preventDefault(); chmClique(chb); return; } // v1.86
  var avb = e.target.closest('[data-avs]'); if (avb && !avb.disabled) { e.preventDefault(); avsClique(avb); return; } // v1.89""")

# ---------------- Configurações: partes e rótulo curto ----------------
um("""    h += '<span class="rotulo">' + esc(s.nome) + '</span><div class="cf-sec">' + s.itens.map(cfHtmlItem).join('') + '</div>';""",
   """    h += '<span class="rotulo">' + esc(s.nome) + '</span>' + cfSecaoHtml(s); // v1.89: agrupada por parte quando der""")
um("""function cfHtmlItem(i) {""", """/* v1.89: seção com parâmetros de várias partes (pela chave) aparece agrupada, com rótulo curto. A busca continua pelo nome inteiro. */
var CF_PARTES = [
  { re: /^VIS_/, nome: 'Quem enxerga a tarefa' },
  { re: /^AND_/, nome: 'Avisos de andamento' },
  { re: /^CHM_/, nome: 'Chamar alguém' },
  { re: /^LMB_EMAIL/, nome: 'E-mail de segurança', dep: 'Vale com “Chamar alguém” ligado.' },
  { re: /^LMB_LEMBRETE/, nome: 'Lembrete de pergunta sem resposta', dep: 'Vale com “Chamar alguém” ligado.' },
  { re: /^LMB_ESCADA/, nome: 'Pergunta sem resposta', dep: 'Vale com “Chamar alguém” ligado.' },
  { re: /^LMB_AVISOS/, nome: 'Avisos desta tarefa', dep: 'Vale com “Avisar os envolvidos no sininho” ligado.' },
  { re: /^LMB_SELO/, nome: 'Selo de agente' }];
var CF_ROT = { LMB_EMAIL_TEXTO: 'Frase do e-mail' };
function cfParte(i) { for (var k = 0; k < CF_PARTES.length; k++) if (CF_PARTES[k].re.test(String(i.chave || ''))) return k; return -1; }
function cfRotCurto(i) {
  if (CF_ROT[i.chave]) return CF_ROT[i.chave];
  var n = String(i.nome).replace(/^Andamentos\\s*-\\s*/i, ''), c = n.indexOf(': ');
  if (c > 0) n = n.slice(c + 2);
  return n.charAt(0).toUpperCase() + n.slice(1);
}
function cfSecaoHtml(s) {
  var ps = s.itens.map(cfParte), partes = [];
  ps.forEach(function (p) { if (partes.indexOf(p) < 0) partes.push(p); });
  if (partes.length < 3 || partes.indexOf(-1) >= 0) return '<div class="cf-sec">' + s.itens.map(function (i) { return cfHtmlItem(i); }).join('') + '</div>';
  partes.sort(function (a, b) { return a - b; });
  return partes.map(function (p) {
    var P = CF_PARTES[p];
    return '<div class="cf-parte"><span class="cf-parte-t">' + esc(P.nome) + '</span>' + (P.dep ? '<small class="cf-parte-d">' + esc(P.dep) + '</small>' : '') + '</div>' +
      '<div class="cf-sec">' + s.itens.filter(function (i, k) { return ps[k] === p; }).map(function (i) { i.rotulo = cfRotCurto(i); return cfHtmlItem(i); }).join('') + '</div>';
  }).join('');
}
function cfHtmlItem(i) {""")
um("""    '<div class="cf-tx"><label for="' + id + '"><b>' + esc(i.nome) + '</b></label>' +""",
   """    '<div class="cf-tx"><label for="' + id + '"><b>' + esc(i.rotulo || i.nome) + '</b></label>' +""")
um("""    default:
      h += '<input class="cf-in" id="' + id + '" ' + c + ' type="' + (i.formato === 'link' ? 'url' : 'text') + '" value="' + esc(v) + '"' + (i.maxTexto ? ' maxlength="' + i.maxTexto + '"' : '') + '>';""",
   """    default:
      if (i.formato === 'texto' && String(v).length > 60) { // v1.89: frase longa (ex.: texto de e-mail) em várias linhas
        h += '<textarea class="cf-in cf-area" id="' + id + '" ' + c + ' rows="3" maxlength="' + (i.maxTexto || 200) + '">' + esc(v) + '</textarea>';
        break;
      }
      h += '<input class="cf-in" id="' + id + '" ' + c + ' type="' + (i.formato === 'link' ? 'url' : 'text') + '" value="' + esc(v) + '"' + (i.maxTexto ? ' maxlength="' + i.maxTexto + '"' : '') + '>';""")

open(dst, 'w', encoding='utf-8').write(t)
print('ok', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16], len(t.encode('utf-8')))
