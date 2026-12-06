#!/usr/bin/env python3
# Site 1.85: follow-up que avisa + quem enxerga a tarefa (fase 1, etapa 2; motor 0.67.0+).
# (a) Configurações › Empresas parceiras › [empresa] › [condomínio]: "O que a empresa enxerga neste condomínio"
# (b) sininho com os avisos de andamento (tarefas.inicio › andamentos), agrupados por tarefa, botão "Ver andamento"
# (c) tarefa de outra empresa: selo "Só acompanha", aquisição sem valores, faixa com o olho
# (d) portal.visibilidade e portal.visibilidadePrevia na API_LEITURA
# Uso: python3 aplicar_visibilidade_185.py <index.html 1.84> <saida>
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
H184 = '3430dfa0'  # 8 primeiros do sha256 do 1.84 (commit 9e6098a); conferido abaixo
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
if not h.startswith(H184):
    print('AVISO: o index.html de entrada não é o 1.84 conhecido (' + h[:8] + '). As trocas conferem cada trecho.')

def um(a, b, n=1):
    global t
    assert t.count(a) == n, (a[:90], t.count(a))
    t = t.replace(a, b)

um("var VERSAO_SITE = '1.84';", "var VERSAO_SITE = '1.85';")

# (d) leituras
um("tarefas.solOpcoes tarefas.solMinhas tarefas.pinOpcoes').split(' ')",
   "tarefas.solOpcoes tarefas.solMinhas tarefas.pinOpcoes portal.visibilidade portal.visibilidadePrevia').split(' ')")

# CSS
um(".bt.urgencia.ativa{background:var(--urgencia);color:#fff}\n", """.bt.urgencia.ativa{background:var(--urgencia);color:#fff}
/* v1.85: quem enxerga a tarefa (empresa parceira × condomínio), andamentos no sininho e "Só acompanha" */
.selo-acomp{display:inline-flex;align-items:center;gap:.4em;align-self:flex-start;font-size:.75em;font-weight:600;color:var(--azul);background:#fff;border:1px solid var(--linha);border-radius:999px;padding:.25em .7em}
.selo-acomp svg,.pilula.acomp svg,.cat-acomp svg{width:1.05em;height:1.05em;stroke:currentColor;flex:none}
.pilula.acomp{display:inline-flex;align-items:center;gap:.35em;font-weight:600;color:var(--azul);background:#fff;border:1px solid var(--linha)}
.caixa-acomp{display:flex;gap:.65em;align-items:flex-start;background:#FBF9F4;border:1px dashed var(--linha);border-radius:1em;padding:.8em 1em;font-size:.875em;line-height:1.45;color:var(--azul)}
.caixa-acomp svg{width:1.25em;height:1.25em;margin-top:.1em;stroke:currentColor;flex:none}
.cat-acomp{display:inline-flex;color:var(--suave)}
.cp-oculto{margin:.25em 0 0}
.sn-pt.and{background:var(--azul)}
.vis-niveis,.vis-mods{display:flex;flex-direction:column;gap:.55em}
.vis-op{display:flex;align-items:center;gap:.8em;width:100%;min-height:4em;padding:.7em .95em;border:1px solid var(--linha2);border-radius:1em;background:#fff;color:var(--azul);text-align:left;font:inherit;cursor:pointer}
.vis-op[aria-checked="true"]{border-color:var(--ouro);box-shadow:0 0 0 1px var(--ouro)}
.vis-op .rd{width:1.35em;height:1.35em;border-radius:50%;border:1.5px solid var(--suave);flex:none;display:flex;align-items:center;justify-content:center}
.vis-op[aria-checked="true"] .rd{border-color:var(--azul)}
.vis-op[aria-checked="true"] .rd::after{content:"";width:.72em;height:.72em;border-radius:50%;background:var(--azul)}
.vis-op b{display:block;font-size:.9375em}
.vis-op small{display:block;margin-top:.15em;font-size:.8em;font-weight:400;color:var(--suave);line-height:1.4}
.vis-mod{display:flex;align-items:center;gap:.7em;width:100%;min-height:3em;padding:.4em .95em;border:1px solid var(--linha2);border-radius:.8em;background:#fff;color:var(--azul);text-align:left;font:inherit;cursor:pointer}
.vis-mod .nm{flex:1;font-size:.9375em}
.vis-mod .st{font-size:.8em;font-weight:600}
.vis-mod svg{width:1.25em;height:1.25em;flex:none}
.vis-mod[aria-pressed="false"] .st{font-weight:500;color:var(--suave)}
.vis-mod.fora{flex-wrap:wrap;background:#FBF9F4;border-style:dashed;color:var(--suave);cursor:default}
.vis-mod.fora small{flex-basis:100%;font-size:.78em;line-height:1.4;padding-bottom:.2em}
.vis-sw{display:flex;align-items:center;gap:.8em;width:100%;min-height:3.6em;padding:.6em .95em;border:1px solid var(--linha2);border-radius:.8em;background:#fff;color:var(--azul);text-align:left;font:inherit;cursor:pointer}
.vis-sw .tx{flex:1}
.vis-sw b{display:block;font-size:.9375em}
.vis-sw small{display:block;font-size:.8em;color:var(--suave)}
.vis-prev{background:var(--ouro-fundo);border-radius:1em;padding:.8em 1em;font-size:.875em;line-height:1.45;color:var(--azul)}
.vis-bts{display:flex;flex-direction:column;gap:.6em;margin:.5em 0 .3em}
.vis-bts .bt{width:100%;min-height:3em}
.vis-rep{display:flex;flex-direction:column;gap:.6em;background:#FBF9F4;border:1px solid var(--linha2);border-radius:1em;padding:.85em 1em}
.vis-rep small{font-size:.8em;color:var(--suave);line-height:1.4}
.vis-rep .chip-op{min-height:44px}
.bt.vis-rep-bt{width:100%;min-height:3em}
.vis-hist{margin-top:.4em}
@media(min-width:768px){.vis-bts{flex-direction:row;justify-content:flex-end}.vis-bts .bt,.bt.vis-rep-bt{width:auto}.bt.vis-rep-bt{align-self:flex-end}}
""")

