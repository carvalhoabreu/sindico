/* ================= v1.150 (Navegação nova · N1b): continua o bloco NAV2, atrás do MESMO interruptor (nav.json) =================
   Decisões 3 a 7 da prévia (claude/app-navegacao-nova-previa). Só site, só com o que já está no aparelho: nenhuma chamada nova ao motor.
   Com o interruptor desligado nada daqui aparece nem responde (tudo confere NAV2.on; o CSS depende de body.nav2).
   1) Criar contextual: cria no módulo aberto; no Início, em Módulos e nos módulos sem criação própria pergunta "Criar em…";
      tocar e segurar (ou botão direito) abre criar em outros módulos, e a folha do toque simples traz a linha "Criar em outro módulo";
      "Ditar por voz" vem primeiro. As formas de criar são as de hoje (abrirDitado, abrirNova, abrirVideoTarefa).
   2) Sininho: já fica no topo para todos; na barra só no perfil simples (N1a). Aqui só os testes.
   3) Ambiente no nome (a marca do topo): a seta só aparece para quem tem mais de um ambiente. Hoje o motor não manda a lista
      (S.portal.ambientes): todo mundo tem um só, sem seta. A troca em si depende do motor (N1c): gancho NAV2B.trocar.
   4) Configurações: na foto (celular e tablet) e no rodapé da lateral (computador, N1a), só para quem já tem hoje; sai da tela Módulos.
   5) Busca no módulo aberto, no que está no aparelho; Ctrl K (⌘K) no computador. "Buscar em tudo" fica para a N1c.
   Não edita as funções da N1a: embrulha nav2Montar, nav2Desmontar, nav2Desenhar, nav2ModulosCorpo e abrirMenuConta. */
var NAV2B = { criarEm: 0, lp: null, lpFez: 0, engole: false, marca: null, trocar: null, trava: 0 };
var NAV2B_CRIAR = '#bbNova, #icNova, #btNova';
var NAV2B_MAC = /Mac|iPhone|iPad/.test((navigator.platform || '') + (navigator.userAgent || ''));

