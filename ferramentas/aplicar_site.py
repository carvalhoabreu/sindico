#!/usr/bin/env python3
"""Aplica o site 1.71 (Pedir inspeção a partir de uma tarefa) sobre o index.html 1.70. Uso: aplicar_site.py <index_1.70.html> <saida.html>
Confere o hash da base e que cada trecho a trocar existe uma única vez; se algo não bater, para sem escrever."""
import sys, hashlib
BASE_HASH16 = '3dbba50597314109'
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
h = hashlib.sha256(open(src, 'rb').read()).hexdigest()[:16]
if h != BASE_HASH16: sys.exit('Base diferente da 1.70 (hash %s). Parar e reaplicar com cuidado.' % h)
def sub(old, new):
    global s
    if s.count(old) != 1: sys.exit('Trecho não encontrado exatamente uma vez: ' + old[:70])
    s = s.replace(old, new)

sub("var VERSAO_SITE = '1.70';", "var VERSAO_SITE = '1.71';")
sub("tarefas.solOpcoes tarefas.solMinhas')", "tarefas.solOpcoes tarefas.solMinhas tarefas.pinOpcoes')")
sub('<div id="faixaSol"></div>', '<div id="faixaSol"></div>\n      <div id="faixaPin"></div>')
sub("  h += htmlSolicitacoes(t); // v1.70 (Ocorrências, etapa 3)\n", "  h += htmlSolicitacoes(t); // v1.70 (Ocorrências, etapa 3)\n  h += htmlInspecaoPedida(t); // v1.71 (pedir inspeção a partir de uma tarefa)\n")
sub("  desenharFaixaSol(); // v1.70\n", "  desenharFaixaSol(); // v1.70\n  desenharFaixaPin(); // v1.71\n")
sub("  var slb = e.target.closest('[data-sol]'); if (slb && !slb.disabled) { e.preventDefault(); solClique(slb); return; } // v1.70 (Ocorrências, etapa 3)\n",
    "  var slb = e.target.closest('[data-sol]'); if (slb && !slb.disabled) { e.preventDefault(); solClique(slb); return; } // v1.70 (Ocorrências, etapa 3)\n"
    "  var pnb = e.target.closest('[data-pin]'); if (pnb && !pnb.disabled) { e.preventDefault(); pinClique(pnb); return; } // v1.71\n")
# concluir inspeção: com parecer quando foi pedida por uma tarefa
sub("""function insConcluir(b) {
  var t = S.det; if (!t) return;
  b.disabled = true;
  api('tarefas.insConcluir', { id: t.id }).then(function (r) {""",
"""function insConcluir(b, parecer) {
  var t = S.det; if (!t) return;
  if (t.exigeParecer && !parecer) { pinAbrirParecer(); return; } // v1.71: inspeção pedida por uma tarefa conclui com parecer
  b.disabled = true;
  api('tarefas.insConcluir', Object.assign({ id: t.id }, parecer || {})).then(function (r) {""")
sub("""    fecharCamadas(); S.ins = null;
    avisar('Inspeção concluída · ' + r.resumo.txt);""", """    fecharCamadas(); S.ins = null;
    avisar('Inspeção concluída · ' + r.resumo.txt + (r.volta ? ' · a tarefa ' + r.volta.idTarefa + ' voltou a andar' : ''));""")

CSS = """
/* ================= v1.71: pedir inspeção a partir de uma tarefa ================= */
#faixaPin:empty{display:none}
.pin-faixa{display:flex;flex-direction:column;gap:.5em}
.pin-item{background:#fff;border:1px solid var(--linha);border-left:3px solid var(--ouro);border-radius:.875em;padding:.75em .9em;display:flex;flex-direction:column;gap:.35em}
.pin-item b{color:var(--azul);font-size:.9375em}
.pin-item small{font-size:.8125em;color:var(--suave)}
.pin-bts{display:flex;gap:.5em;margin-top:.25em}
.pin-bts .bt-sol{flex:1}
.pin-espera{border-left:3px solid var(--ouro)}
.pin-itens{font:400 .9375em/1.45 Inter,system-ui,sans-serif}
.pin-ck{display:flex;align-items:center;gap:.5em;min-height:44px;font-size:.875em;color:var(--azul)}
"""
sub("/* ================= v1.70 (Ocorrências, etapa 3): solicitação à parte externa — tokens do bloco v1.30 ================= */",
    CSS + "/* ================= v1.70 (Ocorrências, etapa 3): solicitação à parte externa — tokens do bloco v1.30 ================= */")

