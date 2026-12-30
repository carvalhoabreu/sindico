/* ================= v1.139: Contatos E3 — moradores por condomínio, unidades por torre, ficha da unidade, A conferir, postos designados =================
   Motor 1.11.0 (Contatos_Moradores.gs). Master: tudo. Posto designado: nome, vínculo, Ligar e WhatsApp; o número só ao tocar (registrado no motor).
   Telas: Condomínios (cards "X de Y unidades com contato") → condomínio em Unidades (grade por torre) | Moradores (A–Z) → ficha da unidade. */
var CNM_FILTROS = [['', 'Todos'], ['MORA', 'Mora'], ['DONO', 'Dono'], ['MORA+DONO', 'Mora e é dono'], ['INQUILINO', 'Inquilino']];
function cnmMaster() { return !!(S.portal && S.portal.usuario && S.portal.usuario.master); }
function cnmIniciais(n) { var p = String(n || '').trim().split(/\s+/).filter(function (x) { return x.length > 2 || /^[A-ZÁ-Ú]/.test(x); }); return ((p[0] || '?').charAt(0) + (p.length > 1 ? p[p.length - 1].charAt(0) : '')).toUpperCase(); }
function cnmAndroid() { return /Android/i.test(navigator.userAgent || ''); }
/* WhatsApp de trabalho: no Android abre direto o WhatsApp Business; no computador, o link comum (WhatsApp Web). */
function cnmWhats(num) {
  var n = String(num || '').replace(/\D/g, ''); if (n.length === 11) n = '55' + n;
  return cnmAndroid() ? 'intent://send/?phone=' + n + '#Intent;scheme=whatsapp;package=com.whatsapp.w4b;S.browser_fallback_url=' + encodeURIComponent('https://wa.me/' + n) + ';end' : 'https://wa.me/' + n;
}
function cnmAbrirLink(url) { try { if (/^tel:|^intent:/.test(url)) location.href = url; else window.open(url, '_blank', 'noopener'); } catch (e) { location.href = url; } }
function cnmCarregarLista() {
  return api('contatos.porCondominio').then(function (r) {
    if (!$('cnt')) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível abrir os condomínios.'; cntDesenhar(); return; }
    CNT.lc = r; cntDesenhar();
  });
}
/* ---------- Condomínios ---------- */
function cnmHtmlCond() {
  if (CNT.uf) return cnmHtmlFicha();
  if (CNT.cod) return cnmHtmlCondo();
  if (!CNT.lc) { if (!CNT.carLc) { CNT.carLc = 1; cnmCarregarLista().then(function () { CNT.carLc = 0; }); } return '<p class="vazio">Carregando…</p>'; }
  var cs = CNT.lc.condominios || [], m = CNT.lc.visao === 'master';
  var h = '<div class="cnm-topo"><p class="cnm-intro">' + cs.length + (cs.length === 1 ? ' condomínio' : ' condomínios') + ' · escolha um para ver as unidades e os moradores</p>' +
    (m && CNT.lc.aConferir ? '<button type="button" class="cnm-selo-bt" data-cnt-aba="conferir">A conferir · ' + CNT.lc.aConferir + '</button>' : '') + '</div>';
  if (CNT.erro) h += '<p class="cnt-erro" role="alert">' + esc(CNT.erro) + '</p>';
  if (!cs.length) return h + '<p class="vazio">' + (m ? 'A base ainda está vazia.' : 'Nenhum condomínio liberado para você.') + '</p>';
  h += '<div class="cnm-cards">' + cs.map(function (c) {
    var pct = c.unidadesTotal ? Math.min(100, Math.round(100 * c.unidadesComContato / c.unidadesTotal)) : 0;
    return '<button type="button" class="cnm-card" data-cnm-cond="' + esc(c.codigo) + '"><span class="cnm-card-l1"><b>' + esc(c.nome) + '</b><span class="cnm-cod">' + esc(c.codigo) + '</span></span>' +
      (c.listaCarregada ? '<span class="cnm-num"><b>' + c.unidadesComContato + '</b> de ' + c.unidadesTotal + ' unidades com contato</span><span class="cnm-barra" aria-hidden="true"><i style="width:' + pct + '%"></i></span>'
        : '<span class="cnm-num"><b>' + c.contatos + '</b> contatos · lista de unidades ainda não carregada</span>') +
      '<span class="cnm-card-l3"><span class="cnt-sub">Fonte: ' + esc(c.fonte) + '</span>' + (m && c.aConferir ? '<span class="cnm-warn">' + c.aConferir + ' a conferir</span>' : '') + '</span></button>';
  }).join('') + '</div>';
  return h;
}
function cnmAbrirCondo(cod) { CNT.cod = cod; CNT.sub = 'unid'; CNT.grade = null; CNT.mor = null; CNT.torre = ''; CNT.fst = ''; CNT.fv = ''; CNT.mq = ''; CNT.erro = ''; cntDesenhar(); cnmCarregarGrade(); }
function cnmCarregarGrade() {
  var cod = CNT.cod;
  return api('contatos.unidades', { codigo: cod }).then(function (r) {
    if (!$('cnt') || CNT.cod !== cod) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível abrir as unidades.'; cntDesenhar(); return; }
    CNT.grade = r; if (!CNT.torre && r.grupos.length) CNT.torre = r.grupos[0].grupo; cntDesenhar();
  });
}
function cnmCarregarMor() {
  var cod = CNT.cod;
  return api('contatos.moradores', { codigo: cod }).then(function (r) {
    if (!$('cnt') || CNT.cod !== cod) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível abrir os moradores.'; cntDesenhar(); return; }
    CNT.mor = r; cntDesenhar();
  });
}
function cnmNomeCondo() { var c = ((CNT.lc && CNT.lc.condominios) || []).filter(function (x) { return x.codigo === CNT.cod; })[0]; return (c && c.nome) || (CNT.grade && CNT.grade.condominio) || cntNome(CNT.cod); }
function cnmHtmlCondo() {
  var g = CNT.grade, h = '<button type="button" class="bt-pil cnt-voltar" data-cnm="voltarLista">← Condomínios</button>' +
    '<div class="cnm-cab"><h2>' + esc(cnmNomeCondo()) + '</h2><span class="cnm-cod">' + esc(CNT.cod) + (g && g.grupos.length > 1 ? ' · ' + g.grupos.length + (g.grupos[0].rotulo.indexOf('Quadra') === 0 ? ' quadras' : ' torres') : '') + '</span></div>' +
    '<div class="cnt-abas cnm-sub" role="tablist">' + [['unid', 'Unidades'], ['mor', 'Moradores']].map(function (a) {
      return '<button type="button" role="tab" class="cnt-aba" data-cnm-sub="' + a[0] + '" aria-selected="' + (CNT.sub === a[0]) + '">' + a[1] + '</button>'; }).join('') + '</div>';
  if (CNT.erro) h += '<p class="cnt-erro" role="alert">' + esc(CNT.erro) + '</p>';
  return h + (CNT.sub === 'mor' ? cnmHtmlMoradores() : cnmHtmlGrade());
}
function cnmHtmlGrade() {
  var g = CNT.grade; if (!g) return '<p class="vazio">Carregando…</p>';
  var m = g.visao === 'master', c = g.contagem, tot = c.com + c.sem + c.conferir, total = g.unidadesTotal || tot;
  var h = '<p class="cnm-resumo"><b>' + (c.com + c.conferir) + '</b> de ' + total + ' unidades com contato · fonte ' + esc(g.fonte) + '</p>';
  h += '<div class="cnm-leg" role="group" aria-label="Filtrar unidades">' + [['', 'Todas', tot], ['com', 'Com contato', c.com], ['sem', 'Sem contato', c.sem]].concat(m ? [['conferir', 'Conferir', c.conferir]] : []).map(function (x) {
    return '<button type="button" class="cnt-fil cnm-l-' + (x[0] || 'todas') + '" data-cnm-fst="' + x[0] + '" aria-pressed="' + (CNT.fst === x[0]) + '"><i aria-hidden="true"></i>' + x[1] + ' · ' + x[2] + '</button>'; }).join('') + '</div>';
  if (!g.grupos.length) return h + '<p class="vazio">Nenhuma unidade na base deste condomínio.</p>';
  if (g.grupos.length > 1) h += '<div class="cnm-torres" role="tablist" aria-label="' + (g.grupos[0].rotulo.indexOf('Quadra') === 0 ? 'Quadra' : 'Torre') + '">' + g.grupos.map(function (x) {
    return '<button type="button" role="tab" class="cnm-tor" data-cnm-tor="' + esc(x.grupo) + '" aria-selected="' + (CNT.torre === x.grupo) + '">' + esc(x.rotulo.replace(/^(Torre|Quadra) /, '')) + '</button>'; }).join('') + '</div>';
  else if (!g.grupos[0].grupo) h += '<p class="cnt-nota">Torre única, sem bloco: a grade mostra só a unidade.</p>';
  var gr = g.grupos.filter(function (x) { return x.grupo === CNT.torre; })[0] || g.grupos[0], us = gr.unidades.filter(function (u) { return !CNT.fst || u.status === CNT.fst; });
  h += (gr.rotulo ? '<p class="cnt-rot">' + esc(gr.rotulo) + ' · ' + gr.unidades.length + ' unidades</p>' : '') + '<div class="cnm-grade">' + us.map(function (u) {
    var st = u.status === 'com' ? 'com contato' : u.status === 'sem' ? 'sem contato' : 'conferir';
    return '<button type="button" class="cnm-u ' + u.status + '" data-cnm-uni="' + esc(u.id) + '" aria-label="' + esc((gr.rotulo ? gr.rotulo + ', ' : '') + 'unidade ' + u.rotulo + ', ' + st) + '"><b>' + esc(u.rotulo) + '</b>' +
      (u.status === 'conferir' ? '<span class="cnm-u-m" aria-hidden="true">!</span>' : '') + '</button>';
  }).join('') + (us.length ? '' : '<p class="vazio">Nenhuma unidade com este filtro.</p>') + '</div>';
  return h;
}
function cnmHtmlMoradores() {
  var r = CNT.mor; if (!r) { if (!CNT.carMor) { CNT.carMor = 1; cnmCarregarMor().then(function () { CNT.carMor = 0; }); } return '<p class="vazio">Carregando…</p>'; }
  var q = cfNorm(CNT.mq), m = r.visao === 'master';
  var l = r.moradores.filter(function (x) { return (!CNT.fv || x.vinculo === CNT.fv) && (!q || cfNorm(x.nome + ' ' + x.unidade).indexOf(q) >= 0); });
  var h = '<label class="cnt-busca"><span class="sr">Buscar morador</span><input id="cnmQ" type="search" autocomplete="off" placeholder="Buscar por nome ou unidade" value="' + esc(CNT.mq) + '"></label>' +
    '<div class="cnt-chips" role="group" aria-label="Vínculo">' + CNM_FILTROS.map(function (f) { return '<button type="button" class="cnt-fil" data-cnm-fv="' + f[0] + '" aria-pressed="' + (CNT.fv === f[0]) + '">' + f[1] + '</button>'; }).join('') + '</div>' +
    '<p class="cnt-rot">' + l.length + (l.length === 1 ? ' morador' : ' moradores') + ' · A–Z</p>';
  var letra = '', lista = l.slice(0, CNT.maisMor || 200).map(function (x) {
    var L = cfNorm(x.nome).charAt(0).toUpperCase(), sep = L !== letra ? '<p class="cnm-letra" aria-hidden="true">' + esc(L) + '</p>' : ''; letra = L;
    return sep + '<button type="button" class="cnm-mor" data-cnm-uni="' + esc(x.idUnidade) + '"><span class="cnm-av" aria-hidden="true">' + esc(cnmIniciais(x.nome)) + '</span><span class="cnm-mor-tx"><b>' + esc(x.nome) + '</b><span class="cnt-sub">' + esc(x.unidade) +
      (m && x.celular ? ' · ' + esc(x.celular) : '') + '</span></span><span class="cnt-chip">' + esc(x.rotulo) + '</span></button>';
  }).join('');
  h += '<div class="cnm-lista-mor">' + (lista || '<p class="vazio">Nenhum morador encontrado.</p>') + '</div>';
  if (l.length > (CNT.maisMor || 200)) h += '<button type="button" class="bt-pil" data-cnm="maisMor">Mostrar mais</button>';
  if (!m) h += '<p class="cnt-nota">Telefone e e-mail aparecem só para o síndico do condomínio. Você vê nome, vínculo e os botões de contato.</p>';
  return h;
}
/* ---------- Ficha da unidade ---------- */
function cnmAbrirFicha(id) {
  CNT.uf = 'carregando'; CNT.erro = ''; cntDesenhar();
  return api('contatos.fichaUnidade', { idUnidade: id }).then(function (r) {
    if (!$('cnt')) return;
    if (!r.ok) { CNT.uf = null; CNT.erro = r.mensagem || 'Não foi possível abrir a ficha.'; } else CNT.uf = r;
    cntDesenhar(); var c = $('cnt'); if (c) c.scrollTop = 0;
  });
}
function cnmHtmlPessoa(p, m) {
  var linha = m ? (p.telefones || []).concat(p.emails || []).join(' · ') : (p.mascara || '');
  var bts = p.temCelular ? (m ? '<a class="bt-pil cnm-bt" href="tel:+55' + esc(p.celular) + '">Ligar</a><button type="button" class="bt-pil cnm-bt" data-cnm-wa="' + esc(p.celular) + '">WhatsApp</button>'
    : '<button type="button" class="bt-pil cnm-bt" data-cnm-num="' + esc(p.idVinculo) + '" data-para="ligar">Ligar</button><button type="button" class="bt-pil cnm-bt" data-cnm-num="' + esc(p.idVinculo) + '" data-para="whatsapp">WhatsApp</button>' +
      '<button type="button" class="bt-pil cnm-bt" data-cnm-num="' + esc(p.idVinculo) + '" data-para="ver">Ver número</button>') : '';
  if (m && p.emails && p.emails.length) bts += '<a class="bt-pil cnm-bt" href="mailto:' + esc(p.emails[0]) + '">E-mail</a>';
  return '<div class="cnm-pes"><span class="cnm-av" aria-hidden="true">' + esc(cnmIniciais(p.nome)) + '</span><div class="cnm-pes-tx"><b>' + esc(p.nome) + '</b>' +
    (linha ? '<span class="cnt-sub cnm-linha" id="cnmN' + esc(p.idVinculo) + '">' + esc(linha) + '</span>' : '<span class="cnt-sub">Sem celular cadastrado</span>') +
    '<span class="cnt-chip">' + esc(p.rotulo) + '</span>' + (p.mesmoDoProprietario ? '<span class="cnt-sub">Mesmo contato do proprietário: quem é dono e mora aparece nos dois blocos.</span>' : '') +
    (bts ? '<div class="cnm-bts">' + bts + '</div>' : '') + '</div></div>';
}
function cnmHtmlFicha() {
  var f = CNT.uf; if (f === 'carregando') return '<p class="vazio">Abrindo a ficha…</p>';
  var u = f.unidade, m = f.visao === 'master', nada = !f.proprietarios.length && !f.quemMora.length;
  var h = '<button type="button" class="bt-pil cnt-voltar" data-cnm="voltarCondo">← ' + esc(u.condominio) + '</button>' +
    '<div class="cnm-cab"><h2>' + esc((/^\d/.test(u.rotulo) ? 'AP ' : '') + u.rotulo) + (u.grupo ? ' · ' + esc(u.grupo) : '') + '</h2><span class="cnm-cod">' + esc(u.condominio) + ' · ' + esc(u.codigo) + '</span>' +
    (m ? '' : '<span class="cnm-posto">Visão do posto</span>') + '</div>';
  if (m && f.conferir && f.conferir.length) h += '<div class="cnm-alerta" role="note">' + f.conferir.map(function (c) { return '<p>Conferir: ' + esc(c.texto) + '.</p>'; }).join('') +
    '<button type="button" class="bt-pil" data-cnt-aba="conferir">Resolver em A conferir</button></div>';
  if (!m && f.emConferencia) h += '<p class="cnm-nota-c">Dados em conferência pelo síndico.</p>';
  if (nada) {
    h += '<div class="cnm-bloco"><p class="vazio">Nenhum contato nesta unidade.</p>' + (m ? '<p class="cnt-nota">Cadastre no Google Contatos no padrão do nome (Nome - unidade - condomínio - código - vínculo); entra na próxima leitura.</p>' +
      '<a class="bt-pil" href="https://contacts.google.com/new" target="_blank" rel="noopener">Cadastrar contato</a>' : '') + '</div>';
  } else {
    [['Proprietário', f.proprietarios], ['Quem mora', f.quemMora]].forEach(function (b) {
      h += '<section class="cnm-bloco" aria-label="' + b[0] + '"><p class="cnm-bloco-t">' + b[0] + '</p>' + (b[1].length ? b[1].map(function (p) { return cnmHtmlPessoa(p, m); }).join('') : '<p class="cnt-sub">Ninguém cadastrado.</p>') + '</section>';
    });
  }
  if (m && f.historico && f.historico.length) h += '<details class="cnm-hist"><summary>Histórico · ' + f.historico.length + (f.historico.length === 1 ? ' ex-morador' : ' ex-moradores') + '</summary>' +
    f.historico.map(function (x) { return '<p class="cnt-h"><span>' + esc(x.nome) + '</span>' + esc(x.rotulo) + (x.ate ? ' · até ' + esc(String(x.ate).slice(0, 10)) : '') + '</p>'; }).join('') + '</details>';
  if (S.dados) h += cntHtmlAcoesFicha({ codigo: u.codigo, unidade: u.unidade, id: u.id }).replace('Abrir para', 'Abrir chamado desta unidade · ');
  h += '<p class="cnt-nota">O WhatsApp abre no WhatsApp Business (Android); no computador, no WhatsApp Web.' + (m ? '' : ' Cada abertura desta ficha fica registrada para o síndico.') + '</p>';
  return h;
}
function cnmNumero(b) {
  var idV = b.getAttribute('data-cnm-num'), para = b.getAttribute('data-para');
  var j = para === 'whatsapp' ? window.open('', '_blank') : null; // abre a aba no toque (bloqueio de pop-up), o endereço vem depois
  b.disabled = true;
  return api('contatos.numero', { idVinculo: idV, para: para }).then(function (r) {
    b.disabled = false;
    if (!r.ok) { if (j) j.close(); avisar(r.mensagem || 'Não foi possível pegar o número.', true); return; }
    var el = $('cnmN' + idV); if (el) el.textContent = r.exibir;
    if (para === 'ligar') cnmAbrirLink('tel:+55' + r.celular);
    else if (para === 'whatsapp') { var url = cnmWhats(r.celular); if (j && !/^intent:/.test(url)) j.location.href = url; else { if (j) j.close(); cnmAbrirLink(url); } }
    else if (b) { b.textContent = r.exibir; b.setAttribute('aria-label', 'Número: ' + r.exibir); }
  }, function () { b.disabled = false; if (j) j.close(); });
}
/* ---------- A conferir (master) ---------- */
function cnmCarregarConf() {
  return api('contatos.aConferir', CNT.acf ? { codigo: CNT.acf } : {}).then(function (r) {
    if (!$('cnt')) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível abrir A conferir.'; cntDesenhar(); return; }
    CNT.ac = r; cntDesenhar();
  });
}
function cnmHtmlConferir() {
  var r = CNT.ac; if (!r) { if (!CNT.carAc) { CNT.carAc = 1; cnmCarregarConf().then(function () { CNT.carAc = 0; }); } return '<p class="vazio">Carregando…</p>'; }
  var cods = {}; r.itens.forEach(function (i) { cods[i.codigo] = i.condominio; });
  var h = '<p class="cnt-nota">Diferenças entre o app, o Google Contatos e as listas. A sua escolha já é a aprovação.</p>' +
    '<div class="cnm-fila"><b>' + r.naFila + '</b> na fila do próximo lote do Google<span class="cnt-sub">' + esc(r.rotina) + '</span></div>';
  if (Object.keys(cods).length > 1 || CNT.acf) h += '<div class="cnt-chips" role="group" aria-label="Condomínio"><button type="button" class="cnt-fil" data-cnm-acf="" aria-pressed="' + (!CNT.acf) + '">Todos</button>' +
    Object.keys(cods).sort().map(function (c) { return '<button type="button" class="cnt-fil" data-cnm-acf="' + esc(c) + '" aria-pressed="' + (CNT.acf === c) + '">' + esc(cods[c]) + '</button>'; }).join('') + '</div>';
  if (CNT.erro) h += '<p class="cnt-erro" role="alert">' + esc(CNT.erro) + '</p>';
  if (!r.itens.length) return h + '<p class="vazio">Nada a conferir.</p>';
  h += '<div class="cnt-lista">' + r.itens.map(function (i) {
    var x = i.resolvido;
    return '<div class="cnt-card cnm-ci' + (x ? ' feito' : '') + '"><span class="cnm-ci-t">' + esc(i.tipo) + '</span><b>' + esc(i.condominio) + ' · ' + esc(i.onde) + '</b>' + (i.valor ? '<span class="cnt-sub">' + esc(i.valor) + '</span>' : '') +
      (x ? '<span class="cnt-chip ok">Resolvido: ' + esc(x.escolha) + '</span><span class="cnt-sub">Vai para o Google no próximo lote · sua escolha já é a aprovação</span>' +
        '<button type="button" class="bt-pil" data-cnm-desf="' + esc(i.chave) + '">Desfazer</button>'
        : '<div class="cnt-vinc" role="group" aria-label="Resolver">' + i.opcoes.map(function (o, k) { return '<button type="button" class="bt-pil" data-cnm-res="' + esc(i.chave) + '" data-k="' + k + '">' + esc(o) + '</button>'; }).join('') + '</div>') + '</div>';
  }).join('') + '</div>';
  return h;
}
function cnmResolver(b) {
  var k = b.getAttribute('data-cnm-res'), it = (CNT.ac.itens || []).filter(function (i) { return i.chave === k; })[0]; if (!it) return;
  var esc0 = it.opcoes[Number(b.getAttribute('data-k'))];
  return umaVez('cnmRes' + k, b, 'Salvando…', function () { return api('contatos.resolverConferencia', { chave: k, escolha: esc0 }); }).then(function (r) {
    if (!r || r.ignorado) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível salvar.'; cntDesenhar(); return; }
    CNT.erro = ''; CNT.lc = null; CNT.grade = null; cnmCarregarConf();
  });
}
function cnmDesfazer(b) {
  var k = b.getAttribute('data-cnm-desf');
  return umaVez('cnmDes' + k, b, 'Desfazendo…', function () { return api('contatos.desfazerConferencia', { chave: k }); }).then(function (r) {
    if (!r || r.ignorado) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível desfazer.'; cntDesenhar(); return; }
    CNT.lc = null; cnmCarregarConf();
  });
}
/* ---------- Postos designados (master; também em Configurações › Pessoas e acesso) ---------- */
function cnmCarregarPostos() {
  var cod = CNT.pcod;
  return api('contatos.postos', { codigo: cod }).then(function (r) {
    if (!$('cnt') || CNT.pcod !== cod) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível abrir os postos.'; cntDesenhar(); return; }
    CNT.pd = r; cntDesenhar();
  });
}
function cnmHtmlPostos() {
  if (!CNT.lc) { if (!CNT.carLc) { CNT.carLc = 1; cnmCarregarLista().then(function () { CNT.carLc = 0; }); } return '<p class="vazio">Carregando…</p>'; }
  var cs = CNT.lc.condominios || [];
  if (!CNT.pcod && cs.length) { CNT.pcod = cs[0].codigo; CNT.pd = null; }
  var h = '<p class="cnt-nota">Quem pode ver os moradores de cada condomínio. Por padrão ninguém vê: você designa um a um.</p>' +
    '<label class="cnt-busca"><span class="cnt-rot">Condomínio</span><select id="cnmPcod">' + cs.map(function (c) { return '<option value="' + esc(c.codigo) + '"' + (CNT.pcod === c.codigo ? ' selected' : '') + '>' + esc(c.nome) + ' · ' + esc(c.codigo) + '</option>'; }).join('') + '</select></label>';
  if (CNT.erro) h += '<p class="cnt-erro" role="alert">' + esc(CNT.erro) + '</p>';
  var r = CNT.pd; if (!r) { if (CNT.pcod && !CNT.carPd) { CNT.carPd = 1; cnmCarregarPostos().then(function () { CNT.carPd = 0; }); } return h + '<p class="vazio">Carregando…</p>'; }
  var lin = function (p, on) {
    return '<div class="cnm-pd"><span class="cnm-av" aria-hidden="true">' + esc(cnmIniciais(p.nome)) + '</span><span class="cnm-mor-tx"><b>' + esc(p.nome) + '</b><span class="cnt-sub">' + esc(p.papel) + '</span></span>' +
      (p.pelaMatriz ? '<span class="cnt-chip">pela matriz</span>' : '<button type="button" class="bt-pil" data-cnm-des="' + esc(p.email) + '" data-on="' + (on ? 0 : 1) + '">' + (on ? 'Remover' : 'Designar') + '</button>') + '</div>';
  };
  h += '<section class="cnm-bloco"><p class="cnm-bloco-t">Podem ver moradores · ' + r.designados.length + '</p>' + (r.designados.length ? r.designados.map(function (p) { return lin(p, true); }).join('') : '<p class="cnt-sub">Nenhum posto designado. Só você vê os moradores.</p>') + '</section>' +
    '<section class="cnm-bloco"><p class="cnm-bloco-t">Postos sem acesso · ' + r.semAcesso.length + '</p>' + (r.semAcesso.length ? r.semAcesso.map(function (p) { return lin(p, false); }).join('') : '<p class="cnt-sub">Todos os postos deste condomínio já podem ver.</p>') + '</section>' +
    '<div class="cnm-info"><p class="cnm-bloco-t">O que o posto designado vê</p><p>Nome, vínculo e unidade</p><p>Botões Ligar e WhatsApp; o número só aparece ao tocar</p><p>Abrir Ocorrência, Manutenção e Inspeção da unidade</p><p>Não vê e-mail, histórico nem "A conferir"; não exporta lista</p></div>' +
    '<section class="cnm-bloco"><p class="cnm-bloco-t">Quem abriu fichas · ' + r.aberturasSemana + ' na semana</p>' + (r.aberturas.length ? r.aberturas.map(function (a) {
      return '<p class="cnt-h"><span>' + esc(a.quem) + '</span>' + esc(a.oque) + ' · ' + esc(a.unidade) + ' · ' + esc(String(a.quando).slice(8, 10) + '/' + String(a.quando).slice(5, 7) + ' ' + String(a.quando).slice(11, 16)) + '</p>'; }).join('') : '<p class="cnt-sub">Nenhuma abertura nos últimos 7 dias.</p>') + '</section>';
  return h;
}
function cnmDesignar(b) {
  var email = b.getAttribute('data-cnm-des'), on = b.getAttribute('data-on') === '1';
  return umaVez('cnmDsg' + CNT.pcod + email, b, 'Salvando…', function () { return api('contatos.designar', { codigo: CNT.pcod, email: email, ligar: on }); }).then(function (r) {
    if (!r || r.ignorado) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível salvar.'; cntDesenhar(); return; }
    CNT.erro = ''; cnmCarregarPostos();
  });
}
/* Cliques do E3 (antes do cntClique antigo). true = tratado. */
function cnmClique(ev) {
  var b = ev.target.closest('[data-cnm],[data-cnm-cond],[data-cnm-sub],[data-cnm-tor],[data-cnm-fst],[data-cnm-fv],[data-cnm-uni],[data-cnm-wa],[data-cnm-num],[data-cnm-res],[data-cnm-desf],[data-cnm-acf],[data-cnm-des]'); if (!b) return false;
  var d = b.dataset;
  if (d.cnmCond) { cnmAbrirCondo(d.cnmCond); return true; }
  if (d.cnmSub) { CNT.sub = d.cnmSub; CNT.erro = ''; cntDesenhar(); return true; }
  if (d.cnmTor !== undefined) { CNT.torre = d.cnmTor; cntDesenhar(); return true; }
  if (d.cnmFst !== undefined) { CNT.fst = d.cnmFst; cntDesenhar(); return true; }
  if (d.cnmFv !== undefined) { CNT.fv = d.cnmFv; cntDesenhar(); return true; }
  if (d.cnmUni) { cnmAbrirFicha(d.cnmUni); return true; }
  if (d.cnmWa) { cnmAbrirLink(cnmWhats(d.cnmWa)); return true; }
  if (d.cnmNum) { cnmNumero(b); return true; }
  if (d.cnmRes) { cnmResolver(b); return true; }
  if (d.cnmDesf) { cnmDesfazer(b); return true; }
  if (d.cnmAcf !== undefined) { CNT.acf = d.cnmAcf; CNT.ac = null; cntDesenhar(); return true; }
  if (d.cnmDes) { cnmDesignar(b); return true; }
  switch (d.cnm) {
    case 'voltarLista': CNT.cod = ''; CNT.grade = null; CNT.mor = null; CNT.erro = ''; cntDesenhar(); return true;
    case 'voltarCondo': CNT.uf = null; CNT.erro = ''; if (!CNT.cod) CNT.aba = 'cond'; cntDesenhar(); if (CNT.cod && !CNT.grade) cnmCarregarGrade(); return true;
    case 'maisMor': CNT.maisMor = (CNT.maisMor || 200) + 200; cntDesenhar(); return true;
  }
  return false;
}
function cnmEntrada(ev) {
  var t = ev.target;
  if (t.id === 'cnmQ') { CNT.mq = t.value; clearTimeout(CNT.tq); CNT.tq = setTimeout(cntDesenhar, 180); return; }
  if (t.id === 'cnmPcod') { CNT.pcod = t.value; CNT.pd = null; CNT.erro = ''; cntDesenhar(); }
}