/* ---- 1) Criar contextual ---- */
function nav2Onde() { // onde a pessoa pode criar: as mesmas categorias do Nova de hoje
  try { return catalogoDaTela().filter(function (c) { return !c.emBreve && condosDaCategoria(c.nome).length; }); } catch (e) { return []; }
}
function nav2Ditado() { // regras do ditado, se a pessoa pode ditar neste aparelho (as mesmas condições de hoje)
  try { var R = dtRegras(); return R && temMicro() && ((S.dados && S.dados.condos) || []).some(function (c) { return c.ditar; }) ? R : null; } catch (e) { return null; }
}
function nav2CatDoDitado(cat) { var R = null; try { R = dtRegras(); } catch (e) {} return !faixaAtiva() || (!!R && cat === R.categoria); }
function nav2ComoCriar(cat) { // formas de criar nesta categoria: a voz primeiro
  var ops = [], naCat = nav2CatDoDitado(cat), pode = false;
  if (nav2Ditado() && naCat) ops.push({ k: 'audio', ic: nav2Svg(DIT_IC.mic, 18), t: 'Ditar por voz', s: 'Você fala e o app escreve a tarefa' });
  ops.push({ k: 'escrever', ic: nav2Svg(DIT_IC.lapis, 18), t: 'Escrever', s: 'Preencher a tarefa' });
  try { pode = naCat && vtPode(); } catch (e) {}
  if (pode) ops.push({ k: 'midia', ic: nav2Svg(VT_IC.video, 18), t: 'Mídia', s: 'Um vídeo ou uma foto vira tarefa' });
  return ops;
}
function nav2CriarAqui(onde) { // a categoria do módulo em uso, se dá para criar nela; senão null (pergunta "Criar em…")
  if (modAtual === 'bomdia' || modAtual === 'modulos') return null;
  var ctx = nav2Ctx(nav2Inv());
  if (ctx.indexOf('cat:') !== 0) return null;
  var cat = ctx.slice(4);
  if (!cat) return onde.length === 1 ? onde[0] : null;
  return onde.filter(function (c) { return c.nome === cat; })[0] || null;
}
function nav2Fazer(k, cat) {
  fecharCamadas();
  if (k === 'audio') abrirDitado();
  else if (k === 'midia') abrirVideoTarefa('');
  else abrirNova(cat ? { categoria: cat } : {});
}
function nav2Lin(attrs, ic, t, s, cls) {
  return '<button type="button" class="mp-lin' + (cls ? ' ' + cls : '') + '" ' + attrs + '><span class="ico" aria-hidden="true">' + ic + '</span><span class="tx"><b>' + esc(t) + '</b>' + (s ? '<small>' + esc(s) + '</small>' : '') + '</span>' + IC.chevD + '</button>';
}
/* outros = veio do toque longo ou da linha "Criar em outro módulo". */
function nav2Criar(outros) {
  var onde = nav2Onde(); if (!onde.length) return;
  var aqui = nav2CriarAqui(onde), dit = nav2Ditado(), h, titulo, sub;
  if (onde.length === 1) { aqui = onde[0]; outros = false; }
  if (aqui && !outros) {
    var ops = nav2ComoCriar(aqui.nome), resto = onde.length > 1;
    if (ops.length === 1 && !resto) { nav2Fazer('escrever', aqui.nome); return; }
    titulo = faixaAtiva() ? 'Criar em ' + aqui.nome : 'Criar tarefa'; sub = 'Como você quer criar?';
    h = ops.map(function (o) { return nav2Lin('data-n2c="' + o.k + '" data-n2v="' + esc(aqui.nome) + '"', o.ic, o.t, o.s); }).join('') +
      (resto ? '<div class="n2-sep" role="separator"></div>' + nav2Lin('data-n2c="outros"', nav2Svg(NAV2_IC.modulos, 18), 'Criar em outro módulo', 'Sem sair desta tela', 'n2-outros') : '');
  } else {
    var lista = onde.filter(function (c) { return !aqui || c.nome !== aqui.nome; });
    if (lista.length === 1 && !dit) { nav2Fazer('escrever', lista[0].nome); return; }
    titulo = aqui ? 'Criar em outro módulo' : 'Criar em…'; sub = 'Escolha onde a tarefa nasce';
    h = (dit ? nav2Lin('data-n2c="audio"', nav2Svg(DIT_IC.mic, 18), 'Ditar por voz', 'Vira tarefa de ' + dit.categoria) + '<div class="n2-sep" role="separator"></div>' : '') +
      lista.map(function (c) { return nav2Lin('data-n2c="escrever" data-n2v="' + esc(c.nome) + '"', nav2SvgCat(c.nome, 18), c.nome, c.explicacao || ''); }).join('');
  }
  NAV2B.criarEm = Date.now();
  var quem = NAV2B.quemCriar && document.body.contains(NAV2B.quemCriar) ? NAV2B.quemCriar : null;
  abrirJanela(titulo, sub, '<div class="jan-corpo n2-folha"><div class="mp-lista" role="group" aria-label="' + esc(titulo) + '">' + h + '</div></div>', 'centro', function (raiz) {
    raiz.addEventListener('click', function (e) {
      var b = e.target.closest('[data-n2c]'); if (!b || Date.now() - NAV2B.criarEm < 450) return; // o 2º toque de um clique duplo cai em cima da folha
      var k = b.getAttribute('data-n2c');
      if (k === 'outros') nav2Criar(true); else nav2Fazer(k, b.getAttribute('data-n2v') || '');
    });
    nav2EscVolta(raiz, quem);
    var p = raiz.querySelector('[data-n2c]'); if (p) p.focus({ preventScroll: true });
  });
}
function nav2EscVolta(raiz, quem) { // Esc fecha (como em toda janela) e o foco volta para quem abriu
  raiz.addEventListener('keydown', function (e) { if (e.key === 'Escape') setTimeout(function () { if (quem && document.body.contains(quem) && !$('camadas').firstChild) quem.focus({ preventScroll: true }); }, 0); });
}
function nav2LpLimpa() { if (NAV2B.lp) { clearTimeout(NAV2B.lp.t); NAV2B.lp = null; } }
function nav2LpAlvo(e) { return NAV2.on && e.target && e.target.closest ? e.target.closest(NAV2B_CRIAR) : null; }
document.addEventListener('pointerdown', function (e) {
  nav2LpLimpa(); NAV2B.engole = false;
  if (!nav2LpAlvo(e) || (e.pointerType === 'mouse' && e.button !== 0)) return;
  NAV2B.lp = { x: e.clientX, y: e.clientY, t: setTimeout(function () {
    NAV2B.lp = null; NAV2B.engole = true; NAV2B.lpFez = Date.now();
    try { if (navigator.vibrate) navigator.vibrate(12); } catch (e2) {}
    nav2Criar(true);
  }, 550) };
}, true);
document.addEventListener('pointermove', function (e) { if (NAV2B.lp && (Math.abs(e.clientX - NAV2B.lp.x) > 10 || Math.abs(e.clientY - NAV2B.lp.y) > 10)) nav2LpLimpa(); }, true);
['pointerup', 'pointercancel'].forEach(function (t) { document.addEventListener(t, nav2LpLimpa, true); });
document.addEventListener('contextmenu', function (e) { // segurar no Android e botão direito no computador
  if (!nav2LpAlvo(e)) return;
  e.preventDefault(); nav2LpLimpa();
  if (Date.now() - NAV2B.lpFez < 900) return;
  NAV2B.engole = e.pointerType !== 'mouse' && e.button !== 2; NAV2B.lpFez = Date.now(); nav2Criar(true);
}, true);

