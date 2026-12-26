/* ================= v1.119: módulo Contatos (C3) — moradores e unidades do Google Contatos =================
   Só o master (motor 0.95.3). Telefone e e-mail só chegam do motor para o master. Escreve na base do app, nunca no Google.
   Abas: Unidades (busca e ficha) · Completar vínculo · Atualização (Atualizar agora e leitura diária). */
var CNT = null;
var CNT_VINC = [['MORA', 'Mora'], ['DONO', 'Dono'], ['MORA+DONO', 'Mora e é dono'], ['INQUILINO', 'Inquilino']];
var ICO_CONT = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>';
/* O motor deixa 'contatos' fora da lista de módulos (semMenu); só o master o vê, e o motor também recusa quem não é master. */
function temContatos() { return !!(S.portal && S.portal.usuario && S.portal.usuario.master); }
function cntRotuloVinc(v) { var r = { 'MORA': 'Mora', 'DONO': 'Dono', 'MORA+DONO': 'Mora e é dono', 'INQUILINO': 'Inquilino', 'EX-MORA': 'Ex-morador', 'EX-DONO': 'Ex-dono' }[v]; return r || v || ''; }
function cntTorreDoId(id) { var m = /^[A-Z]+-T([A-Z0-9]{1,2})-/.exec(String(id || '')); return m ? m[1] : ''; }
function cntNome(cod) { return (typeof nomeCondo === 'function' && nomeCondo(cod)) || cod; }
function cntMontar() {
  var a = CNT;
  CNT = { aba: a ? a.aba : 'unidades', q: a ? a.q : '', cond: a ? a.cond : '', res: a ? a.res : null, ficha: a ? a.ficha : null, resumo: a ? a.resumo : null, estado: a ? a.estado : null,
    nid: a ? a.nid : null, cf: a ? a.cf : '', sel: {}, selOn: false, mais: 60, msg: '', erro: '', conf: false };
  moduloTela('Contatos', 'Moradores e unidades, lidos do Google Contatos', '<div class="cnt" id="cnt"><p class="vazio">Carregando…</p></div>', function (raiz) {
    raiz.addEventListener('click', cntClique);
    raiz.addEventListener('submit', function (e) { e.preventDefault(); cntBuscar(); });
    cntCarregar();
  });
}
function cntCarregar() {
  return Promise.all([api('contatos.resumo'), api('contatos.estado')]).then(function (r) {
    if (!$('cnt')) return;
    if (!r[0].ok || !r[1].ok) { $('cnt').innerHTML = '<p class="vazio">' + esc((!r[0].ok ? r[0] : r[1]).mensagem || 'Não foi possível abrir os Contatos.') + '</p>'; return; }
    CNT.resumo = r[0]; CNT.estado = r[1]; cntDesenhar();
  });
}
function cntCarregarNid() {
  return api('contatos.naoIdentificados').then(function (r) { if (!$('cnt')) return; if (r.ok) CNT.nid = r.itens || []; else CNT.erro = r.mensagem || ''; cntDesenhar(); });
}
function cntDesenhar() {
  if (!$('cnt')) return;
  var e = CNT.estado || {}, nC = e.podemCompletar || 0;
  var abas = [['unidades', 'Unidades'], ['completar', 'Completar vínculo' + (nC ? ' · ' + nC : '')], ['atualizar', 'Atualização']];
  var h = '<div class="cnt-abas" role="tablist">' + abas.map(function (a) {
    return '<button type="button" role="tab" class="cnt-aba" data-cnt-aba="' + a[0] + '" aria-selected="' + (CNT.aba === a[0]) + '">' + esc(a[1]) + '</button>';
  }).join('') + '</div>';
  h += CNT.aba === 'unidades' ? cntHtmlUnidades() : CNT.aba === 'completar' ? cntHtmlCompletar() : cntHtmlAtualizar();
  var foco = document.activeElement && document.activeElement.id, ini = null;
  try { if (foco === 'cntQ') ini = document.activeElement.selectionStart; } catch (x) {}
  $('cnt').innerHTML = h;
  if (foco === 'cntQ' && $('cntQ')) { $('cntQ').focus(); try { $('cntQ').setSelectionRange(ini, ini); } catch (x2) {} }
}
/* ---------- Unidades ---------- */
function cntHtmlUnidades() {
  if (CNT.ficha) return cntHtmlFicha();
  var cs = (CNT.resumo && CNT.resumo.condominios) || [];
  var h = '<form class="cnt-busca" role="search"><label class="cnt-rot" for="cntQ">Buscar morador ou unidade</label>' +
    '<input id="cntQ" type="search" autocomplete="off" placeholder="Nome, unidade ou código (ex.: CSBL-AP72)" value="' + esc(CNT.q) + '">' +
    '<label class="cnt-rot" for="cntCond">Condomínio</label><select id="cntCond"><option value="">Todos</option>' +
    cs.map(function (c) { return '<option value="' + esc(c.codigo) + '"' + (CNT.cond === c.codigo ? ' selected' : '') + '>' + esc(cntNome(c.codigo)) + '</option>'; }).join('') + '</select>' +
    '<button class="bt" type="submit">Buscar</button></form>';
  if (CNT.erro) h += '<p class="cnt-erro" role="alert">' + esc(CNT.erro) + '</p>';
  if (CNT.res) {
    h += '<div class="cnt-lista" aria-live="polite">';
    if (!CNT.res.contatos.length) h += '<p class="vazio">Nenhum morador encontrado.</p>';
    CNT.res.contatos.forEach(function (c) {
      h += '<button type="button" class="cnt-card" data-cnt-ficha="' + esc(c.idUnidade) + '"><b>' + esc(c.nome) + '</b>' +
        '<span class="cnt-sub">' + esc(cntNome(c.codigo)) + ' · ' + esc(c.unidade) + (cntTorreDoId(c.idUnidade) ? ' · Torre ' + esc(cntTorreDoId(c.idUnidade)) : '') + '</span>' +
        '<span class="cnt-chip">' + esc(c.vinculoRotulo || cntRotuloVinc(c.vinculo)) + '</span></button>';
    });
    if (CNT.res.cortado) h += '<p class="cnt-nota">Mostrando os primeiros ' + CNT.res.contatos.length + ' de ' + CNT.res.total + '. Refine a busca.</p>';
    h += '</div>';
  } else {
    h += '<div class="cnt-lista"><p class="cnt-rot">Por condomínio</p>' + cs.map(function (c) {
      return '<button type="button" class="cnt-card" data-cnt-cond="' + esc(c.codigo) + '"><b>' + esc(cntNome(c.codigo)) + '</b>' +
        '<span class="cnt-sub">' + c.ativos + ' moradores ativos' + (c.soCelular ? ' · ' + c.soCelular + ' só com celular' : '') + '</span></button>';
    }).join('') + (cs.length ? '' : '<p class="vazio">A base ainda está vazia. Use a aba Atualização para ler o Google Contatos.</p>') + '</div>';
  }
  return h;
}
function cntBuscar() {
  var q = ($('cntQ') || {}).value || '', cond = ($('cntCond') || {}).value || '';
  CNT.q = q.trim(); CNT.cond = cond; CNT.erro = ''; CNT.ficha = null;
  if (!CNT.q && !CNT.cond) { CNT.res = null; cntDesenhar(); return Promise.resolve(); }
  return api('contatos.buscar', { q: CNT.q, codigo: CNT.cond }).then(function (r) {
    if (!$('cnt')) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível buscar.'; CNT.res = null; } else CNT.res = r;
    cntDesenhar();
  });
}
function cntHtmlFicha() {
  var f = CNT.ficha;
  if (f === 'carregando') return '<p class="vazio">Abrindo a ficha…</p>';
  var u = f.unidade, t = cntTorreDoId(u.id);
  var h = '<button type="button" class="bt-pil cnt-voltar" data-cnt="voltar">← Voltar à busca</button>' +
    '<div class="cnt-fic"><h2>' + esc(cntNome(u.codigo)) + ' · ' + esc(u.unidade) + '</h2><p class="cnt-sub">' + esc(u.id) + (t ? ' · Torre ' + esc(t) : '') + '</p>' +
    (u.observacao ? '<p class="cnt-nota">' + esc(u.observacao) + '</p>' : '') + '</div>';
  h += '<div class="cnt-lista">' + f.vinculos.map(function (v) {
    var tels = String(v.telefones || '').split(',').map(function (x) { return x.trim(); }).filter(String), ems = String(v.emails || '').split(',').map(function (x) { return x.trim(); }).filter(String);
    return '<div class="cnt-card cnt-v' + (v.vinculoAtivo ? '' : ' enc') + '"><b>' + esc(v.nome) + '</b>' +
      '<span class="cnt-chip' + (v.vinculoAtivo ? '' : ' enc') + '">' + esc(v.vinculoRotulo || cntRotuloVinc(v.vinculo)) + (v.vinculoAtivo ? '' : ' · encerrado') + '</span>' +
      (v.contatoAtivo ? '' : '<span class="cnt-sub">Não está mais no Google Contatos</span>') +
      tels.map(function (x) { return '<a class="cnt-lig" href="tel:' + esc(x.replace(/[^\d+]/g, '')) + '">' + esc(x) + '</a>'; }).join('') +
      ems.map(function (x) { return '<a class="cnt-lig" href="mailto:' + esc(x) + '">' + esc(x) + '</a>'; }).join('') +
      (!tels.length && !ems.length ? '<span class="cnt-sub">Sem telefone nem e-mail no Google</span>' : '') + '</div>';
  }).join('') + '</div>';
  if (f.historico && f.historico.length) {
    h += '<div class="cnt-hist"><p class="cnt-rot">Histórico</p>' + f.historico.map(function (x) {
      return '<p class="cnt-h"><span>' + esc(String(x.quando).slice(0, 16)) + '</span> ' + esc(x.campo) + (x.de || x.para ? ': ' + esc(x.de || '—') + ' → ' + esc(x.para || '—') : '') + '</p>';
    }).join('') + '</div>';
  }
  return h;
}
function cntAbrirFicha(id) {
  CNT.ficha = 'carregando'; cntDesenhar();
  return api('contatos.ficha', { idUnidade: id }).then(function (r) {
    if (!$('cnt')) return;
    if (!r.ok) { CNT.ficha = null; CNT.erro = r.mensagem || 'Não foi possível abrir a ficha.'; } else CNT.ficha = r;
    cntDesenhar(); window.scrollTo(0, 0);
  });
}
/* ---------- Completar vínculo ---------- */
function cntHtmlCompletar() {
  if (!CNT.nid) { if (!CNT.carregandoNid) { CNT.carregandoNid = true; cntCarregarNid().then(function () { CNT.carregandoNid = false; }); } return '<p class="vazio">Carregando…</p>'; }
  var todos = CNT.nid, comp = todos.filter(function (x) { return x.podeCompletar; }), outros = todos.filter(function (x) { return !x.podeCompletar; });
  var cont = {}; comp.forEach(function (x) { cont[x.codigo] = (cont[x.codigo] || 0) + 1; });
  var lista = comp.filter(function (x) { return !CNT.cf || x.codigo === CNT.cf; });
  var nSel = Object.keys(CNT.sel).length;
  var h = '<p class="cnt-nota">Contatos com o nome certo, mas sem o vínculo (Mora, Dono…). A sua escolha fica só no app e vale na próxima leitura. O Google não muda.</p>';
  if (CNT.erro) h += '<p class="cnt-erro" role="alert">' + esc(CNT.erro) + '</p>';
  if (!comp.length) h += '<p class="vazio">Nenhum contato esperando vínculo.</p>';
  else {
    h += '<div class="cnt-chips"><button type="button" class="cnt-fil" data-cnt-cf="" aria-pressed="' + (!CNT.cf) + '">Todos · ' + comp.length + '</button>' +
      Object.keys(cont).sort().map(function (c) { return '<button type="button" class="cnt-fil" data-cnt-cf="' + esc(c) + '" aria-pressed="' + (CNT.cf === c) + '">' + esc(cntNome(c)) + ' · ' + cont[c] + '</button>'; }).join('') + '</div>';
    h += '<div class="cnt-bts"><button type="button" class="bt-pil" data-cnt="selOn" aria-pressed="' + CNT.selOn + '">' + (CNT.selOn ? 'Sair da seleção' : 'Escolher vários') + '</button>' +
      (CNT.selOn ? '<button type="button" class="bt-pil" data-cnt="selTodos">Marcar os ' + Math.min(lista.length, CNT.mais) + ' da tela</button>' : '') + '</div>';
    if (CNT.selOn && nSel) h += '<div class="cnt-lote" role="group" aria-label="Aplicar a ' + nSel + ' contatos"><b>' + nSel + ' marcado' + (nSel > 1 ? 's' : '') + ': aplicar</b>' +
      CNT_VINC.map(function (v) { return '<button type="button" class="bt-pil" data-cnt-lote="' + esc(v[0]) + '">' + esc(v[1]) + '</button>'; }).join('') + '</div>';
    h += '<div class="cnt-lista">' + lista.slice(0, CNT.mais).map(function (x) {
      var esc2 = x.vinculoEscolhido;
      return '<div class="cnt-card" data-cnt-gid="' + esc(x.idGoogle) + '">' +
        (CNT.selOn ? '<label class="cnt-marca"><input type="checkbox" data-cnt-sel="' + esc(x.idGoogle) + '"' + (CNT.sel[x.idGoogle] ? ' checked' : '') + '><b>' + esc(x.nomeNoGoogle) + '</b></label>' : '<b>' + esc(x.nomeNoGoogle) + '</b>') +
        '<span class="cnt-sub">' + esc(x.condominio || cntNome(x.codigo)) + ' · Unidade ' + esc(x.unidade) + (x.torre ? ' · Torre ' + esc(x.torre) : '') + '</span>' +
        (esc2 ? '<span class="cnt-chip ok">Escolhido: ' + esc(cntRotuloVinc(esc2)) + ' · entra na próxima leitura</span>' : '') +
        (CNT.selOn ? '' : '<div class="cnt-vinc" role="group" aria-label="Vínculo de ' + esc(x.nomeNoGoogle) + '">' + CNT_VINC.map(function (v) {
          return '<button type="button" class="bt-pil' + (esc2 === v[0] ? ' on' : '') + '" data-cnt-vinc="' + esc(v[0]) + '" data-gid="' + esc(x.idGoogle) + '">' + esc(v[1]) + '</button>';
        }).join('') + '</div>') + '</div>';
    }).join('') + '</div>';
    if (lista.length > CNT.mais) h += '<button type="button" class="bt-pil cnt-mais" data-cnt="mais">Mostrar mais (' + (lista.length - CNT.mais) + ')</button>';
  }
  if (outros.length) {
    h += '<details class="cnt-outros"><summary>Precisam de ajuste no nome, no Google · ' + outros.length + '</summary><div class="cnt-lista">' +
      outros.slice(0, 80).map(function (x) {
        return '<div class="cnt-card"><b>' + esc(x.nomeNoGoogle) + '</b><span class="cnt-sub">' + esc(x.motivo) + '</span>' + (x.sugestao ? '<span class="cnt-sub">Sugestão: ' + esc(x.sugestao) + '</span>' : '') +
          '<button type="button" class="bt-pil" data-cnt-ign="' + esc(x.idGoogle) + '">Ignorar</button></div>';
      }).join('') + (outros.length > 80 ? '<p class="cnt-nota">Mostrando 80 de ' + outros.length + '.</p>' : '') + '</div></details>';
  }
  return h;
}
function cntAplicar(ids, vinculo, el) {
  var itens = ids.map(function (g) { return { idGoogle: g, vinculo: vinculo }; });
  CNT.erro = '';
  return umaVez('ctv' + ids.join(',').slice(0, 60), el, 'Salvando…', function () { return api('contatos.completarVinculo', { itens: itens }); }).then(function (r) {
    if (!r || r.ignorado) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível salvar.'; cntDesenhar(); return; }
    var set = {}; ids.forEach(function (g) { set[g] = 1; });
    (CNT.nid || []).forEach(function (x) { if (set[x.idGoogle]) x.vinculoEscolhido = vinculo; });
    if (CNT.estado) CNT.estado.aguardandoLeitura = (CNT.nid || []).filter(function (x) { return x.podeCompletar && x.vinculoEscolhido; }).length;
    CNT.sel = {}; cntDesenhar();
    avisar(ids.length === 1 ? 'Vínculo guardado. Entra na base na próxima leitura.' : ids.length + ' vínculos guardados. Entram na base na próxima leitura.');
  });
}
/* ---------- Atualização ---------- */
function cntHtmlAtualizar() {
  var e = CNT.estado || {}, u = e.ultimaLeitura, lig = !!e.leituraDiariaLigada;
  var h = '<div class="cnt-card cnt-atu"><div class="cnt-linha"><b>Atualizar a base agora</b><span class="cnt-sub">Só você</span></div>' +
    '<p>Lê o Google Contatos e atualiza a base do app. O Google não é alterado. Pode levar cerca de um minuto.</p>' +
    '<div class="cnt-fato"><span>Última leitura</span><b>' + (u ? esc(cntQuando(u.quando)) + (u.modo ? ' · ' + esc(u.modo) : '') : 'ainda não houve') + '</b></div>' +
    (u && u.observacao ? '<p class="cnt-nota">' + esc(u.observacao) + '</p>' : '') +
    '<button type="button" class="bt" id="cntAtualiza" data-cnt="atualizar">Atualizar agora</button>' +
    (CNT.msg ? '<p class="cnt-ok" role="status">' + esc(CNT.msg) + '</p>' : '') + (CNT.erro ? '<p class="cnt-erro" role="alert">' + esc(CNT.erro) + '</p>' : '') + '</div>';
  h += '<div class="cnt-card cnt-atu"><div class="cnt-linha"><span id="cntLbl"><b>Leitura diária automática</b><span class="cnt-sub" style="display:block">' +
    (lig ? 'Ligada · todo dia depois das ' + String(e.horaLeitura == null ? 6 : e.horaLeitura).padStart(2, '0') + ':00' : 'Desligada') + '</span></span>' +
    '<button type="button" role="switch" class="cnt-sw" aria-checked="' + lig + '" aria-labelledby="cntLbl" data-cnt="alternar"><span class="cnt-sw-t"><span class="cnt-sw-b"></span></span></button></div>' +
    (CNT.conf ? '<div class="cnt-conf" role="alertdialog" aria-label="Ligar a leitura diária"><p>Ligar a leitura diária? Todo dia o app lê o Google Contatos (só leitura) e atualiza a base.</p>' +
      '<div class="cnt-bts"><button type="button" class="bt" data-cnt="ligar">Ligar</button><button type="button" class="bt-pil" data-cnt="cancelar">Cancelar</button></div></div>' : '') +
    '<p class="cnt-nota">Ao ligar, o app pede a sua confirmação. Desligar vale na hora.</p></div>';
  h += '<div class="cnt-card cnt-atu"><div class="cnt-fato"><span>Aguardando vínculo</span><b>' + (e.podemCompletar || 0) + '</b></div>' +
    '<div class="cnt-fato"><span>Escolhidos, entram na próxima leitura</span><b>' + (e.aguardandoLeitura || 0) + '</b></div>' +
    '<div class="cnt-fato"><span>Na fila para conferir</span><b>' + (e.naoIdentificados || 0) + '</b></div></div>';
  return h;
}
function cntQuando(s) { var m = /^(\d{4})-(\d{2})-(\d{2})[ T](\d{2}:\d{2})/.exec(String(s || '')); return m ? m[3] + '/' + m[2] + '/' + m[1] + ' ' + m[4] : String(s || ''); }
function cntSalvarLigada(valor, el) {
  return umaVez('ctlig', el, '', function () { return api('portal.salvarConfiguracoes', { mudancas: [{ chave: 'CTN_LIGADA', valor: valor }] }); }).then(function (r) {
    if (!r || r.ignorado) return;
    CNT.conf = false;
    if (!r.ok) CNT.erro = r.mensagem || 'Não foi possível mudar.'; else { CNT.erro = ''; CNT.estado.leituraDiariaLigada = valor === 'Sim'; }
    cntDesenhar();
  });
}
function cntAtualizarAgora(el) {
  CNT.msg = ''; CNT.erro = '';
  return umaVez('cntAtual', el, 'Atualizando…', function () { return api('contatos.atualizarAgora'); }).then(function (r) {
    if (!r || r.ignorado) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível atualizar.'; cntDesenhar(); return; }
    CNT.msg = 'Atualizado. Lidos ' + r.lidos + ' · novos ' + r.novos + ' · alterados ' + r.alterados + (r.completados ? ' · vínculos completados ' + r.completados : '') + (r.juntados ? ' · juntados ' + r.juntados : '') + '.' + (r.aviso ? ' ' + r.aviso : '');
    CNT.nid = null; CNT.res = null;
    return Promise.all([api('contatos.resumo'), api('contatos.estado')]).then(function (x) { if (x[0].ok) CNT.resumo = x[0]; if (x[1].ok) CNT.estado = x[1]; cntDesenhar(); });
  });
}
function cntClique(ev) {
  var b = ev.target.closest('[data-cnt-aba],[data-cnt-ficha],[data-cnt-cond],[data-cnt],[data-cnt-cf],[data-cnt-vinc],[data-cnt-lote],[data-cnt-ign],[data-cnt-sel]'); if (!b) return;
  var d = b.dataset;
  if (d.cntAba) { CNT.aba = d.cntAba; CNT.erro = ''; CNT.msg = ''; CNT.selOn = false; CNT.sel = {}; if (d.cntAba === 'completar') CNT.nid = null; cntDesenhar(); return; }
  if (d.cntFicha) { cntAbrirFicha(d.cntFicha); return; }
  if (d.cntCond !== undefined) { CNT.cond = d.cntCond; CNT.q = ''; cntBuscar(); return; }
  if (d.cntCf !== undefined) { CNT.cf = d.cntCf; CNT.mais = 60; cntDesenhar(); return; }
  if (d.cntVinc) { cntAplicar([d.gid], d.cntVinc, b); return; }
  if (d.cntLote) { cntAplicar(Object.keys(CNT.sel), d.cntLote, b); return; }
  if (d.cntIgn) { umaVez('ctign' + d.cntIgn, b, '', function () { return api('contatos.ignorar', { idGoogle: d.cntIgn }); }).then(function (r) { if (r && r.ok) { CNT.nid = (CNT.nid || []).filter(function (x) { return x.idGoogle !== d.cntIgn; }); cntDesenhar(); } }); return; }
  if (d.cntSel !== undefined && b.type === 'checkbox') { if (b.checked) CNT.sel[d.cntSel] = 1; else delete CNT.sel[d.cntSel]; cntDesenhar(); return; }
  switch (d.cnt) {
    case 'voltar': CNT.ficha = null; cntDesenhar(); break;
    case 'selOn': CNT.selOn = !CNT.selOn; CNT.sel = {}; cntDesenhar(); break;
    case 'selTodos': (CNT.nid || []).filter(function (x) { return x.podeCompletar && (!CNT.cf || x.codigo === CNT.cf); }).slice(0, CNT.mais).forEach(function (x) { CNT.sel[x.idGoogle] = 1; }); cntDesenhar(); break;
    case 'mais': CNT.mais += 60; cntDesenhar(); break;
    case 'atualizar': cntAtualizarAgora(b); break;
    case 'alternar': if (CNT.estado && CNT.estado.leituraDiariaLigada) cntSalvarLigada('Não', b); else { CNT.conf = !CNT.conf; cntDesenhar(); } break;
    case 'ligar': cntSalvarLigada('Sim', b); break;
    case 'cancelar': CNT.conf = false; cntDesenhar(); break;
  }
}