# ---------- (a) Configurações › Empresas parceiras ----------
um("""  else if (/^empresa:/.test(CF.vista)) { h = ctHtmlEmpresa(CF.vista.slice(8)); sub = 'O que a empresa recebe'; }""",
   """  else if (/^empresa:/.test(CF.vista)) { h = ctHtmlEmpresa(CF.vista.slice(8)); sub = 'O que a empresa recebe'; }
  else if (/^vis:/.test(CF.vista)) { h = visHtml(CF.vista.slice(4)); sub = 'Quem enxerga as tarefas'; } // v1.85""")

um("""' · recebe ' + (e.categorias.length ? e.categorias.join(', ') : 'nenhuma categoria'));""",
   """' · recebe ' + (e.categorias.length ? e.categorias.join(', ') : 'nenhuma categoria') + visListaTxt(e)); // v1.85""")

um("""  h += '<p class="dica-campo cf-nota">Cada pessoa da empresa continua limitada pelo próprio perfil e pelos condomínios dela. A empresa só vê as tarefas dela: nunca as de outra empresa ou da casa.</p>';""",
   """  h += visSecaoEmpresa(e); // v1.85: o que ela enxerga em cada condomínio
  h += '<p class="dica-campo cf-nota">Cada pessoa da empresa continua limitada pelo próprio perfil e pelos condomínios dela. ' + (e.visibilidade ? 'Por padrão a empresa só vê as tarefas dela; o que ela enxerga em cada condomínio fica na lista acima.' : 'A empresa só vê as tarefas dela: nunca as de outra empresa ou da casa.') + '</p>';""")

um("""function cliqueCat(ev, b) {
  var a;
""", """function cliqueCat(ev, b) {
  var a;
  if (visClique(b)) return true; // v1.85
""")