/* ---- 3) ambiente no nome ---- */
function nav2Ambientes() {
  var p = S.portal || {}, l = Array.isArray(p.ambientes) ? p.ambientes.filter(function (a) { return a && a.id && a.nome; }) : [];
  if (!l.length) { var s = document.querySelector('.marca-sub'); l = [{ id: '', nome: s ? s.textContent.trim() : '', atual: true }]; }
  if (!l.some(function (a) { return a.atual; })) l[0].atual = true;
  return l;
}
function nav2Marca() {
  var b = $('btMarca'); if (!b) return;
  var l = nav2Ambientes(), atual = l.filter(function (a) { return a.atual; })[0] || l[0], varios = l.length > 1;
  if (!NAV2B.marca) NAV2B.marca = { rot: b.getAttribute('aria-label'), pop: b.getAttribute('aria-haspopup'), tab: b.getAttribute('tabindex') };
  b.classList.toggle('n2-varios', varios);
  if (varios) { b.setAttribute('aria-label', 'Ambiente ' + atual.nome + ': trocar de ambiente'); b.setAttribute('aria-haspopup', 'menu'); b.removeAttribute('tabindex'); }
  else if (faixa() === 'celular' && MODULOS.modulos.pode()) { b.setAttribute('aria-label', (atual.nome ? atual.nome + ': ' : '') + 'abrir Módulos'); b.removeAttribute('aria-haspopup'); b.removeAttribute('tabindex'); }
  else nav2MarcaVolta(b);
}
function nav2MarcaVolta(b) {
  var m = NAV2B.marca; if (!m || !b) return;
  [['aria-label', m.rot], ['aria-haspopup', m.pop], ['tabindex', m.tab]].forEach(function (x) { if (x[1] === null) b.removeAttribute(x[0]); else b.setAttribute(x[0], x[1]); });
}
function nav2AmbMenu() {
  var b = $('btMarca'), l = nav2Ambientes(), r = b.getBoundingClientRect();
  fecharCamadas();
  $('camadas').innerHTML = '<div class="fundo" data-acao="fecharJan" style="background:transparent"></div><div class="menu n2-amb" role="menu" aria-label="Trocar de ambiente">' +
    '<div class="mc-rot" aria-hidden="true">Ambiente</div>' +
    l.map(function (a) { return '<button type="button" class="menu-item" role="menuitemradio" aria-checked="' + (a.atual ? 'true' : 'false') + '" data-n2amb="' + esc(a.id) + '"><span class="n2-amb-ok" aria-hidden="true">' + (a.atual ? NAV2_IC.feito.replace(/width="24" height="24"/, 'width="18" height="18"') : '') + '</span><span style="flex:1">' + esc(a.nome) + '</span></button>'; }).join('') + '</div>';
  var m = $('camadas').querySelector('.menu');
  m.style.top = (r.bottom + 8) + 'px'; m.style.left = Math.max(12, r.left) + 'px'; m.style.right = 'auto';
  m.addEventListener('click', function (e) {
    var it = e.target.closest('[data-n2amb]'); if (!it) return;
    var id = it.getAttribute('data-n2amb'), a = l.filter(function (x) { return String(x.id) === id; })[0];
    fecharCamadas(); b.focus({ preventScroll: true });
    if (!a || a.atual) return;
    if (typeof NAV2B.trocar === 'function') NAV2B.trocar(a); else avisar('A troca de ambiente ainda não está ligada. Nada mudou.', true);
  });
  m.addEventListener('keydown', function (e) {
    var d = e.key === 'ArrowDown' ? 1 : e.key === 'ArrowUp' ? -1 : 0; if (!d) return;
    var its = Array.prototype.slice.call(m.querySelectorAll('[data-n2amb]'));
    e.preventDefault(); its[(its.indexOf(document.activeElement) + d + its.length) % its.length].focus();
  });
  document.addEventListener('keydown', escFecha);
  (m.querySelector('[aria-checked="true"]') || m.querySelector('[data-n2amb]')).focus({ preventScroll: true });
}

