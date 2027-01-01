/* ================= v1.152 (Navegação nova · N1c): continua o bloco NAV2, atrás do MESMO interruptor (nav.json) =================
   Prévia: claude/app-navegacao-nova-previa (Início por perfil, decisões 9 a 11); decisões do Willian de 01/01/2027 (Criar no Início
   do computador; o logo abre o Início; lista de ambientes e troca). Doc: claude/app-navegacao-nova-n1c-rascunho.
   Com o interruptor desligado nada daqui aparece nem responde (tudo confere NAV2.on; o CSS depende de body.nav2 ou de elementos que
   só existem com a navegação ligada).
   1) Início por perfil (?m=inicio), desenhado só com o que já está no aparelho (portal.inicio, tarefas.inicio e, para quem tem, o
      painel Bom dia já lido); em segundo plano confere se os dados estão velhos e os atualiza pelas leituras de sempre.
      painel (síndico, Adjunto e quem tiver a linha "Ver painel do ambiente"): Urgências · Precisa de você · Resumo por módulo;
      colaborador: o que está com ele; local (Equipe local): Abrir chamado e Registrar ocorrência + Meus chamados;
      hoje (Gestor e Líder de parceira): visitas de hoje, urgências e abertas por condomínio; operador: Minhas tarefas.
      Qual Início abre vem do motor 1.20.0 (S.portal.nav). Com motor anterior o site deduz pelo que já chega (e não há buscar em tudo).
   2) "Buscar em tudo" na janela da busca da N1b, só para quem tem a linha "Buscar em todos os módulos": tarefas abertas do aparelho
      (todas as categorias) na hora + portal.buscarTudo (leitura) para abertas que não estão no aparelho e concluídas.
      Contato de morador NÃO é buscado aqui: a linha "Procurar em Contatos" leva ao módulo, que busca pelo motor, com registro.
   3) Criar no Início do computador; no computador e no tablet, com um ambiente só, o logo abre o Início (perfil simples: como hoje).
   4) Ambientes: nome e lista vêm do motor (S.portal.nav); a troca chama portal.trocarAmbiente pelo gancho NAV2B.trocar.
   5) Perfil simples (barra fixa): o Início passa a ser o 1º item. Com 2 módulos o Sugerir sai da barra e vai para o menu da foto.
   Não edita N1a/N1b/1.151: embrulha nav2Ir, nav2Ctx, nav2CriarAqui, nav2Itens, nav2Lateral, nav2Desmontar, nav2Desenhar, nav2Ambientes, nav2Buscar,
   nav2BuscaAchar, nav2Aplicar, abrirMenuConta, desenhar e bdAtualizarTiles. Não toca nos blocos da M6 (gravação no banco novo, leitura da Fase A e envio do follow-up). */
var NAV2C = { hI: null, hC: null, primeira: true, marcaSub: null, conf: 0, tudo: false, seq: 0, rem: null, t: null, ops: [], sel: -1 };
API_LEITURA['portal.buscarTudo'] = 1;
NAV2B_CRIAR = NAV2B_CRIAR + ', [data-n2criar]';
var NAV2C_IC = {
  chamado: '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.5 6.5a4 4 0 0 0-5.2 5.2L4 17l3 3 5.3-5.3a4 4 0 0 0 5.2-5.2l-2.6 2.6-2.1-.5-.5-2.1z"/></svg>',
  ocorrencia: '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4l9 15H3z"/><path d="M12 10v4M12 17v.5"/></svg>',
  mais: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
  tudo: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
};