VIS_JS = r"""
/* ================= v1.85: o que a empresa parceira enxerga em cada condomínio =================
   Fonte: motor 0.67.0 (portal.visibilidade, portal.visibilidadePrevia, portal.salvarVisibilidade). Textos dos níveis vêm do motor.
   Enxergar não é ser avisado: o aviso vai só para os envolvidos da tarefa (motor). */
var VIS_OLHO = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
var VIS_OK = '<svg viewBox="0 0 24 24" fill="none" stroke="#0F2646" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5l10-10"/></svg>';
var VIS_VAZIO = '<svg viewBox="0 0 24 24" fill="none" stroke="#9AA3B2" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="8"/></svg>';
var VIS_FORA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 6L6 18M6 6l12 12"/></svg>';
function visCurto(ap) { return nomeEmpresaCurto(ap); }
function visResumoCondo(c) {
  if (!c || c.nivel !== 'Tudo' || !(c.categorias || []).length) return 'Só o que é da empresa';
  return 'Tudo de: ' + (c.categoriasNomes || c.categorias).join(', ') + (c.escreve ? ' · escreve andamentos' : ' · só lê');
}
function visListaTxt(e) {
  var n = (e.visibilidade || []).filter(function (c) { return c.nivel === 'Tudo'; }).length;
  return n ? ' · vê tudo em ' + n + (n === 1 ? ' condomínio' : ' condomínios') : '';
}
function visSecaoEmpresa(e) {
  if (!e || !e.visibilidade || !e.visibilidade.length) return '';
  var ap = e.apelido;
  return '<span class="rotulo">O que a ' + esc(visCurto(ap)) + ' enxerga</span><div class="mp-lista">' + e.visibilidade.map(function (c) {
    return cfLinha('data-ct-ir="vis:' + esc(ap) + '|' + esc(c.codigo) + '"', VIS_OLHO.replace('width="16" height="16"', 'width="18" height="18"'), c.nome, visResumoCondo(c));
  }).join('') + '</div>';
}
function visEmp(ap) { return ((CF && CF.dados && CF.dados.empresas) || []).filter(function (x) { return x.apelido === ap; })[0] || null; }
function visCondo(ap, cod) { var v = CF.vis && CF.vis[ap]; return ((v && v.condos) || []).filter(function (x) { return x.codigo === cod; })[0] || null; }
function visOutros(ap, cod) { var v = CF.vis && CF.vis[ap]; return ((v && v.condos) || []).filter(function (x) { return x.codigo !== cod; }); }
function visCarregar(ap, forcar) {
  CF.vis = CF.vis || {};
  if (!forcar && (CF.vis[ap] || CF.visCarregando === ap)) return;
  CF.visCarregando = ap;
  api('portal.visibilidade', { empresa: ap }).then(function (r) {
    if (!CF) return;
    if (CF.visCarregando === ap) CF.visCarregando = '';
    CF.vis = CF.vis || {};
    if (r && r.ok !== false) CF.vis[ap] = r;
    else if (!CF.vis[ap]) CF.vis[ap] = { erro: (r && r.mensagem) || 'Não deu para abrir agora. Tente de novo em instantes.' };
    if (/^vis:/.test(CF.vista || '')) desenharCfg();
  });
}
function visForm(ap, cod) {
  var k = 'vis:' + ap + '|' + cod;
  CF.form = CF.form || {};
  if (!CF.form[k]) {
    var c = visCondo(ap, cod) || {}, lib = ((CF.vis[ap] || {}).liberaveis || []).map(function (x) { return x.codigo; });
    var tudo = c.nivel === 'Tudo' && (c.categorias || []).length > 0;
    CF.form[k] = { nivel: tudo ? 'Tudo' : 'Empresa', cats: tudo ? c.categorias.slice() : lib.slice(), escreve: tudo ? !!c.escreve : true };
  }
  return CF.form[k];
}
function visAssinatura(nivel, cats, escreve) { return nivel === 'Tudo' ? 'Tudo|' + cats.slice().sort().join(',') + '|' + !!escreve : 'Empresa'; }
function visMudou(f, c) {
  var orig = c.nivel === 'Tudo' && (c.categorias || []).length ? visAssinatura('Tudo', c.categorias, c.escreve) : 'Empresa';
  return orig !== visAssinatura(f.nivel, f.cats, f.escreve);
}
function visPreviaDe(ap, cod, f) {
  if (!f.cats.length) return { vazio: true };
  CF.visPrev = CF.visPrev || {};
  var k = ap + '|' + cod + '|' + f.cats.slice().sort().join(',');
  if (CF.visPrev[k]) return CF.visPrev[k];
  clearTimeout(CF.visPrevTm);
  CF.visPrevTm = setTimeout(function () {
    if (!CF || !CF.visPrev || CF.visPrev[k]) return;
    api('portal.visibilidadePrevia', { empresa: ap, condo: cod, categorias: f.cats }).then(function (r) {
      if (!CF || !CF.visPrev) return;
      CF.visPrev[k] = r && r.ok !== false ? r : { erro: (r && r.mensagem) || 'Não deu para calcular agora.' };
      if (CF.vista === 'vis:' + ap + '|' + cod) desenharCfg();
    });
  }, 300);
  return null;
}
function visPreviaTxt(pv, curto) {
  if (pv.vazio) return 'Marque pelo menos um módulo.';
  if (pv.erro) return esc(pv.erro);
  var por = (pv.porCategoria || []).filter(function (x) { return x.abertas; }).map(function (x) { return x.nome + ' ' + x.abertas; });
  var hoje = ' Hoje vê ' + pv.daEmpresa + (pv.daEmpresa === 1 ? ' tarefa aberta' : ' tarefas abertas') + ' da própria ' + esc(curto) + '.';
  return pv.aMais
    ? '<b>Passa a acompanhar ' + pv.aMais + (pv.aMais === 1 ? ' tarefa aberta' : ' tarefas abertas') + '</b> de outras empresas e do condomínio' + (por.length ? ' (' + esc(por.join(', ')) + ')' : '') + '.' + hoje
    : 'Agora não há tarefa aberta de outras empresas nesses módulos; quando houver, a ' + esc(curto) + ' passa a acompanhar.' + hoje;
}
function visErro(msg) { var el = document.querySelector('#camadas #visErro'); if (el) { el.textContent = msg; el.hidden = false; } else avisar(msg, true); }
function visHtml(ref) {
  var p = ref.split('|'), ap = p[0], cod = p[1] || '', curto = visCurto(ap);
  var cab = function (nome) {
    return '<div class="cf-cab"><button class="cf-voltar" data-cf-ir="empresa:' + esc(ap) + '">' + IC.voltar + '<span>' + esc(ap) + '</span></button>' +
      '<h2>O que a ' + esc(curto) + ' enxerga neste condomínio</h2>' + (nome ? '<small class="ct-sub">' + esc(nome) + '</small>' : '') + '</div>';
  };
  visCarregar(ap);
  var v = CF.vis && CF.vis[ap];
  if (!v) return cab('') + '<div class="carregando">Carregando…</div>';
  if (v.erro) return cab('') + '<p class="erro-txt">' + esc(v.erro) + '</p>';
  if (!v.ligada) return cab('') + '<p class="vazio">Este recurso ainda não foi ligado no motor do app.</p>';
  var c = visCondo(ap, cod);
  if (!c) return cab('') + '<p class="vazio">A ' + esc(curto) + ' não atende este condomínio.</p>';
  var f = visForm(ap, cod), tudo = f.nivel === 'Tudo';
  var h = cab(c.nome);
  h += '<div class="vis-niveis" role="radiogroup" aria-label="O que a ' + esc(curto) + ' enxerga">' + (v.niveis || []).map(function (n) {
    var nome = n.id === 'Empresa' ? String(n.nome).replace(/da empresa$/, 'da ' + curto) : n.nome;
    return '<button class="vis-op" role="radio" data-vis-nivel="' + esc(n.id) + '" aria-checked="' + (f.nivel === n.id) + '"><span class="rd" aria-hidden="true"></span><span><b>' + esc(nome) + '</b><small>' + esc(n.desc || '') + '</small></span></button>';
  }).join('') + '</div>';
  if (tudo) {
    h += '<span class="rotulo">Módulos liberados</span><div class="vis-mods">' + (v.liberaveis || []).map(function (m) {
      var on = f.cats.indexOf(m.codigo) >= 0;
      return '<button class="vis-mod" data-vis-cat="' + esc(m.codigo) + '" aria-pressed="' + on + '"><span class="nm">' + esc(m.nome) + '</span><span class="st">' + (on ? 'Liberado' : 'Não liberado') + '</span>' + (on ? VIS_OK : VIS_VAZIO) + '</button>';
    }).join('') + (v.bloqueadas || []).map(function (m) {
      return '<div class="vis-mod fora"><span class="nm">' + esc(m.nome) + '</span><span class="st">Fora</span>' + VIS_FORA + '<small>' + esc(m.motivo) + '</small></div>';
    }).join('') + '</div>';
    h += '<button class="vis-sw" role="switch" data-vis-escreve aria-checked="' + !!f.escreve + '"><span class="tx"><b>Podem escrever nos andamentos</b><small>Criar e concluir seguem o perfil de cada pessoa.</small></span><span class="pf-sw" aria-hidden="true" aria-checked="' + !!f.escreve + '"></span></button>';
    var pv = visPreviaDe(ap, cod, f);
    h += '<div class="vis-prev" aria-live="polite">' + (pv ? visPreviaTxt(pv, curto) : 'Calculando quantas tarefas ela passa a acompanhar…') + '</div>';
  }
  h += '<p class="dica-campo cf-nota">Enxergar não é ser avisado: só quem está envolvido na tarefa recebe aviso. Cada mudança fica registrada com quem alterou e quando.</p>';
  var mud = visMudou(f, c), rep = CF.visRep && CF.visRep.k === ref ? CF.visRep : null;
  h += '<span class="erro-txt" id="visErro" role="alert" hidden></span>';
  if (!rep) h += '<div class="vis-bts">' + (mud ? '<button class="bt claro" data-vis-desc>Descartar</button>' : '') + '<button class="bt" data-vis-salvar' + (mud ? '' : ' disabled') + '>Salvar</button></div>';
  var outros = visOutros(ap, cod);
  if (outros.length && rep) {
    var n = outros.filter(function (o) { return rep.sel[o.codigo]; }).length;
    h += '<div class="vis-rep"><b>Repetir nos outros condomínios da ' + esc(curto) + '</b><small>Vale o que está marcado acima: ' +
      esc(f.nivel === 'Tudo' ? visResumoCondo({ nivel: 'Tudo', categorias: f.cats, categoriasNomes: (v.liberaveis || []).filter(function (m) { return f.cats.indexOf(m.codigo) >= 0; }).map(function (m) { return m.nome; }), escreve: f.escreve }) : 'Só o que é da empresa') + '.</small>' +
      '<div class="chips-linha">' + outros.map(function (o) { return '<button class="chip-op" data-vis-repc="' + esc(o.codigo) + '" aria-pressed="' + !!rep.sel[o.codigo] + '">' + esc(o.nome) + '</button>'; }).join('') + '</div>' +
      '<div class="vis-bts"><button class="bt claro" data-vis-repfechar>Cancelar</button><button class="bt" data-vis-repok' + (n ? '' : ' disabled') + '>' + (n ? 'Salvar aqui e em mais ' + n : 'Escolha os condomínios') + '</button></div></div>';
  } else if (outros.length) {
    h += '<button class="bt claro vis-rep-bt" data-vis-rep>Repetir nos outros condomínios da ' + esc(curto) + '</button>';
  }
  var hs = (v.historico || []).filter(function (x) { return String(x.campo).indexOf(' · ' + c.nome + ' · ') >= 0; });
  h += '<details class="historico vis-hist"><summary>Histórico deste condomínio (' + hs.length + ')</summary>' + (hs.length ? '<ol>' + hs.map(function (x) {
    return '<li>' + esc(quando(x.quando)) + ' · ' + esc(x.quem) + ': ' + esc(x.antigo) + ' → ' + esc(x.novo) + '</li>';
  }).join('') + '</ol>' : '<p class="cartao-meta" style="margin:.5em 0 0">Nenhuma mudança ainda: vale o padrão.</p>') + '</details>';
  return h;
}
/** Cliques da tela "O que a empresa enxerga". Devolve true se tratou. */
function visClique(b) {
  if (!CF || !/^vis:/.test(CF.vista || '')) return false;
  var ref = CF.vista.slice(4), p = ref.split('|'), ap = p[0], cod = p[1] || '';
  var f = CF.form && CF.form['vis:' + ref]; if (!f) return false;
  var a;
  if ((a = b.getAttribute('data-vis-nivel'))) { f.nivel = a; desenharCfg(); return true; }
  if ((a = b.getAttribute('data-vis-cat'))) { var i = f.cats.indexOf(a); if (i >= 0) f.cats.splice(i, 1); else f.cats.push(a); desenharCfg(); return true; }
  if (b.hasAttribute('data-vis-escreve')) { f.escreve = !f.escreve; desenharCfg(); return true; }
  if (b.hasAttribute('data-vis-desc')) { delete CF.form['vis:' + ref]; CF.visRep = null; desenharCfg(); return true; }
  if (b.hasAttribute('data-vis-rep')) { var sel = {}; visOutros(ap, cod).forEach(function (o) { sel[o.codigo] = true; }); CF.visRep = { k: ref, sel: sel }; desenharCfg(); return true; }
  if ((a = b.getAttribute('data-vis-repc'))) { if (CF.visRep) CF.visRep.sel[a] = !CF.visRep.sel[a]; desenharCfg(); return true; }
  if (b.hasAttribute('data-vis-repfechar')) { CF.visRep = null; desenharCfg(); return true; }
  if (b.hasAttribute('data-vis-salvar') || b.hasAttribute('data-vis-repok')) {
    var cods = [cod];
    if (b.hasAttribute('data-vis-repok') && CF.visRep) Object.keys(CF.visRep.sel).forEach(function (k) { if (CF.visRep.sel[k] && k !== cod) cods.push(k); });
    if (f.nivel === 'Tudo' && !f.cats.length) { visErro('Marque pelo menos um módulo, ou escolha "Só o que é da empresa".'); return true; }
    var dados = { empresa: ap, condos: cods, nivel: f.nivel, categorias: f.nivel === 'Tudo' ? f.cats.slice() : [], escreve: f.nivel === 'Tudo' ? !!f.escreve : false };
    umaVez('vis:salvar:' + ap, b, 'Salvando…', function () { return api('portal.salvarVisibilidade', dados); }).then(function (r) {
      if (!r || r.ignorado) return;
      if (!r.ok) { visErro(r.mensagem || 'Não deu para salvar agora.'); return; }
      if (CF.vis && CF.vis[ap] && r.condos) CF.vis[ap].condos = r.condos;
      var e = visEmp(ap); if (e && r.condos) e.visibilidade = r.condos;
      cods.forEach(function (k) { delete CF.form['vis:' + ap + '|' + k]; });
      CF.visRep = null;
      avisar(!r.mudou ? 'Nada mudou' : cods.length > 1 ? 'Salvo em ' + r.mudou + (r.mudou === 1 ? ' condomínio' : ' condomínios') + ' · vale a partir de agora' : 'Salvo · vale a partir de agora');
      desenharCfg();
      visCarregar(ap, true); // histórico novo
    });
    return true;
  }
  return false;
}
"""
um("/* Empresas parceiras: o que cada uma recebe */\nfunction ctHtmlEmpresas() {", VIS_JS + "/* Empresas parceiras: o que cada uma recebe */\nfunction ctHtmlEmpresas() {")