/* ---- 4) Configurações na foto (celular e tablet); no computador fica no rodapé da lateral ---- */
function nav2TemConfig(inv) { return (inv || nav2Inv()).filter(function (x) { return x.acao === 'configuracoes'; })[0] || null; }
var nav2ContaBase = abrirMenuConta;
abrirMenuConta = function () {
  nav2ContaBase.apply(this, arguments);
  try {
    if (!NAV2.on || faixa() === 'computador') return;
    var m = $('camadas').querySelector('.menu.conta'), x = nav2TemConfig(), cab = m && m.querySelector('.mc-cab');
    if (cab && x) cab.insertAdjacentHTML('afterend', '<button class="menu-item n2-cfg" data-acao="configuracoes">' + nav2Svg(x.svg, 18) + 'Configurações</button><div class="mc-sep"></div>');
  } catch (e) {}
};
var nav2ModCorpoBase = nav2ModulosCorpo;
nav2ModulosCorpo = function (inv) {
  nav2ModCorpoBase((inv || []).filter(function (x) { return x.acao !== 'configuracoes'; }));
  var g = $('n2Mod') && $('n2Mod').querySelector('[aria-label="Condomínios e configurações"]'); if (g) g.setAttribute('aria-label', 'Condomínios');
};

/* ---- 5) busca no módulo aberto, no que está no aparelho ---- */
var NAV2B_LUPA = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>';
function nav2CampoBusca() { return Array.prototype.filter.call($('modHost').querySelectorAll('input[type="search"]'), function (i) { return i.offsetParent; })[0] || null; }
function nav2FocarCampo(c) { if (!c) return; c.focus(); try { c.select(); c.scrollIntoView({ block: 'center' }); } catch (e) {} }
function nav2BuscaCtx() {
  var c;
  if (modAtual !== 'tarefas') { // o módulo já tem a busca dele: o campo à vista, ou a aba "Buscar" (Contatos: o contato só vem do motor, com registro de acesso)
    c = nav2CampoBusca(); if (c) return { campo: c };
    var aba = Array.prototype.filter.call($('modHost').querySelectorAll('button, [role="tab"]'), function (b) { return b.offsetParent && b.textContent.trim() === 'Buscar'; })[0];
    if (aba) return { aba: aba };
  }
  if (modAtual === 'tarefas' && S.visao === 'concluidas') { c = $('concBusca'); if (c && c.offsetParent) return { campo: c }; }
  if (modAtual === 'tarefas' || modAtual === 'agenda' || modAtual === 'notificacoes' || modAtual === 'assuntos') {
    var ctx = nav2Ctx(nav2Inv());
    return { tarefas: true, cat: ctx.indexOf('cat:') === 0 ? ctx.slice(4) : '' };
  }
  return { tarefas: false };
}
function nav2BuscaAchar(q, cx, inv) {
  var tk = norm(q).split(/\s+/).filter(Boolean), bate = function (txt) { var a = norm(txt); return tk.every(function (k) { return a.indexOf(k) >= 0; }); };
  var ts = [], total = 0, ds = [];
  if (cx.tarefas && tk.length) {
    var filtra = cx.cat && faixaAtiva(), noTit = [], resto = [];
    ((S.dados && S.dados.tarefas) || []).forEach(function (t) {
      if (filtra && t.categoria !== cx.cat) return;
      var cond = ''; try { cond = nomeCondo(t.condo) || ''; } catch (e) {}
      var linha = { tipo: 't', v: t.id, t: t.titulo || t.id, s: [cond, t.empresa, t.id].filter(Boolean).join(' · '), urg: !!t.urgente };
      if (bate([t.titulo, t.id].join(' '))) noTit.push(linha);
      else if (bate([t.titulo, t.id, t.tituloUnidade, cond, t.condo, t.bloco, t.unidade, t.empresa, t.assuntoNome, t.direcionadoNome].join(' '))) resto.push(linha);
    });
    ts = noTit.concat(resto); total = ts.length; ts = ts.slice(0, 20);
  }
  if (tk.length || !cx.tarefas) {
    var dest = [];
    if (!document.body.classList.contains('nav2-simples')) dest.push({ tipo: 'i', v: '', t: 'Início', s: '', svg: nav2Svg(NAV2_IC.inicio, 18) });
    inv.forEach(function (x) { if (x.grupo !== 'inicio') dest.push({ tipo: x.cat ? 'c' : 'a', v: x.cat || x.acao, t: x.nome, s: x.cat ? 'Módulo' : (x.sub || ''), svg: x.cat ? nav2SvgCat(x.cat, 18) : nav2Svg(x.svg, 18) }); });
    ds = dest.filter(function (d) { return !tk.length || bate(d.t + ' ' + d.s); });
  }
  return { ts: ts, total: total, ds: ds, vazio: !tk.length };
}
function nav2Buscar() {
  if (!NAV2.on) return false;
  var cx = nav2BuscaCtx();
  if (cx.campo) { fecharCamadas(); nav2FocarCampo(cx.campo); return true; }
  if (cx.aba) { fecharCamadas(); cx.aba.click(); setTimeout(function () { nav2FocarCampo(nav2CampoBusca()); }, 80); return true; }
  var quem = document.activeElement && document.activeElement !== document.body ? document.activeElement : null;
  var inv = nav2Inv(), onde = cx.tarefas ? (cx.cat && faixaAtiva() ? cx.cat : 'Tarefas') : '', ops = [], sel = -1;
  var h = '<div class="jan-corpo n2-busca"><label class="n2-bq">' + NAV2B_LUPA + '<span class="sr">' + (cx.tarefas ? 'Buscar em ' + esc(onde) : 'Ir para') + '</span>' +
    '<input type="search" id="n2Q" data-semmic autocomplete="off" enterkeyhint="search" maxlength="80" role="combobox" aria-expanded="true" aria-controls="n2R" aria-autocomplete="list" placeholder="' + (cx.tarefas ? 'Título, unidade, condomínio ou número' : 'Nome do módulo ou da tela') + '"></label>' +
    '<p class="n2-bs" id="n2BS" role="status"></p><div id="n2R" role="listbox" aria-label="Resultados"></div></div>';
  abrirJanela(cx.tarefas ? 'Buscar em ' + onde : 'Ir para', cx.tarefas ? 'Tarefas abertas que já estão neste aparelho' : 'Módulos e telas', h, 'centro', function (raiz) {
    raiz.classList.add('n2-busca-jan'); nav2EscVolta(raiz, quem);
    var q = raiz.querySelector('#n2Q'), R = raiz.querySelector('#n2R'), st = raiz.querySelector('#n2BS');
    var marcar = function (i) {
      sel = !ops.length || i < 0 ? -1 : Math.min(ops.length - 1, i);
      Array.prototype.forEach.call(R.querySelectorAll('.n2-op'), function (el, k) { el.setAttribute('aria-selected', k === sel ? 'true' : 'false'); if (k === sel) { q.setAttribute('aria-activedescendant', el.id); try { el.scrollIntoView({ block: 'nearest' }); } catch (e) {} } });
      if (sel < 0) q.removeAttribute('aria-activedescendant');
    };
    var op = function (o, i) { return '<div class="n2-op" role="option" id="n2o' + i + '" aria-selected="false" data-i="' + i + '"><span class="ico" aria-hidden="true">' + (o.tipo === 't' ? nav2Svg(NAV2_IC.lista, 18) : o.svg) + '</span><span class="tx"><b>' + esc(o.t) + '</b>' + (o.s ? '<small>' + esc(o.s) + '</small>' : '') + '</span>' + (o.urg ? '<span class="n2-op-urg">Urgente</span>' : '') + '</div>'; };
    var pintar = function () {
      var r = nav2BuscaAchar(q.value, cx, inv), html = '';
      ops = r.ts.concat(r.ds);
      if (r.ts.length) html += r.ts.map(op).join('');
      if (r.ds.length) html += (cx.tarefas ? '<div class="n2-rt" aria-hidden="true">Ir para</div>' : '') + r.ds.map(function (o, i) { return op(o, r.ts.length + i); }).join('');
      R.innerHTML = html;
      st.textContent = r.vazio ? (cx.tarefas ? 'Digite parte do título, da unidade, do condomínio ou o número da tarefa.' : '') :
        !ops.length ? 'Nada encontrado' + (cx.tarefas ? ' nas abertas de ' + onde : '') + '.' :
        cx.tarefas ? [r.total ? (r.total === 1 ? '1 tarefa' : r.total + ' tarefas') + (r.total > r.ts.length ? ' (as ' + r.ts.length + ' primeiras)' : '') : '', r.ds.length ? r.ds.length + (r.ds.length === 1 ? ' tela' : ' telas') : ''].filter(Boolean).join(' e ') + '.' : '';
      marcar(ops.length && !r.vazio ? 0 : -1);
    };
    var abrir = function (o) {
      if (!o) return;
      fecharCamadas();
      if (o.tipo === 't') abrirTarefa(o.v);
      else if (o.tipo === 'i') nav2Ir('inicio', '');
      else if (o.tipo === 'c') nav2Ir('cat', o.v);
      else { var bt = document.createElement('button'); bt.hidden = true; bt.setAttribute('data-acao', o.v); document.body.appendChild(bt); bt.click(); bt.remove(); }
      NAV2B.trava = Date.now(); // o 2º toque de um clique duplo não pode cair no que estava atrás da janela
    };
    q.addEventListener('input', pintar);
    q.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); marcar(sel + 1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); marcar(Math.max(0, sel - 1)); }
      else if (e.key === 'Enter' && !e.isComposing) { e.preventDefault(); if (sel >= 0) abrir(ops[sel]); }
    });
    R.addEventListener('click', function (e) { var el = e.target.closest('.n2-op'); if (el) abrir(ops[+el.getAttribute('data-i')]); });
    pintar(); q.focus({ preventScroll: true });
  });
  return true;
}
document.addEventListener('keydown', function (e) {
  if (!NAV2.on || $('app').hidden || !(e.ctrlKey || e.metaKey) || e.altKey || e.shiftKey || String(e.key).toLowerCase() !== 'k') return;
  var c = $('camadas'), minha = c.querySelector('.n2-busca');
  if (c.firstChild && !minha) return; // há uma janela aberta: não derruba o que a pessoa está fazendo
  e.preventDefault();
  if (minha) { $('n2Q').focus(); return; }
  nav2Buscar();
});

