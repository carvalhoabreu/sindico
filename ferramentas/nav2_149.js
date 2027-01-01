/* ================= v1.149 (Navegação nova · N1a): a casca, atrás de interruptor =================
   Caminho A aprovado em 26/12/2026 (claude/app-navegacao-nova-previa). Só site, só com o que já está no aparelho
   (portal.inicio, tarefas.inicio e o menu que o app já monta): nenhuma chamada nova ao motor.
   INTERRUPTOR: arquivo nav.json na raiz do site { ligado, todos, empresas: [apelidos], pessoas: [código da pessoa] }.
   Fora da lista (ou ligado:false, ou arquivo ausente) NADA muda: a barra, a coluna e a lateral de hoje ficam como estão.
   Volta: "ligado": false no nav.json (vale na próxima abertura ou em até 10 min com o app aberto).
   Ligado:
   - celular: barra de 5 itens: Início · [módulo em uso] · Criar · [2º destino do módulo] · Módulos;
     perfil simples (Operador, posto da Equipe local, quem tem menos de 3 módulos): barra fixa, sem Módulos;
   - tablet: a mesma barra na coluna de ícones;
   - computador: lateral por grupos: Início · Operação · Relacionamento · Compras · Gestão; no rodapé, Meus condomínios e Configurações;
   - tela Módulos (?m=modulos), nos mesmos grupos.
   Nesta etapa Início e Criar abrem o que já existe (Bom dia ou o início da lista; o Nova de hoje).
   Os itens reaproveitam os botões que o app já sabe tratar (data-acao e data-menucat): item novo em outro lugar do app
   aparece aqui sozinho, no grupo Gestão, até ganhar grupo em NAV2_GRUPO. Não toca em gravação, banco (BNG/CNR) nem enviarObs. */
var NAV2 = { on: false, cfg: null, ultimo: 0, buscando: false, orig: null, hB: null, hC: null, hL: null, hR: null, hM: null };
var NAV2_IC = {
  inicio: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11l8-7 8 7"/><path d="M6 10v10h12V10"/><path d="M10 20v-5h4v5"/></svg>',
  modulos: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/></svg>',
  lista: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2"/></svg>',
  feito: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.8 2.8L16 9.5"/></svg>',
  sino: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9a6 6 0 0 1 12 0c0 6 2.5 7.5 2.5 7.5h-17S6 15 6 9z"/><path d="M10 20a2 2 0 0 0 4 0"/></svg>',
  ideia: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>',
  mais: '<span class="mais" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#E3C894" stroke-width="2.6" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></span>',
  maisCol: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
};
/* Grupo de cada destino. O que não está aqui cai em Gestão (nada some). Categoria: pelo nome/fluxo (nav2GrupoCat). */
var NAV2_GRUPO = { bomdia: 'inicio', modTarefas: 'op', agenda: 'op', programadas: 'op', roteiros: 'op', relatorios: 'op',
  notificacoes: 'rel', solicitacoes: 'rel', conversas: 'rel', contatos: 'rel', condominios: 'rod', configuracoes: 'rod' };
var NAV2_ORDEM = ['modTarefas', 'notificacoes', 'solicitacoes', 'agenda', 'programadas', 'roteiros', 'relatorios', 'conversas', 'contatos', 'condominios', 'configuracoes'];
var NAV2_GRUPOS = [['op', 'Operação'], ['rel', 'Relacionamento'], ['com', 'Compras'], ['ges', 'Gestão']];
/* Nome curto na barra: o módulo em uso (prévia: Manutenção = Tarefas · Nova · Agenda) e o 2º destino de cada um. */
var NAV2_ROT_CAT = { MANUTENCAO: 'Tarefas', OCORRENCIA: 'Ocorrências', AQUISICOES: 'Itens', 'PEDIDO MENSAL': 'Cotações', COTACAO: 'Cotações', INSPECAO: 'Inspeções', PROGRAMADA: 'Programadas' };
var NAV2_SEGUNDO = { MANUTENCAO: 'agenda', OCORRENCIA: 'notificacoes', INSPECAO: 'roteiros', PROGRAMADA: 'programadas' };
var NAV2_ROT_ACAO = { agenda: 'Agenda', notificacoes: 'Notificações', roteiros: 'Roteiros', programadas: 'Programadas', relatorios: 'Relatórios', conversas: 'Conversas', contatos: 'Contatos',
  condominios: 'Condomínios', perfil: 'Perfil', ressarcimentos: 'Reembolsos', evolucao: 'Evolução', solicitacoes: 'Ocorrências', modTarefas: 'Tarefas' };