# ---------- (b) sininho: andamentos agrupados por tarefa ----------
um("""  dtSinoItens(out, oc, comLidos); // v1.83
  return out;""", """  // v1.85: avisos de andamento (motor 0.67.0), já agrupados por tarefa; saem ao abrir a tarefa
  ((S.dados && S.dados.andamentos) || []).forEach(function (a) {
    var k = 'n:' + a.id + ':' + (a.em || ''), t = porId[a.tarefa];
    if (oc[k] || (!comLidos && a.lido)) return;
    var quem = a.autor || 'Alguém', pv = a.previa ? '“' + a.previa + '”' : '';
    var linha = a.n > 1 ? a.titulo + ' · último: ' + quem + (pv ? ', ' + pv : '') : quem + (pv ? ': ' + pv : ' escreveu um andamento');
    out.push({ k: k, via: 'an', id: a.id, fonte: a, lido: !!a.lido, pede: true, and: true, urg: !!(t && t.urgencia),
      t: t ? t.titulo : a.titulo, s: (t ? (t.condo ? nomeCondo(t.condo) + ' · ' : '') : 'Tarefa ' + a.tarefa + ' · ') + linha, h: haQuanto(a.em),
      acao: { rotulo: (a.acao && a.acao.rotulo) || 'Ver andamento', attr: 'data-andamento="' + esc(a.tarefa) + '"' } });
  });
  dtSinoItens(out, oc, comLidos); // v1.83
  return out;""")