/* ---- toques próprios desta etapa (fase de captura: o Criar não cai no Nova antigo) ---- */
document.addEventListener('click', function (e) {
  if (!NAV2.on || !e.target.closest) return;
  if (e.target.closest(NAV2B_CRIAR)) {
    e.preventDefault(); e.stopPropagation();
    if (NAV2B.engole) { NAV2B.engole = false; return; } // soltou o dedo depois do toque longo
    if (Date.now() - NAV2B.criarEm < 450) return; // clique duplo: abre uma vez só
    NAV2B.quemCriar = e.target.closest(NAV2B_CRIAR); nav2Criar(false); return;
  }
  if (e.target.closest('[data-n2b]')) { e.preventDefault(); e.stopPropagation(); nav2Buscar(); return; }
}, true);
/* Ouvido na janela, para valer antes de tudo: (a) o resto de um clique duplo logo depois de escolher um resultado da busca;
   (b) a marca com mais de um ambiente, antes do toque da N1a (que leva a Módulos). */
window.addEventListener('click', function (e) {
  if (!NAV2.on || !e.target.closest) return;
  if (e.isTrusted && Date.now() - NAV2B.trava < 350) { e.preventDefault(); e.stopPropagation(); return; }
  if (!e.target.closest('#btMarca') || nav2Ambientes().length < 2) return;
  e.preventDefault(); e.stopPropagation(); nav2AmbMenu();
}, true);