var NAV2_PAR = { conversas: 'contatos', contatos: 'conversas', condominios: 'perfil', perfil: 'condominios' };

/* ---- interruptor ---- */
function nav2Cod(s) { // código curto da pessoa (o e-mail não fica escrito no arquivo público)
  var h1 = 0xdeadbeef, h2 = 0x41c6ce57; s = String(s || '').trim().toLowerCase();
  for (var i = 0, ch; i < s.length; i++) { ch = s.charCodeAt(i); h1 = Math.imul(h1 ^ ch, 2654435761); h2 = Math.imul(h2 ^ ch, 1597334677); }
  h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
  h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
  return (4294967296 * (2097151 & h2) + (h1 >>> 0)).toString(16);
}
function nav2Cfg() {
  if (!NAV2.cfg) { try { NAV2.cfg = JSON.parse(localStorage.getItem('nav2Cfg') || 'null'); } catch (e) { NAV2.cfg = null; } }
  return NAV2.cfg && typeof NAV2.cfg === 'object' ? NAV2.cfg : {};
}
function nav2Deve() {
  var c = nav2Cfg(), p = S.portal, u = p && p.usuario;
  if (c.ligado !== true || !u || !u.email || p.termoLocal || !S.sessao) return false;
  if (c.todos === true) return true;
  if (Array.isArray(c.empresas) && u.empresa && c.empresas.map(norm).indexOf(norm(u.empresa)) >= 0) return true;
  return Array.isArray(c.pessoas) && c.pessoas.indexOf(nav2Cod(u.email)) >= 0;
}
function nav2Verificar() {
  if (NAV2.buscando || document.visibilityState !== 'visible' || (NAV2.ultimo && Date.now() - NAV2.ultimo < 120000)) return;
  NAV2.ultimo = Date.now(); NAV2.buscando = true;
  fetch(location.pathname.replace(/[^\/]*$/, '') + 'nav.json?_=' + Date.now(), { cache: 'no-store' })
    .then(function (r) { if (r.status === 404) return { ligado: false }; return r.ok ? r.json().catch(function () { return { ligado: false }; }) : null; })
    .then(function (j) {
      NAV2.buscando = false; if (!j || typeof j !== 'object') return;
      NAV2.cfg = j; try { localStorage.setItem('nav2Cfg', JSON.stringify(j)); } catch (e) {}
      nav2Aplicar();
    }).catch(function () { NAV2.buscando = false; });
}

/* ---- liga e desliga (sem recarregar) ---- */
function nav2Aplicar() {
  if ($('app').hidden) return;
  var deve = nav2Deve();
  if (deve !== NAV2.on) {
    NAV2.on = deve;
    if (deve) nav2Montar(); else nav2Desmontar();
    document.body.classList.toggle('nav2', deve);
    medirCasca();
  }
  if (NAV2.on) nav2Desenhar();
}
function nav2Montar() {
  var bar = document.querySelector('.barra-baixo'), col = document.querySelector('.coluna-icones'), lat = document.querySelector('.lateral');
  NAV2.orig = { bar: bar.innerHTML, col: col.innerHTML };
  NAV2.hB = NAV2.hC = NAV2.hL = NAV2.hR = null;
  var a = document.createElement('div'); a.id = 'nav2Lat'; lat.insertBefore(a, lat.firstChild);
  var r = document.createElement('div'); r.id = 'nav2LatRod'; lat.insertBefore(r, lat.querySelector('.lat-rodape'));
}
function nav2Desmontar() {
  var bar = document.querySelector('.barra-baixo'), col = document.querySelector('.coluna-icones'), nc = !!$('btNova').hidden;
  if (NAV2.orig) { bar.innerHTML = NAV2.orig.bar; col.innerHTML = NAV2.orig.col; }
  NAV2.orig = null;
  ['nav2Lat', 'nav2LatRod'].forEach(function (id) { var e = $(id); if (e) e.remove(); });
  ['icNova', 'bbNova'].forEach(function (id) { if ($(id)) $(id).hidden = nc; });
  document.body.classList.remove('nav2', 'nav2-simples');
  if (modAtual === 'modulos') ir('tarefas', { substituir: true });
  nav2MarcarBase();
}