um("""  var corpo = '<span class="sn-pt' + (i.urg ? ' urg' : (i.pede ? ' pede' : '')) + '" aria-hidden="true"></span>' +""",
   """  var corpo = '<span class="sn-pt' + (i.urg ? ' urg' : i.and ? ' and' : (i.pede ? ' pede' : '')) + '" aria-hidden="true"></span>' +""")

um("""  var pede = l.filter(function (i) { return i.pede; }).sort(function (x, y) { return (y.urg ? 1 : 0) - (x.urg ? 1 : 0); }), info = l.filter(function (i) { return !i.pede; });
  var h = '';
  if (pede.length) h += '<div class="sn-sec">PRECISA DE VOCÊ</div>' + pede.map(sinoLinha).join('');""",
   """  var pede = l.filter(function (i) { return i.pede && !i.and; }).sort(function (x, y) { return (y.urg ? 1 : 0) - (x.urg ? 1 : 0); }), info = l.filter(function (i) { return !i.pede; });
  var and = l.filter(function (i) { return i.and; }); // v1.85
  var h = '';
  if (pede.length) h += '<div class="sn-sec">PRECISA DE VOCÊ</div>' + pede.map(sinoLinha).join('');
  if (and.length) h += '<div class="sn-sec">ANDAMENTOS</div>' + and.map(sinoLinha).join('');""")