/* ---- entra e sai junto com a casca ---- */
var nav2MontarBase = nav2Montar;
nav2Montar = function () {
  nav2MontarBase();
  var sino = $('btSino'), lat = document.querySelector('.lateral'), b, d;
  if (sino && !$('n2Lupa')) {
    b = document.createElement('button'); b.className = 'icone-bt'; b.id = 'n2Lupa'; b.type = 'button'; b.setAttribute('data-n2b', '1'); b.setAttribute('aria-label', 'Buscar'); b.setAttribute('aria-haspopup', 'dialog');
    b.innerHTML = NAV2B_LUPA; sino.parentNode.insertBefore(b, sino);
  }
  if (lat && !$('nav2LatTopo')) {
    d = document.createElement('div'); d.id = 'nav2LatTopo';
    d.innerHTML = '<button type="button" class="n2-busca-bt" data-n2b="1" aria-label="Buscar" aria-haspopup="dialog" aria-keyshortcuts="' + (NAV2B_MAC ? 'Meta+K' : 'Control+K') + '">' + NAV2B_LUPA + '<span>Buscar</span><kbd aria-hidden="true">' + (NAV2B_MAC ? '⌘K' : 'Ctrl K') + '</kbd></button>';
    lat.insertBefore(d, lat.firstChild);
  }
};
var nav2DesmontarBase = nav2Desmontar;
nav2Desmontar = function () {
  nav2LpLimpa();
  if ($('camadas').querySelector('.n2-folha, .n2-busca, .n2-amb')) fecharCamadas();
  ['n2Lupa', 'nav2LatTopo'].forEach(function (id) { var e = $(id); if (e) e.remove(); });
  var b = $('btMarca'); if (b) { b.classList.remove('n2-varios'); nav2MarcaVolta(b); } NAV2B.marca = null;
  var bn = $('btNova'); if (bn) bn.removeAttribute('aria-haspopup');
  nav2DesmontarBase();
};
var nav2DesenharBase = nav2Desenhar;
nav2Desenhar = function () {
  nav2DesenharBase();
  try {
    Array.prototype.forEach.call(document.querySelectorAll(NAV2B_CRIAR), function (b) { b.setAttribute('aria-haspopup', 'dialog'); });
    nav2Marca();
  } catch (e) {}
};