JS = r"""
/* ---------- v1.71: Pedir inspeção a partir de uma tarefa ----------
   A tarefa (Manutenção, Ocorrência…) pede uma inspeção e fica aguardando; volta sozinha com o parecer.
   Quem cria inspeção cria direto; quem só pede manda um pedido que Master/Supervisor aprova (item fixo no topo, 2 toques). */
var PINP = null, PINC = { conf: '', lib: false };
function pinHoje() { var d = new Date(); return new Intl.DateTimeFormat('en-CA', { timeZone: TZ }).format(d); }
function htmlInspecaoPedida(t) {
  var a = t.aguardandoInspecao, p = t.pode || {}, h = '';
  if (a) {
    var ped = a.pedido;
    h += '<div class="bloco sol-bloco" id="blocoPin"><div class="sol-caixa sol-status pin-espera"><span class="rotulo">Status</span>' +
      '<b>Aguardando inspeção · ' + esc(a.id) + '</b>' +
      '<small>' + (ped ? 'Pedido enviado por ' + esc(String(a.quem).split(' ')[0]) + ', aguardando aprovação. ' : 'Pedida por ' + esc(String(a.quem).split(' ')[0]) + '. ') +
      'O prazo está pausado e volta de onde parou' + (a.diasRestantes != null && a.diasRestantes !== '' ? ' (' + a.diasRestantes + (Number(a.diasRestantes) === 1 ? ' dia útil' : ' dias úteis') + ')' : '') + '. A tarefa só conclui depois da inspeção.</small></div>';
    if (p.decidirPedido) h += '<div class="pin-bts"><button class="bt-sol ouro" data-pin="aprovar" data-pin-ped="' + esc(a.id) + '">' + (PINC.conf === a.id ? 'Toque de novo para aprovar' : 'Aprovar') + '</button><button class="bt-sol" data-pin="recusar" data-pin-ped="' + esc(a.id) + '">Recusar</button></div>';
    if (p.liberarInspecao) h += '<button class="bt-sol" data-pin="liberar">' + (PINC.lib ? 'Toque de novo para liberar a tarefa' : 'Liberar mesmo assim (só o síndico)') + '</button>';
    return h + '</div>';
  }
  if (p.pedirInspecao) return '<div class="bloco sol-bloco"><button class="bt-sol ouro" data-pin="abrir">Pedir inspeção</button><p class="dica-campo sol-nota">' +
    (t.modoInspecao === 'pedido' ? 'O pedido vai para o Master ou Supervisor aprovar. ' : '') + 'A tarefa fica aguardando e volta com o parecer quando a inspeção terminar.</p></div>';
  return '';
}
function pinAbrirPedir() {
  var t = S.det; if (!t) return;
  PINP = { id: t.id, op: null, roteiro: '', itens: '', salvar: false, nome: '', data: pinHoje(), empresa: '', motivo: '', erro: '' };
  abrirJanela('Pedir inspeção', nomeCondo(t.condo) + ' · ' + t.id, '<div class="jan-corpo sol-ped" id="pinPed"><p class="vazio">Carregando…</p></div>', 'centro', function (raiz) {
    raiz.addEventListener('input', function (e) {
      if (!PINP) return;
      var i = e.target.id;
      if (i === 'pinMotivo') { PINP.motivo = e.target.value; ajustarAltura(e.target); }
      else if (i === 'pinItens') { PINP.itens = e.target.value; ajustarAltura(e.target); }
      else if (i === 'pinNome') PINP.nome = e.target.value;
      else if (i === 'pinData') PINP.data = e.target.value;
    });
    raiz.addEventListener('change', function (e) { if (PINP && e.target.id === 'pinSalvar') { PINP.salvar = e.target.checked; pinDesenharPedir(); } });
  });
  api('tarefas.pinOpcoes', { id: t.id }).then(function (r) {
    if (!PINP || PINP.id !== t.id) return;
    if (!r.ok) { PINP.erro = r.mensagem; pinDesenharPedir(); return; }
    PINP.op = r; PINP.data = r.hoje || PINP.data;
    if (r.destinos && r.destinos.length === 1) PINP.empresa = r.destinos[0].empresa;
    pinDesenharPedir();
  }).catch(function () { if (PINP) { PINP.erro = 'Sem conexão. Tente de novo.'; pinDesenharPedir(); } });
}
function pinDesenharPedir() {
  var el = $('pinPed'); if (!el || !PINP) return;
  if (PINP.erro && !PINP.op) { el.innerHTML = '<p class="vazio">' + esc(PINP.erro) + '</p>'; return; }
  var r = PINP.op, direto = r.modo === 'direto', avulsa = PINP.roteiro === '*';
  var chip = function (rot, ch, on, extra) { return '<button type="button" class="chip-op sol-chip" data-pin="' + ch + '" aria-pressed="' + (!!on) + '">' + esc(rot) + (extra ? '<small>' + esc(extra) + '</small>' : '') + '</button>'; };
  var h = '<label class="rotulo" for="pinMotivo">O que precisa ser verificado</label><div class="desc-wrap"><textarea class="campo" id="pinMotivo" rows="3" maxlength="1000" placeholder="Ex.: infiltração no quarto parece vir da parede da fachada; verificar fissuras">' + esc(PINP.motivo) + '</textarea>' +
    (temMicro() ? '<button type="button" class="mic mic-desc" id="pinMic" aria-label="Ditar o motivo">' + IC.mic + '</button>' : '') + '</div>';
  h += '<span class="rotulo">Roteiro</span><div class="chips-linha sol-chips">' + r.roteiros.map(function (x) { return chip(x.nome, 'rot:' + x.codigo, PINP.roteiro === x.codigo, x.nItens + ' itens'); }).join('') + chip('Avulsa', 'rot:*', avulsa, 'itens na hora') + '</div>';
  if (avulsa) {
    h += '<label class="rotulo" for="pinItens">Itens a inspecionar</label><textarea class="campo" id="pinItens" rows="4" placeholder="Um item por linha. Termine com (foto) se exigir foto.">' + esc(PINP.itens) + '</textarea>' +
      '<p class="dica-campo sol-nota">Até ' + (r.maxItens || 60) + ' itens. Ex.: Fissuras na fachada (foto)</p>';
    if (direto) h += '<label class="pin-ck"><input type="checkbox" id="pinSalvar"' + (PINP.salvar ? ' checked' : '') + '><span>Salvar como roteiro para usar de novo</span></label>' +
      (PINP.salvar ? '<input class="campo" id="pinNome" maxlength="60" placeholder="Nome do roteiro" value="' + esc(PINP.nome) + '" aria-label="Nome do roteiro">' : '');
  }
  h += '<label class="rotulo" for="pinData">' + (direto ? 'Data da inspeção' : 'Data sugerida') + '</label><input class="campo" type="date" id="pinData" min="' + esc(r.hoje) + '" value="' + esc(PINP.data) + '">';
  if (direto) {
    h += '<span class="rotulo">Quem executa</span><div class="chips-linha sol-chips">' + (r.destinos.length ? r.destinos.map(function (d) { return chip(nomeEmpresaCurto(d.empresa), 'emp:' + d.empresa, PINP.empresa === d.empresa); }).join('') : '<p class="dica-campo sol-nota">Nenhuma empresa executa Inspeção neste condomínio.</p>') + '</div>';
  } else h += '<p class="dica-campo sol-nota">Este pedido vai para o Master ou Supervisor aprovar. Enquanto isso o prazo da tarefa fica pausado.</p>';
  h += '<span class="erro-txt" id="pinErro" role="alert"' + (PINP.erro ? '' : ' hidden') + '>' + esc(PINP.erro) + '</span>' +
    '<div class="sol-bts"><button class="bt-sol ouro" data-pin="enviar"><span>' + (direto ? 'Pedir inspeção' : 'Enviar pedido') + '</span></button><button class="bt-sol" data-acao="fecharJan">Cancelar</button></div>';
  el.innerHTML = h;
  ajustarAltura($('pinMotivo')); if ($('pinItens')) ajustarAltura($('pinItens'));
  if ($('pinMic')) ligarMicrofone($('pinMic'), $('pinMotivo'), { max: 1000, rot: 'Ditar o motivo' });
}
function pinItensDoTexto(txt) {
  return String(txt || '').split('\n').map(function (l) { return l.trim(); }).filter(Boolean).map(function (l) {
    var foto = /\(foto\)\s*$/i.test(l);
    return { item: l.replace(/\(foto\)\s*$/i, '').trim(), exigeFoto: foto };
  });
}
function pinEnviar(b) {
  if (!PINP || !PINP.op) return;
  var erro = function (m) { PINP.erro = m; var e = $('pinErro'); if (e) { e.textContent = m; e.hidden = false; } };
  var r = PINP.op, direto = r.modo === 'direto', avulsa = PINP.roteiro === '*';
  if (String(PINP.motivo).trim().length < 5) return erro('Escreva o que precisa ser verificado.');
  if (!PINP.roteiro) return erro('Escolha um roteiro ou "Avulsa".');
  var d = { id: PINP.id, motivo: PINP.motivo.trim(), data: PINP.data, idCliente: 'pin-' + PINP.id + '-' + Date.now().toString(36) };
  if (avulsa) {
    d.itens = pinItensDoTexto(PINP.itens);
    if (!d.itens.length) return erro('Escreva pelo menos um item para inspecionar.');
    if (direto && PINP.salvar) { d.salvarRoteiro = true; d.nomeRoteiro = PINP.nome; if (String(PINP.nome).trim().length < 3) return erro('Dê um nome ao roteiro.'); }
  } else d.roteiro = PINP.roteiro;
  if (!PINP.data) return erro('Escolha a data.');
  if (direto) { if (!PINP.empresa) return erro('Escolha quem executa.'); d.empresa = PINP.empresa; }
  umaVez('pinPedir:' + PINP.id, b, 'Enviando…', function () { return api('tarefas.pinPedir', d); }).then(function (x) {
    if (!x || x.ignorado) return;
    if (!x.ok) { erro(x.mensagem || 'Não foi possível pedir.'); return; }
    var id = PINP.id; PINP = null; fecharCamadas();
    avisar(direto ? 'Inspeção pedida · a tarefa aguarda' : 'Pedido enviado para aprovação');
    abrirTarefa(id, true); recarregar();
  });
}
function pinAbrirParecer() {
  var t = S.det; if (!t) return;
  var pc = { causa: '', rec: '' };
  abrirJanela('Parecer da inspeção', 'A tarefa ' + (t.pedidaPor || '') + ' volta a andar com este parecer', '<div class="jan-corpo sol-ped" id="pinPar">' +
    '<label class="rotulo" for="pinCausa">Causa provável</label><textarea class="campo" id="pinCausa" rows="3" maxlength="600" placeholder="Ex.: fissura na fachada com entrada de água"></textarea>' +
    '<label class="rotulo" for="pinRec">Recomendação</label><textarea class="campo" id="pinRec" rows="3" maxlength="600" placeholder="Ex.: tratar a fissura e reaplicar impermeabilizante"></textarea>' +
    '<span class="erro-txt" id="pinParErro" role="alert" hidden></span>' +
    '<div class="sol-bts"><button class="bt-sol ouro" data-pin="concluirPar"><span>Concluir inspeção</span></button><button class="bt-sol" data-acao="fecharJan">Voltar</button></div></div>', 'centro', function (raiz) {
    raiz.addEventListener('input', function (e) { if (e.target.id === 'pinCausa') pc.causa = e.target.value; if (e.target.id === 'pinRec') pc.rec = e.target.value; if (e.target.tagName === 'TEXTAREA') ajustarAltura(e.target); });
  });
  PINC.parecer = pc;
}
function pinConcluirParecer(b) {
  var pc = PINC.parecer || {}, e = $('pinParErro');
  var erro = function (m) { if (e) { e.textContent = m; e.hidden = false; } };
  if (String(pc.causa || '').trim().length < 10) return erro('Escreva a causa provável (mínimo de 10 letras).');
  if (String(pc.rec || '').trim().length < 10) return erro('Escreva a recomendação (mínimo de 10 letras).');
  insConcluir(b, { causa: pc.causa.trim(), recomendacao: pc.rec.trim() });
}
function pinAbrirRecusa(ped) {
  var motivo = '';
  abrirJanela('Recusar pedido', 'A tarefa volta a andar e o motivo fica no acompanhamento', '<div class="jan-corpo sol-ped"><label class="rotulo" for="pinRecMot">Por que recusou?</label><textarea class="campo" id="pinRecMot" rows="3" maxlength="500" placeholder="Ex.: resolve com a própria manutenção"></textarea>' +
    '<span class="erro-txt" id="pinRecErro" role="alert" hidden></span><div class="sol-bts"><button class="bt-sol ouro" data-pin="recusarEnviar" data-pin-ped="' + esc(ped) + '"><span>Recusar pedido</span></button><button class="bt-sol" data-acao="fecharJan">Voltar</button></div></div>', 'centro', function (raiz) {
    raiz.addEventListener('input', function (e) { if (e.target.id === 'pinRecMot') { PINC.motivo = e.target.value; ajustarAltura(e.target); } });
  });
  PINC.motivo = motivo;
}
function pinDecidir(ped, aprovar, b, motivo) {
  var d = { pedido: ped, aprovar: aprovar }; if (!aprovar) d.motivo = motivo;
  return umaVez('pinDecidir:' + ped, b, aprovar ? 'Aprovando…' : 'Recusando…', function () { return api('tarefas.pinDecidir', d); }).then(function (r) {
    if (!r || r.ignorado) return;
    if (!r.ok) { avisar(r.mensagem || 'Não foi possível decidir.', true); return; }
    PINC.conf = '';
    if (S.portal && S.portal.pedidosInspecao) {
      var it = S.portal.pedidosInspecao.itens.filter(function (x) { return x.id !== ped; });
      S.portal.pedidosInspecao = it.length ? { aguardando: it.length, itens: it } : null;
    }
    fecharCamadas(); desenharFaixaPin();
    avisar(r.jaDecidido ? 'Este pedido já tinha sido decidido' : aprovar ? 'Pedido aprovado · inspeção ' + (r.idInspecao || '') : 'Pedido recusado');
    if (S.det) abrirTarefa(S.det.id, true);
    recarregar();
  });
}
function pinClique(b) {
  var a = b.getAttribute('data-pin'), ped = b.getAttribute('data-pin-ped');
  if (a === 'abrir') return pinAbrirPedir();
  if (a.indexOf('rot:') === 0 && PINP) { PINP.roteiro = a.slice(4); PINP.erro = ''; return pinDesenharPedir(); }
  if (a.indexOf('emp:') === 0 && PINP) { PINP.empresa = a.slice(4); PINP.erro = ''; return pinDesenharPedir(); }
  if (a === 'enviar') return pinEnviar(b);
  if (a === 'concluirPar') return pinConcluirParecer(b);
  if (a === 'aprovar') {
    if (PINC.conf !== ped) { PINC.conf = ped; if (S.det) desenharDetalhe(); desenharFaixaPin(); return; }
    return pinDecidir(ped, true, b);
  }
  if (a === 'recusar') return pinAbrirRecusa(ped);
  if (a === 'recusarEnviar') {
    var m = String(PINC.motivo || '').trim(), e = $('pinRecErro');
    if (m.length < 3) { if (e) { e.textContent = 'Diga em poucas palavras por que recusou.'; e.hidden = false; } return; }
    return pinDecidir(ped, false, b, m);
  }
  if (a === 'liberar') {
    if (!PINC.lib) { PINC.lib = true; if (S.det) desenharDetalhe(); return; }
    PINC.lib = false;
    return acaoDetalhe('pinLiberar', { motivo: 'Liberada pelo síndico sem esperar a inspeção' }, function () { avisar('Tarefa liberada'); }, b, 'Liberando…');
  }
}
/* Item fixo no topo (junto do sininho): pedidos de inspeção aguardando aprovação */
function desenharFaixaPin() {
  var el = $('faixaPin'); if (!el) return;
  var p = S.portal && S.portal.pedidosInspecao;
  if (!p || !p.aguardando) { el.innerHTML = ''; return; }
  el.innerHTML = '<div class="pin-faixa" role="region" aria-label="Pedidos de inspeção aguardando aprovação">' + p.itens.map(function (x) {
    return '<div class="pin-item"><b>Pedido de inspeção · ' + esc(x.condo) + '</b><small>' + esc(x.titulo || x.idTarefa) + ' · de ' + esc(String(x.por).split(' ')[0]) + (x.empresa ? ' (' + esc(nomeEmpresaCurto(x.empresa)) + ')' : '') + '</small>' +
      '<small>' + esc(x.motivo) + '</small><div class="pin-bts"><button class="bt-sol ouro" data-pin="aprovar" data-pin-ped="' + esc(x.id) + '">' + (PINC.conf === x.id ? 'Toque de novo para aprovar' : 'Aprovar') + '</button>' +
      '<button class="bt-sol" data-pin="recusar" data-pin-ped="' + esc(x.id) + '">Recusar</button></div></div>';
  }).join('') + (p.aguardando > p.itens.length ? '<small class="sol-meta">e mais ' + (p.aguardando - p.itens.length) + ' pedido(s) nas tarefas</small>' : '') + '</div>';
}
"""
sub("/* ---------- Aquisições = fluxo Compra pontual (v1.18) ---------- */", JS + "\n/* ---------- Aquisições = fluxo Compra pontual (v1.18) ---------- */")
open(out, 'w', encoding='utf-8').write(s)
print('ok', len(s))