/* ---- o que a pessoa tem: lido do menu que o app já monta ---- */
function nav2Cats() { try { return faixaAtiva() ? catsDaFaixa() : []; } catch (e) { return []; } }
function nav2GrupoCat(nome) {
  var n = norm(nome), info = null; try { info = catDaTela(nome); } catch (e) {}
  if (/OCORR/.test(n)) return 'rel';
  if ((info && info.fluxo === FLX.COMPRA) || /AQUISI|COMPRA|COTA|PEDIDO/.test(n)) return 'com';
  return 'op';
}
function nav2Inv() {
  var d = document.createElement('div'), l = [], visto = {};
  try { d.innerHTML = htmlMenuPortal(); } catch (e) { d.innerHTML = ''; }
  Array.prototype.forEach.call(d.querySelectorAll('button.mp-mod, button.mp-lin'), function (b) {
    var cat = b.getAttribute('data-menucat'), acao = b.getAttribute('data-acao');
    if (b.disabled || (!cat && !acao)) return;
    var ch = cat ? 'cat:' + cat : acao; if (visto[ch]) return; visto[ch] = 1;
    var t = b.querySelector('b'), sm = b.querySelector('small'), sv = b.querySelector('svg'), se = b.querySelector('.selo, .cont');
    l.push({ ch: ch, cat: cat, acao: acao, nome: acao === 'bomdia' ? 'Bom dia' : (t ? t.textContent.trim() : (cat || acao)), sub: sm ? sm.textContent.trim() : '',
      svg: sv ? sv.outerHTML : '', selo: se ? se.textContent.trim() : '', urg: !!b.querySelector('.cat-urg'), grupo: cat ? nav2GrupoCat(cat) : (NAV2_GRUPO[acao] || 'ges') });
  });
  if (nav2Cats().length) l = l.filter(function (x) { return x.acao !== 'modTarefas'; }); // com categorias, cada uma é um módulo
  else if (!visto.modTarefas) l.unshift({ ch: 'modTarefas', cat: null, acao: 'modTarefas', nome: 'Tarefas', sub: '', svg: NAV2_IC.lista, selo: String(((S.dados && S.dados.tarefas) || []).length || ''), urg: false, grupo: 'op' });
  // dentro do grupo: os módulos (categorias) primeiro, depois os destinos na ordem de NAV2_ORDEM; o resto fica como o menu de hoje
  return l.map(function (x, i) { x.i = i; return x; }).sort(function (a, b) { return nav2Peso(a) - nav2Peso(b) || a.i - b.i; });
}
function nav2Peso(x) { if (x.cat) return 0; var p = NAV2_ORDEM.indexOf(x.acao); return p < 0 ? 50 : p + 1; }
function nav2Svg(svg, tam) { // ícone do menu na cor do texto, no tamanho pedido
  return String(svg || NAV2_IC.lista).replace(/stroke="#[0-9A-Fa-f]{3,6}"/g, 'stroke="currentColor"').replace(/width="\d+" height="\d+"/, 'width="' + tam + '" height="' + tam + '"');
}
function nav2SvgCat(nome, tam) { try { return nav2Svg(icoCatMenu(nome, 'currentColor'), tam); } catch (e) { return nav2Svg('', tam); } }
/* Perfil simples = barra fixa, sem tela Módulos: Operador (e posto da Equipe local, que hoje entra como Operador) e quem tem menos de 3 módulos. */
function nav2Simples(inv) {
  var u = (S.portal && S.portal.usuario) || {};
  if (u.master || u.adjunto) return false;
  if (norm(u.perfil) === 'OPERADOR') return true;
  return inv.filter(function (x) { return x.grupo !== 'ges' && x.grupo !== 'inicio' && !/^(agenda|programadas|roteiros|relatorios|notificacoes)$/.test(x.acao || ''); }).length < 3;
}
function nav2VeConcluidas() { try { return podeVerConcluidas(); } catch (e) { return false; } }
function nav2NaCat(nome) { return modAtual === 'tarefas' && S.cat === nome; }
function nav2ModNoAr(acao) { return acao === 'modTarefas' ? modAtual === 'tarefas' : (modAtual === 'assuntos' ? 'notificacoes' : modAtual) === acao; }