um("""      var b = e.target.closest('[data-alerta]');
      if (b) { fecharCamadas(); abrirTarefa(b.getAttribute('data-alerta')); return; }""",
   """      var ba = e.target.closest('[data-andamento]'); // v1.85
      if (ba) { fecharCamadas(); abrirAndamento(ba.getAttribute('data-andamento')); return; }
      var b = e.target.closest('[data-alerta]');
      if (b) { fecharCamadas(); abrirTarefa(b.getAttribute('data-alerta')); return; }""")

um("""function lerAlertasDa(idTarefa) {
  var ids = (S.dados.alertas || []).filter(function (a) { return a.tarefa === idTarefa && !a.lido; }).map(function (a) { return a.id; });
  if (!ids.length) return;""", """/* v1.85: "Ver andamento" abre a tarefa no follow-up. O motor tira o aviso ao abrir; aqui ele sai da tela na hora. */
function andTirar(idTarefa) {
  if (!S.dados || !S.dados.andamentos) return;
  var antes = S.dados.andamentos.length;
  S.dados.andamentos = S.dados.andamentos.filter(function (a) { return a.tarefa !== idTarefa; });
  if (S.dados.andamentos.length !== antes) desenharSino();
}
function abrirAndamento(idTarefa) { andTirar(idTarefa); S.irAndamento = idTarefa; abrirTarefa(idTarefa); }
function irAoAndamento(idTarefa) {
  if (S.irAndamento !== idTarefa) return;
  S.irAndamento = null;
  var alvo = document.querySelectorAll('#detalhe .obs, #detalhe .obs-auto, #detalhe .obs-sol');
  alvo = alvo.length ? alvo[alvo.length - 1] : $('txtObs');
  try { if (alvo) alvo.scrollIntoView({ block: 'center' }); } catch (e) {}
}
function lerAlertasDa(idTarefa) {
  andTirar(idTarefa); irAoAndamento(idTarefa); // v1.85
  var ids = (S.dados.alertas || []).filter(function (a) { return a.tarefa === idTarefa && !a.lido; }).map(function (a) { return a.id; });
  if (!ids.length) return;""")