/* ---- o que o motor manda sobre a pessoa (motor 1.20.0); com motor anterior, o que dá para saber pelo que já chega ---- */
function nav2cNav() {
  var p = S.portal || {}, u = p.usuario || {}, n = p.nav;
  if (n && n.v && n.inicio) return n;
  var cs = (S.dados && S.dados.condos) || [], posto = cs.length > 0 && cs.every(function (c) { return c.portaria; });
  var casa = false; try { casa = !!(u.supervisorCasa || u.compras || ehCasa(u.empresa)); } catch (e) {}
  var ini = (u.master || u.adjunto) ? 'painel' : posto ? 'local' : casa ? 'colaborador' : (norm(u.perfil) === 'GESTOR' || cs.some(function (c) { return c.lider; })) ? 'hoje' : 'operador';
  return { v: 0, inicio: ini, painel: ini === 'painel', buscarTudo: false, ambiente: null, ambientes: null };
}
function nav2cPodeTudo() { var n = S.portal && S.portal.nav; return !!(NAV2.on && n && n.v && n.buscarTudo === true); }
function nav2cHoje() { try { return new Intl.DateTimeFormat('en-CA', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
function nav2cSauda() {
  var h = 12; try { h = +new Intl.DateTimeFormat('en-GB', { timeZone: TZ, hour: '2-digit', hour12: false }).format(new Date()) % 24; } catch (e) {}
  return h < 12 ? 'Bom dia' : h < 18 ? 'Boa tarde' : 'Boa noite';
}
function nav2cN(n, um, varios) { return n + ' ' + (n === 1 ? um : varios); }
function nav2cCond(cod) { var c = ''; try { c = nomeCondo(cod) || ''; } catch (e) {} return c || cod || ''; }

/* ---- 1) Início por perfil ---- */
function nav2cLinT(t, extra) { // uma tarefa: abre ao tocar
  var sub = [nav2cCond(t.condo), t.empresaRotulo || t.empresa, extra || t.etiqueta].filter(Boolean).join(' · ');
  return '<button type="button" class="mp-lin n2i-t" data-n2t="' + esc(t.id) + '"><span class="ico" aria-hidden="true">' + nav2SvgCat(t.categoria, 18) + '</span>' +
    '<span class="tx"><b>' + esc(t.titulo || t.id) + '</b><small>' + esc(sub) + '</small></span>' +
    (t.urgencia ? '<span class="n2i-tag urg">Urgência</span>' : t.urgente ? '<span class="n2i-tag">Prioridade</span>' : '') + IC.chevD + '</button>';
}
function nav2cLin(attrs, ic, t, s, selo) {
  return '<button type="button" class="mp-lin" ' + attrs + '><span class="ico" aria-hidden="true">' + ic + '</span><span class="tx"><b>' + esc(t) + '</b>' + (s ? '<small>' + esc(s) + '</small>' : '') + '</span>' +
    (selo ? '<span class="selo estatico" aria-hidden="true">' + esc(selo) + '</span>' : '') + IC.chevD + '</button>';
}
function nav2cSec(id, titulo, conta, corpo) {
  return '<section class="n2i-sec" aria-labelledby="' + id + '"><div class="n2i-cab"><h2 class="mp-rot" id="' + id + '">' + esc(titulo) + '</h2>' + (conta ? '<span class="n2i-n">' + esc(conta) + '</span>' : '') + '</div>' + corpo + '</section>';
}
function nav2cVazio(txt) { return '<p class="n2i-vazio">' + esc(txt) + '</p>'; }
function nav2cLista(rot, linhas) { return '<div class="mp-lista" role="group" aria-label="' + esc(rot) + '">' + linhas.join('') + '</div>'; }
function nav2cMais(n, rot, attrs) { return n > 0 ? '<button type="button" class="n2i-mais" ' + attrs + '>' + esc(rot) + '</button>' : ''; }
function nav2cPeso(t) { return (t.urgencia ? 0 : 1) * 1000 + (t.urgente ? (t.posicao || 99) : 500); }

function nav2cModelo() {
  var p = S.portal || {}, u = p.usuario || {}, d = S.dados, nv = nav2cNav(), amb = nv.ambiente && nv.ambiente.nome;
  var nome = String(u.nome || '').trim().split(/\s+/)[0] || '';
  var dia = ''; try { dia = new Intl.DateTimeFormat('pt-BR', { timeZone: TZ, weekday: 'long', day: 'numeric', month: 'long' }).format(new Date()); dia = dia.charAt(0).toUpperCase() + dia.slice(1); } catch (e) {}
  var m = { tipo: nv.inicio, titulo: nav2cSauda() + (nome ? ', ' + nome : ''), sub: dia, pronto: !!d, ts: (d && d.tarefas) || [], parcial: !!(d && d.parcial && d.parcial.contagens), eu: String(u.nome || '').trim() };
  m.urg = m.ts.filter(function (t) { return t.urgencia || t.urgente; }).sort(function (a, b) { return nav2cPeso(a) - nav2cPeso(b); });
  m.comigo = m.ts.filter(function (t) { return t.paraVoce; }).sort(function (a, b) { return nav2cPeso(a) - nav2cPeso(b); });
  m.perguntas = ((d && d.andamentos) || []).filter(function (a) { return a.chamado; }).length;
  return m;
}
/* O que espera uma decisão ou resposta da pessoa, com o que o app já sabe (nenhuma leitura nova). */
function nav2cPrecisa(m) {
  var l = [], p = S.portal || {}, g = p.gestao || {}, k = S.bd && S.bd.kpis, n;
  if (m.perguntas) l.push(nav2cLin('data-nav2="avisos"', nav2Svg(NAV2_IC.sino, 18), nav2cN(m.perguntas, 'pergunta para você', 'perguntas para você'), 'Responda pelos avisos', m.perguntas));
  if (k && k.pagamentos) l.push(nav2cLin('data-acao="bomdia"', ICO_SOL_N2(), nav2cN(k.pagamentos, 'pagamento a confirmar', 'pagamentos a confirmar'), 'No Bom dia', k.pagamentos));
  if (k && k.comVoce) l.push(nav2cLin('data-acao="bomdia"', ICO_SOL_N2(), nav2cN(k.comVoce, 'acompanhamento com você', 'acompanhamentos com você'), k.vencidos ? nav2cN(k.vencidos, 'prazo vencido', 'prazos vencidos') : 'No Bom dia', k.comVoce));
  if (g.pedidos) l.push(nav2cLin('data-acao="pedidos"', IC.caixa, nav2cN(g.pedidos, 'pedido de acesso', 'pedidos de acesso'), 'Aguardando a sua aprovação', g.pedidos));
  n = (p.pedidosInspecao && p.pedidosInspecao.aguardando) || 0;
  if (n) l.push(nav2cLin('data-nav2="avisos"', nav2Svg(NAV2_IC.feito, 18), nav2cN(n, 'pedido de inspeção', 'pedidos de inspeção'), 'Aprove ou recuse pelos avisos', n));
  n = (p.solicitacoes && p.solicitacoes.aguardando) || 0;
  if (n) l.push(nav2cLin('data-acao="solicitacoes"', nav2Svg(NAV2_IC.lista, 18), nav2cN(n, 'solicitação aguardando você', 'solicitações aguardando você'), 'Ocorrências', n));
  n = 0; try { n = evoDecidirN(); } catch (e) {}
  if (n && MODULOS.evolucao.pode()) l.push(nav2cLin('data-acao="evolucao"', nav2Svg(NAV2_IC.ideia, 18), nav2cN(n, 'sugestão do app para decidir', 'sugestões do app para decidir'), 'Evolução do app', n));
  return l;
}
function ICO_SOL_N2() { try { return nav2Svg(ICO_SOL, 18); } catch (e) { return nav2Svg(NAV2_IC.inicio, 18); } }
function nav2cResumo(inv) { // um cartão por módulo que a pessoa tem
  var ts = (S.dados && S.dados.tarefas) || [], parcial = !!(S.dados && S.dados.parcial && S.dados.parcial.contagens);
  return inv.filter(function (x) { return (x.grupo === 'op' || x.grupo === 'rel' || x.grupo === 'com') && (x.cat || !/^(agenda|programadas|roteiros|relatorios|notificacoes)$/.test(x.acao)); }).map(function (x) {
    var sub = x.sub || '', urg = 0;
    if (x.cat) {
      var c = { n: 0, u: 0 }; try { c = contagemCat(x.cat); } catch (e) {}
      var par = parcial ? 0 : ts.filter(function (t) { return t.categoria === x.cat && t.etiqueta; }).length;
      urg = parcial ? 0 : ts.filter(function (t) { return t.categoria === x.cat && t.urgencia; }).length;
      sub = c.n ? [nav2cN(c.n, 'aberta', 'abertas'), c.u ? nav2cN(c.u, 'prioridade', 'prioridades') : '', par ? nav2cN(par, 'parada ou atrasada', 'paradas ou atrasadas') : ''].filter(Boolean).join(' · ') : 'Nada aberto';
    } else if (/^\d+$/.test(x.selo) && +x.selo) sub = (sub ? sub + ' · ' : '') + x.selo;
    return '<button type="button" class="n2-mod" ' + (x.cat ? 'data-menucat="' + esc(x.cat) + '"' : 'data-acao="' + esc(x.acao) + '"') + '><span class="n2-mod-ic">' + (x.cat ? nav2SvgCat(x.cat, 22) : nav2Svg(x.svg, 22)) + '</span><b>' + esc(x.nome) + '</b><small>' + esc(sub) + '</small>' +
      (urg ? '<span class="n2i-tag urg n2i-tag-c">' + nav2cN(urg, 'urgência', 'urgências') + '</span>' : (x.urg ? '<span class="n2-urg" aria-label="com prioridades"></span>' : '')) + '</button>';
  });
}
function nav2cCatDe(re) { // categoria em que a pessoa pode criar, pelo nome (Manutenção, Ocorrência)
  return nav2Onde().filter(function (c) { return re.test(norm(c.nome)); })[0] || null;
}
function nav2cHtml(m) {
  if (!m.pronto) return '<p class="vazio">Carregando…</p>';
  var inv = nav2Inv(), h = '', L = 6, l, resto, bd = false; try { bd = temBomDia(); } catch (e) {}
  var aviso = m.parcial ? '<p class="n2i-nota">Há muitas tarefas abertas: as listas abaixo mostram só as do módulo ' + esc((S.dados.parcial && S.dados.parcial.categoria) || 'aberto') + '. Os números do resumo contam tudo.</p>' : '';
  var secUrg = function (rot) {
    return nav2cSec('n2iU', rot || 'Urgências', m.urg.length ? String(m.urg.length) : '', m.urg.length ? nav2cLista('Urgências', m.urg.slice(0, L).map(function (t) { return nav2cLinT(t); })) +
      (m.urg.length > L ? '<p class="n2i-resto">e mais ' + (m.urg.length - L) + ' com prioridade nas listas dos módulos.</p>' : '') : nav2cVazio('Nenhuma urgência nem prioridade agora.'));
  };
  if (m.tipo === 'painel') {
    var prec = nav2cPrecisa(m);
    h += aviso + secUrg();
    l = m.comigo.filter(function (t) { return m.urg.indexOf(t) < 0; });
    h += nav2cSec('n2iP', 'Precisa de você', (prec.length + l.length) ? String(prec.length + l.length) : '', (prec.length || l.length) ?
      nav2cLista('Precisa de você', prec.concat(l.slice(0, 4).map(function (t) { return nav2cLinT(t, 'direcionada a você'); }))) + (l.length > 4 ? '<p class="n2i-resto">e mais ' + (l.length - 4) + ' direcionadas a você.</p>' : '')
      : nav2cVazio(bd && !S.bd ? 'Conferindo o que espera por você…' : 'Nada esperando por você agora.'));
    resto = nav2cResumo(inv);
    h += nav2cSec('n2iR', 'Resumo por módulo', '', resto.length ? '<div class="n2-grade" role="group" aria-label="Resumo por módulo">' + resto.join('') + '</div>' : nav2cVazio('Nenhum módulo ligado.'));
  } else if (m.tipo === 'local') {
    var cm = nav2cCatDe(/^MANUTEN/), co = nav2cCatDe(/OCORR/), outras = nav2Onde().filter(function (c) { return c !== cm && c !== co; });
    var bt = function (c, rot, sub, ic) { return '<button type="button" class="n2i-big" data-n2nova="' + esc(c.nome) + '"><span class="n2i-big-ic" aria-hidden="true">' + ic + '</span><span class="n2i-big-tx"><b>' + esc(rot) + '</b><small>' + esc(sub) + '</small></span></button>'; };
    var bts = (cm ? bt(cm, 'Abrir chamado', 'Algo quebrou ou precisa de conserto', NAV2C_IC.chamado) : '') + (co ? bt(co, 'Registrar ocorrência', 'Algo aconteceu e precisa ficar registrado', NAV2C_IC.ocorrencia) : '') +
      (!cm && !co ? outras.slice(0, 2).map(function (c) { return bt(c, 'Criar em ' + c.nome, c.explicacao || 'Abrir uma tarefa nova', NAV2C_IC.chamado); }).join('') : '');
    h += bts ? '<div class="n2i-bigs' + (cm && co ? '' : ' um') + '" role="group" aria-label="Criar">' + bts + '</div>' : '';
    l = m.ts.filter(function (t) { return m.eu && t.criadoPor === m.eu; });
    h += aviso + nav2cSec('n2iM', 'Meus chamados', l.length ? String(l.length) : '', l.length ? nav2cLista('Meus chamados', l.slice(0, 10).map(function (t) { return nav2cLinT(t, t.etiqueta || ('aberto ' + haQuanto(t.criadoEm))); })) +
      (l.length > 10 ? '<p class="n2i-resto">e mais ' + (l.length - 10) + ' na lista.</p>' : '') : nav2cVazio('Você não tem chamado aberto.'));
    if (m.comigo.length) h += nav2cSec('n2iC', 'Com você', String(m.comigo.length), nav2cLista('Com você', m.comigo.slice(0, 5).map(function (t) { return nav2cLinT(t, 'direcionada a você'); })));
    h += nav2cMais(m.ts.length, 'Ver as ' + nav2cN(m.ts.length, 'tarefa aberta', 'tarefas abertas') + ' do condomínio', 'data-nav2="cat" data-n2v=""');
  } else if (m.tipo === 'hoje') {
    var hoje = nav2cHoje(), vis = m.ts.filter(function (t) { return t.proxVisita && t.proxVisita.dia === hoje; }).sort(function (a, b) { return String(a.proxVisita.hora).localeCompare(String(b.proxVisita.hora)); });
    h += aviso + nav2cSec('n2iV', 'Visitas de hoje', vis.length ? String(vis.length) : '', vis.length ? nav2cLista('Visitas de hoje', vis.slice(0, 8).map(function (t) { return nav2cLinT(t, 'visita às ' + t.proxVisita.hora); })) : nav2cVazio('Nenhuma visita marcada para hoje.'));
    h += secUrg('Urgências e prioridades');
    var por = {}; m.ts.forEach(function (t) { var o = por[t.condo] = por[t.condo] || { n: 0, u: 0 }; o.n++; if (t.urgencia || t.urgente) o.u++; });
    l = Object.keys(por).sort(function (a, b) { return por[b].u - por[a].u || por[b].n - por[a].n; });
    h += nav2cSec('n2iK', 'Abertas por condomínio', l.length ? String(m.ts.length) : '', l.length ? '<div class="n2i-conds" role="list">' + l.map(function (c) {
      return '<div class="n2i-cond" role="listitem"><b>' + esc(nav2cCond(c)) + '</b><span>' + nav2cN(por[c].n, 'aberta', 'abertas') + (por[c].u ? ' · ' + nav2cN(por[c].u, 'com prioridade', 'com prioridade') : '') + '</span></div>'; }).join('') + '</div>' : nav2cVazio('Nenhuma tarefa aberta.'));
    if (m.comigo.length) h += nav2cSec('n2iC', 'Com você', String(m.comigo.length), nav2cLista('Com você', m.comigo.slice(0, 5).map(function (t) { return nav2cLinT(t, 'direcionada a você'); })));
    h += nav2cMais(m.ts.length, 'Abrir a lista de tarefas', 'data-nav2="cat" data-n2v=""');
  } else { // colaborador e operador: o que está com a pessoa
    var op = m.tipo === 'operador', minhas = m.comigo, outras2 = m.ts.filter(function (t) { return !t.paraVoce && !t.soAcompanha; });
    if (m.perguntas) h += '<div class="mp-lista" role="group" aria-label="Perguntas">' + nav2cLin('data-nav2="avisos"', nav2Svg(NAV2_IC.sino, 18), nav2cN(m.perguntas, 'pergunta para você', 'perguntas para você'), 'Responda pelos avisos', m.perguntas) + '</div>';
    h += aviso + nav2cSec('n2iC', op ? 'Minhas tarefas' : 'Com você', minhas.length ? String(minhas.length) : '', minhas.length ? nav2cLista(op ? 'Minhas tarefas' : 'Com você', minhas.slice(0, 10).map(function (t) { return nav2cLinT(t); })) +
      (minhas.length > 10 ? '<p class="n2i-resto">e mais ' + (minhas.length - 10) + ' na lista.</p>' : '') : nav2cVazio(op ? 'Nenhuma tarefa direcionada a você agora.' : 'Nada direcionado a você agora.'));
    if (op) {
      l = outras2.slice().sort(function (a, b) { return nav2cPeso(a) - nav2cPeso(b); });
      if (l.length) h += nav2cSec('n2iE', 'Da equipe', String(l.length), nav2cLista('Da equipe', l.slice(0, 8).map(function (t) { return nav2cLinT(t); })) + (l.length > 8 ? '<p class="n2i-resto">e mais ' + (l.length - 8) + ' na lista.</p>' : ''));
    } else {
      if (m.urg.some(function (t) { return !t.paraVoce; })) h += secUrg('Urgências e prioridades');
      resto = nav2cResumo(inv);
      if (resto.length) h += nav2cSec('n2iR', 'Seus módulos', '', '<div class="n2-grade" role="group" aria-label="Seus módulos">' + resto.join('') + '</div>');
    }
    h += nav2cMais(m.ts.length, 'Abrir a lista de tarefas', 'data-nav2="cat" data-n2v=""');
  }
  if (bd) h += '<div class="mp-lista n2i-bd" role="group" aria-label="Painel do dia">' + nav2cLin('data-acao="bomdia"', ICO_SOL_N2(), 'Bom dia', 'Acompanhamentos, pagamentos e rotinas do dia', S.bd && S.bd.selo > 0 ? String(S.bd.selo) : '') + '</div>';
  return h + '<p class="n2-pe" id="n2iPe"></p>';
}
function nav2cPe() { // de quando são os dados e se está conferindo
  var el = $('n2iPe'); if (!el) return;
  var ult = 0; try { ult = ATZ.ultima || 0; } catch (e) {}
  var min = ult ? Math.floor((Date.now() - ult) / 60000) : -1, busy = false; try { busy = recarregando || !!S.bdCarregando; } catch (e) {}
  el.textContent = busy ? 'Conferindo…' : min < 0 ? '' : min < 1 ? 'Atualizado agora' : 'Atualizado há ' + min + ' min';
}
function nav2cCorpo(m) {
  var el = $('n2Ini'); if (!el) return;
  m = m || nav2cModelo();
  var h = nav2cHtml(m);
  if (h !== NAV2C.hI) { NAV2C.hI = h; nav2Por(el, h); }
  var cab = document.querySelector('#modHost .mod-cab'); if (cab) {
    var h1 = cab.querySelector('h1'), sm = cab.querySelector('small'), pode = nav2Onde().length > 0, b = cab.querySelector('[data-n2criar]');
    if (h1 && h1.textContent !== m.titulo) h1.textContent = m.titulo;
    if (sm && sm.textContent !== m.sub) sm.textContent = m.sub;
    if (pode && !b) cab.insertAdjacentHTML('beforeend', '<button type="button" class="bt n2i-criar" data-n2criar aria-haspopup="dialog">' + NAV2C_IC.mais + '<span>Criar</span></button>');
    else if (!pode && b) b.remove();
  }
  nav2cPe();
}
function nav2cMontar() {
  NAV2C.hI = null;
  var m = nav2cModelo();
  moduloTela(m.titulo, m.sub, '<div class="mp n2-tela n2i" id="n2Ini"></div>', function (raiz) { raiz.classList.add('n2i-jan'); raiz.addEventListener('click', nav2cClique); });
  nav2cCorpo(m);
  nav2cConferir();
}
/* Em segundo plano: se o que está no aparelho é velho, busca de novo pelas leituras de sempre (a tela já está desenhada). */
function nav2cConferir() {
  if (!NAV2.on || modAtual !== 'inicio' || document.visibilityState !== 'visible') return;
  var agora = Date.now(); if (agora - NAV2C.conf < 20000) return; NAV2C.conf = agora;
  var ult = 0; try { ult = ATZ.ultima || 0; } catch (e) {}
  try { if (S.sessao && !recarregando && (!S.dados || agora - ult > 120000)) recarregar().then(nav2cPe, nav2cPe); } catch (e) {}
  try { if (nav2cNav().inicio === 'painel' && temBomDia() && !S.bdCarregando && (!S.bd || agora - (S.bdEm || 0) > 60000)) bdCarregar(false); } catch (e) {}
  nav2cPe();
}
function nav2cClique(e) {
  if (!NAV2.on || !e.target.closest) return;
  var b = e.target.closest('[data-n2t]');
  if (b) { e.preventDefault(); if (Date.now() - NAV2B.trava < 350) return; NAV2B.trava = Date.now(); abrirTarefa(b.getAttribute('data-n2t')); return; }
  b = e.target.closest('[data-n2nova]');
  if (b) { e.preventDefault(); if (Date.now() - NAV2B.criarEm < 450) return; NAV2B.criarEm = Date.now(); nav2cNova(b.getAttribute('data-n2nova'), b); NAV2B.trava = Date.now(); } // o 2º toque de um clique duplo não cai no formulário que acabou de abrir
}
function nav2cNova(cat, quem) { // botão grande do posto: vai direto ao formulário; se a categoria aceita voz ou mídia, a folha do Criar
  var ops = nav2ComoCriar(cat);
  if (ops.length <= 1) { nav2Fazer('escrever', cat); return; }
  NAV2B.quemCriar = quem;
  abrirJanela(faixaAtiva() ? 'Criar em ' + cat : 'Criar tarefa', 'Como você quer criar?', '<div class="jan-corpo n2-folha"><div class="mp-lista" role="group" aria-label="Como criar">' +
    ops.map(function (o) { return nav2Lin('data-n2c="' + o.k + '" data-n2v="' + esc(cat) + '"', o.ic, o.t, o.s); }).join('') + '</div></div>', 'centro', function (raiz) {
    raiz.addEventListener('click', function (ev) { var x = ev.target.closest('[data-n2c]'); if (!x || Date.now() - NAV2B.criarEm < 450) return; nav2Fazer(x.getAttribute('data-n2c'), x.getAttribute('data-n2v') || ''); });
    nav2EscVolta(raiz, quem);
    var p = raiz.querySelector('[data-n2c]'); if (p) p.focus({ preventScroll: true });
  });
}
MODULOS.inicio = { pode: function () { return NAV2.on; }, abrir: function () { nav2cMontar(); } };

/* ---- o Início passa a ser a tela nova (antes: Bom dia ou o começo da lista) ---- */
var nav2IrBase = nav2Ir;
nav2Ir = function (tipo, v) {
  if (tipo !== 'inicio') { nav2IrBase(tipo, v); return; }
  fecharCamadas();
  if (modAtual === 'inicio') { var el = $('n2Ini'); if (el) el.scrollTo({ top: 0, behavior: 'smooth' }); nav2cConferir(); return; }
  ir('inicio');
};
/* No Início, a barra lembra o último módulo e o Criar pergunta "Criar em…" (como já era no Bom dia e em Módulos). */
var nav2CtxBase = nav2Ctx;
nav2Ctx = function (inv) {
  if (modAtual !== 'inicio') return nav2CtxBase(inv);
  modAtual = 'modulos'; try { return nav2CtxBase(inv); } finally { modAtual = 'inicio'; }
};
var nav2CriarAquiBase = nav2CriarAqui;
nav2CriarAqui = function (onde) { return modAtual === 'inicio' ? null : nav2CriarAquiBase(onde); };
/* Barra e coluna: o Início marca a tela nova (e o Bom dia, que se abre por ela). Perfil simples: o Início entra como 1º item. */
var nav2ItensBase = nav2Itens;
nav2Itens = function (inv) {
  var B = nav2ItensBase(inv), noInicio = modAtual === 'inicio' || modAtual === 'bomdia';
  try {
    if (B.simples) {
      var l = B.itens.filter(function (o) { return !(o.attrs && /data-nav2="inicio"/.test(o.attrs)); });
      var mods = l.filter(function (o) { return o.attrs && /data-nav2="cat"/.test(o.attrs); });
      var criar = l.filter(function (o) { return o.criar; })[0], avisos = l.filter(function (o) { return o.attrs && /data-nav2="avisos"/.test(o.attrs); })[0], sug = l.filter(function (o) { return o.attrs && /data-acao="sugerir"/.test(o.attrs); })[0];
      var ini = { rot: 'Início', svg: NAV2_IC.inicio, attrs: 'data-nav2="inicio"', atual: noInicio };
      B.itens = mods.length > 1 ? [ini, mods[0], criar, mods[1], avisos] : [ini].concat(mods, [criar, avisos, sug]);
      B.itens = B.itens.filter(Boolean); B.semSugerir = mods.length > 1;
    } else B.itens.forEach(function (o) { if (o.attrs && /data-nav2="inicio"/.test(o.attrs)) o.atual = noInicio; });
  } catch (e) {}
  NAV2C.semSugerir = !!B.semSugerir;
  return B;
};
var nav2LateralBase = nav2Lateral;
nav2Lateral = function (inv, simples) {
  nav2LateralBase(inv, simples);
  try {
    var a = $('nav2Lat'); if (!a) return;
    var b = a.querySelector('[data-nav2="inicio"]');
    if (!b && simples) { a.insertAdjacentHTML('afterbegin', '<button class="lat-item" type="button" data-nav2="inicio" aria-label="Início">' + nav2Svg(NAV2_IC.inicio, 20) + '<span style="flex:1">Início</span></button>'); b = a.firstChild; }
    if (b) { if (modAtual === 'inicio' || modAtual === 'bomdia') b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); }
  } catch (e) {}
};
/* Sugerir no menu da foto quando saiu da barra fixa (perfil simples com 2 módulos). */
var nav2cContaBase = abrirMenuConta;
abrirMenuConta = function () {
  nav2cContaBase.apply(this, arguments);
  try {
    if (!NAV2.on || !NAV2C.semSugerir || !document.body.classList.contains('nav2-simples') || faixa() === 'computador') return;
    var m = $('camadas').querySelector('.menu.conta'), sep = m && m.querySelector('.mc-sep');
    if (sep && !m.querySelector('[data-acao="sugerir"]')) sep.insertAdjacentHTML('beforebegin', '<button class="menu-item n2-sug" data-acao="sugerir">' + nav2Svg(NAV2_IC.ideia, 18) + 'Sugerir melhoria</button>');
  } catch (e) {}
};

/* ---- 3) o logo abre o Início (computador e tablet, um ambiente só; perfil simples segue com o menu de hoje) ---- */
function nav2cLogoInicio() { return NAV2.on && faixa() !== 'celular' && !document.body.classList.contains('nav2-simples') && nav2Ambientes().length < 2; }
window.addEventListener('click', function (e) {
  if (NAV2.on && e.target.closest && e.target.closest('[data-n2criar]')) { NAV2B.trava = Date.now(); return; } // clique duplo no Criar do cabeçalho: o 2º toque não fecha a folha
  if (!NAV2.on || !e.target.closest || !e.target.closest('#btMarca') || !nav2cLogoInicio()) return;
  e.preventDefault(); e.stopPropagation(); nav2Ir('inicio', '');
}, true);

/* ---- 4) ambientes: nome e lista vêm do motor; a troca liga no gancho da N1b ---- */
var nav2AmbientesBase = nav2Ambientes;
nav2Ambientes = function () {
  var p = S.portal || {}, n = p.nav, l = n && Array.isArray(n.ambientes) ? n.ambientes.filter(function (a) { return a && a.id && a.nome; }) : [];
  if (!l.length || (Array.isArray(p.ambientes) && p.ambientes.length)) return nav2AmbientesBase(); // sem a lista do motor (ou com a lista no lugar antigo da N1b): como na N1b
  var topo = NAV2C.marcaSub !== null ? NAV2C.marcaSub : ((document.querySelector('.marca-sub') || {}).textContent || '');
  l = l.map(function (a) { var nome = String(a.nome); return { id: String(a.id), nome: norm(nome) === norm(topo) ? topo.trim() : nome, atual: !!a.atual }; }); // mesmo nome do topo: mantém a grafia que a tela já mostra
  if (!l.some(function (a) { return a.atual; })) l[0].atual = true;
  return l;
};
function nav2cMarca() {
  var b = $('btMarca'), s = document.querySelector('.marca-sub'); if (!b || !s) return;
  var n = S.portal && S.portal.nav, nome = n && n.ambiente && n.ambiente.nome ? String(n.ambiente.nome) : '';
  if (NAV2C.marcaSub === null) NAV2C.marcaSub = s.textContent;
  if (nome && norm(nome) !== norm(s.textContent)) s.textContent = nome; // o nome do cadastro; igual ao de hoje, nada muda na tela
  if (nav2cLogoInicio()) { b.setAttribute('aria-label', (s.textContent.trim() ? s.textContent.trim() + ': ' : '') + 'abrir o Início'); b.removeAttribute('aria-haspopup'); b.removeAttribute('tabindex'); }
}
NAV2B.trocar = function (a) {
  if (!a || !a.id || NAV2C.trocando) return;
  NAV2C.trocando = true; NAV2B.trava = Date.now(); // o resto de um clique duplo no menu não cai no que está atrás
  var b = $('btMarca'); if (b) b.setAttribute('aria-busy', 'true');
  var fim = function () { NAV2C.trocando = false; var x = $('btMarca'); if (x) x.removeAttribute('aria-busy'); };
  api('portal.trocarAmbiente', { id: a.id }).then(function (r) {
    fim();
    if (!r || !r.ok) { if (r && r.codigo !== 'REDE' && r.codigo !== 'EM_CURSO') avisar((r && r.mensagem) || 'Não foi possível trocar de ambiente. Nada mudou.', true); return; }
    if (S.portal && S.portal.nav && Array.isArray(r.ambientes)) { S.portal.nav.ambientes = r.ambientes; S.portal.nav.ambiente = r.ambiente; }
    if (!r.mudou) { nav2Aplicar(); return; }
    avisar('Ambiente: ' + ((r.ambiente && r.ambiente.nome) || a.nome));
    S.dados = null; S.bd = null; NAV2C.hI = null;
    if (S.selId) fecharDetalhe();
    ir('inicio', { substituir: true }); nav2cCorpo();
    recarregar();
  }, fim);
};

/* ---- 2) buscar em tudo, dentro da janela da busca da N1b ---- */
var nav2BuscaAcharBase = nav2BuscaAchar;
nav2BuscaAchar = function (q, cx, inv) { // "Ir para": o Bom dia continua ao alcance (agora o Início é a tela nova)
  var r = nav2BuscaAcharBase(q, cx, inv);
  try {
    var bd = inv.filter(function (x) { return x.acao === 'bomdia'; })[0], tk = norm(q).split(/\s+/).filter(Boolean);
    if (bd && (tk.length || !cx.tarefas) && !r.ds.some(function (d) { return d.v === 'bomdia'; }) && tk.every(function (k) { return norm('Bom dia painel do dia').indexOf(k) >= 0; }))
      r.ds.push({ tipo: 'a', v: 'bomdia', t: 'Bom dia', s: 'Painel do dia', svg: ICO_SOL_N2() });
  } catch (e) {}
  return r;
};
function nav2cIrBuscar(mod, q) { // leva o texto ao campo de busca do próprio módulo (Contatos e Conversas buscam pelo motor)
  fecharCamadas(); ir(mod);
  var n = 0, t = setInterval(function () {
    var cx = null; n++;
    try { cx = nav2BuscaCtx(); } catch (e) {}
    if (modAtual !== mod || n > 25) { clearInterval(t); return; }
    if (cx && cx.aba && !NAV2C.abaCli) { NAV2C.abaCli = 1; cx.aba.click(); return; }
    var c = cx && cx.campo; if (!c) return;
    clearInterval(t); NAV2C.abaCli = 0;
    c.value = q; c.dispatchEvent(new Event('input', { bubbles: true })); nav2FocarCampo(c);
  }, 120);
  NAV2C.abaCli = 0;
}
function nav2cBuscaMontar(raiz, cx) {
  var q = raiz.querySelector('#n2Q'), R = raiz.querySelector('#n2R'), st = raiz.querySelector('#n2BS'), corpo = raiz.querySelector('.n2-busca'), bq = raiz.querySelector('.n2-bq');
  if (!q || !R || !corpo || raiz.querySelector('#n2Tudo')) return;
  raiz.classList.add('n2-tudo-jan');
  var tit = raiz.querySelector('.jan-cab b'), sub = raiz.querySelector('.jan-cab small'), rot0 = { t: tit ? tit.textContent : '', s: sub ? sub.textContent : '', ph: q.getAttribute('placeholder') || '' };
  bq.insertAdjacentHTML('afterend', '<div class="n2-tudo-l"><button type="button" class="n2-tudo" id="n2Tudo" role="switch" aria-checked="false">' + NAV2C_IC.tudo + '<span>Buscar em tudo</span><i aria-hidden="true"></i></button></div>');
  R.insertAdjacentHTML('afterend', '<p class="n2-bs" id="n2TS" role="status" hidden></p><div id="n2RT" role="listbox" aria-label="Resultados em todos os módulos" hidden></div>');
  var bt = raiz.querySelector('#n2Tudo'), RT = raiz.querySelector('#n2RT'), TS = raiz.querySelector('#n2TS'), inv = nav2Inv(), seq = 0, rem = null, remQ = '', timer = null, ops = [], sel = -1, carregando = false, erroRem = '';
  var marcar = function (i) {
    sel = !ops.length || i < 0 ? -1 : Math.min(ops.length - 1, i);
    Array.prototype.forEach.call(RT.querySelectorAll('.n2-op'), function (el, k) { el.setAttribute('aria-selected', k === sel ? 'true' : 'false'); if (k === sel) { q.setAttribute('aria-activedescendant', el.id); try { el.scrollIntoView({ block: 'nearest' }); } catch (e) {} } });
    if (sel < 0) q.removeAttribute('aria-activedescendant');
  };
  var op = function (o, i) {
    return '<div class="n2-op" role="option" id="n2t' + i + '" aria-selected="false" data-i="' + i + '"><span class="ico" aria-hidden="true">' + (o.svg || nav2Svg(NAV2_IC.lista, 18)) + '</span><span class="tx"><b>' + esc(o.t) + '</b>' + (o.s ? '<small>' + esc(o.s) + '</small>' : '') + '</span>' +
      (o.tag ? '<span class="n2-op-urg' + (o.tagCls ? ' ' + o.tagCls : '') + '">' + esc(o.tag) + '</span>' : '') + '</div>';
  };
  var grupo = function (rot) { return '<div class="n2-rt" aria-hidden="true">' + esc(rot) + '</div>'; };
  var pintar = function () {
    var txt = q.value, limpo = norm(txt).replace(/\s+/g, ' ').trim(), curto = limpo.replace(/ /g, '').length < 2, html = '', i = 0, vistos = {};
    ops = [];
    if (!curto) {
      var loc = nav2BuscaAchar(txt, { tarefas: true, cat: '' }, inv);
      var ab = loc.ts.map(function (o) { vistos[o.v] = 1; var t = null; try { t = tarefaPorId(o.v); } catch (e) {} return { tipo: 't', v: o.v, t: o.t, s: [t ? t.categoria : '', o.s].filter(Boolean).join(' · '), svg: t ? nav2SvgCat(t.categoria, 18) : '', tag: t && t.urgencia ? 'Urgência' : (o.urg ? 'Prioridade' : ''), tagCls: t && t.urgencia ? '' : 'pri' }; });
      var remOk = rem && remQ === limpo;
      if (remOk) rem.abertas.forEach(function (x) { if (vistos[x.id]) return; vistos[x.id] = 1; ab.push({ tipo: 't', v: x.id, t: x.titulo || x.id, s: [x.categoria, x.condoNome, x.empresa, x.id].filter(Boolean).join(' · '), svg: nav2SvgCat(x.categoria, 18), tag: x.urgencia ? 'Urgência' : (x.prioridade ? 'Prioridade' : ''), tagCls: x.urgencia ? '' : 'pri' }); });
      ab = ab.slice(0, 20);
      var co = remOk ? rem.concluidas.map(function (x) { var dt = ''; try { dt = x.concluidoEm ? new Intl.DateTimeFormat('pt-BR', { timeZone: TZ, day: '2-digit', month: '2-digit' }).format(new Date(x.concluidoEm)) : ''; } catch (e) {} return { tipo: 't', v: x.id, t: x.titulo || x.id, s: [x.categoria, x.condoNome, x.empresa, x.id].filter(Boolean).join(' · '), svg: nav2Svg(NAV2_IC.feito, 18), tag: dt ? 'Concluída ' + dt : 'Concluída', tagCls: 'feita' }; }) : [];
      var ds = loc.ds, mais = [];
      try { if (temContatos()) mais.push({ tipo: 'm', v: 'contatos', t: 'Procurar “' + txt.trim() + '” em Contatos', s: 'Abre o módulo Contatos; a consulta fica registrada', svg: nav2Svg((inv.filter(function (x) { return x.acao === 'contatos'; })[0] || {}).svg, 18) }); } catch (e) {}
      try { if (temConversas()) mais.push({ tipo: 'm', v: 'conversas', t: 'Procurar “' + txt.trim() + '” em Conversas', s: 'Abre o módulo Conversas', svg: nav2Svg((inv.filter(function (x) { return x.acao === 'conversas'; })[0] || {}).svg, 18) }); } catch (e) {}
      if (ab.length) { html += grupo('Abertas'); ab.forEach(function (o) { html += op(o, i++); ops.push(o); }); }
      if (co.length) { html += grupo('Concluídas'); co.forEach(function (o) { html += op(o, i++); ops.push(o); }); }
      if (ds.length) { html += grupo('Ir para'); ds.forEach(function (o) { html += op(o, i++); ops.push(o); }); }
      if (mais.length) { html += grupo('Em outros módulos'); mais.forEach(function (o) { html += op(o, i++); ops.push(o); }); }
      var nAb = Math.max(ab.length, remOk ? rem.totalAbertas : 0, loc.total), nCo = remOk ? rem.totalConcluidas : 0;
      TS.textContent = (carregando ? 'Procurando também nas concluídas… ' : erroRem ? erroRem + ' ' : '') + (!ab.length && !co.length ? (carregando ? '' : 'Nenhuma tarefa encontrada.') :
        [nAb ? nav2cN(nAb, 'aberta', 'abertas') + (nAb > ab.length ? ' (as ' + ab.length + ' primeiras)' : '') : '', nCo ? nav2cN(nCo, 'concluída', 'concluídas') + (nCo > co.length ? ' (as ' + co.length + ' mais recentes)' : '') : ''].filter(Boolean).join(' e ') + '.');
    } else {
      TS.textContent = limpo ? 'Digite pelo menos 2 letras.' : 'Procura em todos os módulos: título, número, unidade, condomínio, empresa ou assunto. Contato de morador fica no módulo Contatos.';
      if (!limpo && !cx.tarefas) { var todos = nav2BuscaAchar('', { tarefas: false }, inv).ds; if (todos.length) { html += grupo('Ir para'); todos.forEach(function (o) { html += op(o, i++); ops.push(o); }); } }
    }
    RT.innerHTML = html;
    marcar(ops.length && !curto ? 0 : -1);
  };
  var pedir = function () {
    clearTimeout(timer);
    var limpo = norm(q.value).replace(/\s+/g, ' ').trim();
    if (limpo.replace(/ /g, '').length < 2) { carregando = false; erroRem = ''; return; }
    if (rem && remQ === limpo) return;
    carregando = true; erroRem = '';
    timer = setTimeout(function () {
      var meu = ++seq;
      api('portal.buscarTudo', { q: limpo }).then(function (r) {
        if (meu !== seq || !document.body.contains(RT)) return;
        carregando = false;
        if (r && r.ok) { rem = r; remQ = limpo; } else erroRem = r && (r.codigo === 'REDE' || r.codigo === 'LENTO') ? 'Sem conexão: mostrando só o que está no aparelho.' : r && r.codigo === 'NAO_AUTORIZADO' ? '' : 'Não consegui procurar nas concluídas agora.';
        if (NAV2C.tudo) pintar();
      }, function () { if (meu !== seq) return; carregando = false; erroRem = 'Sem conexão: mostrando só o que está no aparelho.'; if (NAV2C.tudo && document.body.contains(RT)) pintar(); });
    }, 350);
  };
  var abrir = function (o) {
    if (!o) return;
    if (o.tipo === 'm') { NAV2B.trava = Date.now(); nav2cIrBuscar(o.v, q.value.trim()); return; }
    fecharCamadas();
    if (o.tipo === 't') abrirTarefa(o.v);
    else if (o.tipo === 'i') nav2Ir('inicio', '');
    else if (o.tipo === 'c') nav2Ir('cat', o.v);
    else { var x = document.createElement('button'); x.hidden = true; x.setAttribute('data-acao', o.v); document.body.appendChild(x); x.click(); x.remove(); }
    NAV2B.trava = Date.now();
  };
  var modo = function (on, foco) {
    NAV2C.tudo = !!on;
    bt.setAttribute('aria-checked', on ? 'true' : 'false');
    R.hidden = !!on; if (st) st.hidden = !!on; RT.hidden = !on; TS.hidden = !on;
    q.setAttribute('aria-controls', on ? 'n2RT' : 'n2R');
    if (tit) tit.textContent = on ? 'Buscar em tudo' : rot0.t; if (sub) sub.textContent = on ? 'Tarefas abertas e concluídas de todos os módulos' : rot0.s;
    raiz.setAttribute('aria-label', on ? 'Buscar em tudo' : rot0.t);
    q.setAttribute('placeholder', on ? 'Título, unidade, condomínio ou número' : rot0.ph);
    if (on) { pintar(); pedir(); } else { clearTimeout(timer); seq++; carregando = false; q.dispatchEvent(new Event('input')); }
    if (foco) q.focus({ preventScroll: true });
  };
  bt.addEventListener('click', function () { modo(!NAV2C.tudo, true); });
  // fase de captura na janela: com "buscar em tudo" ligado, as setas e o Enter valem para a lista nova (a da N1b fica escondida)
  raiz.addEventListener('keydown', function (e) {
    if (!NAV2C.tudo || e.target !== q) return;
    if (e.key === 'ArrowDown') { e.preventDefault(); e.stopPropagation(); marcar(sel + 1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); e.stopPropagation(); marcar(Math.max(0, sel - 1)); }
    else if (e.key === 'Enter' && !e.isComposing) { e.preventDefault(); e.stopPropagation(); if (sel >= 0) abrir(ops[sel]); }
  }, true);
  q.addEventListener('input', function () { if (NAV2C.tudo) { pintar(); pedir(); } });
  RT.addEventListener('click', function (e) { var el = e.target.closest('.n2-op'); if (el) abrir(ops[+el.getAttribute('data-i')]); });
  modo(!cx.tarefas, false); // no Início e em Módulos já abre buscando em tudo; dentro de um módulo, começa no módulo
}
var nav2BuscarBase = nav2Buscar;
nav2Buscar = function () {
  var r = nav2BuscarBase();
  try {
    NAV2C.tudo = false;
    var raiz = $('camadas').querySelector('.janela.n2-busca-jan');
    if (r && raiz && nav2cPodeTudo()) { var cx = { tarefas: /^Buscar em /.test(raiz.getAttribute('aria-label') || '') }; nav2cBuscaMontar(raiz, cx); }
  } catch (e) {}
  return r;
};

/* ---- entra e sai junto com a casca; redesenha quando os dados mudam ---- */
var nav2cDesmontarBase = nav2Desmontar;
nav2Desmontar = function () {
  try {
    var s = document.querySelector('.marca-sub'); if (s && NAV2C.marcaSub !== null) s.textContent = NAV2C.marcaSub; NAV2C.marcaSub = null;
    if (modAtual === 'inicio') ir('tarefas', { substituir: true });
    NAV2C.hI = null; NAV2C.tudo = false;
  } catch (e) {}
  nav2cDesmontarBase();
};
var nav2cDesenharBase = nav2Desenhar;
nav2Desenhar = function () {
  nav2cDesenharBase();
  try { nav2cMarca(); if (modAtual === 'inicio') nav2cCorpo(); } catch (e) {}
};
var nav2cListaBase = desenhar;
desenhar = function () { nav2cListaBase.apply(this, arguments); try { if (NAV2.on && modAtual === 'inicio') nav2cCorpo(); } catch (e) {} };
var nav2cBdBase = bdAtualizarTiles;
bdAtualizarTiles = function () { nav2cBdBase.apply(this, arguments); try { if (NAV2.on && modAtual === 'inicio') nav2cCorpo(); } catch (e) {} };
/* Ao abrir o app já na navegação nova, sem endereço de módulo nem de tarefa, a primeira tela é o Início. */
var nav2cAplicarBase = nav2Aplicar;
nav2Aplicar = function () {
  var antes = NAV2.on;
  nav2cAplicarBase();
  try {
    if ($('app').hidden) return;
    var primeira = NAV2C.primeira; NAV2C.primeira = false;
    if (primeira && !antes && NAV2.on && modAtual === 'tarefas' && !S.selId && !location.search && !$('camadas').firstChild) ir('inicio', { substituir: true });
  } catch (e) {}
};
document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') setTimeout(nav2cConferir, 600); });
setInterval(function () { try { if (NAV2.on && modAtual === 'inicio') { nav2cConferir(); nav2cPe(); } } catch (e) {} }, 60000);