/* ---- módulo em uso (o par do meio da barra) ---- */
function nav2Ctx(inv) {
  var cats = nav2Cats(), acha = function (k) { return cats.filter(function (c) { return norm(c) === k; })[0]; }, c = '';
  if (modAtual === 'tarefas') c = 'cat:' + (S.cat && cats.indexOf(S.cat) >= 0 ? S.cat : '');
  else if (modAtual === 'agenda') c = 'cat:' + (acha('MANUTENCAO') || '');
  else if (modAtual === 'notificacoes' || modAtual === 'assuntos') c = 'cat:' + (acha('OCORRENCIA') || '');
  else if (modAtual === 'bomdia' || modAtual === 'modulos') c = NAV2.ult || lerLocal('nav2Ult') || '';
  else c = 'mod:' + modAtual;
  if (c.indexOf('cat:') === 0 && c.length > 4 && cats.indexOf(c.slice(4)) < 0) c = '';
  if (c.indexOf('mod:') === 0 && !inv.some(function (x) { return x.acao === c.slice(4); })) c = '';
  if (!c || c === 'cat:') c = cats.length ? 'cat:' + ((S.cat && cats.indexOf(S.cat) >= 0 && S.cat) || cats[0]) : 'cat:';
  if (c !== NAV2.ult) { NAV2.ult = c; guardarLocal('nav2Ult', c); }
  return c;
}
/* Um item da barra/coluna: { rot, svg, attrs, atual, selo, urg } */
function nav2ItemCat(nome, rotulo) {
  var c = { n: 0, u: 0 }; try { c = contagemCat(nome); } catch (e) {}
  return { rot: rotulo || nome, svg: nav2SvgCat(nome, 24), attrs: 'data-nav2="cat" data-n2v="' + esc(nome) + '"', atual: nav2NaCat(nome) && S.visao !== 'concluidas', selo: c.n, urg: c.u };
}
function nav2ItemTarefas() { return { rot: 'Tarefas', svg: NAV2_IC.lista, attrs: 'data-nav2="cat" data-n2v=""', atual: modAtual === 'tarefas' && S.visao !== 'concluidas', selo: ((S.dados && S.dados.tarefas) || []).length }; }
function nav2ItemAcao(x) { return { rot: NAV2_ROT_ACAO[x.acao] || x.nome, svg: nav2Svg(x.svg, 24), attrs: 'data-acao="' + esc(x.acao) + '"', atual: nav2ModNoAr(x.acao), selo: /^\d+$/.test(x.selo) ? +x.selo : 0 }; }
function nav2ItemConc(cat) { return { rot: 'Concluídas', svg: NAV2_IC.feito, attrs: 'data-nav2="conc" data-n2v="' + esc(cat || '') + '"', atual: modAtual === 'tarefas' && S.visao === 'concluidas' }; }
function nav2ItemSugerir() { return { rot: 'Sugerir', svg: NAV2_IC.ideia, attrs: 'data-acao="sugerir"' }; }
function nav2ItemAvisos() {
  var s = $('seloSino'), n = s && !s.hidden ? s.textContent.trim() : '';
  return { rot: 'Avisos', svg: NAV2_IC.sino, attrs: 'data-nav2="avisos" aria-haspopup="true"', selo: /^\d+\+?$/.test(n) ? n : 0, seloRot: n ? n + (n === '1' ? ' aviso novo' : ' avisos novos') : '' };
}
function nav2Par(inv, ctx) {
  var porAcao = function (a) { return inv.filter(function (x) { return x.acao === a; })[0]; }, cats = nav2Cats();
  var resto = function (cat) { return nav2VeConcluidas() ? nav2ItemConc(cat) : nav2ItemSugerir(); };
  if (ctx.indexOf('mod:') === 0) {
    var m = porAcao(ctx.slice(4)), par = porAcao(NAV2_PAR[ctx.slice(4)] || '');
    return [nav2ItemAcao(m), par ? nav2ItemAcao(par) : (cats.length ? nav2ItemCat(cats[0], NAV2_ROT_CAT[norm(cats[0])]) : nav2ItemTarefas())];
  }
  var cat = ctx.slice(4);
  if (!cat) return [nav2ItemTarefas(), porAcao('agenda') ? nav2ItemAcao(porAcao('agenda')) : resto('')];
  var seg = porAcao(NAV2_SEGUNDO[norm(cat)] || '');
  return [nav2ItemCat(cat, NAV2_ROT_CAT[norm(cat)]), seg ? nav2ItemAcao(seg) : resto(cat)];
}
function nav2Itens(inv) { // a barra inteira, na ordem
  var simples = nav2Simples(inv), criar = { criar: true }, inicio = { rot: 'Início', svg: NAV2_IC.inicio, attrs: 'data-nav2="inicio"', atual: modAtual === 'bomdia' };
  if (simples) {
    var cats = nav2Cats().slice(0, 2), l = cats.length ? cats.map(function (c) { return nav2ItemCat(c); }) : [nav2ItemTarefas()];
    return { simples: true, itens: l.concat([criar, nav2ItemAvisos(), nav2ItemSugerir()]) };
  }
  var par = nav2Par(inv, nav2Ctx(inv));
  return { simples: false, itens: [inicio, par[0], criar, par[1], { rot: 'Módulos', svg: NAV2_IC.modulos, attrs: 'data-nav2="modulos"', atual: modAtual === 'modulos' }] };
}
function nav2Selo(o) {
  var h = '';
  if (o.selo) h += '<span class="n2-selo" aria-label="' + esc(o.seloRot || (o.selo + (o.selo === 1 ? ' aberta' : ' abertas'))) + '">' + esc(o.selo > 99 ? '99+' : o.selo) + '</span>';
  if (o.urg) h += '<span class="n2-urg" aria-label="' + o.urg + (o.urg === 1 ? ' urgente' : ' urgentes') + '"></span>';
  return h;
}