# ---------- (c) tarefa de outra empresa: só acompanha ----------
um("""    (t.urgente ? '<span class="pilula urg">Prioridade ' + t.posicao + '</span>' : '') +
    (t.etiqueta ? '<span class="pilula atraso">' + esc(t.etiqueta) + '</span>' : '') +""",
   """    (t.urgente ? '<span class="pilula urg">Prioridade ' + t.posicao + '</span>' : '') +
    (t.outraEmpresa ? '<span class="pilula acomp">' + VIS_OLHO + 'Só acompanha</span>' : '') + // v1.85
    (t.etiqueta ? '<span class="pilula atraso">' + esc(t.etiqueta) + '</span>' : '') +""")

um("""  h += htmlDitadoDet(t); // v1.83: em triagem / pendência / desfazer
""", """  h += htmlDitadoDet(t); // v1.83: em triagem / pendência / desfazer
  h += htmlSoAcompanha(t, pend); // v1.85: tarefa de outra empresa
""")

um("""function desenharDetalhe() {""", """/* v1.85: quem vê a tarefa pela visibilidade ampliada da empresa só acompanha (o motor recusa as ações) */
function htmlSoAcompanha(t, pend) {
  if (!t || !t.outraEmpresa) return '';
  var pode = t.pode || {};
  return '<div class="caixa-acomp">' + VIS_OLHO + '<span><b>Você acompanha esta tarefa.</b> Quem cuida dela: ' + esc(rotEmpT(t)) + '. ' +
    (!pend ? 'Já foi concluída.' : pode.observar ? 'Você pode escrever no follow-up; concluir e mudar ficam com quem é da tarefa.' : 'Só leitura: concluir, mudar e escrever ficam com quem é da tarefa.') + '</span></div>';
}
function desenharDetalhe() {""")

