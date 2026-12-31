
/* ================= Conversas (v1.145) =================
   v1.145: etapa 1 do atendimento, com a disposição da prévia aprovada em 31/12/2026 (motor: Conversas_Atendimento.gs).
   Mensagens do WhatsApp dentro do app (motor: Conversas.gs). O site só fala com o motor: token da Meta e banco ficam no servidor.
   Modo "ensaio": pessoas fictícias, nada sai do app. Situação muda sozinha no motor; aqui só se mostra. */
var CNV = { mapa: {}, msgs: {}, filtro: 'entrada', com: '', condo: '', ordem: 'recentes', q: '', achados: {}, sel: null, modo: 'msg', rasc: {}, cita: null, det: true, fila: {}, midia: {}, tmp: 0, resp: [], urg: [], pag: {}, ficha: {}, lt: { quem: 'pessoa', un: '' } };
function cnvI(p, op) { return '<svg viewBox="0 0 24 24" fill="' + (op || 'none') + '" stroke="' + (op ? 'none' : 'currentColor') + '" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'; }
var CNI = {
  entrada: cnvI('<path d="M4 13l2.5-8h11L20 13v6H4z"/><path d="M4 13h4.5l1 2.5h5l1-2.5H20"/>'),
  nos: cnvI('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>'),
  eles: cnvI('<path d="M4 5h16v11H9l-5 4z"/>'),
  depois: cnvI('<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5h4"/>'),
  feitas: cnvI('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
  menu: cnvI('<path d="M4 7h16M4 12h16M4 17h16"/>'),
  lupa: cnvI('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L20 20"/>'),
  filtro: cnvI('<path d="M4 5h16l-6 7.5V19l-4-2v-4.5z"/>'),
  pessoas: cnvI('<circle cx="9" cy="8.5" r="3.5"/><path d="M2.5 19.5c.5-3.5 3-5.5 6.5-5.5s6 2 6.5 5.5M16 5.3a3.5 3.5 0 0 1 0 6.4M18 14.5c2 .7 3.2 2.4 3.5 5"/>'),
  pessoa: cnvI('<circle cx="12" cy="8" r="4"/><path d="M4.5 20c.6-4 3.5-6 7.5-6s6.9 2 7.5 6"/>'),
  ordem: cnvI('<path d="M8 5v14M5 16l3 3 3-3M16 19V5M13 8l3-3 3 3"/>'),
  nova: cnvI('<path d="M4 5h16v11H9l-5 4z"/><path d="M12 7.8v5.4M9.3 10.5h5.4"/>'),
  voltar: cnvI('<path d="M15 5l-7 7 7 7"/>'),
  abaixo: cnvI('<path d="M6 9l6 6 6-6"/>'),
  concluir: cnvI('<circle cx="12" cy="12" r="8.5"/><path d="M8 12.3l2.8 2.8L16 9.5"/>'),
  reabrir: cnvI('<path d="M5 9h9a5 5 0 0 1 0 10H9"/><path d="M8.5 5.5L5 9l3.5 3.5"/>'),
  fone: cnvI('<path d="M6 4h3.5l1.5 4.5-2 1.5a11 11 0 0 0 5 5l1.5-2 4.5 1.5V18a2 2 0 0 1-2 2A14 14 0 0 1 4 6a2 2 0 0 1 2-2z"/>'),
  clipe: cnvI('<path d="M19 11l-7.5 7.5a4.5 4.5 0 0 1-6.4-6.4l8-8a3 3 0 0 1 4.3 4.3l-8 8a1.5 1.5 0 0 1-2.2-2.2l7-7"/>'),
  enviar: cnvI('<path d="M20.5 3.5L3.5 10.5l7 3 3 7z"/><path d="M20.5 3.5l-10 10"/>'),
  emoji: cnvI('<circle cx="12" cy="12" r="8.5"/><path d="M8.5 14c1.8 2.6 5.2 2.6 7 0M9 9.8h.01M15 9.8h.01"/>'),
  mic: cnvI('<rect x="9" y="3.5" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3"/>'),
  doc: cnvI('<path d="M6 3.5h8l4 4v13H6z"/><path d="M14 3.5v4h4"/>'),
  foto: cnvI('<rect x="3.5" y="5" width="17" height="14" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="M4 17l5-4 3.5 3 3-2.5 4.5 4"/>'),
  camera: cnvI('<path d="M4 8h3.5L9 5.5h6L16.5 8H20v11H4z"/><circle cx="12" cy="13" r="3.5"/>'),
  play: cnvI('<circle cx="12" cy="12" r="8.5"/><path d="M10 8.5l5.5 3.5-5.5 3.5z"/>'),
  desligar: cnvI('<path d="M9.5 14.5L7 17a3.5 3.5 0 0 1-5-5l2.5-2.5M14.5 9.5L17 7a3.5 3.5 0 0 1 5 5l-2.5 2.5M8 4.5V7M4.5 8H7M16 19.5V17M19.5 16H17"/>'),
  um: cnvI('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
  dois: cnvI('<path d="M2.5 12.5L7 17l8.5-9M11 16l1 1 9.5-9.5"/>'),
  espera: cnvI('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12h3.5"/>'),
  coluna: cnvI('<rect x="3.5" y="5" width="17" height="14" rx="2"/><path d="M14.5 5v14"/>'),
  raio: cnvI('<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>'),
  salvar: cnvI('<path d="M3.5 6h6l2 2.5h9V19h-17z"/><path d="M12 11v5M9.8 14l2.2 2.2 2.2-2.2"/>'),
  pdf: cnvI('<path d="M6 3.5h8l4 4v13H6z"/><path d="M14 3.5v4h4M9 12h6M9 15.5h6"/>'),
  ligou: cnvI('<path d="M6 4h3.5l1.5 4.5-2 1.5a11 11 0 0 0 5 5l1.5-2 4.5 1.5V18a2 2 0 0 1-2 2A14 14 0 0 1 4 6a2 2 0 0 1 2-2z"/><path d="M20 4l-5 5M15 5v4h4"/>'),
  casa: cnvI('<path d="M4 11l8-7 8 7"/><path d="M6 9.5V20h12V9.5M10 20v-5.5h4V20"/>'),
  email: cnvI('<rect x="3.5" y="5.5" width="17" height="13" rx="1.5"/><path d="M4 7l8 6 8-6"/>'),
  multa: cnvI('<path d="M6 3.5h8l4 4v13H6z"/><path d="M12 10v4.5M12 17.2h.01"/>'),
  pasta: cnvI('<path d="M3.5 6h6l2 2.5h9V19h-17z"/>'),
  lapis: cnvI('<path d="M5 19l1-4L16 5l3 3L9 18z"/>'),
  lixo: cnvI('<path d="M5 7h14M10 7V4.5h4V7M7 7l1 13h8l1-13"/>'),
  ampliar: cnvI('<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>'),
  urg: cnvI('<path d="M12 4.5L21 19.5H3z"/><path d="M12 10.5v4M12 17h.01"/>'),
  relogio: cnvI('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>'),
  zap: '<svg class="cnv-zap" viewBox="0 0 24 24" role="img" aria-label="WhatsApp"><path fill="#25D366" d="M12 1.5A10.4 10.4 0 0 0 3 17.1L1.5 22.5l5.5-1.4A10.4 10.4 0 1 0 12 1.5z"/><path fill="#fff" d="M8.6 6.7c-.3 0-.7.1-1 .5-.4.4-1.2 1.2-1.2 2.8s1.2 3.2 1.4 3.4c.2.2 2.3 3.6 5.7 4.9 2.8 1.1 3.4.9 4 .8.6-.1 1.9-.8 2.2-1.5.3-.8.3-1.4.2-1.5-.1-.2-.3-.3-.7-.4l-2.2-1.1c-.3-.1-.6-.2-.8.2l-1 1.2c-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.7-1.7-1-.9-1.7-2-1.9-2.3-.2-.4 0-.5.1-.7l.5-.6.3-.6v-.6l-1-2.4c-.3-.5-.5-.5-.7-.5z"/></svg>'
};
var CNV_SIT = { nos: 'Por nós', eles: 'Por eles', depois: 'Depois', feitas: 'Feitas' };
var CNV_DADOS = 'Olá! Tudo bem? Eu ainda não tinha o seu contato salvo aqui comigo. Para que eu consiga te atender com maior qualidade, peço sua ajuda com:\n\n1. Nome completo\n2. E-mail\n3. Condomínio e apartamento (e torre, se houver)\n4. Se é dono, inquilino ou outro morador\n\nAgradeço por isso. Com sua resposta já vou salvar seu contato e avançamos pra que eu consiga ajudar na sua demanda. 😊🙏';
function temConversas() { return ((S.portal && S.portal.modulos) || []).some(function (m) { return m.id === 'conversas'; }); }
function cnvAberto() { return modAtual === 'conversas' && !!$('modHost').querySelector('.cnv'); }
function cnvEl(s) { return $('modHost').querySelector(s); }
function cnvSel() { return CNV.sel ? CNV.mapa[CNV.sel] : null; }

/* ---- datas e nomes ---- */
function cnvHora(q) { return new Date(q).toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' }); }
function cnvDiaDe(q) { var d = new Date(q); return d.getFullYear() * 10000 + d.getMonth() * 100 + d.getDate(); }
function cnvDia(q, curto) {
  var d = new Date(q), h = new Date(), o = new Date(h.getFullYear(), h.getMonth(), h.getDate() - 1), am = new Date(h.getFullYear(), h.getMonth(), h.getDate() + 1);
  if (cnvDiaDe(d) === cnvDiaDe(h)) return curto ? cnvHora(q) : 'Hoje';
  if (cnvDiaDe(d) === cnvDiaDe(o)) return curto ? 'ontem' : 'Ontem';
  if (cnvDiaDe(d) === cnvDiaDe(am)) return curto ? 'amanhã' : 'Amanhã';
  return d.toLocaleDateString('pt-BR', d.getFullYear() === h.getFullYear() ? { day: '2-digit', month: '2-digit' } : { day: '2-digit', month: '2-digit', year: '2-digit' });
}
function cnvFone(t) {
  var n = String(t || '').replace(/\D/g, '').replace(/^55(?=\d{10,11}$)/, '');
  return n.length === 11 ? '(' + n.slice(0, 2) + ') ' + n.slice(2, 7) + '-' + n.slice(7) : n.length === 10 ? '(' + n.slice(0, 2) + ') ' + n.slice(2, 6) + '-' + n.slice(6) : t || '';
}
function cnvNome(c) { return c.nome || c.nomePerfil || cnvFone(c.telefone) || 'Sem nome'; }
function cnvOnde(c) {
  if (!c.unidade && (c.opcoes || []).length > 1) return c.opcoes.length + ' unidades, falta escolher';
  if (!c.conhecido) return 'Número sem cadastro';
  return [c.unidade || c.empresa, c.condominio].filter(Boolean).join(' - ');
}
/* segunda linha da lista: AP 72 - RESIDENCIAL AURORA - AURO - MORA */
function cnvLinha2(c) { return c.unidade ? [c.unidade, c.condominio, c.codigo, c.vinculo].filter(Boolean).join(' - ').toUpperCase() : cnvOnde(c); }
function cnvTrata(c) { return c.chamarDe || String(c.nome || c.nomePerfil || '').split(' ')[0]; }
function cnvBt(a, i, r, x) { return '<button type="button" class="cnv-ico' + ((x && x.c) ? ' ' + x.c : '') + '" data-cnv="' + a + '"' + ((x && x.v) ? ' data-v="' + esc(x.v) + '"' : '') + ((x && x.off) ? ' disabled' : '') + ' aria-label="' + r + '" title="' + r + '">' + CNI[i] + '</button>'; }
function cnvIsoLocal(d) { var z = function (n) { return ('0' + n).slice(-2); }; return d.getFullYear() + '-' + z(d.getMonth() + 1) + '-' + z(d.getDate()) + 'T' + z(d.getHours()) + ':' + z(d.getMinutes()); }
function cnvDiaHora(q) { return cnvDia(q).toLowerCase() + ', ' + cnvHora(q); }
function cnvTempo(min) { return min < 1 ? 'agora' : min < 60 ? 'há ' + Math.floor(min) + ' min' : min < 1440 ? 'há ' + Math.floor(min / 60) + ' h' : 'há ' + Math.floor(min / 1440) + (min < 2880 ? ' dia' : ' dias'); }
function cnvEspera(c) { return c.situacao === 'nos' && c.esperaDesde ? Math.max(0, (Date.now() - new Date(c.esperaDesde)) / 60000) : 0; }
function cnvPonto(c) {
  if (c.situacao !== 'nos') return '<i class="cnv-pt" aria-hidden="true"></i>';
  var h = cnvEspera(c) / 60;
  return '<i class="cnv-pt p' + (h >= 8 ? 8 : h >= 4 ? 4 : h >= 2 ? 2 : h >= 1 ? 1 : 0) + '" aria-hidden="true"></i>';
}
function cnvPessoa(e) { var p = (CNV.equipe || []).filter(function (x) { return x.email === e; })[0]; return !e ? '' : e === CNV.eu ? 'você' : p ? p.nome : 'outra pessoa'; }
function cnvEstado(c) {
  var com = c.com ? '. Com ' + cnvPessoa(c.com) : '';
  if (c.urgente && c.situacao !== 'feitas') return { t: 'Urgente, ' + c.urgente.nome.charAt(0).toLowerCase() + c.urgente.nome.slice(1) + '. ' + (c.situacao === 'nos' ? 'Esperando ' + cnvTempo(cnvEspera(c)) : c.situacao === 'depois' ? 'Volta ' + cnvDia(c.lembrarEm, 1) : 'Esperando por eles') + com, mal: true };
  if (c.falhou) return { t: 'Mensagem não entregue' + com, mal: true };
  if (c.situacao === 'nos') return { t: 'Esperando ' + cnvTempo(cnvEspera(c)) + com };
  if (c.situacao === 'depois') return { t: 'Volta ' + cnvDia(c.lembrarEm, 1).replace(/^(\d\d\/)/, 'em $1') + com };
  return { t: (c.situacao === 'feitas' ? 'Concluída' : 'Esperando por eles') + com };
}
function cnvJanelaAberta(c) { return !!c.janelaAte && new Date(c.janelaAte) > new Date(); }

/* ---- entrar no módulo ---- */
function cnvDaUrl() { try { return new URLSearchParams(location.search).get('cv') || ''; } catch (e) { return ''; } }
function cnvUrl(id, novo) {
  try {
    var q = new URLSearchParams(location.search); q.set('m', 'conversas'); if (id) q.set('cv', id); else q.delete('cv');
    history[novo ? 'pushState' : 'replaceState']({ m: 'conversas', cv: id || '' }, '', location.pathname + '?' + q.toString());
  } catch (e) {}
}
function cnvMontar(arg) {
  var alvo = arg || cnvDaUrl();
  $('modHost').innerHTML = '<section class="janela gestao integrada cnv-jan" aria-label="Conversas"><div class="cnv' + (CNV.det ? ' det' : '') + '">' +
    '<nav class="cnv-trilho" aria-label="Filtros das conversas"></nav><div class="cnv-lista"><div class="cnv-lt"></div><div class="cnv-itens"><div class="cnv-vazio">Abrindo as conversas…</div></div></div>' +
    '<div class="cnv-conv"></div><aside class="cnv-contato" aria-label="Contato"></aside></div></section>';
  document.body.classList.add('cnv-tela'); CNV.sel = null; medirCasca();
  if (CNV.ate) cnvPintar();
  cnvCarregar(alvo);
}
function cnvSair() { document.body.classList.remove('cnv-tela', 'cnv-aberta'); clearTimeout(CNV.relogio); cnvGuardarRasc(); CNV.sel = null; CNV.hist = false; cnvGravCancelar(); }
function cnvCarregar(alvo) {
  return api('conversas.inicio', {}).then(function (r) {
    if (!cnvAberto()) return;
    if (!r.ok) { cnvEl('.cnv-itens').innerHTML = '<div class="cnv-vazio">' + esc(r.mensagem || 'Não consegui abrir as conversas.') + '<div class="cnv-bts"><button class="cnv-bt" data-cnv="recarregar">Tentar de novo</button></div></div>'; return; }
    cnvInicio(r); cnvPintar();
    if (alvo) { if (CNV.mapa[alvo]) cnvAbrir(alvo, true); else cnvAbrirSolta(alvo); }
    cnvAgendar();
  });
}
function cnvInicio(r) {
  CNV.modoMotor = r.modo; CNV.eu = r.eu; CNV.equipe = r.equipe || []; CNV.modelos = r.modelos || []; CNV.avisoModelos = r.avisoModelos || ''; CNV.resp = r.respostas || []; CNV.urg = r.urgencias || []; CNV.cortado = r.cortado; CNV.ate = r.ate;
  CNV.mapa = {}; (r.conversas || []).forEach(function (c) { CNV.mapa[c.id] = c; });
}
/* conversa antiga, fora da lista carregada (veio de um aviso) */
function cnvAbrirSolta(id) {
  api('conversas.abrir', { id: id }).then(function (r) {
    if (!r.ok || !cnvAberto()) { if (cnvAberto()) { cnvUrl(''); avisar(r.mensagem, true); } return; }
    CNV.mapa[id] = r.conversa; cnvPintar(); cnvAbrir(id, true);
  });
}

/* ---- novidades: sem gastar à toa ---- */
function cnvAgendar(ja) {
  clearTimeout(CNV.relogio);
  if (!cnvAberto() || document.hidden) return;
  CNV.relogio = setTimeout(cnvNovidades, ja ? 0 : Date.now() - (CNV.mexeu || 0) < 180000 ? 10000 : 25000);
}
function cnvNovidades() {
  if (!cnvAberto() || !CNV.ate) return;
  if (CNV.lendo) { CNV.deNovo = true; return; }
  CNV.lendo = true;
  var sel = CNV.sel, geracao = CNV.geracao;
  api('conversas.mudancas', { desde: CNV.ate, conversa: sel || '' }).then(function (r) {
    CNV.lendo = false;
    if (!cnvAberto() || geracao !== CNV.geracao) return cnvAgendar();
    if (r.ok && r.recarregar) return cnvCarregar(sel);
    if (r.ok) {
      CNV.ate = r.ate;
      var mudou = false;
      (r.conversas || []).forEach(function (c) { if (cnvPor(c)) mudou = true; });
      var g = sel && CNV.msgs[sel];
      if (g && g.l && cnvJuntar(sel, r.mensagens) && CNV.sel === sel) cnvPintarMsgs();
      if (mudou) { CNV.mexeu = Date.now(); cnvPintarLista(); if (sel && CNV.sel === sel) { cnvPintarCab(); cnvPintarContato(); cnvLer(); } }
      else cnvPintarItens();
    }
    var ja = CNV.deNovo; CNV.deNovo = false; cnvAgendar(ja);
  }, function () { CNV.lendo = false; cnvAgendar(); });
}
/* resposta velha não passa por cima da mais nova */
function cnvPor(c) {
  var a = CNV.mapa[c.id];
  if (a && a.atualizadoEm && c.atualizadoEm && a.atualizadoEm >= c.atualizadoEm) return false;
  CNV.mapa[c.id] = c; return true;
}
function cnvJuntar(id, l) {
  var g = CNV.msgs[id] || (CNV.msgs[id] = { l: [] }), mudou = false;
  (l || []).forEach(function (m) {
    for (var i = 0; i < g.l.length; i++) if (g.l[i].id === m.id) { if ((g.l[i].mudouEm || '') < (m.mudouEm || '')) { g.l[i] = m; mudou = true; } return; }
    g.l.push(m); mudou = true;
  });
  if (mudou) g.l.sort(function (a, b) { return (a.tmp ? 1 : 0) - (b.tmp ? 1 : 0) || (a.quando < b.quando ? -1 : a.quando > b.quando ? 1 : 0); });
  return mudou;
}

/* ---- lista ---- */
function cnvPassa(c, f) { return f === 'entrada' ? c.situacao !== 'feitas' : c.situacao === f; }
function cnvBase() {
  return Object.keys(CNV.mapa).map(function (k) { return CNV.mapa[k]; }).filter(function (c) {
    return (!CNV.com || (CNV.com === '-' ? !c.com : c.com === CNV.com)) && (!CNV.condo || c.condominio === CNV.condo);
  });
}
function cnvLimpo(t) { return String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); }
function cnvLista() {
  var q = cnvLimpo(CNV.q).trim(), dig = CNV.q.replace(/\D/g, ''), l = cnvBase();
  if (q) l = l.filter(function (c) {
    var alvo = cnvLimpo([cnvNome(c), c.nomePerfil, c.unidade, c.empresa, c.condominio, (c.ultima || {}).texto].join(' '));
    return q.split(/\s+/).every(function (p) { return alvo.indexOf(p) >= 0; }) || (dig.length >= 4 && String(c.telefone).indexOf(dig) >= 0) || CNV.achados[c.id];
  });
  else l = l.filter(function (c) { return cnvPassa(c, CNV.filtro); });
  var quando = function (c) { return (c.ultima && c.ultima.quando) || c.criadaEm || ''; };
  return l.sort(function (a, b) {
    var ua = a.urgente && a.situacao === 'nos' ? 1 : 0, ub = b.urgente && b.situacao === 'nos' ? 1 : 0; if (ua !== ub) return ub - ua; // urgente no alto
    if (CNV.ordem === 'espera') { var d = cnvEspera(b) - cnvEspera(a); if (d) return d; }
    return quando(a) < quando(b) ? 1 : -1;
  });
}
function cnvPintar() { cnvPintarTopo(); cnvPintarLista(); cnvPintarConversa(); }
function cnvPintarTopo() {
  var ens = CNV.modoMotor === 'ensaio', tem = Object.keys(CNV.mapa).length, b = function (a, ic, rot, on, cl) { return '<button type="button" class="cnv-ico' + (cl || '') + '" data-cnv="' + a + '" aria-label="' + rot + '" title="' + rot + '" aria-pressed="' + !!on + '">' + CNI[ic] + '</button>'; };
  var ord = function (cl) { return b('ordenar', 'ordem', CNV.ordem === 'espera' ? 'Ordem: quem espera há mais tempo' : 'Ordem: mais recentes', CNV.ordem === 'espera', cl); };
  cnvEl('.cnv-lt').innerHTML = '<div class="cnv-lt-l"><h1>Conversas</h1>' + b('filtrar', 'filtro', 'Filtrar por condomínio', CNV.condo) + ord(' so-pc') + b('regLigacao', 'ligou', 'Registrar ligação recebida') + b('nova', 'nova', 'Nova conversa') + '</div>' +
    '<div class="cnv-lt-l cnv-lt-b"><label class="cnv-busca">' + CNI.lupa + '<span class="sr">Buscar conversa</span><input type="search" id="cnvBusca" placeholder="Buscar" autocomplete="off" value="' + esc(CNV.q) + '"></label>' + b('filtrarCom', 'pessoas', 'Filtrar por quem atende', CNV.com) + ord(' so-cel') + '</div>';
  var v = cnvEl('.cnv-ensaio'); if (v) v.remove();
  if (ens || CNV.modoMotor === 'teste') cnvEl('.cnv-lt').insertAdjacentHTML('afterend', '<div class="cnv-ensaio' + (ens ? '' : ' teste') + '">' +
    (ens ? '<b>Ensaio.</b> Pessoas fictícias, nada sai do app.<div class="cnv-bts">' + (tem ? '<button class="cnv-bt claro" data-cnv="ensLimpar">Recomeçar o ensaio</button>' : '<button class="cnv-bt claro" data-cnv="ensCriar">Criar conversas de ensaio</button>') + '</div>'
      : '<b>Número de teste.</b> O seu número principal não está ligado aqui.') + '</div>');
}
function cnvPintarLista() {
  var b = cnvBase(), f = [['entrada', 'Entrada'], ['nos', 'Por nós'], ['eles', 'Por eles'], ['depois', 'Depois'], ['feitas', 'Feitas']];
  cnvEl('.cnv-trilho').innerHTML = '<button type="button" class="cnv-tri mnu" data-cnv="menuApp">' + '<b>' + CNI.menu + '</b><span>Menu</span></button>' + f.map(function (x) {
    var n = b.filter(function (c) { return cnvPassa(c, x[0]); }).length;
    return '<button type="button" class="cnv-tri" data-cnv="filtro" data-v="' + x[0] + '" aria-pressed="' + (CNV.filtro === x[0]) + '"><b>' + CNI[x[0]] + n + '</b><span>' + x[1] + '</span></button>';
  }).join('');
  cnvPintarItens();
}
function cnvPintarItens() {
  var l = cnvLista(), el = cnvEl('.cnv-itens'), h = '';
  if (!l.length) h = '<div class="cnv-vazio">' + (CNV.q ? 'Nada encontrado para “' + esc(CNV.q) + '”.' : CNV.com || CNV.condo ? 'Nenhuma conversa com este filtro.' : CNV.filtro === 'nos' ? 'Ninguém esperando por nós.' : 'Nenhuma conversa aqui.') +
    (CNV.com || CNV.condo ? '<div class="cnv-bts"><button class="cnv-bt" data-cnv="limparFiltro">Tirar o filtro</button></div>' : '') + '</div>';
  l.forEach(function (c) {
    var u = c.ultima || {}, e = cnvEstado(c), a = CNV.q && CNV.achados[c.id];
    h += '<button type="button" class="cnv-it" data-cnv="abrir" data-id="' + esc(c.id) + '" aria-current="' + (c.id === CNV.sel) + '"><span class="cnv-it-1"><b>' + esc(cnvNome(c)) + '</b>' + CNI.zap + '<span class="esp"></span>' +
      (c.novas ? '<span class="cnv-nv" aria-label="' + c.novas + (c.novas > 1 ? ' novas' : ' nova') + '">' + c.novas + '</span>' : '') + (c.urgente && c.situacao !== 'feitas' ? '<span class="cnv-urg" role="img" aria-label="Urgente">' + CNI.urg + '</span>' : '') + (c.tipo === 'prestador' || c.prestador ? '<span class="cnv-p" title="Prestador" aria-label="Prestador">P</span>' : '') + cnvPonto(c) + '<time>' + (u.quando ? cnvDia(u.quando, 1) : '') + '</time></span>' +
      '<p class="un">' + esc(cnvLinha2(c)) + '</p><p' + (c.novas ? ' class="novo"' : '') + '>' + esc(a || (u.sentido === 'saiu' ? 'Nós: ' : '') + (u.texto || 'Sem mensagens ainda')) + '</p><p class="est' + (e.mal ? ' mal' : '') + '">' + esc(e.t) + '</p></button>';
  });
  if (CNV.cortado && !CNV.q) h += '<div class="cnv-vazio">Aparecem as 300 mais recentes. Use a busca para achar as antigas.</div>';
  if (el._h !== h) { el._h = h; el.innerHTML = h; }
}
var cnvBuscaT = 0;
function cnvBuscar(v) {
  CNV.q = v; CNV.achados = {}; cnvPintarItens(); clearTimeout(cnvBuscaT);
  if (v.trim().length < 3) return;
  cnvBuscaT = setTimeout(function () {
    api('conversas.buscar', { q: v.trim() }).then(function (r) {
      if (!r.ok || CNV.q !== v || !cnvAberto()) return;
      r.achados.forEach(function (a) { CNV.achados[a.id] = a.trecho; });
      cnvPintarItens();
    });
  }, 500);
}

/* ---- conversa aberta ---- */
function cnvAbrir(id, semHist) {
  if (CNV.sel === id) return;
  cnvGuardarRasc(); cnvGravCancelar();
  var antes = CNV.sel; CNV.sel = id; CNV.modo = 'msg'; CNV.cita = null; CNV.mexeu = Date.now(); CNV.lt = { quem: 'pessoa', un: '' };
  var novo = !semHist && faixa() !== 'computador' && !antes; if (novo) CNV.hist = true; cnvUrl(id, novo);
  cnvPintarItens(); cnvPintarConversa(); cnvLer(); cnvFicha();
  api('conversas.abrir', { id: id }).then(function (r) {
    if (!r.ok) { if (CNV.sel === id) avisar(r.mensagem, true); return; }
    cnvPor(r.conversa); var g = CNV.msgs[id] || (CNV.msgs[id] = { l: [] });
    if (g.temMais === undefined) g.temMais = r.temMais;
    g.pronto = true; cnvJuntar(id, r.mensagens);
    if (CNV.sel === id && cnvAberto()) { cnvPintarCab(); cnvPintarMsgs(true); cnvPintarContato(); cnvPintarPe(); }
  });
}
function cnvLer() {
  var c = cnvSel(); if (!c || !c.novas || document.hidden) return;
  c.novas = 0; cnvPintarItens(); api('conversas.lida', { id: c.id });
}
function cnvFechar() { cnvGuardarRasc(); cnvGravCancelar(); CNV.sel = null; cnvUrl(''); cnvPintarItens(); cnvPintarConversa(); }
function cnvPop() { // voltar do celular fecha a conversa e fica na lista
  var id = cnvDaUrl();
  CNV.hist = false;
  if (!cnvAberto() || id === (CNV.sel || '')) return;
  if (id && CNV.mapa[id]) cnvAbrir(id, true); else cnvFechar();
}
function cnvPintarConversa() {
  var c = cnvSel(), el = cnvEl('.cnv-conv');
  cnvEl('.cnv').classList.toggle('aberta', !!c); document.body.classList.toggle('cnv-aberta', !!c); medirCasca();
  if (!c) { el.innerHTML = '<div class="cnv-vazio" style="margin:auto">Escolha uma conversa na lista.</div>'; cnvEl('.cnv-contato').innerHTML = ''; return; }
  el.innerHTML = '<div class="cnv-cab"></div><div class="cnv-faixa"></div><div class="cnv-msgs" tabindex="0" aria-label="Mensagens"></div><div class="cnv-pe"></div>';
  cnvPintarCab(); cnvPintarMsgs(true); cnvPintarPe(); cnvPintarContato();
}
function cnvPintarCab() {
  var c = cnvSel(), el = cnvEl('.cnv-cab'); if (!c || !el) return;
  var fim = c.situacao === 'feitas', on = cnvOnde(c), fi = CNV.ficha[c.id], mul = fi && fi.notificacoes && fi.notificacoes.length;
  el.innerHTML = '<div class="cnv-cab-1">' + cnvBt('fechar', 'voltar', 'Voltar para a lista') + '<div class="cnv-quem"><h2 title="' + esc(cnvNome(c) + (on ? ' - ' + on : '')) + '"><b>' + esc(cnvNome(c)) + '</b>' + (on ? ' - ' + esc(on) : '') + '</h2>' +
    (c.nome || c.nomePerfil ? '<small class="cnv-fone">' + esc(cnvFone(c.telefone)) + '</small>' : '') + (mul ? '<button type="button" class="cnv-mul" data-cnv="multas">' + CNI.multa + (fi.notificacoes.some(function (n) { return /multa/i.test(n.tipo); }) ? 'Tem multa' : 'Tem notificação') + '</button>' : '') + '</div></div>' +
    '<div class="cnv-cab-2"><button type="button" class="cnv-sit" data-cnv="situacao" aria-haspopup="true">' + cnvPonto(c) + (/^(nos|eles)$/.test(c.situacao) ? '<span class="so-pc">Esperando ' + CNV_SIT[c.situacao].toLowerCase() + '</span><span class="so-cel">' + CNV_SIT[c.situacao] + '</span>' : CNV_SIT[c.situacao]) + CNI.abaixo + '</button>' +
    '<button type="button" class="cnv-com" data-cnv="com" aria-label="Quem atende: ' + esc(cnvPessoa(c.com) || 'ninguém ainda') + '">' + CNI.pessoas + esc(c.com ? (c.com === CNV.eu ? 'Você' : cnvPessoa(c.com)) : 'Ninguém') + '</button><span class="esp"></span>' +
    cnvBt('contato', 'pessoa', 'Contato e linha do tempo', { c: 'cnv-abre-ct' }) + (fim ? cnvBt('reabrir', 'reabrir', 'Reabrir o atendimento') : cnvBt('concluir', 'concluir', 'Concluir atendimento', { c: 'ok' })) + '</div>';
  var pg = JSON.stringify(c.programada || ''), ms = cnvEl('.cnv-msgs'); if (ms && ms._pg !== undefined && ms._pg !== pg) cnvPintarMsgs(true);
  var fx = '', sem = !c.unidade && !c.tipo;
  if (sem && (c.opcoes || []).length > 1) fx = '<div class="cnv-aviso">Esta pessoa tem mais de uma unidade. De qual é o assunto?<div class="cnv-bts">' + c.opcoes.map(function (o) { return '<button class="cnv-bt claro" data-cnv="unidade" data-v="' + esc(o.vinculoId) + '">' + esc([o.unidade, o.condominio].filter(Boolean).join(' - ')) + '</button>'; }).join('') + '</div></div>';
  else if (!c.conhecido) fx = '<div class="cnv-aviso">Número sem cadastro.<div class="cnv-bts"><button class="cnv-bt claro" data-cnv="cadastrar">Cadastrar</button>' + (cnvJanelaAberta(c) ? '<button class="cnv-bt claro" data-cnv="pedirDados">Pedir os dados</button>' : '') + '</div></div>';
  var f = cnvEl('.cnv-faixa'); if (f._h !== fx) { f._h = fx; f.innerHTML = fx; }
}

/* ---- mensagens ---- */
function cnvTexto(t) {
  var h = esc(t || '');
  h = h.replace(/(^|[\s(])(https?:\/\/[^\s<]+)/g, function (x, a, u) { var fim = /[.,;:!?)]+$/.exec(u); fim = fim ? fim[0] : ''; if (fim) u = u.slice(0, -fim.length); return a + '<a href="' + u + '" target="_blank" rel="noopener noreferrer">' + u + '</a>' + fim; });
  return h.replace(/(^|[\s(])\*([^\s*][^*\n]*)\*(?=$|[\s.,;:!?)])/g, '$1<b>$2</b>');
}
function cnvCurto(m) { return m.texto || (m.arquivo && m.arquivo.nome) || { foto: 'Foto', video: 'Vídeo', audio: 'Áudio', documento: 'Documento' }[m.tipo] || 'Mensagem'; }
function cnvArqHtml(m) {
  var a = m.arquivo, k = CNV.midia[m.id], ic = { foto: 'foto', video: 'play', audio: 'mic', documento: 'doc' }[m.tipo] || 'doc';
  if (!a) return '';
  if (k && k.url && m.tipo === 'foto') return '<button type="button" class="cnv-foto" data-cnv="verFoto" data-id="' + esc(m.id) + '" aria-label="Ampliar a foto"><img src="' + k.url + '" alt="Foto da conversa"></button>';
  if (k && k.url && m.tipo === 'audio') return '<audio controls preload="metadata" src="' + k.url + '"></audio>';
  if (k && k.url && m.tipo === 'video') return '<video controls playsinline preload="metadata" src="' + k.url + '"></video>';
  var est = k && k.lendo ? 'Abrindo…' : a.estado === 'falhou' ? 'Não baixou. Toque para tentar de novo' : a.estado === 'baixar' ? 'Recebendo…' : (m.tipo === 'audio' ? 'Toque para ouvir' : m.tipo === 'documento' ? 'Toque para abrir' : 'Toque para ver') + (a.tam ? ', ' + tamanhoTxt(a.tam) : '');
  return '<button type="button" class="cnv-arq" data-cnv="midia" data-id="' + esc(m.id) + '">' + CNI[ic] + '<span>' + esc(m.tipo === 'documento' ? a.nome || 'Documento' : cnvCurto({ tipo: m.tipo })) + '<small>' + est + '</small></span></button>';
}
function cnvMsgHtml(m, porId) {
  if (m.tipo === 'registro') return '<div class="cnv-reg">' + cnvHora(m.quando) + ', ' + esc(m.texto) + '</div>';
  var nota = m.tipo === 'nota', lig = m.tipo === 'ligacao', h = '<div class="cnv-m ' + (nota ? 'nota' : m.sentido) + (lig ? ' lig' : '') + (m.reacao || m.reacaoNossa ? ' com-rea' : '') + '" data-msg="' + esc(m.id) + '">';
  if (lig) h += '<div class="rot">' + CNI.fone + (m.sentido === 'entrou' ? 'Ligação recebida' : 'Ligação feita') + '</div>';
  if (nota) h += '<div class="rot">Nota interna, só a equipe vê</div>';
  if (m.respondeA) h += '<div class="cit">' + esc(porId[m.respondeA] ? cnvCurto(porId[m.respondeA]) : 'Resposta a uma mensagem anterior') + '</div>';
  h += cnvArqHtml(m);
  if (m.tipo === 'localizacao' && m.lat) h += '<a class="cnv-arq" target="_blank" rel="noopener noreferrer" href="https://www.google.com/maps?q=' + Number(m.lat) + ',' + Number(m.lng) + '">Abrir a localização no mapa</a>';
  if (m.tipo === 'nao_suportado' && !m.texto) h += '<p class="tx">Mensagem que o app não sabe mostrar. Peça para a pessoa enviar de outro jeito.</p>';
  if (m.texto) h += '<p class="tx">' + cnvTexto(m.texto) + '</p>';
  var st = '';
  if (m.sentido === 'saiu') st = m.estado === 'enviando' ? CNI.espera + 'enviando' : m.estado === 'falhou' ? '' : '<span class="' + (m.estado === 'lida' ? 'lida' : '') + '" role="img" aria-label="' + ({ lida: 'Lida', entregue: 'Entregue' }[m.estado] || 'Enviada') + '" title="' + ({ lida: 'Lida', entregue: 'Entregue' }[m.estado] || 'Enviada') + '" style="display:inline-flex">' + (m.estado === 'lida' || m.estado === 'entregue' ? CNI.dois : CNI.um) + '</span>';
  h += '<div class="pe">' + cnvHora(m.quando) + (m.autorNome && (m.sentido !== 'entrou' || lig) ? ', ' + (lig ? 'anotada por ' : '') + esc(m.autorNome) : '') + (m.modelo ? ', texto modelo' : '') + (m.programada ? ', programada' : '') + (lig ? '' : st) + '</div>' + (m.salvo ? '<div class="pe">' + CNI.pasta + 'Salvo na pasta da unidade</div>' : '') + ((m.levadas || []).length ? '<div class="pe">Na tarefa ' + esc(m.levadas.join(', ')) + '</div>' : '');
  if (m.estado === 'falhou') h += '<div class="pe falha">Não foi entregue. ' + esc(m.erro || '') + '</div>' + (m.refazer ? '<div class="cnv-bts" style="margin:.3em 0"><button class="cnv-bt claro" data-cnv="refazer" data-id="' + esc(m.id) + '">Tentar de novo</button><button class="cnv-bt claro" data-cnv="descartar" data-id="' + esc(m.id) + '">Descartar</button></div>' : '');
  if (m.reacao || m.reacaoNossa) h += '<span class="rea" aria-label="Reação ' + esc([m.reacao, m.reacaoNossa].filter(Boolean).join(' ')) + '">' + esc([m.reacao, m.reacaoNossa].filter(Boolean).join(' ')) + '</span>';
  if (!m.tmp && !nota && !lig && cnvSel() && cnvJanelaAberta(cnvSel())) h += '<button type="button" class="cnv-sorri" data-cnv="reagir" data-id="' + esc(m.id) + '" aria-label="Reagir" title="Reagir">' + CNI.emoji + '</button>';
  if (!m.tmp) h += '<button type="button" class="cnv-mais" data-cnv="maisMsg" data-id="' + esc(m.id) + '" aria-label="Opções da mensagem">' + CNI.abaixo + '</button>';
  return h + '</div>';
}
function cnvPintarMsgs(fim) {
  var el = cnvEl('.cnv-msgs'), g = CNV.msgs[CNV.sel]; if (!el) return;
  if (!g || (!g.pronto && !g.l.length)) { el.innerHTML = '<div class="cnv-vazio">Abrindo…</div>'; return; }
  var tocando = Array.prototype.some.call(el.querySelectorAll('audio,video'), function (x) { return !x.paused && !x.ended; });
  if (tocando && !fim) { clearTimeout(CNV.depoisT); CNV.depoisT = setTimeout(function () { cnvPintarMsgs(); }, 1500); return; } // não corta o áudio no meio
  var perto = fim || el.scrollHeight - el.scrollTop - el.clientHeight < 120, alt = el.scrollHeight, topo = el.scrollTop, dia = 0, porId = {};
  g.l.forEach(function (m) { porId[m.id] = m; });
  el.innerHTML = (g.temMais ? '<button class="cnv-bt" style="align-self:center" data-cnv="antigas">Ver mais antigas</button>' : '') + g.l.map(function (m) {
    var d = cnvDiaDe(m.quando), s = d !== dia ? '<div class="cnv-dia">' + cnvDia(m.quando) + '</div>' : ''; dia = d; return s + cnvMsgHtml(m, porId);
  }).join('') + (g.l.length ? '' : '<div class="cnv-vazio">Nenhuma mensagem ainda.</div>') + cnvProgHtml(cnvSel());
  el._pg = JSON.stringify((cnvSel() || {}).programada || '');
  el.scrollTop = perto ? el.scrollHeight : CNV.subindo ? topo + el.scrollHeight - alt : topo;
  CNV.subindo = false; CNV.noFim = perto; cnvFotos();
}
function cnvAntigas() {
  var id = CNV.sel, g = CNV.msgs[id]; if (!g || !g.l.length || g.lendo) return; g.lendo = true;
  api('conversas.abrir', { id: id, antes: g.l[0].quando }).then(function (r) {
    g.lendo = false; if (!r.ok) return avisar(r.mensagem, true);
    g.temMais = r.temMais; cnvJuntar(id, r.mensagens); if (CNV.sel === id) { CNV.subindo = true; cnvPintarMsgs(); }
  }, function () { g.lendo = false; });
}
function cnvMsg(id) { var g = CNV.msgs[CNV.sel]; return g && g.l.filter(function (m) { return m.id === id; })[0]; }

/* ---- arquivos recebidos ---- */
function cnvMidia(conv, m) {
  var k = CNV.midia[m.id];
  if (k && k.url) return Promise.resolve(k);
  if (k && k.p) return k.p;
  k = CNV.midia[m.id] = { lendo: true };
  var partes = [], ler = function (ini) {
    return api('conversas.midia', { id: conv, msg: m.id, inicio: ini }).then(function (r) {
      if (!r.ok) throw r;
      var b = atob(r.dados), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
      partes.push(u); if (!r.fim && u.length) return ler(ini + u.length);
      k.url = URL.createObjectURL(new Blob(partes, { type: r.mime })); k.lendo = false; return k;
    });
  };
  k.p = (m.arquivo.estado === 'pronto' ? Promise.resolve() : api('conversas.midiaBaixar', { id: conv, msg: m.id }).then(function (r) { if (!r.ok) throw r; m.arquivo = r.arquivo; })).then(function () { return ler(0); });
  k.p.catch(function () { delete CNV.midia[m.id]; });
  return k.p;
}
function cnvFotos() { // fotos recentes aparecem sozinhas, uma de cada vez
  var id = CNV.sel, g = CNV.msgs[id]; if (!g || CNV.baixando) return;
  var m = g.l.slice(-25).reverse().filter(function (x) { return x.tipo === 'foto' && x.arquivo && x.arquivo.estado === 'pronto' && !CNV.midia[x.id] && !x.semFoto; })[0];
  if (!m) return;
  CNV.baixando = true;
  cnvMidia(id, m).catch(function () { m.semFoto = true; }).then(function () { CNV.baixando = false; if (CNV.sel === id && cnvAberto()) cnvPintarMsgs(); });
}
function cnvAbrirMidia(mid) {
  var m = cnvMsg(mid), id = CNV.sel; if (!m || !m.arquivo) return;
  if (m.arquivo.estado === 'baixar' && Date.now() - new Date(m.quando) < 60000) return avisar('O arquivo ainda está chegando.');
  var p = cnvMidia(id, m); cnvPintarMsgs();
  p.then(function (k) {
    if (CNV.sel === id && cnvAberto()) cnvPintarMsgs();
    if (m.tipo !== 'documento') return;
    var a = document.createElement('a'); a.href = k.url; a.download = m.arquivo.nome || 'documento'; document.body.appendChild(a); a.click(); a.remove();
  }, function (e) { avisar((e && e.mensagem) || 'Não consegui abrir o arquivo.', true); if (cnvAberto()) cnvPintarMsgs(); });
}
function cnvVisor(mid) {
  var k = CNV.midia[mid]; if (!k) return;
  var v = document.createElement('div'); v.className = 'cnv-visor'; v.setAttribute('role', 'dialog'); v.setAttribute('aria-label', 'Foto');
  v.innerHTML = '<img src="' + k.url + '" alt="Foto da conversa"><button type="button" class="cnv-ico" aria-label="Fechar">' + IC.fechar + '</button>';
  var tecla = function (e) { if (e.key === 'Escape') sair(); }, sair = function () { v.remove(); document.removeEventListener('keydown', tecla); };
  v.addEventListener('click', sair); document.addEventListener('keydown', tecla); document.body.appendChild(v); v.querySelector('button').focus();
}

/* ---- escrever ---- */
function cnvGuardarRasc() { var t = $('cnvTexto'); if (t && CNV.sel) CNV.rasc[CNV.sel + CNV.modo] = t.value; }
function cnvPintarPe() {
  var c = cnvSel(), el = cnvEl('.cnv-pe'); if (!c || !el || CNV.gravador) return;
  var foco = document.activeElement === $('cnvTexto'); cnvGuardarRasc();
  var nota = CNV.modo === 'nota', ab = cnvJanelaAberta(c), ens = CNV.modoMotor === 'ensaio', cit = CNV.cita && cnvMsg(CNV.cita);
  el.className = 'cnv-pe' + (nota ? ' nota' : ''); el._ab = ab;
  var h = '<div class="cnv-modos"><button type="button" class="cnv-modo" data-cnv="modo" data-v="msg" aria-pressed="' + !nota + '">Mensagem</button><button type="button" class="cnv-modo nota" data-cnv="modo" data-v="nota" aria-pressed="' + nota + '">Nota interna</button><span class="esp"></span>' +
    '<span class="cnv-ferr so-largo">' + CNV_FERR.map(function (f) { return cnvBt(f[0], f[1], f[2], { c: 'ouro' }); }).join('') + '</span>' + cnvBt('pilha', 'menu', 'Mais ações', { c: 'ouro so-estreito' }) + '</div>';
  if (cit && !nota) h += '<div class="cnv-cita"><span>Respondendo a: ' + esc(cnvCurto(cit)) + '</span><button type="button" class="cnv-ico" data-cnv="tirarCita" aria-label="Não citar">' + IC.fechar + '</button></div>';
  if (!nota && !ab) h += '<div class="cnv-aviso" style="border:0;border-radius:.7em">' + (c.janelaAte ? 'Passaram 24 horas desde a última mensagem da pessoa. Agora só dá para enviar um texto modelo.' : 'Para começar a conversa, envie um texto modelo.') + '<div class="cnv-bts"><button class="cnv-bt cheio" data-cnv="modelos">Escolher texto modelo</button></div></div>';
  else h += '<div class="cnv-sug" hidden></div><div class="cnv-esc"><div class="cnv-cx"><textarea id="cnvTexto" maxlength="4000" aria-label="' + (nota ? 'Nota interna' : 'Mensagem') + '" placeholder="' + (nota ? 'Só a equipe vê' : c.tipo ? 'Escreva para a pessoa' : 'Escreva para o morador') + '"></textarea>' +
    '<button type="button" class="cnv-in emo" data-cnv="emoji" aria-label="Emojis" title="Emojis">' + CNI.emoji + '</button>' + (temMicro() ? '<button type="button" class="cnv-in" id="cnvMic" aria-label="Ditar" title="Ditar">' + CNI.mic + '</button>' : '') + '</div><div class="cnv-esc-b">' +
    (nota ? '' : '<button type="button" class="cnv-ico gr" data-cnv="anexar" aria-label="Anexar" title="Anexar">' + CNI.clipe + '</button>') +
    '<button type="button" class="cnv-ico gr cnv-env" data-cnv="enviar" aria-label="' + (nota ? 'Enviar nota interna' : 'Enviar mensagem') + '" title="' + (nota ? 'Enviar nota interna' : 'Enviar') + ' (Ctrl + Enter)">' + CNI.enviar + '</button></div></div>';
  h += '<div class="cnv-bts cnv-acoes"><button class="cnv-bt so-pc" data-cnv="novaTarefa">Nova tarefa</button><button class="cnv-bt so-pc" data-cnv="ligarTarefa">Ligar à tarefa</button><button class="cnv-bt so-cel" data-cnv="tarefas">Tarefas</button><button class="cnv-bt" data-cnv="lembrar">Lembrar</button>' +
    (nota ? '' : '<button class="cnv-bt verde" data-cnv="agendar" id="cnvMaisTarde" hidden>' + CNI.relogio + 'Enviar mais tarde</button>') + (ens ? '<button class="cnv-bt claro" data-cnv="ensResponder">Responder como morador</button>' : '') + '</div>';
  el.innerHTML = h;
  var t = $('cnvTexto'); if (t) { t.value = CNV.rasc[c.id + CNV.modo] || ''; if (foco) t.focus(); if ($('cnvMic')) ligarMicrofone($('cnvMic'), t, { max: 4000, rot: 'Ditar' }); cnvDigitou(); }
}
function cnvEnviar() {
  var t = $('cnvTexto'), c = cnvSel(); if (!t || !c) return;
  var texto = t.value.trim(); if (!texto) { t.focus(); return; }
  if (CNV.modo === 'nota') {
    var hoje = new Date().toDateString();
    if (lerLocal('cnvNotaNao') !== '1' && lerLocal('cnvNotaDia') !== hoje) return cnvConfirmarNota(texto, hoje);
    return cnvMandarNota(texto);
  }
  cnvMandar(texto);
}
function cnvLimparTexto() { var t = $('cnvTexto'); if (t) { t.value = ''; cnvDigitou(); } CNV.rasc[CNV.sel + CNV.modo] = ''; }
function cnvMandar(texto) {
  var d = { id: CNV.sel, texto: texto }; if (CNV.cita) d.respondeA = CNV.cita;
  cnvLimparTexto(); if (CNV.cita) { CNV.cita = null; cnvPintarPe(); }
  cnvFila('conversas.enviar', d, { tipo: 'texto', texto: texto, respondeA: d.respondeA });
}
/* A mensagem aparece na hora e sai pela fila da conversa, na ordem. Se falhar, fica marcada com "Tentar de novo". */
function cnvFila(acao, d, m) {
  var id = d.id, tmp = 'tmp' + (++CNV.tmp), g = CNV.msgs[id] || (CNV.msgs[id] = { l: [], pronto: true });
  m.id = tmp; m.tmp = true; m.quando = new Date().toISOString(); m.sentido = 'saiu'; m.estado = 'enviando'; m.autorNome = ''; m.pedido = [acao, d];
  g.l.push(m); CNV.mexeu = Date.now(); if (CNV.sel === id) cnvPintarMsgs(true);
  return cnvDespachar(id, m);
}
function cnvDespachar(id, m) {
  var tira = function () { var g = CNV.msgs[id]; g.l = g.l.filter(function (x) { return x !== m; }); };
  var p = (CNV.fila[id] || Promise.resolve()).then(function () { GV.origem = null; return gravar(m.pedido[0], m.pedido[1]); }).then(function (r) {
    if (r.ok) { tira(); cnvJuntar(id, [r.mensagem]); cnvPor(r.conversa); }
    else if (r.codigo === 'ENVIADA') { m.estado = 'enviada'; avisar(r.mensagem, true); }
    else { m.estado = 'falhou'; m.erro = r.codigo === 'REDE' ? 'Sem resposta do servidor.' : r.mensagem; m.refazer = true; if (r.codigo === 'JANELA') cnvPintarPe(); }
  }, function () { m.estado = 'falhou'; m.erro = 'Sem resposta do servidor.'; m.refazer = true; }).then(function () {
    if (!cnvAberto()) return; cnvPintarLista(); if (CNV.sel === id) { cnvPintarMsgs(true); cnvPintarCab(); }
  });
  CNV.fila[id] = p; return p;
}
function cnvConfirmarNota(texto, hoje) {
  abrirJanela('Enviar nota interna?', cnvNome(cnvSel()), '<div class="jan-corpo"><p style="margin:0">O morador não recebe esta nota.</p><div class="cnv-previa" style="background:#F3E6CC">' + esc(texto) + '</div>' +
    '<label style="display:flex;align-items:center;gap:.6em;min-height:44px"><input type="checkbox" id="cnvNaoMais"> Não perguntar de novo neste aparelho</label>' +
    '<div class="cnv-bts"><button class="cnv-bt cheio" id="cnvNotaSim">Enviar nota interna</button>' + (cnvJanelaAberta(cnvSel()) ? '<button class="cnv-bt" id="cnvNotaMsg">Era para o morador</button>' : '') + '</div></div>', 'centro', function (r) {
    r.querySelector('#cnvNotaSim').addEventListener('click', function () { guardarLocal('cnvNotaDia', hoje); if (r.querySelector('#cnvNaoMais').checked) guardarLocal('cnvNotaNao', '1'); fecharCamadas(); cnvMandarNota(texto); });
    var e = r.querySelector('#cnvNotaMsg'); if (e) e.addEventListener('click', function () { fecharCamadas(); cnvLimparTexto(); CNV.modo = 'msg'; CNV.rasc[CNV.sel + 'msg'] = texto; cnvEl('.cnv-pe').innerHTML = ''; cnvPintarPe(); avisar('Confira e toque em enviar.'); });
  });
}
function cnvMandarNota(texto) {
  var id = CNV.sel; GV.origem = null; cnvLimparTexto();
  gravar('conversas.nota', { id: id, texto: texto }).then(function (r) {
    if (!r.ok) { CNV.rasc[id + 'nota'] = texto; if (CNV.sel === id && CNV.modo === 'nota' && $('cnvTexto')) $('cnvTexto').value = texto; return avisar(r.mensagem, true); }
    cnvJuntar(id, [r.mensagem]); if (CNV.sel === id) { cnvPintarMsgs(true); CNV.modo = 'msg'; cnvEl('.cnv-pe').innerHTML = ''; cnvPintarPe(); } avisar('Nota enviada. Só a equipe vê.');
  }, function () { CNV.rasc[id + 'nota'] = texto; });
}
function cnvInserir(x) { var t = $('cnvTexto'); if (!t) return; var i = t.selectionStart, f = t.selectionEnd; t.value = t.value.slice(0, i) + x + t.value.slice(f); t.focus(); t.selectionStart = t.selectionEnd = i + x.length; cnvGuardarRasc(); cnvDigitou(); }

/* ---- anexos ---- */
var CNV_ACEITA = { foto: [/^image\/(jpeg|png)$/, 5], video: [/^video\/(mp4|3gpp)$/, 16], audio: [/^audio\/(ogg|mpeg|mp4|aac|amr)$/, 16], documento: [/^(application\/(pdf|msword|vnd\.(ms-excel|ms-powerpoint|openxmlformats-officedocument\..+))|text\/plain)$/, 16] };
function cnvTipoArq(mime) { mime = String(mime).split(';')[0]; return Object.keys(CNV_ACEITA).filter(function (k) { return CNV_ACEITA[k][0].test(mime); })[0] || ''; }
function cnvAnexar(bt) {
  var item = function (t, i, r) { return '<button class="menu-item" data-a="' + t + '">' + CNI[i].replace('<svg', '<svg width="20" height="20"') + r + '</button>'; };
  cnvMenu(bt, item('galeria', 'foto', 'Foto') + item('camera', 'camera', 'Tirar foto') + item('videogal', 'play', 'Vídeo') + item('todos', 'doc', 'Documento ou áudio') + (cnvMimeVoz() ? item('voz', 'mic', 'Gravar áudio') : ''), function (a) {
    if (a === 'voz') return cnvGravar();
    if (a !== 'todos') return escolherArquivos(a, cnvPrepararArqs);
    var i = document.createElement('input'); i.type = 'file'; i.multiple = true; i.accept = '.pdf,.doc,.docx,.xls,.xlsx,.ppt,.pptx,.txt,audio/*'; i.style.display = 'none';
    i.addEventListener('change', function () { var fs = Array.prototype.slice.call(i.files || []); i.remove(); if (fs.length) cnvPrepararArqs(fs); }); document.body.appendChild(i); i.click();
  });
}
function cnvPrepararArqs(fs) {
  fs = fs.slice(0, 10);
  Promise.all(fs.map(function (f) {
    if (/^image\//.test(f.type)) return prepararFoto(f).then(function (p) { return { nome: f.name.replace(/\.\w+$/, '') + '.jpg', mime: 'image/jpeg', blob: p[0] }; }, function () { return { nome: f.name, mal: 'Não consegui ler esta foto.' }; });
    var t = cnvTipoArq(f.type); return { nome: f.name, mime: String(f.type).split(';')[0], blob: f, mal: !t ? 'O WhatsApp não aceita este tipo de arquivo.' : f.size > CNV_ACEITA[t][1] * 1048576 ? 'Passa do limite de ' + CNV_ACEITA[t][1] + ' MB.' : '' };
  })).then(function (l) {
    var bons = l.filter(function (x) { return !x.mal; }), urls = [], t0 = $('cnvTexto'), leg = t0 && CNV.modo === 'msg' ? t0.value : '';
    abrirJanela(bons.length > 1 ? 'Enviar ' + bons.length + ' arquivos' : 'Enviar arquivo', cnvNome(cnvSel()), '<div class="jan-corpo"><div class="cnv-ops cnv-miniaturas">' + l.map(function (x) {
      var u = !x.mal && /^image/.test(x.mime) ? URL.createObjectURL(x.blob) : ''; if (u) urls.push(u);
      return '<div>' + (u ? '<img src="' + u + '" alt="">' : '') + '<small>' + esc(x.nome) + (x.blob ? ', ' + tamanhoTxt(x.blob.size) : '') + '</small>' + (x.mal ? '<p class="cnv-erro">' + esc(x.mal) + '</p>' : '') + '</div>';
    }).join('') + '</div>' + (bons.length ? '<label><span class="cnv-rot">Legenda, se quiser</span><textarea class="campo" id="cnvLeg" rows="2" maxlength="1000">' + esc(leg) + '</textarea></label><div class="cnv-bts"><button class="cnv-bt cheio" id="cnvArqSim">Enviar</button></div>' : '') + '</div>', 'centro', function (r) {
      var b = r.querySelector('#cnvArqSim'); if (!b) return;
      b.addEventListener('click', function () {
        var id = CNV.sel, txt = r.querySelector('#cnvLeg').value.trim(); fecharCamadas(); if (leg) cnvLimparTexto();
        bons.forEach(function (x, i) { cnvMandarArq(id, x, i ? '' : txt); });
      });
    });
  });
}
function cnvMandarArq(id, x, texto) {
  var tipo = cnvTipoArq(x.mime), legenda = tipo === 'audio' ? '' : texto;
  var antes = CNV.lendoArq || Promise.resolve();
  CNV.lendoArq = antes.then(function () { return blobParaB64(x.blob); }).then(function (b64) {
    var m = { tipo: tipo, texto: legenda, arquivo: { nome: x.nome, mime: x.mime, tam: x.blob.size, estado: 'pronto' } };
    var p = cnvFila('conversas.enviarArquivo', { id: id, nome: x.nome, mime: x.mime, dados: b64, texto: legenda }, m);
    CNV.midia[m.id] = { url: URL.createObjectURL(x.blob) }; if (CNV.sel === id && cnvAberto()) cnvPintarMsgs(true);
    if (tipo === 'audio' && texto) cnvFila('conversas.enviar', { id: id, texto: texto }, { tipo: 'texto', texto: texto });
    p.then(function () { if (m.estado === 'enviando') m.pedido = null; });
  }, function () { avisar('Não consegui ler o arquivo.', true); });
}
/* Áudio gravado no app: só quando o aparelho grava num formato que o WhatsApp aceita. */
function cnvMimeVoz() {
  if (!window.MediaRecorder || !navigator.mediaDevices) return '';
  return ['audio/mp4;codecs=mp4a.40.2', 'audio/ogg;codecs=opus'].filter(function (m) { try { return MediaRecorder.isTypeSupported(m); } catch (e) { return false; } })[0] || '';
}
function cnvGravar() {
  var mime = cnvMimeVoz(), id = CNV.sel; cnvGuardarRasc();
  navigator.mediaDevices.getUserMedia({ audio: true }).then(function (st) {
    if (CNV.sel !== id || !cnvEl('.cnv-pe')) return st.getTracks().forEach(function (t) { t.stop(); });
    var rec = new MediaRecorder(st, { mimeType: mime, audioBitsPerSecond: 32000 }), ps = [], t0 = Date.now();
    rec.ondataavailable = function (e) { if (e.data && e.data.size) ps.push(e.data); };
    var g = CNV.gravador = { rec: rec, st: st, vai: false };
    rec.onstop = function () {
      clearInterval(g.tick); st.getTracks().forEach(function (t) { t.stop(); }); CNV.gravador = null; if (cnvEl('.cnv-pe')) { cnvEl('.cnv-pe').innerHTML = ''; cnvPintarPe(); }
      if (g.vai && ps.length) cnvMandarArq(id, { nome: 'Áudio.' + (/mp4/.test(mime) ? 'm4a' : 'ogg'), mime: mime.split(';')[0], blob: new Blob(ps, { type: mime.split(';')[0] }) }, '');
    };
    cnvEl('.cnv-pe').innerHTML = '<div class="cnv-esc"><div class="cnv-gravando" role="status">Gravando <span id="cnvGravT">0:00</span></div><button type="button" class="cnv-ico" data-cnv="gravNao" aria-label="Descartar o áudio">' + IC.fechar + '</button><button type="button" class="cnv-ico cnv-env" data-cnv="gravSim" aria-label="Enviar o áudio">' + CNI.enviar + '</button></div>';
    g.tick = setInterval(function () { var s = Math.floor((Date.now() - t0) / 1000), e = $('cnvGravT'); if (e) e.textContent = Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); if (s >= 600) { g.vai = true; rec.stop(); } }, 500);
    rec.start(1000);
  }, function () { avisar('Permita o microfone neste navegador para gravar.', true); });
}
function cnvGravCancelar() { var g = CNV.gravador; if (g) { g.vai = false; try { g.rec.stop(); } catch (e) {} } }

/* ---- texto modelo ---- */
function cnvModelos() {
  var l = CNV.modelos;
  abrirJanela('Texto modelo', cnvNome(cnvSel()), '<div class="jan-corpo">' + (l.length ? '<div class="cnv-ops">' + l.map(function (m, i) { return '<button class="cnv-op" data-i="' + i + '"><b>' + esc(m.titulo || m.nome) + '</b><small>' + esc(m.texto) + '</small></button>'; }).join('') + '</div>' : '<p>' + esc(CNV.avisoModelos || 'Nenhum texto modelo pronto na Meta ainda.') + '</p>') + '</div>', 'centro', function (r) {
    r.addEventListener('click', function (e) { var b = e.target.closest('[data-i]'); if (b) cnvModelo(l[+b.getAttribute('data-i')]); });
  });
}
function cnvModelo(m) {
  var c = cnvSel(), campos = m.campos || [];
  abrirJanela(m.titulo || m.nome, cnvNome(c), '<div class="jan-corpo">' + campos.map(function (n, i) { return '<label><span class="cnv-rot">' + esc(n) + '</span><input class="campo" data-c="' + i + '" maxlength="200" value="' + (/nome/i.test(n) && (c.nome || c.nomePerfil) ? esc(cnvNome(c).split(' ')[0]) : '') + '"></label>'; }).join('') +
    '<div class="cnv-previa"></div><div class="cnv-bts"><button class="cnv-bt cheio" id="cnvModSim">Enviar</button></div></div>', 'centro', function (r) {
    var vs = function () { return Array.prototype.map.call(r.querySelectorAll('[data-c]'), function (x) { return x.value.trim(); }); };
    var ver = function () { var v = vs(); r.querySelector('.cnv-previa').textContent = m.texto.replace(/\{\{(\d+)\}\}/g, function (x, n) { return v[n - 1] || '[' + campos[n - 1] + ']'; }); r.querySelector('#cnvModSim').disabled = v.some(function (x) { return !x; }); };
    r.addEventListener('input', ver); ver();
    r.querySelector('#cnvModSim').addEventListener('click', function () { var t = r.querySelector('.cnv-previa').textContent, v = vs(); fecharCamadas(); cnvFila('conversas.modelo', { id: c.id, nome: m.nome, idioma: m.idioma, valores: v }, { tipo: 'texto', texto: t, modelo: m.nome }); });
  });
}

/* ---- menus e mudanças rápidas ---- */
function cnvMenu(bt, html, fn) {
  abrirMenu(bt, html, function (m) {
    var r = bt.getBoundingClientRect();
    if (r.bottom + m.offsetHeight + 16 > window.innerHeight) m.style.top = Math.max(8, r.top - m.offsetHeight - 8) + 'px';
    m.style.top = Math.max(8, Math.min(parseFloat(m.style.top) || 8, window.innerHeight - m.offsetHeight - 8)) + 'px';
    var x = Math.max(8, Math.min(r.left, window.innerWidth - m.offsetWidth - 8)); m.style.right = 'auto'; m.style.left = x + 'px';
    m.addEventListener('click', function (e) { var b = e.target.closest('[data-a]'); if (!b) return; var a = b.getAttribute('data-a'); fecharCamadas(); fn(a); });
  });
}
function cnvItem(a, rot, on) { return '<button class="menu-item" role="menuitemradio" aria-checked="' + !!on + '" data-a="' + esc(a) + '">' + (on ? '<b>' + esc(rot) + '</b>' : esc(rot)) + '</button>'; }
function cnvAplicar(acao, d, dito, desfaz) {
  d.id = d.id || CNV.sel; CNV.mexeu = Date.now();
  return gravar('conversas.' + acao, d).then(function (r) {
    if (!r.ok) { avisar(r.mensagem, true); return r; }
    if (r.conversa) cnvPor(r.conversa);
    if (cnvAberto()) { cnvPintarLista(); cnvPintarCab(); cnvPintarContato(); if (cnvEl('.cnv-pe') && cnvSel() && cnvEl('.cnv-pe')._ab !== cnvJanelaAberta(cnvSel())) cnvPintarPe(); cnvAgendar(true); }
    if (dito) avisar(dito, false, desfaz ? { rotulo: 'Desfazer', seg: 7, fn: desfaz } : null);
    return r;
  });
}
function cnvSituacao(s, quando) {
  var c = cnvSel(), id = c.id, ant = c.situacao, lemb = c.lembrarEm;
  cnvAplicar('situacao', { situacao: s, lembrarEm: quando }, s === 'feitas' ? 'Atendimento concluído.' : s === 'depois' ? 'Volta ' + cnvDia(quando, 1).replace(/^(\d\d\/)/, 'em $1') + ', às ' + cnvHora(quando) + '.' : 'Mudou para ' + CNV_SIT[s] + '.',
    ant !== s && (ant !== 'depois' || new Date(lemb) > new Date()) ? function () { cnvAplicar('situacao', { id: id, situacao: ant, lembrarEm: lemb || undefined }); } : null);
}
function cnvMenuSituacao(bt) {
  var c = cnvSel(), p = c.janelaAte, txt = cnvJanelaAberta(c) ? 'Escreva à vontade até ' + cnvDia(p).toLowerCase() + ', ' + cnvHora(p) + '. Depois, só texto modelo.' : 'Agora, só texto modelo.';
  cnvMenu(bt, '<div class="menu-vazio" style="white-space:normal;max-width:18em">' + esc(cnvEstado(c).t) + '.<br>' + txt + '</div>' + cnvItem('nos', 'Esperando por nós', c.situacao === 'nos') + cnvItem('eles', 'Esperando por eles', c.situacao === 'eles') + cnvItem('depois', 'Depois, com lembrete', c.situacao === 'depois') + cnvItem('feitas', 'Concluir atendimento', c.situacao === 'feitas') + (c.situacao === 'feitas' ? '' : c.urgente ? cnvItem('naoUrg', 'Não é urgente') : cnvItem('urg', 'Tratar como urgente')) + cnvItem('palavras', 'Palavras de urgência'), function (a) {
    if (a === 'naoUrg') return cnvAplicar('urgente', { tirar: true }, 'Marca de urgente retirada.'); if (a === 'urg') return cnvAplicar('urgente', {}, 'Marcada como urgente.'); if (a === 'palavras') return cnvUrgPalavras();
    if (a === 'depois') return cnvLembrar(); if (a !== c.situacao) cnvSituacao(a);
  });
}
function cnvLembrar() {
  var d = function (n, h) { var x = new Date(); x.setDate(x.getDate() + n); x.setHours(h, 0, 0, 0); return x; }, seg = (8 - new Date().getDay()) % 7 || 7, z = function (n) { return ('0' + n).slice(-2); };
  var ops = [['Amanhã, 8h', d(1, 8)], ['Em 3 dias, 8h', d(3, 8)], ['Segunda, 8h', d(seg, 8)]]; if (seg === 1) ops.splice(2, 1);
  if (new Date().getHours() < 14) ops.unshift(['Hoje, 16h', d(0, 16)]);
  var am = d(1, 8);
  abrirJanela('Lembrar', 'A conversa volta para "Por nós" na hora marcada, ou antes, se a pessoa escrever', '<div class="jan-corpo"><p class="cnv-sub">A conversa volta para "Por nós" na hora marcada, ou antes, se a pessoa escrever.</p><div class="cnv-ops">' + ops.map(function (o, i) { return '<button class="cnv-op" data-i="' + i + '">' + o[0] + '</button>'; }).join('') +
    '</div><label><span class="cnv-rot">Outro dia e hora</span><input type="datetime-local" class="campo" id="cnvQd" value="' + am.getFullYear() + '-' + z(am.getMonth() + 1) + '-' + z(am.getDate()) + 'T08:00"></label><div class="cnv-bts"><button class="cnv-bt" id="cnvQdSim">Lembrar neste dia</button></div></div>', 'centro', function (r) {
    r.addEventListener('click', function (e) {
      var b = e.target.closest('[data-i]'), q = b ? ops[+b.getAttribute('data-i')][1] : e.target.closest('#cnvQdSim') ? new Date(r.querySelector('#cnvQd').value) : null;
      if (!q) return; if (isNaN(q) || q <= new Date()) return avisar('Escolha um dia à frente.', true);
      fecharCamadas(); cnvSituacao('depois', q.toISOString());
    });
  });
}

/* ---- contato e tarefas ---- */
function cnvContatoHtml(c) {
  var fi = CNV.ficha[c.id] || {}, em = (fi.emails || []).length, mu = (fi.notificacoes || []).length, pr = c.tipo === 'prestador', ops = (c.opcoes || []).length ? c.opcoes : c.unidade ? [c] : [];
  var h = '<div class="cnv-ct"><div class="cnv-ct-t"><b>' + esc(pr ? 'Prestador' : c.vinculo || (c.conhecido ? 'Contato' : 'Sem cadastro')) + '</b>' + cnvBt('contato', 'coluna', 'Recolher a coluna', { c: 'cnv-recolhe' }) + '</div>' +
    '<div class="cnv-mini">' + cnvBt('cadastrar', 'pessoa', c.conhecido ? 'Trocar o contato' : 'Cadastrar') + (pr ? '' : cnvBt('casa', 'casa', 'Unidade e vínculo')) + cnvBt('emails', 'email', em ? 'E-mail' : 'Sem e-mail no cadastro', { off: !em }) + (pr ? '' : cnvBt('multas', 'multa', mu ? 'Notificações da unidade: ' + mu : 'Sem notificações', { off: !mu, c: mu ? 'mal' : '' })) + cnvBt('salvarAnexos', 'pasta', 'Arquivos da conversa') + '</div>';
  if (!c.conhecido) h += '<div class="cnv-bts" style="margin-bottom:.8em"><button class="cnv-bt" data-cnv="cadastrar">Cadastrar</button></div>';
  h += '<div class="cnv-l"><span>Chamar de</span><button type="button" class="cnv-txt" data-cnv="chamar">' + esc(cnvTrata(c) || 'Escolher') + CNI.lapis + '</button></div>' +
    '<div class="cnv-l"><span>Tipo de contato</span><button class="cnv-bt" data-cnv="maisTipo">+ tipo</button></div><p class="cnv-v">' + esc(pr ? 'Prestador' + (c.empresa ? ', ' + c.empresa : '') : c.tipo === 'outro' ? 'Outro' : (c.conhecido ? 'Condômino' : 'A definir') + (c.prestador ? ' e prestador' + (c.empresa ? ', ' + c.empresa : '') : '')) + '</p>';
  if (!pr) h += '<div class="cnv-l"><span>Unidade do assunto</span><button class="cnv-bt" data-cnv="maisUnidade">+ unidade</button></div><div role="radiogroup" aria-label="Unidade do assunto">' + (ops.map(function (o) {
    var on = !!c.unidade && (o === c || o.vinculoId === c.vinculoId);
    return '<button type="button" class="cnv-un" role="radio" aria-checked="' + on + '"' + (on ? '' : ' data-cnv="unidade" data-v="' + esc(o.vinculoId) + '"') + '><i></i><span>' + esc([o.condominio, o.unidade].filter(Boolean).join(', ')) + (o.vinculo ? '<small>' + esc(o.vinculo) + '</small>' : '') + '</span></button>';
  }).join('') || '<p class="cnv-v fraco">Nenhuma unidade ligada.</p>') + '</div>';
  h += '<div class="cnv-l cnv-h"><h3>Notas</h3><button class="cnv-bt" data-cnv="maisNota">+ nota</button></div>' + ((c.notas || []).map(function (n) {
    return '<div class="cnv-nt"><p>' + esc(n.texto) + '<small>' + esc(n.por) + ', ' + new Date(n.em).toLocaleDateString('pt-BR') + '</small></p>' + cnvBt('editaNota', 'lapis', 'Editar a nota', { v: n.id }) + cnvBt('apagaNota', 'lixo', 'Apagar a nota', { v: n.id }) + '</div>';
  }).join('') || '<p class="cnv-v fraco">Só a equipe vê. Não entram em PDF.</p>');
  var lt = cnvLinha(c, 'tudo'), q = CNV.lt.quem;
  h += '<div class="cnv-l cnv-h"><h3>Linha do tempo</h3><span class="esp"></span>' + cnvBt('ltAmpliar', 'ampliar', 'Ampliar a linha do tempo') + cnvBt('ltPdf', 'pdf', 'Exportar a linha do tempo em PDF', { off: !lt.length }) + '</div><div class="cnv-bts cnv-seg"><button class="cnv-bt" data-cnv="ltQuem" data-v="pessoa" aria-pressed="' + (q === 'pessoa') + '">Desta pessoa</button>' +
    (c.idUnidade ? '<button class="cnv-bt" data-cnv="ltQuem" data-v="unidade" aria-pressed="' + (q === 'unidade') + '">Da unidade</button>' : '') + '</div>';
  if (q === 'pessoa' && ops.length > 1) h += '<select class="campo cnv-sel" id="cnvLtUn" aria-label="Unidade"><option value="">Todas as unidades</option>' + ops.map(function (o) { return '<option' + (CNV.lt.un === o.unidade ? ' selected' : '') + '>' + esc(o.unidade) + '</option>'; }).join('') + '</select>';
  h += '<p class="cnv-v fraco">' + (q === 'pessoa' ? 'Só o que envolve esta pessoa.' : 'Tudo da unidade, com outros moradores e notificações.') + '</p>';
  return h + (lt.length ? cnvLinhaHtml(lt.slice(0, 12)) + (lt.length > 12 ? '<div class="cnv-bts"><button class="cnv-bt" data-cnv="ltAmpliar">Ver os ' + lt.length + ' registros</button></div>' : '') : '<p class="cnv-v">Nada registrado ainda.</p>') + '</div>';
}
/* ---- linha do tempo: atendimentos e tarefas da conversa; "Da unidade" soma os outros moradores e as notificações ---- */
function cnvLinha(c, tipo) {
  var l = [], fi = CNV.ficha[c.id] || {}, uni = CNV.lt.quem === 'unidade' && c.idUnidade;
  var de = function (x, outro) {
    (x.atendimentos || []).forEach(function (a) { l.push({ q: a.desde, aberto: !a.fim, k: 'conversa', tipo: 'Conversa' + (outro ? ' com outro morador' : ''), texto: a.texto, onde: [a.condominio, a.unidade].filter(Boolean).join(', '), un: a.unidade }); });
    (x.tarefas || []).forEach(function (t) { l.push({ q: t.desde || '', aberto: !t.fim, k: 'tarefa', tipo: t.categoria || 'Tarefa', texto: t.titulo, onde: [t.condo ? nomeCondo(t.condo) : x.condominio, t.condo ? '' : x.unidade].filter(Boolean).join(', '), un: x.unidade, tarefa: outro ? '' : t.id, t: t }); });
  };
  de(c); if (uni) { l = l.filter(function (x) { return !x.un || x.un === c.unidade; }); (fi.unidade || []).forEach(function (x) { de(x, true); }); (fi.notificacoes || []).forEach(function (n) { l.push({ q: n.quando, k: 'tarefa', tipo: n.tipo, texto: n.assunto, onde: [c.condominio, c.unidade].filter(Boolean).join(', ') }); }); }
  else if (CNV.lt.un) l = l.filter(function (x) { return x.un === CNV.lt.un; });
  var visto = {};
  return l.filter(function (x) { var k = x.t && x.t.id; if (k && visto[k]) return false; if (k) visto[k] = 1; return tipo === 'tudo' || x.k === tipo; }).sort(function (a, b) { return a.q < b.q ? 1 : -1; });
}
function cnvLinhaHtml(l) {
  return '<ol class="cnv-lt-i">' + l.map(function (x) {
    return '<li' + (x.aberto ? ' class="ab"' : '') + '><small>' + (x.q ? cnvDia(x.q) + ', ' + cnvHora(x.q) : 'Sem data') + (x.aberto ? ', em aberto' : '') + '</small><b>' + esc(x.tipo) + '</b><span>' + esc(x.texto || 'Sem texto') + '</span>' + (x.onde ? '<span class="on">' + esc(x.onde) + '</span>' : '') +
      (x.tarefa ? '<div class="cnv-bts"><button class="cnv-bt claro" data-cnv="verTarefa" data-v="' + esc(x.tarefa) + '">Abrir tarefa</button>' + (x.aberto ? '<button class="cnv-bt verde" data-cnv="fimTarefa" data-v="' + esc(x.tarefa) + '">Concluir</button>' : '') + cnvBt('desligar', 'desligar', 'Desligar a tarefa desta conversa', { v: x.tarefa }) + '</div>' : '') + '</li>';
  }).join('') + '</ol>';
}
function cnvLinhaGrande() {
  var c = cnvSel(), k = 'tudo';
  abrirJanela('Linha do tempo', cnvNome(c) + (CNV.lt.quem === 'unidade' ? ', toda a unidade' : ''), '<div class="jan-corpo"><div class="cnv-bts" id="cnvGk">' + [['tudo', 'Tudo'], ['conversa', 'Conversas'], ['tarefa', 'Tarefas']].map(function (x) { return '<button type="button" class="cnv-modo" data-k="' + x[0] + '" aria-pressed="' + (x[0] === k) + '">' + x[1] + '</button>'; }).join('') + '</div><div id="cnvGl"></div><div class="cnv-bts"><button class="cnv-bt" id="cnvGp"></button></div></div>', 'centro', function (r) {
    var l, pinta = function () { l = cnvLinha(c, k); r.querySelector('#cnvGl').innerHTML = l.length ? cnvLinhaHtml(l) : '<p style="margin:0">Nada aqui.</p>'; var b = r.querySelector('#cnvGp'); b.textContent = 'Exportar em PDF (' + l.length + (l.length === 1 ? ' registro)' : ' registros)'); b.disabled = !l.length; };
    r.querySelector('#cnvGk').addEventListener('click', function (e) { var b = e.target.closest('[data-k]'); if (!b) return; k = b.getAttribute('data-k'); Array.prototype.forEach.call(b.parentNode.children, function (x) { x.setAttribute('aria-pressed', x === b); }); pinta(); });
    r.querySelector('#cnvGp').addEventListener('click', function () { cnvLinhaPdf(l); }); pinta();
  });
}
function cnvLinhaPdf(l) {
  cnvPdfVer({ tipo: 'linha', mostra: CNV.lt.quem, itens: l.slice().reverse().map(function (x) { return { quando: (x.q ? new Date(x.q).toLocaleDateString('pt-BR') + ', ' + cnvHora(x.q) : 'Sem data') + (x.aberto ? ', em aberto' : ''), tipo: x.tipo, texto: x.texto, onde: x.onde }; }) });
}
function cnvFicha() { // e-mail, notificações e o resto da unidade: lidos uma vez por conversa
  var id = CNV.sel, c = cnvSel(), k = c && (c.vinculoId || '') + (c.idUnidade || ''), f = CNV.ficha[id]; if (!c || (f && f._k === k)) return;
  api('conversas.ficha', { id: id }).then(function (r) { if (!r.ok) return; r._k = k; CNV.ficha[id] = r; if (CNV.sel === id && cnvAberto()) { cnvPintarCab(); cnvPintarContato(); } });
}
function cnvPintarContato() {
  var c = cnvSel(); if (!c) return; var h = cnvContatoHtml(c), co = cnvEl('.cnv-contato'), tp = co.scrollTop; co.innerHTML = h; co.scrollTop = tp;
  var f = document.querySelector('#camadas .cnv-folha'); if (f) f.innerHTML = h;
}
function cnvContato() {
  if (window.innerWidth >= 1280) { CNV.det = !CNV.det; cnvEl('.cnv').classList.toggle('det', CNV.det); return; }
  var c = cnvSel(); abrirJanela(cnvNome(c), cnvOnde(c), '<div class="jan-corpo cnv-folha">' + cnvContatoHtml(c) + '</div>', 'centro');
}
function cnvOpCondo(v) { return condosAlfa(((S.dados && S.dados.condos) || []).filter(function (c) { return c.codigo !== 'GERAL'; })).map(function (c) { return '<option value="' + esc(c.codigo) + '"' + (v === c.codigo ? ' selected' : '') + '>' + esc(nomeCondo(c.codigo) || c.nome) + '</option>'; }).join(''); }
/* Quem é: procura na base de Contatos; se não achar, cadastra na conversa. A unidade é sempre escolhida da lista. */
function cnvBuscaContato(titulo, sub, extra, aoEscolher) {
  abrirJanela(titulo, sub, '<div class="jan-corpo"><label><span class="cnv-rot">Condomínio</span><select class="campo" id="cnvCc"><option value="">Todos</option>' + cnvOpCondo('') + '</select></label><label><span class="cnv-rot">Nome, unidade ou telefone</span><input class="campo" type="search" id="cnvCq" autocomplete="off"></label><div class="cnv-ops" id="cnvCr"></div>' + extra + '</div>', 'centro', function (r) {
    var seq = 0, tm = 0, l = [], box = r.querySelector('#cnvCr'), q = r.querySelector('#cnvCq');
    var ir1 = function () {
      clearTimeout(tm); var v = q.value.trim(), n = ++seq; if (v.length < 2) { box.innerHTML = ''; return; }
      tm = setTimeout(function () {
        api('conversas.buscarContato', { q: v, codigo: r.querySelector('#cnvCc').value }).then(function (x) {
          if (n !== seq) return; l = x.contatos || [];
          box.innerHTML = !x.ok ? '<p class="cnv-erro">' + esc(x.mensagem) + '</p>' : l.length ? l.slice(0, 8).map(function (c, i) { return '<button class="cnv-op" data-i="' + i + '"><b>' + esc(c.nome) + '</b><small>' + esc([c.unidade, c.condominio, c.vinculo].filter(Boolean).join(' - ')) + '</small></button>'; }).join('') + (l.length > 8 ? '<small>Aparecem 8. Escreva mais para achar os outros.</small>' : '') : '<p style="margin:0">Ninguém encontrado na base de Contatos.</p>';
        });
      }, 350);
    };
    q.addEventListener('input', ir1); r.querySelector('#cnvCc').addEventListener('change', ir1);
    box.addEventListener('click', function (e) { var b = e.target.closest('[data-i]'); if (b) aoEscolher(l[+b.getAttribute('data-i')]); });
  });
}
function cnvCadastrar() {
  var c = cnvSel();
  cnvBuscaContato('Quem é?', cnvFone(c.telefone), '<div class="cnv-bts"><button class="cnv-bt claro" data-cnv="cadNovo">Não está na base, cadastrar aqui</button></div>', function (k) { cnvAplicar('vincular', { id: c.id, vinculoId: k.vinculoId }, 'Contato ligado à conversa.').then(function (r) { if (r.ok) fecharCamadas(); }); });
}
function cnvCadNovo() {
  var c = cnvSel(), tipo = 'morador', un = null, l = [], seq = 0, tm = 0;
  abrirJanela('Cadastrar', cnvFone(c.telefone) + '. O cadastro fica nesta conversa', '<div class="jan-corpo"><p class="cnv-sub">O cadastro fica nesta conversa.</p><label><span class="cnv-rot">Nome</span><input class="campo" id="cnvKn" maxlength="80" value="' + esc(c.nome || c.nomePerfil || '') + '"></label><div class="cnv-bts" id="cnvKt">' + [['morador', 'Condômino'], ['prestador', 'Prestador'], ['outro', 'Outro']].map(function (t) { return '<button type="button" class="cnv-modo" data-t="' + t[0] + '" aria-pressed="' + (t[0] === tipo) + '">' + t[1] + '</button>'; }).join('') + '</div>' +
    '<div id="cnvKm" class="cnv-ops"><label><span class="cnv-rot">Condomínio</span><select class="campo" id="cnvKc"><option value="">Escolha</option>' + cnvOpCondo('') + '</select></label><label><span class="cnv-rot">Número da unidade</span><input class="campo" inputmode="numeric" id="cnvKu" autocomplete="off"></label><div class="cnv-ops" id="cnvKl"></div><label><span class="cnv-rot">Vínculo</span><select class="campo" id="cnvKv"><option value="">Não sei</option><option>Mora</option><option>Dono</option><option>Mora e é dono</option><option>Inquilino</option></select></label></div>' +
    '<label id="cnvKp" hidden><span class="cnv-rot">Empresa</span><input class="campo" id="cnvKe" maxlength="80"></label><p class="cnv-erro" id="cnvKx" hidden></p><div class="cnv-bts"><button class="cnv-bt cheio" id="cnvKs">Salvar</button></div></div>', 'centro', function (r) {
    var g = function (i) { return r.querySelector('#' + i); }, busca = function () {
      un = null; clearTimeout(tm); var cod = g('cnvKc').value, q = g('cnvKu').value.replace(/\D/g, ''), n = ++seq; if (!cod || !q) { g('cnvKl').innerHTML = ''; return; }
      tm = setTimeout(function () { api('tarefas.unidadesBuscar', { codigo: cod, q: q }).then(function (x) {
        if (n !== seq) return; l = x.unidades || [];
        g('cnvKl').innerHTML = l.length ? l.slice(0, 8).map(function (u, i) { return '<button type="button" class="cnv-op" data-u="' + i + '" aria-pressed="false">AP ' + esc(String(u.unidade).replace(/^AP\s*/i, '')) + (u.torre ? ', Torre ' + esc(u.torre) : '') + '</button>'; }).join('') : '<p class="cnv-erro">' + esc(x.ok ? 'Esta unidade não está na lista do condomínio.' : x.mensagem) + '</p>';
      }); }, 300);
    };
    g('cnvKc').addEventListener('change', busca); g('cnvKu').addEventListener('input', busca);
    g('cnvKl').addEventListener('click', function (e) { var b = e.target.closest('[data-u]'); if (!b) return; un = l[+b.getAttribute('data-u')]; Array.prototype.forEach.call(g('cnvKl').children, function (x) { x.setAttribute('aria-pressed', x === b); }); });
    g('cnvKt').addEventListener('click', function (e) { var b = e.target.closest('[data-t]'); if (!b) return; tipo = b.getAttribute('data-t'); Array.prototype.forEach.call(g('cnvKt').children, function (x) { x.setAttribute('aria-pressed', x === b); }); g('cnvKm').hidden = tipo !== 'morador'; g('cnvKp').hidden = tipo === 'morador'; });
    g('cnvKs').addEventListener('click', function () {
      var er = !g('cnvKn').value.trim() ? 'Escreva o nome.' : tipo === 'morador' && !un ? 'Escolha a unidade na lista.' : ''; g('cnvKx').textContent = er; g('cnvKx').hidden = !er; if (er) return;
      cnvAplicar('vincular', { id: c.id, nome: g('cnvKn').value.trim(), tipo: tipo, idUnidade: un ? un.id : '', vinculo: g('cnvKv').value, empresa: g('cnvKe').value.trim() }, 'Contato salvo.').then(function (x) { if (x.ok) fecharCamadas(); });
    });
  });
}
function cnvNova() {
  var abre = function (tel, v) { gravar('conversas.nova', { telefone: tel, vinculoId: v }).then(function (r) { if (!r.ok) return avisar(r.mensagem, true); fecharCamadas(); cnvPor(r.conversa); cnvPintarLista(); cnvAbrir(r.conversa.id); }); };
  cnvBuscaContato('Nova conversa', 'Nada é enviado até você mandar a primeira mensagem', '<label><span class="cnv-rot">Ou um celular com DDD</span><input class="campo" type="tel" id="cnvNt" autocomplete="off"></label><div class="cnv-bts"><button class="cnv-bt" id="cnvNs">Abrir conversa</button></div>', function (k) { if (!k.telefone) return avisar('Este contato não tem celular na base.', true); abre(k.telefone, k.vinculoId); });
  $('cnvNs').addEventListener('click', function () { abre($('cnvNt').value); });
}
function cnvNovaTarefa() {
  var c = cnvSel(), g = CNV.msgs[c.id], ult = g && g.l.filter(function (m) { return m.sentido === 'entrou' && m.texto; }).slice(-1)[0], txt = ult ? ult.texto : '';
  if (CNV.modoMotor === 'ensaio') {
    abrirJanela('Nova tarefa do ensaio', 'Não cria tarefa de verdade', '<div class="jan-corpo"><p class="cnv-sub">Não cria tarefa de verdade.</p><label><span class="cnv-rot">Título</span><input class="campo" id="cnvTt" maxlength="120" value="' + esc(txt.slice(0, 80)) + '"></label><div class="cnv-bts"><button class="cnv-bt cheio" id="cnvTs">Criar tarefa</button></div></div>', 'centro', function (r) {
      r.querySelector('#cnvTs').addEventListener('click', function () { cnvAplicar('ensaioTarefa', { id: c.id, titulo: r.querySelector('#cnvTt').value }, 'Tarefa criada e ligada à conversa.').then(function (x) { if (x.ok) cnvLevar(x.conversa.tarefas.slice(-1)[0].id, true); }); });
    }); return;
  }
  fecharCamadas();
  abrirNova({ descricao: txt, condo: c.codigo || undefined, aoCriar: function (n) { cnvAplicar('tarefaLigar', { id: c.id, tarefa: n.id }, 'Tarefa ' + n.id + ' ligada à conversa.').then(function (x) { if (x.ok && cnvAberto()) cnvLevar(n.id, true); }); } });
}
function cnvLigarTarefa() {
  var c = cnvSel(), ens = CNV.modoMotor === 'ensaio', fict = {}; if (ens) Object.keys(CNV.mapa).forEach(function (k) { (CNV.mapa[k].tarefas || []).forEach(function (t) { if (t.ensaio) fict[t.id] = t; }); }); // no ensaio, só tarefas fictícias
  var todas = (ens ? Object.keys(fict).map(function (k) { return { id: k, titulo: fict[k].titulo, condo: '' }; }) : (S.dados && S.dados.tarefas) || []).filter(function (t) { return !(c.tarefas || []).some(function (x) { return x.id === t.id; }); });
  abrirJanela('Ligar à tarefa', cnvNome(c), '<div class="jan-corpo"><label><span class="cnv-rot">Buscar</span><input class="campo" type="search" id="cnvLq" autocomplete="off"></label><div class="cnv-ops" id="cnvLl"></div></div>', 'centro', function (r) {
    var pinta = function () {
      var q = cnvLimpo(r.querySelector('#cnvLq').value).trim(), l = todas.filter(function (t) { return q ? cnvLimpo([t.id, t.titulo, nomeCondo(t.condo)].join(' ')).indexOf(q) >= 0 : ens || !c.codigo || t.condo === c.codigo; });
      r.querySelector('#cnvLl').innerHTML = l.slice(0, 12).map(function (t) { return '<button class="cnv-op" data-t="' + esc(t.id) + '"><b>' + esc(t.titulo) + '</b><small>' + esc([t.id, t.condo && nomeCondo(t.condo)].filter(Boolean).join(', ')) + '</small></button>'; }).join('') || '<p style="margin:0">Nenhuma tarefa aberta encontrada.</p>';
    };
    r.querySelector('#cnvLq').addEventListener('input', pinta); pinta();
    r.querySelector('#cnvLl').addEventListener('click', function (e) { var b = e.target.closest('[data-t]'); if (!b) return; var tid = b.getAttribute('data-t'); (ens ? cnvAplicar('ensaioTarefa', { id: c.id, ligar: tid }, 'Tarefa ligada à conversa.') : cnvAplicar('tarefaLigar', { id: c.id, tarefa: tid }, 'Tarefa ligada à conversa.')).then(function (x) { if (x.ok) cnvLevar(tid, true); }); });
  });
}

/* ---- toques ---- */
function cnvToque(a, b) {
  var c = cnvSel(), v = b.getAttribute('data-v'), id = b.getAttribute('data-id'), m;
  switch (a) {
    case 'recarregar': cnvCarregar(cnvDaUrl()); break;
    case 'menuApp': abrirMenuPortal(); break;
    case 'filtro': if (CNV.sel && faixa() !== 'computador') { CNV.hist = false; cnvFechar(); } CNV.filtro = v; if (CNV.q) { CNV.q = ''; $('cnvBusca').value = ''; } cnvPintarLista(); cnvEl('.cnv-itens').scrollTop = 0; break;
    case 'limparFiltro': CNV.com = CNV.condo = ''; cnvPintarTopo(); cnvPintarLista(); break;
    case 'ordenar': CNV.ordem = CNV.ordem === 'espera' ? 'recentes' : 'espera'; cnvPintarTopo(); cnvPintarItens(); avisar(CNV.ordem === 'espera' ? 'Primeiro quem espera há mais tempo.' : 'Primeiro as mais recentes.'); break;
    case 'filtrar':
      var cs = {}; Object.keys(CNV.mapa).forEach(function (k) { if (CNV.mapa[k].condominio) cs[CNV.mapa[k].condominio] = 1; });
      cnvMenu(b, cnvItem('', 'Todos os condomínios', !CNV.condo) + Object.keys(cs).sort().map(function (n) { return cnvItem(n, n, CNV.condo === n); }).join(''), function (x) { CNV.condo = x; cnvPintarTopo(); cnvPintarLista(); }); break;
    case 'filtrarCom': cnvMenu(b, cnvItem('', 'Todos que atendem', !CNV.com) + CNV.equipe.map(function (p) { return cnvItem(p.email, p.email === CNV.eu ? 'Você' : p.nome, CNV.com === p.email); }).join('') + cnvItem('-', 'Ninguém ainda', CNV.com === '-'), function (x) { CNV.com = x; cnvPintarTopo(); cnvPintarLista(); }); break;
    case 'nova': cnvNova(); break;
    case 'abrir': cnvAbrir(id); break;
    case 'fechar': if (CNV.hist) history.back(); else cnvFechar(); break;
    case 'situacao': cnvMenuSituacao(b); break;
    case 'com': cnvMenu(b, '<div class="menu-vazio">Quem atende</div>' + CNV.equipe.map(function (p) { return cnvItem(p.email, p.email === CNV.eu ? 'Você' : p.nome, c.com === p.email); }).join(''), function (x) { if (x !== c.com) cnvAplicar('com', { com: x }); }); break;
    case 'contato': cnvContato(); break;
    case 'tarefas': cnvNovaOuLigar(b); break;
    case 'concluir': cnvSituacao('feitas'); break;
    case 'reabrir': cnvSituacao('nos'); break;
    case 'unidade': cnvAplicar('vincular', { vinculoId: v }); break;
    case 'trocarUnidade': cnvMenu(b, c.opcoes.map(function (o) { return cnvItem(o.vinculoId, [o.unidade, o.condominio].filter(Boolean).join(' - '), o.vinculoId === c.vinculoId); }).join(''), function (x) { cnvAplicar('vincular', { vinculoId: x }); }); break;
    case 'cadastrar': cnvCadastrar(); break;
    case 'pilha': cnvMenu(b, CNV_FERR.map(function (f) { return '<button class="menu-item" data-a="' + f[0] + '">' + CNI[f[1]].replace('<svg', '<svg width="20" height="20"') + f[2] + '</button>'; }).join(''), function (x) { cnvToque(x, cnvEl('[data-cnv="pilha"]')); }); break;
    case 'telefone': cnvTelefone(b); break;
    case 'prontas': cnvProntas(); break;
    case 'salvarAnexos': cnvSalvarAnexos(); break;
    case 'exportar': cnvExportar(); break;
    case 'agendar': cnvAgendarEnvio(); break;
    case 'progJa': cnvProgJa(); break;
    case 'progEditar': cnvAgendarEnvio(c.programada); break;
    case 'progNao': cnvAplicar('agendaCancelar', {}, 'Envio cancelado.'); break;
    case 'regLigacao': cnvEscolheLigacao(); break;
    case 'reagir': cnvReagir(b, id); break;
    case 'multas': case 'emails': cnvVerFicha(b, a); break;
    case 'casa': case 'maisUnidade': cnvMaisUnidade(); break;
    case 'chamar': cnvChamarDe(); break;
    case 'maisTipo': cnvMaisTipo(b); break;
    case 'maisNota': cnvNotaContato(null); break;
    case 'editaNota': cnvNotaContato(v); break;
    case 'apagaNota': cnvApagaNota(v); break;
    case 'ltQuem': CNV.lt.quem = v; cnvPintarContato(); break;
    case 'ltAmpliar': cnvLinhaGrande(); break;
    case 'ltPdf': cnvLinhaPdf(cnvLinha(c, 'tudo')); break;
    case 'fimTarefa': if (/^ENSAIO/.test(v)) cnvAplicar('ensaioTarefa', { concluir: v }, 'Tarefa concluída. A conversa voltou para "Por nós".'); else if (tarefaPorId(v)) confirmarConcluir(v); else { fecharCamadas(); abrirTarefa(v); } break;
    case 'levar': cnvLevar(v); break;
    case 'cadNovo': cnvCadNovo(); break;
    case 'pedirDados': CNV.modo = 'msg'; cnvEl('.cnv-pe').innerHTML = ''; CNV.rasc[c.id + 'msg'] = CNV_DADOS; cnvPintarPe(); $('cnvTexto').focus(); break;
    case 'modo': if (v !== CNV.modo) { cnvGuardarRasc(); cnvEl('.cnv-pe').innerHTML = ''; CNV.modo = v; cnvPintarPe(); if ($('cnvTexto')) $('cnvTexto').focus(); } break;
    case 'emoji': cnvMenu(b, '<div class="cnv-emo">' + '😊 🙏 👍 👏 🤝 ✅ 😉 😄 ❤️ 🎉 🙌 👋 📌 📎 📷 📅 ⏰ ⚠️ 🔧 💡 💧 🔑 📦 🏢'.split(' ').map(function (x) { return '<button data-a="' + x + '" aria-label="Emoji ' + x + '">' + x + '</button>'; }).join('') + '</div>', cnvInserir); break;
    case 'tirarCita': CNV.cita = null; cnvPintarPe(); break;
    case 'anexar': cnvAnexar(b); break;
    case 'enviar': cnvEnviar(); break;
    case 'modelos': cnvModelos(); break;
    case 'lembrar': cnvLembrar(); break;
    case 'gravNao': cnvGravCancelar(); break;
    case 'gravSim': if (CNV.gravador) { CNV.gravador.vai = true; CNV.gravador.rec.stop(); } break;
    case 'antigas': cnvAntigas(); break;
    case 'midia': cnvAbrirMidia(id); break;
    case 'verFoto': cnvVisor(id); break;
    case 'refazer': m = cnvMsg(id); if (m && m.estado === 'falhou') { m.estado = 'enviando'; m.refazer = false; m.erro = ''; cnvPintarMsgs(true); cnvDespachar(CNV.sel, m); } break;
    case 'descartar': CNV.msgs[CNV.sel].l = CNV.msgs[CNV.sel].l.filter(function (x) { return x.id !== id; }); cnvPintarMsgs(); break;
    case 'maisMsg':
      m = cnvMsg(id); if (!m) return;
      cnvMenu(b, (!/^(nota|ligacao)$/.test(m.tipo) && cnvJanelaAberta(c) ? cnvItem('reagir', 'Reagir') + cnvItem('citar', 'Responder citando') : '') + (m.texto ? cnvItem('copiar', 'Copiar o texto') : '') + (m.arquivo ? cnvItem('abrir', 'Abrir o arquivo') + cnvItem('salvar', 'Salvar na pasta da unidade') : '') + (m.tipo !== 'nota' ? cnvItem('levar', 'Levar para uma tarefa') : '') + (m.sentido === 'entrou' && !c.urgente ? cnvItem('urg', 'Tratar como urgente') : ''), function (x) {
        if (x === 'reagir') cnvReagir(cnvEl('[data-msg="' + id + '"] .cnv-mais'), id);
        if (x === 'salvar') cnvSalvarAnexos(id);
        if (x === 'levar') cnvLevar('', false, id);
        if (x === 'urg') cnvAplicar('urgente', {}, 'Marcada como urgente.');
        if (x === 'citar') { CNV.cita = id; cnvGuardarRasc(); cnvEl('.cnv-pe').innerHTML = ''; CNV.modo = 'msg'; cnvPintarPe(); $('cnvTexto').focus(); }
        if (x === 'copiar') navigator.clipboard.writeText(m.texto).then(function () { avisar('Texto copiado.'); }, function () { avisar('Não consegui copiar.', true); });
        if (x === 'abrir') { if (m.tipo === 'foto' && CNV.midia[id] && CNV.midia[id].url) cnvVisor(id); else cnvAbrirMidia(id); }
      }); break;
    case 'verTarefa': if (/^ENSAIO/.test(v)) avisar('Tarefa do ensaio: existe só aqui.'); else { fecharCamadas(); abrirTarefa(v); } break;
    case 'desligar': cnvAplicar('tarefaDesligar', { tarefa: v }, 'Tarefa desligada desta conversa.', /^ENSAIO/.test(v) ? null : function () { cnvAplicar('tarefaLigar', { id: c.id, tarefa: v }); }); break;
    case 'novaTarefa': cnvNovaTarefa(); break;
    case 'ligarTarefa': cnvLigarTarefa(); break;
    case 'ensCriar': gravar('conversas.ensaioCriar', {}).then(function (r) { if (!r.ok) return avisar(r.mensagem, true); cnvInicio(r); cnvPintar(); }); break;
    case 'ensLimpar': cnvEnsLimpar(); break;
    case 'ensConcluir': cnvAplicar('ensaioTarefa', { concluir: v }, 'Tarefa concluída. A conversa voltou para "Por nós".'); break;
    case 'ensResponder':
      abrirJanela('Responder como morador', 'Só no ensaio', '<div class="jan-corpo"><textarea class="campo" id="cnvEr" rows="3" aria-label="Mensagem do morador">Obrigado! Fico no aguardo.</textarea><div class="cnv-bts"><button class="cnv-bt cheio" id="cnvEs">Receber a mensagem</button></div></div>', 'centro', function (r) {
        r.querySelector('#cnvEs').addEventListener('click', function () { cnvAplicar('ensaioReceber', { id: c.id, texto: r.querySelector('#cnvEr').value }).then(function (x) { if (x.ok) fecharCamadas(); }); });
      }); break;
  }
}
function cnvNovaOuLigar(b) { cnvMenu(b, cnvItem('n', 'Nova tarefa') + cnvItem('l', 'Ligar à tarefa'), function (x) { if (x === 'n') cnvNovaTarefa(); else cnvLigarTarefa(); }); }
function cnvEnsLimpar() {
  abrirJanela('Recomeçar o ensaio?', 'Apaga só as conversas fictícias', '<div class="jan-corpo"><p class="cnv-sub">Apaga só as conversas fictícias.</p><p style="margin:0">As pessoas do ensaio voltam como no começo. As respostas prontas que você escreveu ficam. Nenhuma conversa de verdade é tocada.</p><div class="cnv-bts"><button class="cnv-bt" id="cnvZs">Recomeçar</button></div></div>', 'centro', function (r) {
    r.querySelector('#cnvZs').addEventListener('click', function () {
      gravar('conversas.ensaioLimpar', { criar: true }).then(function (x) {
        if (!x.ok) throw x; CNV.geracao = (CNV.geracao || 0) + 1; CNV.msgs = {}; CNV.rasc = {}; CNV.ficha = {}; CNV.sel = null; cnvUrl(''); cnvInicio(x); fecharCamadas(); cnvPintar();
      }).catch(function (x) { avisar(x && x.mensagem, true); });
    });
  });
}
/* ================= Ferramentas do atendimento (v1.145) ================= */
var CNV_FERR = [['telefone', 'fone', 'Ligar'], ['prontas', 'raio', 'Respostas prontas'], ['salvarAnexos', 'salvar', 'Salvar anexos'], ['exportar', 'pdf', 'Exportar em PDF']];
function cnvJan(tit, sub, corpo, fn) { var c = cnvSel(); abrirJanela(tit, sub, '<div class="jan-corpo">' + (sub && !(c && sub === cnvNome(c)) ? '<p class="cnv-sub">' + esc(sub) + '.</p>' : '') + corpo + '</div>', 'centro', fn); }
function cnvAviso(r, t) { var e = r.querySelector('.cnv-erro'); e.textContent = t || ''; e.hidden = !t; return !t; }
var CNV_ERR = '<p class="cnv-erro" role="alert" hidden></p>';
function cnvDitar(id) { return temMicro() ? '<button type="button" class="cnv-ico" id="' + id + '" aria-label="Ditar" title="Ditar">' + CNI.mic + '</button>' : ''; }
function cnvDigitou() {
  var t = $('cnvTexto'), b = $('cnvMaisTarde'); if (!t) return;
  if (b) b.hidden = !t.value.trim() || !cnvJanelaAberta(cnvSel()) || !!cnvSel().programada;
  cnvSugerir(t);
}

/* ---- respostas prontas: "/" na mensagem ou pelo botão ---- */
function cnvPreencher(tx, c) {
  var h = new Date().getHours(), eu = cnvPessoaNome(CNV.eu), v = { 'saudação': h < 12 ? 'Bom dia' : h < 18 ? 'Boa tarde' : 'Boa noite', nome: cnvTrata(c), unidade: c.unidade || '', 'condomínio': c.condominio || '', atendente: eu };
  Object.keys(v).forEach(function (k) { tx = v[k] ? tx.split('[' + k + ']').join(v[k]) : tx.replace(new RegExp(',? ?\\[' + k + '\\]', 'g'), ''); });
  return tx;
}
function cnvPessoaNome(e) { var p = (CNV.equipe || []).filter(function (x) { return x.email === e; })[0]; return p ? String(p.nome).split(' ')[0] : ''; }
function cnvPagina(c) {
  var k = c.codigo || ''; if (CNV.pag[k]) return Promise.resolve(CNV.pag[k]); if (!k) return Promise.resolve([]);
  return api('conversas.pagina', { codigo: k }).then(function (r) { return r.ok ? (CNV.pag[k] = r.pagina || []) : []; }, function () { return []; });
}
function cnvMinhas(c) { return CNV.resp.filter(function (x) { return !x.codigo || x.codigo === c.codigo; }); }
function cnvUsar(x, trocar) {
  var c = cnvSel(), tx = cnvPreencher(x.texto, c); fecharCamadas();
  if (!cnvJanelaAberta(c)) return avisar('Passaram 24 horas. Agora só dá para enviar texto modelo.', true);
  if (CNV.modo !== 'msg') { cnvGuardarRasc(); cnvEl('.cnv-pe').innerHTML = ''; CNV.modo = 'msg'; cnvPintarPe(); }
  var t = $('cnvTexto'); if (trocar) { var i = t.selectionStart, a = t.value.slice(0, i).replace(/\/[^\s\/]*$/, ''); t.value = a + t.value.slice(i); t.selectionStart = t.selectionEnd = a.length; }
  cnvInserir(tx);
}
function cnvProntas() {
  var c = cnvSel(), m = cnvMinhas(c), pg = CNV.pag[c.codigo || ''] || null, li = function (l, k) { return l.map(function (x, i) { return '<button class="cnv-op cnv-rp" data-k="' + k + '" data-i="' + i + '"><b>' + esc(x.nome) + '</b><i>/' + esc(x.atalho) + '</i><small>' + esc(x.resumo || x.texto) + '</small></button>'; }).join(''); };
  cnvJan('Respostas prontas', 'Toque para colocar na mensagem. Você revisa antes de enviar', '<div class="cnv-ops"><b class="cnv-rot">Da página do morador</b><div class="cnv-ops" id="cnvRg"></div><b class="cnv-rot">Escritas pela equipe</b>' + (li(m, 'm') || '<p style="margin:0">Nenhuma ainda.</p>') + '</div><div class="cnv-bts"><button class="cnv-bt" id="cnvRa">Ajustar respostas prontas</button></div>', function (r) {
    var g = r.querySelector('#cnvRg'), pinta = function (l) { pg = l; g.innerHTML = li(l, 'p') || '<p style="margin:0">' + (c.codigo ? 'A página deste condomínio não está aberta.' : 'Escolha antes a unidade.') + '</p>'; };
    if (pg) pinta(pg); else { g.textContent = 'Lendo…'; cnvPagina(c).then(pinta); }
    r.addEventListener('click', function (e) { var b = e.target.closest('[data-k]'); if (b) cnvUsar((b.getAttribute('data-k') === 'p' ? pg : m)[+b.getAttribute('data-i')]); else if (e.target.closest('#cnvRa')) cnvAjustarProntas(); });
  });
}
function cnvAjustarProntas() {
  cnvJan('Ajustar respostas prontas', 'Escreva "/" e o atalho na mensagem para usar', '<div class="cnv-ops">' + (CNV.resp.map(function (x) { return '<button class="cnv-op cnv-rp" data-r="' + esc(x.id) + '"><b>' + esc(x.nome) + '</b><i>/' + esc(x.atalho) + '</i><small>' + esc((x.codigo ? (nomeCondo(x.codigo) || x.codigo) : 'Todos os condomínios') + (x.ensaio ? ', exemplo do ensaio' : '')) + '</small></button>'; }).join('') || '<p style="margin:0">Nenhuma ainda.</p>') + '</div><div class="cnv-bts"><button class="cnv-bt cheio" data-r="">Nova resposta</button><button class="cnv-bt" id="cnvRv">Voltar</button></div>', function (r) {
    r.addEventListener('click', function (e) { var b = e.target.closest('[data-r]'); if (b) cnvEditarPronta(CNV.resp.filter(function (x) { return x.id === b.getAttribute('data-r'); })[0]); else if (e.target.closest('#cnvRv')) cnvProntas(); });
  });
}
function cnvEditarPronta(x) {
  var nova = !x, conf = false; x = x || { nome: '', atalho: '', texto: '', codigo: '' };
  cnvJan(nova ? 'Nova resposta pronta' : 'Editar resposta pronta', 'O app troca os campos pelos dados da conversa', '<label><span class="cnv-rot">Nome</span><input class="campo" id="cnvPn" maxlength="60" value="' + esc(x.nome) + '"></label><label><span class="cnv-rot">Atalho, depois da barra</span><input class="campo" id="cnvPa" maxlength="20" autocapitalize="none" value="' + esc(x.atalho) + '"></label>' +
    '<label><span class="cnv-rot">Vale para</span><select class="campo" id="cnvPc"><option value="">Todos os condomínios</option>' + (x.codigo && !nomeCondo(x.codigo) || x.codigo === 'AURO' ? '<option value="' + esc(x.codigo) + '" selected>' + esc(x.codigo) + '</option>' : '') + cnvOpCondo(x.codigo) + '</select></label>' +
    '<label><span class="cnv-rot">Texto</span><textarea class="campo" id="cnvPt" rows="6" maxlength="3000">' + esc(x.texto) + '</textarea></label><div><span class="cnv-rot">Incluir</span><div class="cnv-bts">' + ['saudação', 'nome', 'unidade', 'condomínio', 'atendente'].map(function (k) { return '<button type="button" class="cnv-modo" data-in="[' + k + ']">' + k + '</button>'; }).join('') + cnvDitar('cnvPm') + '</div></div>' + CNV_ERR +
    '<div class="cnv-bts"><button class="cnv-bt cheio" id="cnvPs">Salvar</button>' + (nova ? '' : '<button class="cnv-bt" id="cnvPx">Apagar</button>') + '</div>', function (r) {
    var g = function (i) { return r.querySelector('#' + i); }, fim = function (q, dito) { if (!q.ok) return cnvAviso(r, q.mensagem); CNV.resp = q.respostas; cnvAjustarProntas(); avisar(dito); };
    if (g('cnvPm')) ligarMicrofone(g('cnvPm'), g('cnvPt'), { max: 3000, rot: 'Ditar o texto' });
    r.addEventListener('click', function (e) {
      var b = e.target.closest('[data-in]'), t = g('cnvPt'); if (b) { var i = t.selectionStart, k = b.getAttribute('data-in'); t.value = t.value.slice(0, i) + k + t.value.slice(t.selectionEnd); t.focus(); t.selectionStart = t.selectionEnd = i + k.length; }
      if (e.target.closest('#cnvPs')) gravar('conversas.respostaSalvar', { rid: x.id, nome: g('cnvPn').value, atalho: g('cnvPa').value, texto: t.value, codigo: g('cnvPc').value }).then(function (q) { fim(q, 'Resposta salva.'); });
      if (e.target.closest('#cnvPx')) { if (!conf) { conf = true; g('cnvPx').textContent = 'Toque de novo para apagar'; return; } gravar('conversas.respostaApagar', { rid: x.id }).then(function (q) { fim(q, 'Resposta apagada.'); }); }
    });
  });
}
function cnvSugerir(t) {
  var box = cnvEl('.cnv-sug'), c = cnvSel(); if (!box) return;
  var m = CNV.modo === 'msg' && document.activeElement === t && /(?:^|\s)\/([^\s\/]*)$/.exec(t.value.slice(0, t.selectionStart));
  if (!m) { box.hidden = true; CNV.sug = null; return; }
  if (!CNV.pag[c.codigo || ''] && c.codigo && CNV.pagLendo !== c.codigo) { CNV.pagLendo = c.codigo; cnvPagina(c).then(function () { if ($('cnvTexto') === t) cnvSugerir(t); }); }
  var q = cnvLimpo(m[1]), l = cnvMinhas(c).concat(CNV.pag[c.codigo || ''] || []).filter(function (x) { return !q || x.atalho.indexOf(q) === 0 || cnvLimpo(x.nome).indexOf(q) >= 0; }).slice(0, 6);
  CNV.sug = l.length ? { l: l, i: 0 } : null; cnvSugPinta();
}
function cnvSugPinta() {
  var box = cnvEl('.cnv-sug'), s = CNV.sug; box.hidden = !s; if (!s) return;
  box.innerHTML = s.l.map(function (x, i) { return '<button type="button" class="cnv-op cnv-rp" data-s="' + i + '" aria-pressed="' + (i === s.i) + '"><b>' + esc(x.nome) + '</b><i>/' + esc(x.atalho) + '</i><small>' + esc(x.resumo || x.texto) + '</small></button>'; }).join('');
  if (!box._ok) { box._ok = 1; box.addEventListener('mousedown', function (e) { e.preventDefault(); }); box.addEventListener('click', function (e) { var b = e.target.closest('[data-s]'); if (b) { var x = CNV.sug.l[+b.getAttribute('data-s')]; CNV.sug = null; box.hidden = true; cnvUsar(x, true); } }); }
}
function cnvSugTecla(e) {
  var s = CNV.sug, k = e.key; if (!s || e.ctrlKey || e.metaKey) return false;
  if (k === 'ArrowDown' || k === 'ArrowUp') s.i = (s.i + (k === 'ArrowDown' ? 1 : s.l.length - 1)) % s.l.length;
  else if (k === 'Enter' || k === 'Tab') { var x = s.l[s.i]; e.preventDefault(); CNV.sug = null; cnvEl('.cnv-sug').hidden = true; cnvUsar(x, true); return true; }
  else if (k === 'Escape') CNV.sug = null; else return false;
  e.preventDefault(); e.stopPropagation(); cnvSugPinta(); return true;
}

/* ---- enviar mais tarde ---- */
function cnvProgHtml(c) {
  var p = c && c.programada; if (!p) return '';
  var tit = p.erro ? 'Não saiu. ' + p.erro : p.segurada ? 'Segurada: a pessoa escreveu antes' : 'Programada para ' + cnvDiaHora(p.para);
  return '<div class="cnv-m saiu prog' + (p.erro ? ' mal' : '') + '"><div class="rot">' + CNI.relogio + esc(tit) + '</div><p class="tx">' + cnvTexto(p.texto) + '</p><div class="pe">' + esc(p.autorNome) + (p.segurar && !p.segurada && !p.erro ? ', espera se a pessoa escrever antes' : '') + '</div><div class="cnv-bts"><button class="cnv-bt verde" data-cnv="progJa">Enviar agora</button><button class="cnv-bt" data-cnv="progEditar">Editar</button><button class="cnv-bt" data-cnv="progNao">Cancelar</button></div></div>';
}
function cnvProgJa() { var c = cnvSel(), tx = c.programada.texto; cnvAplicar('agendaCancelar', {}).then(function (r) { if (r.ok) cnvFila('conversas.enviar', { id: c.id, texto: tx }, { tipo: 'texto', texto: tx }); }); }
function cnvAgendarEnvio(p) {
  var c = cnvSel(), t = $('cnvTexto'), lim = new Date(c.janelaAte), q = new Date(), tx = p ? p.texto : t.value.trim(); q.setHours(8, 0, 0, 0); if (q <= new Date()) q.setDate(q.getDate() + 1);
  if (q >= lim) q = new Date(Math.max(Date.now() + 600000, Math.min(lim - 600000, Date.now() + 3600000)));
  if (p && !p.segurada && !p.erro) q = new Date(p.para);
  var iso = cnvIsoLocal(q);
  cnvJan('Enviar mais tarde', cnvNome(c), '<label><span class="cnv-rot">Mensagem</span><textarea class="campo" id="cnvAt" rows="4" maxlength="4000">' + esc(tx) + '</textarea></label><div class="cnv-2"><label><span class="cnv-rot">Dia</span><input type="date" class="campo" id="cnvAd" value="' + iso.slice(0, 10) + '"></label><label><span class="cnv-rot">Hora</span><input type="time" class="campo" id="cnvAh" value="' + iso.slice(11) + '"></label></div>' +
    '<p style="margin:0;color:var(--suave2)">Pelo prazo de 24 horas da Meta, até ' + cnvDiaHora(lim) + '.</p><label class="cnv-chk"><input type="checkbox" id="cnvAs"' + (!p || p.segurar ? ' checked' : '') + '> Se o morador escrever antes, segurar o envio e me avisar</label>' + CNV_ERR + '<div class="cnv-bts"><button class="cnv-bt cheio" id="cnvAg">Programar o envio</button></div>', function (r) {
    r.querySelector('#cnvAg').addEventListener('click', function () {
      var d = r.querySelector('#cnvAd').value, h = r.querySelector('#cnvAh').value, w = new Date(d + 'T' + h), x = r.querySelector('#cnvAt').value.trim();
      if (!cnvAviso(r, !x ? 'Escreva a mensagem.' : !d || !h || isNaN(w) ? 'Escolha o dia e a hora.' : w <= new Date() ? 'Esse horário já passou.' : w >= lim ? 'Escolha um horário antes de ' + cnvDiaHora(lim) + '.' : '')) return;
      gravar('conversas.agendar', { id: c.id, texto: x, para: w.toISOString(), segurar: r.querySelector('#cnvAs').checked }).then(function (q) {
        if (!q.ok) return cnvAviso(r, q.mensagem); fecharCamadas(); cnvPor(q.conversa); if (!p) cnvLimparTexto(); cnvPintarLista(); cnvPintarCab(); cnvAgendar(true); cnvDigitou(); avisar('Programada para ' + cnvDiaHora(w) + '.');
      });
    });
  });
}

/* ---- urgências, reações ---- */
function cnvUrgPalavras() {
  var l = CNV.urg.map(function (x) { return Object.assign({}, x); }), li = function (x) { return '<div class="cnv-uw"><label class="cnv-chk"><input type="checkbox" data-u="ligada"' + (x.ligada ? ' checked' : '') + ' aria-label="Ligada"></label><div><input class="campo" data-u="nome" maxlength="40" placeholder="Assunto" aria-label="Assunto" value="' + esc(x.nome) + '"><textarea class="campo" data-u="palavras" rows="2" placeholder="Palavras, separadas por vírgula" aria-label="Palavras">' + esc(x.palavras) + '</textarea></div></div>'; };
  cnvJan('Palavras de urgência', 'Mensagem com uma delas sobe na lista, em vermelho. O app compara palavras, não entende o sentido', '<div class="cnv-ops" id="cnvUl">' + l.map(li).join('') + '</div>' + CNV_ERR + '<div class="cnv-bts"><button class="cnv-bt" id="cnvUm">Outro assunto</button><button class="cnv-bt cheio" id="cnvUs">Salvar</button></div>', function (r) {
    r.querySelector('#cnvUm').addEventListener('click', function () { l.push({}); r.querySelector('#cnvUl').insertAdjacentHTML('beforeend', li({ nome: '', palavras: '', ligada: true })); });
    r.querySelector('#cnvUs').addEventListener('click', function () {
      var n = Array.prototype.map.call(r.querySelectorAll('.cnv-uw'), function (d, i) { var g = function (k) { return d.querySelector('[data-u="' + k + '"]'); }; return { id: l[i].id, nome: g('nome').value.trim(), palavras: g('palavras').value.trim(), ligada: g('ligada').checked }; }).filter(function (x) { return x.nome || x.palavras; });
      gravar('conversas.urgenciasSalvar', { lista: n }).then(function (q) { if (!q.ok) return cnvAviso(r, q.mensagem); CNV.urg = q.urgencias; fecharCamadas(); avisar('Palavras salvas.'); });
    });
  });
}
function cnvReagir(b, id) {
  var m = cnvMsg(id), conv = CNV.sel; if (!m || !b) return;
  cnvMenu(b, '<div class="cnv-emo">' + ['👍', '🙏', '❤️', '😊', '👏', '✅'].map(function (x) { return '<button data-a="' + x + '" aria-label="Reagir com ' + x + '">' + x + '</button>'; }).join('') + '</div>' + (m.reacaoNossa ? cnvItem('-', 'Tirar a minha reação') : ''), function (x) {
    gravar('conversas.reagir', { id: conv, msg: id, emoji: x === '-' ? '' : x }).then(function (r) { if (!r.ok) return avisar(r.mensagem, true); cnvJuntar(conv, [r.mensagem]); if (CNV.sel === conv) cnvPintarMsgs(); });
  });
}

/* ---- ligação ---- */
function cnvTelefone(b) {
  var c = cnvSel(), n = String(c.telefone || '').replace(/\D/g, '');
  cnvMenu(b, (n ? '<a class="menu-item" href="tel:+' + n + '" data-a="ligar">Ligar para ' + esc(cnvFone(n)) + '</a>' + cnvItem('copiar', 'Copiar o número') : '') + cnvItem('rec', 'Registrar ligação recebida') + cnvItem('fez', 'Registrar ligação feita'), function (x) {
    if (x === 'copiar') navigator.clipboard.writeText('+' + n).then(function () { avisar('Número copiado.'); }, function () { avisar('Não consegui copiar.', true); });
    if (x === 'rec' || x === 'fez') cnvRegLigacao(c, x === 'fez');
  });
}
function cnvEscolheLigacao() {
  var ens = CNV.modoMotor === 'ensaio', cods = {}, base = [], seq = 0, tm = 0; Object.keys(CNV.mapa).forEach(function (k) { var c = CNV.mapa[k]; if (c.codigo) cods[c.codigo] = c.condominio; });
  cnvJan('Registrar ligação recebida', 'Quem ligou?', '<label><span class="cnv-rot">Condomínio</span><select class="campo" id="cnvLc"><option value="">Todos</option>' + (ens ? Object.keys(cods).map(function (k) { return '<option value="' + esc(k) + '">' + esc(cods[k]) + '</option>'; }).join('') : cnvOpCondo('')) + '</select></label><label><span class="cnv-rot">Nome, unidade, telefone ou empresa</span><input type="search" class="campo" id="cnvLb" autocomplete="off"></label><div class="cnv-ops" id="cnvLr"></div><div class="cnv-bts"><button class="cnv-bt claro" id="cnvLs">Pessoa sem cadastro</button></div>', function (r) {
    var g = function (i) { return r.querySelector('#' + i); }, l = [], pinta = function () {
      var q = cnvLimpo(g('cnvLb').value).trim(), dig = q.replace(/\D/g, ''), cod = g('cnvLc').value, tem = {};
      l = Object.keys(CNV.mapa).map(function (k) { return CNV.mapa[k]; }).filter(function (c) { return (!cod || c.codigo === cod) && (!q || q.split(/\s+/).every(function (p) { return cnvLimpo([cnvNome(c), c.unidade, c.empresa, c.condominio].join(' ')).indexOf(p) >= 0; }) || (dig.length >= 4 && String(c.telefone).indexOf(dig) >= 0)); }).sort(function (a, b) { return ((a.ultima || {}).quando || '') < ((b.ultima || {}).quando || '') ? 1 : -1; });
      l.forEach(function (c) { tem[String(c.telefone).slice(-8)] = 1; }); l = l.concat(q ? base.filter(function (k) { return k.telefone && !tem[String(k.telefone).slice(-8)]; }) : []).slice(0, 5);
      g('cnvLr').innerHTML = l.map(function (c, i) { return '<button class="cnv-op" data-i="' + i + '"><b>' + esc(cnvNome(c)) + '</b><small>' + esc([c.unidade || c.empresa, c.condominio].filter(Boolean).join(' - ') || cnvFone(c.telefone)) + '</small></button>'; }).join('') || '<p style="margin:0">Ninguém encontrado.' + (cod ? ' Tente em todos os condomínios.' : '') + '</p>';
    }, busca = function () { base = []; pinta(); clearTimeout(tm); var v = g('cnvLb').value.trim(), n = ++seq; if (ens || v.length < 2) return; tm = setTimeout(function () { api('conversas.buscarContato', { q: v, codigo: g('cnvLc').value }).then(function (x) { if (n === seq && x.ok) { base = x.contatos || []; pinta(); } }); }, 350); };
    g('cnvLb').addEventListener('input', busca); g('cnvLc').addEventListener('change', busca); pinta();
    g('cnvLr').addEventListener('click', function (e) { var b = e.target.closest('[data-i]'); if (b) cnvRegLigacao(l[+b.getAttribute('data-i')], false); });
    g('cnvLs').addEventListener('click', function () { var v = g('cnvLb').value.trim(), so = /^[\d\s()+-]+$/.test(v); cnvRegLigacao({ novo: true, nome: so ? '' : v, telefone: so ? v : '' }, false); });
  });
}
function cnvRegLigacao(c, feita) {
  var nov = c.novo;
  cnvJan(feita ? 'Registrar ligação feita' : 'Registrar ligação recebida', nov ? 'Pessoa sem cadastro' : cnvNome(c), (nov ? '<label><span class="cnv-rot">Nome</span><input class="campo" id="cnvGn" maxlength="80" value="' + esc(c.nome) + '"></label><label><span class="cnv-rot">Telefone com DDD</span><input type="tel" class="campo" id="cnvGt" value="' + esc(c.telefone) + '"></label>' : '') +
    '<div><label class="cnv-rot" for="cnvGx">O que foi conversado</label><div class="cnv-cmic"><textarea class="campo" id="cnvGx" rows="4" maxlength="4000"></textarea>' + cnvDitar('cnvGm') + '</div></div><label><span class="cnv-rot">Quando</span><input type="datetime-local" class="campo" id="cnvGq" value="' + cnvIsoLocal(new Date()) + '"></label><p style="margin:0;color:var(--suave2)">Nada é enviado para a pessoa.' + (feita ? '' : ' A conversa fica em "Por nós".') + '</p>' + CNV_ERR + '<div class="cnv-bts"><button class="cnv-bt cheio" id="cnvGs">Registrar</button></div>', function (r) {
    var g = function (i) { return r.querySelector('#' + i); }; if (g('cnvGm')) ligarMicrofone(g('cnvGm'), g('cnvGx'), { max: 4000, rot: 'Ditar' });
    g('cnvGs').addEventListener('click', function () {
      if (!cnvAviso(r, !g('cnvGx').value.trim() ? 'Conte o que foi conversado.' : '')) return;
      var d = { texto: g('cnvGx').value.trim(), feita: !!feita }, q = new Date(g('cnvGq').value); if (!isNaN(q) && Date.now() - q > 60000) d.quando = q.toISOString(); else if (q > new Date()) return cnvAviso(r, 'A ligação não pode ser no futuro.');
      if (c.id) d.id = c.id; else { d.telefone = nov ? g('cnvGt').value : c.telefone; d.nome = nov ? g('cnvGn').value : c.nome; d.vinculoId = c.vinculoId; }
      gravar('conversas.ligacao', d).then(function (x) { if (!x.ok) return cnvAviso(r, x.mensagem); fecharCamadas(); cnvPor(x.conversa); cnvJuntar(x.conversa.id, [x.mensagem]); cnvPintarLista(); if (CNV.sel === x.conversa.id) { cnvPintarCab(); cnvPintarMsgs(true); cnvPintarContato(); } else cnvAbrir(x.conversa.id); avisar('Ligação registrada.'); });
    });
  });
}

/* ---- contato: chamar de, tipo, notas, unidade ---- */
function cnvVerFicha(b, q) {
  var f = CNV.ficha[CNV.sel] || {};
  if (q === 'emails') return cnvMenu(b, (f.emails || []).map(function (e) { return cnvItem(e, 'Copiar ' + e); }).join(''), function (e) { navigator.clipboard.writeText(e).then(function () { avisar('E-mail copiado.'); }, function () { avisar(e); }); });
  cnvJan('Notificações da unidade', cnvOnde(cnvSel()), '<div class="cnv-ops">' + (f.notificacoes || []).map(function (n) { return '<div class="cnv-op"><b>' + esc(n.tipo) + '</b><small>' + esc([n.assunto, n.quando && new Date(n.quando).toLocaleDateString('pt-BR')].filter(Boolean).join(', ')) + '</small></div>'; }).join('') + '</div>');
}
function cnvPedir(tit, sub, rot, val, max, longo, fn) {
  cnvJan(tit, sub, '<div><label class="cnv-rot" for="cnvYv">' + rot + '</label>' + (longo ? '<div class="cnv-cmic"><textarea class="campo" id="cnvYv" rows="3" maxlength="' + max + '">' + esc(val) + '</textarea>' + cnvDitar('cnvYm') + '</div>' : '<input class="campo" id="cnvYv" maxlength="' + max + '" value="' + esc(val) + '">') + '</div><div class="cnv-bts"><button class="cnv-bt cheio" id="cnvYs">Salvar</button></div>', function (r) {
    var m = r.querySelector('#cnvYm'); if (m) ligarMicrofone(m, r.querySelector('#cnvYv'), { max: max, rot: 'Ditar' });
    r.querySelector('#cnvYs').addEventListener('click', function () { fn(r.querySelector('#cnvYv').value.trim()).then(function (x) { if (x && x.ok) fecharCamadas(); }); });
  });
}
function cnvChamarDe() { var c = cnvSel(); cnvPedir('Chamar de', 'Como a pessoa gosta de ser chamada. Não aparece em PDF', 'Nome', c.chamarDe || cnvTrata(c), 40, false, function (v) { return cnvAplicar('contatoMudar', { id: c.id, chamarDe: v }, 'Salvo.'); }); }
function cnvNotaContato(nid) { var c = cnvSel(), n = (c.notas || []).filter(function (x) { return x.id === nid; })[0]; cnvPedir(n ? 'Editar nota' : 'Nova nota', 'Só a equipe vê. Não entra em PDF', 'Nota sobre ' + esc(cnvTrata(c) || 'a pessoa'), n ? n.texto : '', 500, true, function (v) { return cnvAplicar('contatoMudar', { id: c.id, nid: nid || undefined, nota: v }, 'Nota salva.'); }); }
function cnvApagaNota(nid) { var c = cnvSel(), n = (c.notas || []).filter(function (x) { return x.id === nid; })[0]; if (n) cnvAplicar('contatoMudar', { apagar: nid }, 'Nota apagada.', function () { cnvAplicar('contatoMudar', { id: c.id, nota: n.texto }); }); }
function cnvMaisTipo(b) {
  var c = cnvSel(); if (!c.conhecido) return cnvCadastrar();
  if (c.tipo) return cnvMenu(b, cnvItem('t', 'Trocar o tipo, no cadastro'), cnvCadNovo);
  cnvMenu(b, c.prestador ? cnvItem('n', 'Não é prestador') : cnvItem('p', 'Também é prestador'), function (x) {
    if (x === 'n') return cnvAplicar('contatoMudar', { prestador: false }, 'Tipo atualizado.');
    cnvPedir('Também é prestador', cnvNome(c), 'Empresa ou serviço', '', 80, false, function (v) { return cnvAplicar('contatoMudar', { id: c.id, prestador: true, empresa: v }, 'Tipo atualizado.'); });
  });
}
function cnvMaisUnidade() {
  var c = cnvSel(); if (!c.conhecido) return cnvCadastrar();
  var un = null, l = [], seq = 0, tm = 0;
  cnvJan('Mais uma unidade', cnvNome(c), '<label><span class="cnv-rot">Condomínio</span><select class="campo" id="cnvWc"><option value="">Escolha</option>' + cnvOpCondo(c.codigo) + '</select></label><label><span class="cnv-rot">Número da unidade</span><input class="campo" inputmode="numeric" id="cnvWu" autocomplete="off"></label><div class="cnv-ops" id="cnvWl"></div><label><span class="cnv-rot">Vínculo</span><select class="campo" id="cnvWv"><option value="">Não sei</option><option>Mora</option><option>Dono</option><option>Mora e é dono</option><option>Inquilino</option></select></label>' + CNV_ERR + '<div class="cnv-bts"><button class="cnv-bt cheio" id="cnvWs">Salvar</button></div>', function (r) {
    var g = function (i) { return r.querySelector('#' + i); }, busca = function () {
      un = null; clearTimeout(tm); var cod = g('cnvWc').value, q = g('cnvWu').value.replace(/\D/g, ''), n = ++seq; if (!cod || !q) { g('cnvWl').innerHTML = ''; return; }
      tm = setTimeout(function () { api('tarefas.unidadesBuscar', { codigo: cod, q: q }).then(function (x) {
        if (n !== seq) return; l = x.unidades || [];
        g('cnvWl').innerHTML = l.slice(0, 8).map(function (u, i) { return '<button type="button" class="cnv-op" data-u="' + i + '" aria-pressed="false">AP ' + esc(String(u.unidade).replace(/^AP\s*/i, '')) + (u.torre ? ', Torre ' + esc(u.torre) : '') + '</button>'; }).join('') || '<p style="margin:0">Esta unidade não está na lista do condomínio.</p>';
      }); }, 300);
    };
    g('cnvWc').addEventListener('change', busca); g('cnvWu').addEventListener('input', busca);
    g('cnvWl').addEventListener('click', function (e) { var b = e.target.closest('[data-u]'); if (!b) return; un = l[+b.getAttribute('data-u')]; Array.prototype.forEach.call(g('cnvWl').children, function (x) { x.setAttribute('aria-pressed', x === b); }); });
    g('cnvWs').addEventListener('click', function () { if (cnvAviso(r, un ? '' : 'Escolha a unidade na lista.')) cnvAplicar('unidadeMais', { id: c.id, idUnidade: un.id, vinculo: g('cnvWv').value }, 'Unidade incluída. Toque nela para mudar o assunto.').then(function (x) { if (x.ok) fecharCamadas(); }); });
  });
}

/* ---- escolher mensagens e arquivos ---- */
function cnvEscolha(l, marcada, extra) {
  return '<div class="cnv-ops cnv-esq">' + l.map(function (m) {
    var k = CNV.midia[m.id], im = m.tipo === 'foto' && k && k.url;
    return '<div class="cnv-esi"><label class="cnv-chk"><input type="checkbox" data-m="' + esc(m.id) + '"' + (m.id === marcada ? ' checked' : '') + '>' + (m.arquivo ? (im ? '<img src="' + k.url + '" alt="">' : '<span class="ic">' + CNI[{ foto: 'foto', video: 'play', audio: 'mic' }[m.tipo] || 'doc'] + '</span>') : '') + '<span>' + esc((m.arquivo && m.tipo !== 'foto' && m.arquivo.nome) || cnvCurto(m)) + '<small>' + (m.sentido === 'entrou' ? 'Morador' : 'Nós') + ', ' + cnvDia(m.quando).toLowerCase() + ', ' + cnvHora(m.quando) + (m.salvo ? ', já salvo' : '') + '</small></span></label>' + (extra ? extra(m) : '') + '</div>';
  }).join('') + '</div>';
}
function cnvMarcadas(r) { return Array.prototype.filter.call(r.querySelectorAll('[data-m]'), function (x) { return x.checked; }).map(function (x) { return x.getAttribute('data-m'); }); }
function cnvTodas(r) { var l = r.querySelectorAll('[data-m]'), v = !Array.prototype.every.call(l, function (x) { return x.checked; }); Array.prototype.forEach.call(l, function (x) { x.checked = v; }); }
function cnvSalvarAnexos(so) {
  var c = cnvSel(), g = CNV.msgs[c.id], l = ((g && g.l) || []).filter(function (m) { return m.arquivo && m.arquivo.estado === 'pronto' && !m.tmp; }).reverse();
  if (!l.length) return cnvJan('Salvar anexos', cnvNome(c), '<p style="margin:0">Esta conversa ainda não tem arquivos.</p>');
  if (!c.unidade) return avisar('Escolha antes a unidade do assunto.', true);
  var tema = 'cadastro';
  cnvJan('Salvar anexos', 'Na pasta da unidade', '<div class="cnv-bts"><button class="cnv-bt" id="cnvSt">Marcar todos</button></div>' + cnvEscolha(l, so) + (g.temMais ? '<small>Arquivos mais antigos: toque em "Ver mais antigas" na conversa.</small>' : '') +
    '<div><span class="cnv-rot">Tema</span><div class="cnv-bts" id="cnvSk">' + [['cadastro', 'Cadastro'], ['reforma', 'Plano de reforma'], ['outro', 'Outro']].map(function (x) { return '<button type="button" class="cnv-modo" data-k="' + x[0] + '" aria-pressed="' + (x[0] === tema) + '">' + x[1] + '</button>'; }).join('') + '</div></div><label><span class="cnv-rot" id="cnvSr">Documento</span><input class="campo" id="cnvSa" maxlength="80" placeholder="Ex.: contrato de locação"></label><div class="cnv-2"><div><span class="cnv-rot">Unidade</span><p class="cnv-v">' + esc(c.unidade) + '</p></div><label><span class="cnv-rot">Data</span><input type="date" class="campo" id="cnvSd" value="' + cnvIsoLocal(new Date()).slice(0, 10) + '"></label></div><div class="cnv-onde" id="cnvSo"></div>' + CNV_ERR + '<div class="cnv-bts"><button class="cnv-bt cheio" id="cnvSs">Salvar</button></div>', function (r) {
    var q = function (i) { return r.querySelector('#' + i); }, lim = function (t) { return t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toUpperCase().replace(/[^A-Z0-9 \-]+/g, ' ').replace(/ +/g, ' ').trim(); }, pinta = function () {
      var d = q('cnvSd').value, un = lim(c.unidade.replace(/,/g, '')), as = lim((tema === 'reforma' ? 'Plano de reforma ' : '') + q('cnvSa').value) || '...';
      q('cnvSo').innerHTML = '<small>Vai para</small>' + esc(['UNIDADES', un, { cadastro: 'CADASTRO', reforma: 'REFORMAS > ' + d.slice(0, 7), outro: 'OUTROS' }[tema]].join(' > ')) + '<small>Com o nome</small>' + esc([c.codigo, { cadastro: 'CADASTRO', reforma: 'REFORMA', outro: 'OUTROS' }[tema], un + ' ' + as, d.replace(/-/g, '')].join(' - '));
    };
    r.addEventListener('input', pinta); pinta(); q('cnvSt').addEventListener('click', function () { cnvTodas(r); });
    q('cnvSk').addEventListener('click', function (e) { var b = e.target.closest('[data-k]'); if (!b) return; tema = b.getAttribute('data-k'); Array.prototype.forEach.call(b.parentNode.children, function (x) { x.setAttribute('aria-pressed', x === b); }); q('cnvSr').textContent = tema === 'reforma' ? 'Detalhe, se quiser' : 'Documento'; pinta(); });
    q('cnvSs').addEventListener('click', function () {
      var ms = cnvMarcadas(r); if (!cnvAviso(r, !ms.length ? 'Marque pelo menos um arquivo.' : tema !== 'reforma' && !q('cnvSa').value.trim() ? 'Escreva qual é o documento.' : !q('cnvSd').value ? 'Escolha a data.' : '')) return;
      gravar('conversas.salvarAnexos', { id: c.id, msgs: ms, tema: tema, assunto: q('cnvSa').value, data: q('cnvSd').value }).then(function (x) {
        if (!x.ok) return cnvAviso(r, x.mensagem);
        x.salvas.forEach(function (id, i) { var m = (CNV.msgs[c.id].l.filter(function (y) { return y.id === id; })[0] || {}); m.salvo = x.nomes[i]; }); if (CNV.sel === c.id) cnvPintarMsgs(); cnvAgendar(true);
        cnvJan(x.nomes.length > 1 ? x.nomes.length + ' anexos salvos' : 'Anexo salvo', x.simulado ? 'Ensaio: nada foi gravado no Drive' : x.pasta, (x.simulado ? '<p style="margin:0">Na conversa de verdade ficaria em ' + esc(x.pasta) + '.</p>' : '') + '<div class="cnv-ops">' + x.nomes.map(function (n) { return '<div class="cnv-op">' + esc(n) + '</div>'; }).join('') + '</div>' + (x.link ? '<div class="cnv-bts"><a class="cnv-bt" target="_blank" rel="noopener noreferrer" href="' + esc(x.link) + '">Abrir a pasta</a></div>' : ''));
      });
    });
  });
}
function cnvLevar(tid, nova, so) {
  var c = cnvSel(), ts = (c.tarefas || []).filter(function (t) { return !t.fim; }); if (!tid && !ts.length) return avisar('Crie ou ligue antes uma tarefa a esta conversa.', true);
  tid = tid || ts[ts.length - 1].id; var g = CNV.msgs[c.id], l = ((g && g.l) || []).filter(function (m) { return !m.tmp && ['nota', 'registro'].indexOf(m.tipo) < 0 && (m.levadas || []).indexOf(tid) < 0; }).slice(-30);
  if (!l.length) { fecharCamadas(); return; }
  var manut = function () { return ((c.tarefas || []).filter(function (t) { return t.id === tid; })[0] || {}).categoria === 'Manutenção'; };
  cnvJan('O que vai para a tarefa', 'Nada vai junto sem você marcar', (ts.length > 1 && !nova ? '<label><span class="cnv-rot">Tarefa</span><select class="campo" id="cnvVt">' + ts.map(function (t) { return '<option value="' + esc(t.id) + '"' + (t.id === tid ? ' selected' : '') + '>' + esc(t.titulo) + '</option>'; }).join('') + '</select></label>' : '<p style="margin:0"><b>' + esc((c.tarefas.filter(function (t) { return t.id === tid; })[0] || {}).titulo || tid) + '</b></p>') +
    '<div class="cnv-bts"><button class="cnv-bt" id="cnvVa">Marcar tudo</button></div>' + cnvEscolha(l, so, function (m) { return m.tipo === 'foto' ? '<select class="campo cnv-et" data-e="' + esc(m.id) + '" aria-label="Etapa da foto"' + (manut() ? '' : ' hidden') + '><option>Antes</option><option>Durante</option><option>Depois</option><option>Documento</option></select>' : ''; }) + '<p style="margin:0;color:var(--suave2)">Textos viram um andamento, com "Morador" no lugar do nome. Arquivos vão para Anexos.</p>' + CNV_ERR + '<div class="cnv-bts"><button class="cnv-bt cheio" id="cnvVs">Levar</button>' + (nova ? '<button class="cnv-bt" id="cnvVn">Não levar nada</button>' : '') + '</div>', function (r) {
    var q = function (i) { return r.querySelector('#' + i); };
    q('cnvVa').addEventListener('click', function () { cnvTodas(r); }); if (q('cnvVn')) q('cnvVn').addEventListener('click', fecharCamadas);
    if (q('cnvVt')) q('cnvVt').addEventListener('change', function () { tid = this.value; Array.prototype.forEach.call(r.querySelectorAll('[data-e]'), function (x) { x.hidden = !manut(); }); });
    q('cnvVs').addEventListener('click', function () {
      var ms = cnvMarcadas(r), et = {}; if (!cnvAviso(r, ms.length ? '' : 'Marque o que vai.')) return; if (manut()) Array.prototype.forEach.call(r.querySelectorAll('[data-e]'), function (x) { et[x.getAttribute('data-e')] = x.value; });
      cnvAplicar('levar', { id: c.id, tarefa: tid, msgs: ms, etapas: et }, CNV.modoMotor === 'ensaio' ? 'Levado para a tarefa do ensaio.' : 'Levado para a tarefa.').then(function (x) { if (x.ok) fecharCamadas(); });
    });
  });
}

/* ---- exportar em PDF ---- */
function cnvExportar() {
  var c = cnvSel(), g = CNV.msgs[c.id], l = ((g && g.l) || []).filter(function (m) { return !m.tmp && m.tipo !== 'registro'; }); if (!l.length) return avisar('Ainda não há mensagens para exportar.', true);
  var ops = function (s) { return l.map(function (m, i) { return '<option value="' + i + '"' + (i === s ? ' selected' : '') + '>' + esc(cnvDia(m.quando) + ', ' + cnvHora(m.quando) + ': ' + (m.tipo === 'nota' ? 'nota interna' : cnvCurto(m).slice(0, 40))) + '</option>'; }).join(''); };
  cnvJan('Exportar conversa', cnvNome(c), '<label><span class="cnv-rot">De</span><select class="campo" id="cnvEd">' + ops(0) + '</select></label><label><span class="cnv-rot">Até</span><select class="campo" id="cnvEa">' + ops(l.length - 1) + '</select></label>' + (g.temMais ? '<small>Para incluir mensagens mais antigas, toque antes em "Ver mais antigas" na conversa.</small>' : '') +
    '<label class="cnv-chk"><input type="checkbox" id="cnvEf" checked> Mostrar as fotos</label><label class="cnv-chk"><input type="checkbox" id="cnvEn"> Incluir as notas internas da equipe</label><p style="margin:0;color:var(--suave2)">As notas do contato e o "Chamar de" nunca entram no PDF.</p>' + CNV_ERR + '<div class="cnv-bts"><button class="cnv-bt cheio" id="cnvEv"></button></div>', function (r) {
    var q = function (i) { return r.querySelector('#' + i); }, sel = function () { return [+q('cnvEd').value, +q('cnvEa').value]; }, pinta = function () { var s = sel(), n = l.slice(s[0], s[1] + 1).filter(function (m) { return q('cnvEn').checked || m.tipo !== 'nota'; }).length; q('cnvEv').textContent = 'Ver o relatório (' + n + (n === 1 ? ' mensagem)' : ' mensagens)'); q('cnvEv').disabled = !n; };
    r.addEventListener('change', pinta); pinta();
    q('cnvEv').addEventListener('click', function () { var s = sel(); if (cnvAviso(r, s[0] > s[1] ? '"De" precisa vir antes de "Até".' : '')) cnvPdfVer({ tipo: 'conversa', de: l[s[0]].id, ate: l[s[1]].id, fotos: q('cnvEf').checked, notas: q('cnvEn').checked }); });
  });
}
function cnvPdfVer(d) {
  var c = cnvSel(); d.id = c.id; GV.origem = null;
  api('conversas.exportar', Object.assign({ previa: true }, d)).then(function (x) {
    if (!x.ok) return avisar(x.mensagem, true); if (!cnvAberto() || CNV.sel !== c.id) return;
    cnvJan('Conferir antes de exportar', x.nome, '<iframe class="cnv-folhaA4" sandbox="" title="Relatório"></iframe><div class="cnv-bts"><button class="cnv-bt cheio" data-x="0">Baixar o PDF</button>' + (x.podePasta ? '<button class="cnv-bt" data-x="1">Salvar na pasta da unidade</button>' : '') + '</div>' + (x.podePasta ? '<small>Pasta: ' + esc(x.pasta) + '</small>' : '') + CNV_ERR, function (r) {
      r.querySelector('iframe').srcdoc = x.html.replace('<style>', '<style>body{padding:14px!important}');
      r.addEventListener('click', function (e) {
        var b = e.target.closest('[data-x]'); if (!b) return;
        gravar('conversas.exportar', Object.assign({ pasta: b.getAttribute('data-x') === '1' }, d)).then(function (y) {
          if (!y.ok) return cnvAviso(r, y.mensagem); fecharCamadas(); cnvAgendar(true);
          if (y.link) return avisar('PDF salvo na pasta da unidade.', false, { rotulo: 'Abrir', seg: 9, fn: function () { window.open(y.link, '_blank', 'noopener'); } });
          var a = document.createElement('a'); a.href = URL.createObjectURL(b64ParaBlob(y.dados, 'application/pdf')); a.download = y.nome; document.body.appendChild(a); a.click(); a.remove(); avisar('PDF baixado.');
        });
      });
    });
  });
}
document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('[data-cnv]'); if (b && !b.disabled && modAtual === 'conversas') cnvToque(b.getAttribute('data-cnv'), b); });
document.addEventListener('input', function (e) { if (e.target.id === 'cnvBusca') cnvBuscar(e.target.value); if (e.target.id === 'cnvTexto') cnvDigitou(); });
document.addEventListener('change', function (e) { if (e.target.id === 'cnvLtUn') { CNV.lt.un = e.target.value; cnvPintarContato(); } });
document.addEventListener('keydown', function (e) { if (e.target.id === 'cnvTexto' && cnvSugTecla(e)) return; if (e.target.id === 'cnvTexto' && e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); cnvEnviar(); } });
document.addEventListener('load', function (e) { var el = e.target.closest && e.target.closest('.cnv-msgs'); if (el && CNV.noFim) el.scrollTop = el.scrollHeight; }, true); // a foto abriu: continua no fim da conversa
document.addEventListener('scroll', function (e) { var el = e.target; if (el.classList && el.classList.contains('cnv-msgs')) CNV.noFim = el.scrollHeight - el.scrollTop - el.clientHeight < 120; }, true);
document.addEventListener('visibilitychange', function () { if (!document.hidden && cnvAberto()) { cnvLer(); cnvAgendar(true); } });