/* ---- desenho ---- */
function nav2Desenhar() {
  var inv = nav2Inv(), B = nav2Itens(inv), semCriar = !!$('btNova').hidden, h;
  document.body.classList.toggle('nav2-simples', B.simples);
  // celular: barra de baixo (mesma <nav> de hoje; o Criar é o mesmo botão #bbNova, com o mesmo data-acao="nova")
  h = B.itens.map(function (o) {
    if (o.criar) return '<button class="bb nova" data-acao="nova" id="bbNova"' + (semCriar ? ' hidden' : '') + '>' + NAV2_IC.mais + '<span class="n2-r">Criar</span><i aria-hidden="true"></i></button>';
    return '<button class="bb" ' + o.attrs + (o.atual ? ' aria-current="page"' : '') + '><span class="n2-ico">' + o.svg + nav2Selo(o) + '</span><span class="n2-r">' + esc(o.rot) + '</span><i aria-hidden="true"></i></button>';
  }).join('');
  if (h !== NAV2.hB) { NAV2.hB = h; nav2Por(document.querySelector('.barra-baixo'), h); }
  // tablet: coluna de ícones com os mesmos destinos
  h = B.itens.map(function (o) {
    if (o.criar) return '<button class="ic" data-acao="nova" id="icNova"' + (semCriar ? ' hidden' : '') + '>' + NAV2_IC.maisCol + 'Criar</button>';
    return '<button class="ic" ' + o.attrs + (o.atual ? ' aria-current="page"' : '') + '><span class="n2-ico">' + o.svg + nav2Selo(o) + '</span>' + esc(o.rot) + '</button>';
  }).join('');
  if (h !== NAV2.hC) { NAV2.hC = h; nav2Por(document.querySelector('.coluna-icones'), h); }
  nav2Lateral(inv, B.simples);
  if (modAtual === 'modulos') nav2ModulosCorpo(inv);
  medirCasca();
}
/* Troca o conteúdo sem perder o foco de quem navega pelo teclado ou leitor de tela. */
function nav2Por(el, h) {
  var f = document.activeElement, chave = f && el.contains(f) ? (f.getAttribute('data-nav2') || '') + '|' + (f.getAttribute('data-n2v') || '') + '|' + (f.getAttribute('data-acao') || '') + '|' + (f.getAttribute('data-menucat') || '') : null;
  el.innerHTML = h;
  if (chave === null) return;
  var n = Array.prototype.filter.call(el.querySelectorAll('button'), function (b) { return (b.getAttribute('data-nav2') || '') + '|' + (b.getAttribute('data-n2v') || '') + '|' + (b.getAttribute('data-acao') || '') + '|' + (b.getAttribute('data-menucat') || '') === chave; })[0];
  if (n) n.focus({ preventScroll: true });
}
/* computador: lateral por grupos. */
function nav2LatItem(x) {
  var atual = x.cat ? nav2NaCat(x.cat) : nav2ModNoAr(x.acao);
  return '<button class="lat-item" type="button" ' + (x.cat ? 'data-menucat="' + esc(x.cat) + '"' : 'data-acao="' + esc(x.acao) + '"') + ' aria-label="' + esc(x.nome + (x.selo ? ', ' + x.selo + (x.cat ? (x.selo === '1' ? ' aberta' : ' abertas') : '') : '') + (x.urg ? ', com urgentes' : '')) + '"' + (atual ? ' aria-current="page"' : '') + '>' +
    (x.cat ? nav2SvgCat(x.cat, 20) : nav2Svg(x.svg, 20)) + '<span style="flex:1">' + esc(x.nome) + '</span>' +
    (x.urg ? '<span class="cat-urg" aria-hidden="true"></span>' : '') + (x.selo ? '<span class="cont" aria-hidden="true">' + esc(x.selo) + '</span>' : '') + '</button>';
}
function nav2Lateral(inv, simples) {
  var a = $('nav2Lat'), r = $('nav2LatRod'); if (!a || !r) return;
  var h = simples ? '' : '<button class="lat-item" type="button" data-nav2="inicio" aria-label="Início"' + (modAtual === 'bomdia' ? ' aria-current="page"' : '') + '>' + nav2Svg(NAV2_IC.inicio, 20) + '<span style="flex:1">Início</span></button>';
  NAV2_GRUPOS.forEach(function (g, i) {
    var l = inv.filter(function (x) { return x.grupo === g[0]; }); if (!l.length) return;
    h += '<div class="n2-grp" role="group" aria-labelledby="n2g' + i + '"><span class="lat-titulo" id="n2g' + i + '">' + g[1] + '</span>' + l.map(nav2LatItem).join('') + '</div>';
  });
  if (h !== NAV2.hL) { NAV2.hL = h; nav2Por(a, h); }
  var hr = inv.filter(function (x) { return x.grupo === 'rod'; }).map(nav2LatItem).join('');
  if (hr !== NAV2.hR) { NAV2.hR = hr; nav2Por(r, hr); r.hidden = !hr; }
}