um("""      (t.urgencia && !ord ? seloUrgencia(t) : '') + // v1.84
""", """      (t.urgencia && !ord ? seloUrgencia(t) : '') + // v1.84
      (t.outraEmpresa ? '<span class="selo-acomp">' + VIS_OLHO + 'Só acompanha</span>' : '') + // v1.85
""")

um("""(t.soAcompanha ? 'Acompanhar' : 'Abrir inspeção') + '">' + ICO_CAT.inspecao + '</button>'""",
   """(t.soAcompanha ? 'Acompanhar' : 'Abrir inspeção') + '">' + (t.outraEmpresa ? VIS_OLHO : ICO_CAT.inspecao) + '</button>'""")

# o aviso "nasceu da sua inspeção" não vale para quem acompanha tarefa de outra empresa
um("""  if (t.soAcompanha) h += '<div class="cp-aviso"><span><b>Você acompanha esta tarefa.</b> Ela nasceu da sua inspeção; '""",
   """  if (t.soAcompanha && !t.outraEmpresa) h += '<div class="cp-aviso"><span><b>Você acompanha esta tarefa.</b> Ela nasceu da sua inspeção; '""")

# aquisição sem valores para quem só acompanha
um("""    (c.aprovado !== null ? '<div class="kv"><span>Aprovada</span><b>' + esc(c.aprovadoTxt) + ' · ' + esc(String(c.aprovadoPor || '').split(' ')[0]) + '</b></div>' : '') +
    '</div>';""", """    (c.aprovado !== null ? '<div class="kv"><span>Aprovada</span><b>' + esc(c.aprovadoTxt) + ' · ' + esc(String(c.aprovadoPor || '').split(' ')[0]) + '</b></div>' : '') +
    (c.valoresOcultos ? '<p class="dica-campo cp-oculto">Valores, loja e links ficam só com quem compra.</p>' : '') + // v1.85
    '</div>';""")
um("""    h += '<div class="cp-aviso"><span><b>Aguardando aprovação</b> · ' + esc(c.estimadoTxt) + ' passa do limite de ' + esc(c.limiteTxt) + '.</span>' +""",
   """    h += '<div class="cp-aviso"><span><b>Aguardando aprovação</b>' + (c.valoresOcultos ? ' do síndico.' : ' · ' + esc(c.estimadoTxt) + ' passa do limite de ' + esc(c.limiteTxt) + '.') + '</span>' + // v1.85""")
um("""      '<div class="kv"><span>Onde comprou</span><b>' + esc(c.onde) + '</b></div>' +
      '<div class="kv"><span>Valor</span><b>' + esc(c.valorTxt) + '</b></div>' +""",
   """      (c.valoresOcultos ? '' : '<div class="kv"><span>Onde comprou</span><b>' + esc(c.onde) + '</b></div>' + // v1.85
      '<div class="kv"><span>Valor</span><b>' + esc(c.valorTxt) + '</b></div>') +""")

# faixa: categoria que aparece só para acompanhar
um("""'<span class="ci" aria-hidden="true">' + (ICO_CAT[(info && info.icone) || 'alerta'] || ICO_CAT.alerta) + '</span><span>' + esc(nome) + '</span>' +""",
   """'<span class="ci" aria-hidden="true">' + (ICO_CAT[(info && info.icone) || 'alerta'] || ICO_CAT.alerta) + '</span><span>' + esc(nome) + '</span>' +
      (info && info.soAcompanha ? '<span class="cat-acomp" title="Só acompanha">' + VIS_OLHO + '<span class="sr">só acompanha</span></span>' : '') + // v1.85""")

open(dst, 'w', encoding='utf-8').write(t)
print('ok ·', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16], '·', len(t), 'caracteres')
