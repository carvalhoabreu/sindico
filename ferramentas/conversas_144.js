
/* ================= Conversas (v1.144) =================
   Mensagens do WhatsApp dentro do app (motor: Conversas.gs). O site só fala com o motor: token da Meta e banco ficam no servidor.
   Modo "ensaio": pessoas fictícias, nada sai do app. Situação muda sozinha no motor; aqui só se mostra. */
var CNV = { mapa: {}, msgs: {}, filtro: 'entrada', com: '', condo: '', ordem: 'recentes', q: '', achados: {}, sel: null, modo: 'msg', rasc: {}, cita: null, det: true, fila: {}, midia: {}, tmp: 0 };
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
  if (c.falhou) return { t: 'Mensagem não entregue' + com, mal: true };
  if (c.situacao === 'nos') return { t: 'Esperando por nós ' + cnvTempo(cnvEspera(c)) + com };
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
  CNV.modoMotor = r.modo; CNV.eu = r.eu; CNV.equipe = r.equipe || []; CNV.modelos = r.modelos || []; CNV.avisoModelos = r.avisoModelos || ''; CNV.cortado = r.cortado; CNV.ate = r.ate;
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
    if (CNV.ordem === 'espera') { var d = cnvEspera(b) - cnvEspera(a); if (d) return d; }
    return quando(a) < quando(b) ? 1 : -1;
  });
}
function cnvPintar() { cnvPintarTopo(); cnvPintarLista(); cnvPintarConversa(); }
function cnvPintarTopo() {
  var ens = CNV.modoMotor === 'ensaio', b = function (a, ic, rot, on) { return '<button type="button" class="cnv-ico" data-cnv="' + a + '" aria-label="' + rot + '" title="' + rot + '" aria-pressed="' + !!on + '">' + CNI[ic] + '</button>'; };
  var tem = Object.keys(CNV.mapa).length;
  cnvEl('.cnv-lt').innerHTML = '<div class="cnv-lt-l"><h1>Conversas</h1>' + b('nova', 'nova', 'Nova conversa') + b('filtrar', 'filtro', 'Filtrar por condomínio', CNV.condo) +
    (CNV.equipe.length > 1 ? b('filtrarCom', 'pessoas', 'Filtrar por quem atende', CNV.com) : '') + b('ordenar', 'ordem', CNV.ordem === 'espera' ? 'Ordem: quem espera há mais tempo' : 'Ordem: mais recentes', CNV.ordem === 'espera') + '</div>' +
    '<label class="cnv-busca">' + CNI.lupa + '<span class="sr">Buscar conversa</span><input type="search" id="cnvBusca" placeholder="Buscar" autocomplete="off" value="' + esc(CNV.q) + '"></label>';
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
      (c.novas ? '<span class="cnv-nv" aria-label="' + c.novas + (c.novas > 1 ? ' novas' : ' nova') + '">' + c.novas + '</span>' : '') + cnvPonto(c) + '<time>' + (u.quando ? cnvDia(u.quando, 1) : '') + '</time></span>' +
      '<p class="un">' + esc(cnvOnde(c)) + '</p><p' + (c.novas ? ' class="novo"' : '') + '>' + esc(a || (u.sentido === 'saiu' ? 'Nós: ' : '') + (u.texto || 'Sem mensagens ainda')) + '</p><p class="est' + (e.mal ? ' mal' : '') + '">' + esc(e.t) + '</p></button>';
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
  var antes = CNV.sel; CNV.sel = id; CNV.modo = 'msg'; CNV.cita = null; CNV.mexeu = Date.now();
  var novo = !semHist && faixa() !== 'computador' && !antes; if (novo) CNV.hist = true; cnvUrl(id, novo);
  cnvPintarItens(); cnvPintarConversa(); cnvLer();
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
  var fim = c.situacao === 'feitas', on = cnvOnde(c), ic = function (a, i, r, cl) { return '<button type="button" class="cnv-ico' + (cl || '') + '" data-cnv="' + a + '" aria-label="' + r + '" title="' + r + '">' + CNI[i] + '</button>'; };
  el.innerHTML = '<div class="cnv-cab-1">' + ic('fechar', 'voltar', 'Voltar para a lista') + '<h2 title="' + esc(cnvNome(c) + (on ? ' - ' + on : '')) + '"><b>' + esc(cnvNome(c)) + '</b>' + (on ? ' - ' + esc(on) : '') + '</h2></div>' +
    '<div class="cnv-cab-2"><button type="button" class="cnv-sit" data-cnv="situacao" aria-haspopup="true">' + cnvPonto(c) + CNV_SIT[c.situacao] + CNI.abaixo + '</button>' +
    '<button type="button" class="cnv-com" data-cnv="com" aria-label="Quem atende: ' + esc(cnvPessoa(c.com) || 'ninguém ainda') + '">' + CNI.pessoas + esc(c.com ? (c.com === CNV.eu ? 'Você' : cnvPessoa(c.com)) : 'Ninguém') + '</button><span class="esp"></span>' +
    ic('contato', 'pessoa', 'Contato e tarefas') + (fim ? ic('reabrir', 'reabrir', 'Reabrir o atendimento') : ic('concluir', 'concluir', 'Concluir atendimento', ' ok')) + '</div>';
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
  var nota = m.tipo === 'nota', h = '<div class="cnv-m ' + (nota ? 'nota' : m.sentido) + (m.reacao ? ' com-rea' : '') + '" data-msg="' + esc(m.id) + '">';
  if (nota) h += '<div class="rot">Nota interna, só a equipe vê</div>';
  if (m.respondeA) h += '<div class="cit">' + esc(porId[m.respondeA] ? cnvCurto(porId[m.respondeA]) : 'Resposta a uma mensagem anterior') + '</div>';
  h += cnvArqHtml(m);
  if (m.tipo === 'localizacao' && m.lat) h += '<a class="cnv-arq" target="_blank" rel="noopener noreferrer" href="https://www.google.com/maps?q=' + Number(m.lat) + ',' + Number(m.lng) + '">Abrir a localização no mapa</a>';
  if (m.tipo === 'nao_suportado' && !m.texto) h += '<p class="tx">Mensagem que o app não sabe mostrar. Peça para a pessoa enviar de outro jeito.</p>';
  if (m.texto) h += '<p class="tx">' + cnvTexto(m.texto) + '</p>';
  var st = '';
  if (m.sentido === 'saiu') st = m.estado === 'enviando' ? CNI.espera + 'enviando' : m.estado === 'falhou' ? '' : '<span class="' + (m.estado === 'lida' ? 'lida' : '') + '" role="img" aria-label="' + ({ lida: 'Lida', entregue: 'Entregue' }[m.estado] || 'Enviada') + '" title="' + ({ lida: 'Lida', entregue: 'Entregue' }[m.estado] || 'Enviada') + '" style="display:inline-flex">' + (m.estado === 'lida' || m.estado === 'entregue' ? CNI.dois : CNI.um) + '</span>';
  h += '<div class="pe">' + cnvHora(m.quando) + (m.autorNome && m.sentido !== 'entrou' ? ', ' + esc(m.autorNome) : '') + (m.modelo ? ', texto modelo' : '') + st + '</div>';
  if (m.estado === 'falhou') h += '<div class="pe falha">Não foi entregue. ' + esc(m.erro || '') + '</div>' + (m.refazer ? '<div class="cnv-bts" style="margin:.3em 0"><button class="cnv-bt claro" data-cnv="refazer" data-id="' + esc(m.id) + '">Tentar de novo</button><button class="cnv-bt claro" data-cnv="descartar" data-id="' + esc(m.id) + '">Descartar</button></div>' : '');
  if (m.reacao) h += '<span class="rea" aria-label="Reação ' + esc(m.reacao) + '">' + esc(m.reacao) + '</span>';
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
  }).join('') + (g.l.length ? '' : '<div class="cnv-vazio">Nenhuma mensagem ainda.</div>');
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
    '<button type="button" class="cnv-ico" data-cnv="emoji" aria-label="Emojis" title="Emojis">' + CNI.emoji + '</button></div>';
  if (cit && !nota) h += '<div class="cnv-cita"><span>Respondendo a: ' + esc(cnvCurto(cit)) + '</span><button type="button" class="cnv-ico" data-cnv="tirarCita" aria-label="Não citar">' + IC.fechar + '</button></div>';
  if (!nota && !ab) h += '<div class="cnv-aviso" style="border:0;border-radius:.7em">' + (c.janelaAte ? 'Passaram 24 horas desde a última mensagem da pessoa. Agora só dá para enviar um texto modelo.' : 'Para começar a conversa, envie um texto modelo.') + '<div class="cnv-bts"><button class="cnv-bt cheio" data-cnv="modelos">Escolher texto modelo</button></div></div>';
  else h += '<div class="cnv-esc"><textarea id="cnvTexto" maxlength="4000" aria-label="' + (nota ? 'Nota interna' : 'Mensagem') + '" placeholder="' + (nota ? 'Só a equipe vê' : c.tipo ? 'Escreva para a pessoa' : 'Escreva para o morador') + '"></textarea><div class="cnv-esc-b">' +
    (nota ? '' : '<button type="button" class="cnv-ico" data-cnv="anexar" aria-label="Anexar" title="Anexar">' + CNI.clipe + '</button>') +
    '<button type="button" class="cnv-ico cnv-env" data-cnv="enviar" aria-label="' + (nota ? 'Enviar nota interna' : 'Enviar mensagem') + '" title="' + (nota ? 'Enviar nota interna' : 'Enviar') + ' (Ctrl + Enter)">' + CNI.enviar + '</button></div></div>';
  h += '<div class="cnv-bts cnv-acoes"><button class="cnv-bt" data-cnv="tarefas">Tarefas</button><button class="cnv-bt" data-cnv="lembrar">Lembrar</button>' + (ens ? '<button class="cnv-bt claro" data-cnv="ensResponder">Responder como morador</button>' : '') + '</div>';
  el.innerHTML = h;
  var t = $('cnvTexto'); if (t) { t.value = CNV.rasc[c.id + CNV.modo] || ''; if (foco) t.focus(); }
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
function cnvLimparTexto() { var t = $('cnvTexto'); if (t) { t.value = ''; } CNV.rasc[CNV.sel + CNV.modo] = ''; }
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
function cnvInserir(x) { var t = $('cnvTexto'); if (!t) return; var i = t.selectionStart, f = t.selectionEnd; t.value = t.value.slice(0, i) + x + t.value.slice(f); t.focus(); t.selectionStart = t.selectionEnd = i + x.length; cnvGuardarRasc(); }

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
  cnvMenu(bt, '<div class="menu-vazio" style="white-space:normal;max-width:18em">' + esc(cnvEstado(c).t) + '.<br>' + txt + '</div>' + cnvItem('nos', 'Esperando por nós', c.situacao === 'nos') + cnvItem('eles', 'Esperando por eles', c.situacao === 'eles') + cnvItem('depois', 'Depois, com lembrete', c.situacao === 'depois') + cnvItem('feitas', 'Concluir atendimento', c.situacao === 'feitas'), function (a) {
    if (a === 'depois') return cnvLembrar(); if (a !== c.situacao) cnvSituacao(a);
  });
}
function cnvLembrar() {
  var d = function (n, h) { var x = new Date(); x.setDate(x.getDate() + n); x.setHours(h, 0, 0, 0); return x; }, seg = (8 - new Date().getDay()) % 7 || 7, z = function (n) { return ('0' + n).slice(-2); };
  var ops = [['Amanhã, 8h', d(1, 8)], ['Em 3 dias, 8h', d(3, 8)], ['Segunda, 8h', d(seg, 8)]]; if (seg === 1) ops.splice(2, 1);
  if (new Date().getHours() < 14) ops.unshift(['Hoje, 16h', d(0, 16)]);
  var am = d(1, 8);
  abrirJanela('Lembrar', 'A conversa volta para "Por nós" na hora marcada, ou antes, se a pessoa escrever', '<div class="jan-corpo"><div class="cnv-ops">' + ops.map(function (o, i) { return '<button class="cnv-op" data-i="' + i + '">' + o[0] + '</button>'; }).join('') +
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
  var l = function (r, v) { return v ? '<dt>' + r + '</dt><dd>' + esc(v) + '</dd>' : ''; }, ts = c.tarefas || [];
  return '<div class="cnv-ct"><h3 style="margin-top:0">Contato</h3><dl>' + l('Nome', c.nome || c.nomePerfil) + l('Telefone', cnvFone(c.telefone)) + l('Unidade', c.unidade) + l('Condomínio', c.condominio) + l('Vínculo', c.vinculo) + l('Empresa', c.empresa) + (c.tipo === 'prestador' ? l('Tipo', 'Prestador') : '') + '</dl>' +
    '<div class="cnv-bts">' + (c.telefone ? '<a class="cnv-bt" style="text-decoration:none" href="tel:+' + esc(String(c.telefone).replace(/\D/g, '')) + '">' + CNI.fone + 'Ligar</a>' : '') + '<button class="cnv-bt" data-cnv="cadastrar">' + (c.conhecido ? 'Trocar contato' : 'Cadastrar') + '</button>' + ((c.opcoes || []).length > 1 ? '<button class="cnv-bt" data-cnv="trocarUnidade">Outra unidade</button>' : '') + '</div>' +
    '<h3>Tarefas</h3>' + (ts.length ? ts.map(function (t) {
      return '<div class="cnv-tar"><button type="button" data-cnv="verTarefa" data-v="' + esc(t.id) + '">' + esc(t.titulo) + '<small>' + esc(t.id) + (t.fim ? ', concluída' : ', em andamento') + '</small></button>' + (t.ensaio && !t.fim ? '<button type="button" class="cnv-ico" data-cnv="ensConcluir" data-v="' + esc(t.id) + '" aria-label="Concluir a tarefa do ensaio" title="Concluir a tarefa do ensaio">' + CNI.concluir + '</button>' : '') +
        '<button type="button" class="cnv-ico" data-cnv="desligar" data-v="' + esc(t.id) + '" aria-label="Desligar a tarefa desta conversa" title="Desligar a tarefa desta conversa">' + CNI.desligar + '</button></div>';
    }).join('') : '<p style="color:var(--suave);margin:.2em 0 .7em">Nenhuma tarefa ligada a esta conversa.</p>') +
    '<div class="cnv-bts"><button class="cnv-bt" data-cnv="novaTarefa">Nova tarefa</button>' + (CNV.modoMotor === 'ensaio' ? '' : '<button class="cnv-bt" data-cnv="ligarTarefa">Ligar à tarefa</button>') + '</div></div>';
}
function cnvPintarContato() {
  var c = cnvSel(); if (!c) return; var h = cnvContatoHtml(c);
  cnvEl('.cnv-contato').innerHTML = h; var f = document.querySelector('#camadas .cnv-folha'); if (f) f.innerHTML = h;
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
  abrirJanela('Cadastrar', cnvFone(c.telefone) + '. O cadastro fica nesta conversa', '<div class="jan-corpo"><label><span class="cnv-rot">Nome</span><input class="campo" id="cnvKn" maxlength="80" value="' + esc(c.nome || c.nomePerfil || '') + '"></label><div class="cnv-bts" id="cnvKt">' + [['morador', 'Condômino'], ['prestador', 'Prestador'], ['outro', 'Outro']].map(function (t) { return '<button type="button" class="cnv-modo" data-t="' + t[0] + '" aria-pressed="' + (t[0] === tipo) + '">' + t[1] + '</button>'; }).join('') + '</div>' +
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
    abrirJanela('Nova tarefa do ensaio', 'Não cria tarefa de verdade', '<div class="jan-corpo"><label><span class="cnv-rot">Título</span><input class="campo" id="cnvTt" maxlength="120" value="' + esc(txt.slice(0, 80)) + '"></label><div class="cnv-bts"><button class="cnv-bt cheio" id="cnvTs">Criar tarefa</button></div></div>', 'centro', function (r) {
      r.querySelector('#cnvTs').addEventListener('click', function () { cnvAplicar('ensaioTarefa', { id: c.id, titulo: r.querySelector('#cnvTt').value }, 'Tarefa criada e ligada à conversa.').then(function (x) { if (x.ok) fecharCamadas(); }); });
    }); return;
  }
  fecharCamadas();
  abrirNova({ descricao: txt, condo: c.codigo || undefined, aoCriar: function (n) { cnvAplicar('tarefaLigar', { id: c.id, tarefa: n.id }, 'Tarefa ' + n.id + ' ligada à conversa.'); } });
}
function cnvLigarTarefa() {
  var c = cnvSel(), todas = ((S.dados && S.dados.tarefas) || []).filter(function (t) { return !(c.tarefas || []).some(function (x) { return x.id === t.id; }); });
  abrirJanela('Ligar à tarefa', cnvNome(c), '<div class="jan-corpo"><label><span class="cnv-rot">Buscar</span><input class="campo" type="search" id="cnvLq" autocomplete="off"></label><div class="cnv-ops" id="cnvLl"></div></div>', 'centro', function (r) {
    var pinta = function () {
      var q = cnvLimpo(r.querySelector('#cnvLq').value).trim(), l = todas.filter(function (t) { return q ? cnvLimpo([t.id, t.titulo, nomeCondo(t.condo)].join(' ')).indexOf(q) >= 0 : !c.codigo || t.condo === c.codigo; });
      r.querySelector('#cnvLl').innerHTML = l.slice(0, 12).map(function (t) { return '<button class="cnv-op" data-t="' + esc(t.id) + '"><b>' + esc(t.titulo) + '</b><small>' + esc(t.id + ', ' + nomeCondo(t.condo)) + '</small></button>'; }).join('') || '<p style="margin:0">Nenhuma tarefa aberta encontrada.</p>';
    };
    r.querySelector('#cnvLq').addEventListener('input', pinta); pinta();
    r.querySelector('#cnvLl').addEventListener('click', function (e) { var b = e.target.closest('[data-t]'); if (b) cnvAplicar('tarefaLigar', { id: c.id, tarefa: b.getAttribute('data-t') }, 'Tarefa ligada à conversa.').then(function (x) { if (x.ok) fecharCamadas(); }); });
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
    case 'contato': case 'tarefas': if (a === 'tarefas' && window.innerWidth >= 1280 && CNV.det) cnvNovaOuLigar(b); else cnvContato(); break;
    case 'concluir': cnvSituacao('feitas'); break;
    case 'reabrir': cnvSituacao('nos'); break;
    case 'unidade': cnvAplicar('vincular', { vinculoId: v }); break;
    case 'trocarUnidade': cnvMenu(b, c.opcoes.map(function (o) { return cnvItem(o.vinculoId, [o.unidade, o.condominio].filter(Boolean).join(' - '), o.vinculoId === c.vinculoId); }).join(''), function (x) { cnvAplicar('vincular', { vinculoId: x }); }); break;
    case 'cadastrar': cnvCadastrar(); break;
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
      cnvMenu(b, (m.tipo !== 'nota' && cnvJanelaAberta(c) ? cnvItem('citar', 'Responder citando') : '') + (m.texto ? cnvItem('copiar', 'Copiar o texto') : '') + (m.arquivo ? cnvItem('abrir', 'Abrir o arquivo') : ''), function (x) {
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
function cnvNovaOuLigar(b) { if (CNV.modoMotor === 'ensaio') return cnvNovaTarefa(); cnvMenu(b, cnvItem('n', 'Nova tarefa') + cnvItem('l', 'Ligar à tarefa'), function (x) { if (x === 'n') cnvNovaTarefa(); else cnvLigarTarefa(); }); }
function cnvEnsLimpar() {
  abrirJanela('Recomeçar o ensaio?', 'Apaga só as conversas fictícias', '<div class="jan-corpo"><p style="margin:0">As cinco pessoas do ensaio voltam como no começo. Nenhuma conversa de verdade é tocada.</p><div class="cnv-bts"><button class="cnv-bt" id="cnvZs">Recomeçar</button></div></div>', 'centro', function (r) {
    r.querySelector('#cnvZs').addEventListener('click', function () {
      gravar('conversas.ensaioLimpar', {}).then(function (x) { if (!x.ok) throw x; return gravar('conversas.ensaioCriar', {}); }).then(function (x) {
        if (!x.ok) throw x; CNV.geracao = (CNV.geracao || 0) + 1; CNV.msgs = {}; CNV.rasc = {}; CNV.sel = null; cnvUrl(''); cnvInicio(x); fecharCamadas(); cnvPintar();
      }).catch(function (x) { avisar(x && x.mensagem, true); });
    });
  });
}
document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('[data-cnv]'); if (b && !b.disabled && modAtual === 'conversas') cnvToque(b.getAttribute('data-cnv'), b); });
document.addEventListener('input', function (e) { if (e.target.id === 'cnvBusca') cnvBuscar(e.target.value); });
document.addEventListener('keydown', function (e) { if (e.target.id === 'cnvTexto' && e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); cnvEnviar(); } });
document.addEventListener('load', function (e) { var el = e.target.closest && e.target.closest('.cnv-msgs'); if (el && CNV.noFim) el.scrollTop = el.scrollHeight; }, true); // a foto abriu: continua no fim da conversa
document.addEventListener('scroll', function (e) { var el = e.target; if (el.classList && el.classList.contains('cnv-msgs')) CNV.noFim = el.scrollHeight - el.scrollTop - el.clientHeight < 120; }, true);
document.addEventListener('visibilitychange', function () { if (!document.hidden && cnvAberto()) { cnvLer(); cnvAgendar(true); } });