/* ---- tela Módulos ---- */
function nav2ModulosCorpo(inv) {
  var el = $('n2Mod'); if (!el) return;
  var cartao = function (x) {
    var atual = x.cat ? nav2NaCat(x.cat) : false;
    return '<button class="n2-mod' + (atual ? ' atual' : '') + '" ' + (x.cat ? 'data-menucat="' + esc(x.cat) + '"' : 'data-acao="' + esc(x.acao) + '"') + '>' +
      '<span class="n2-mod-ic">' + (x.cat ? nav2SvgCat(x.cat, 22) : nav2Svg(x.svg, 22)) + '</span><b>' + esc(x.nome) + '</b>' +
      '<small>' + esc(x.cat ? (x.selo ? x.selo + (x.selo === '1' ? ' aberta' : ' abertas') : 'Nada aberto') : (x.sub || '')) + '</small>' +
      (x.urg ? '<span class="n2-urg" aria-label="com urgentes"></span>' : '') + '</button>';
  };
  var linha = function (x) {
    return '<button class="mp-lin" data-acao="' + esc(x.acao) + '"><span class="ico">' + nav2Svg(x.svg, 20) + '</span><span class="tx"><b>' + esc(x.nome) + '</b><small>' + esc(x.sub) + '</small></span>' +
      (x.selo ? '<span class="selo estatico">' + esc(x.selo) + '</span>' : '') + IC.chevD + '</button>';
  };
  var h = '';
  NAV2_GRUPOS.concat([['rod', '']]).forEach(function (g, i) {
    var l = inv.filter(function (x) { return x.grupo === g[0]; }); if (!l.length) return;
    if (g[0] === 'ges' || g[0] === 'rod') { h += (g[1] ? '<h2 class="mp-rot" id="n2m' + i + '">' + g[1] + '</h2>' : '') + '<div class="mp-lista"' + (g[1] ? ' role="group" aria-labelledby="n2m' + i + '"' : ' role="group" aria-label="Condomínios e configurações"') + '>' + l.map(linha).join('') + '</div>'; return; }
    var mods = l.filter(function (x) { return x.cat || !/^(agenda|programadas|roteiros|relatorios|notificacoes)$/.test(x.acao); }), aux = l.filter(function (x) { return mods.indexOf(x) < 0; });
    h += '<h2 class="mp-rot" id="n2m' + i + '">' + g[1] + '</h2><div class="n2-grade" role="group" aria-labelledby="n2m' + i + '">' + mods.map(cartao).join('') + '</div>' +
      (aux.length ? '<div class="mp-lista" role="group" aria-label="' + g[1] + ': mais">' + aux.map(linha).join('') + '</div>' : '');
  });
  h += '<div class="mp-lista" role="group" aria-label="Ajuda">' + '<button class="mp-lin" data-acao="sugerir"><span class="ico">' + nav2Svg(NAV2_IC.ideia, 20) + '</span><span class="tx"><b>Sugerir melhoria</b><small>Problema, ideia ou dúvida sobre o app</small></span>' + IC.chevD + '</button></div>' +
    '<p class="n2-pe"><a href="privacidade.html">Política de privacidade</a> · v' + VERSAO_SITE + '</p>';
  if (h !== NAV2.hM) { NAV2.hM = h; nav2Por(el, h); }
}
function nav2ModulosMontar() {
  NAV2.hM = null;
  moduloTela('Módulos', 'Tudo o que você usa no app', '<div class="mp n2-tela" id="n2Mod"></div>');
  nav2ModulosCorpo(nav2Inv());
}
MODULOS.modulos = { pode: function () { return NAV2.on && !document.body.classList.contains('nav2-simples'); }, abrir: function () { nav2ModulosMontar(); } };

/* ---- toques próprios da casca (o resto segue pelos data-acao e data-menucat de sempre) ---- */
function nav2Ir(tipo, v) {
  fecharCamadas();
  if (tipo === 'inicio') { if (temBomDia()) ir('bomdia'); else { ir('tarefas'); inicioTarefas(); } return; }
  if (tipo === 'modulos') { ir('modulos'); return; }
  if (tipo === 'avisos') { abrirSino(); return; }
  if (tipo === 'cat' || tipo === 'conc') {
    var jaAqui = modAtual === 'tarefas' && (!v || S.cat === v) && S.visao === (tipo === 'conc' ? 'concluidas' : 'abertas');
    if (modAtual !== 'tarefas') ir('tarefas');
    if (S.selId) fecharDetalhe();
    if (jaAqui) { window.scrollTo({ top: 0, behavior: 'smooth' }); return; }
    if (v && v !== S.cat) trocarCat(v);
    trocarVisao(tipo === 'conc' ? 'concluidas' : 'abertas');
    nav2Aplicar();
  }
}
document.addEventListener('click', function (e) {
  if (!NAV2.on || !e.target.closest) return;
  var b = e.target.closest('[data-nav2]');
  if (b) { e.preventDefault(); e.stopPropagation(); nav2Ir(b.getAttribute('data-nav2'), b.getAttribute('data-n2v') || ''); return; }
  // no celular, a marca do topo leva à tela Módulos (em vez do menu antigo); perfil simples continua com o menu de hoje
  var m = e.target.closest('#btMarca');
  if (m && faixa() === 'celular' && MODULOS.modulos.pode()) { e.preventDefault(); e.stopPropagation(); ir('modulos'); }
}, true);

/* ---- ganchos: redesenha junto com o que o app já redesenha (módulo, categoria, lista, avisos) ---- */
var nav2MarcarBase = marcarModulo;
marcarModulo = function () { nav2MarcarBase(); try { nav2Aplicar(); } catch (e) {} };
var nav2SinoBase = desenharSino;
desenharSino = function () { nav2SinoBase.apply(this, arguments); try { if (NAV2.on) nav2Desenhar(); } catch (e) {} };
var nav2VisaoBase = desenharAlternancia;
desenharAlternancia = function () { nav2VisaoBase.apply(this, arguments); try { if (NAV2.on) nav2Desenhar(); } catch (e) {} };
document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') setTimeout(nav2Verificar, 1200); });
setInterval(nav2Verificar, 600000);
setTimeout(nav2Verificar, 900);
