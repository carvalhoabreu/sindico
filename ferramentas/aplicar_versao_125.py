"""Site 1.125 (Equipe local · versão mínima, Frente D). Base: site 1.124 (commit ec07dc3). Sem motor (motor 0.99.0).
Uso: python3 aplicar_versao_125.py <pasta do site>
- Meus condomínios › página do condomínio ganha a aba "Equipe local" (2ª, depois de Cadastro). Só aparece para quem não
  é parceiro, e hoje isso é só o Master (as leituras e gravações abaixo exigem o Master no motor).
- Grupos: Postos (coluna POSTO NO CONDOMÍNIO; selo "Posto de [empresa]" e "Cobertura" quando não é a casa) e Contas do
  posto (perfil Equipe local; só leitura, "Abrir ficha" leva à ficha em Configurações › Pessoas).
- "Associar pessoa": pessoas ativas que já têm acesso ao condomínio (O ou L) e ainda não são posto ali; sem as agentes
  (e-mail apelido "+" do e-mail do Master: nenhum nome no código). Quem já é posto em outro condomínio entra como
  cobertura. "Tirar": dois toques; tira só o posto. As duas gravam por portal.salvarUsuario com a ficha da pessoa como
  está (lida de novo na hora de salvar), mudando só os postos. Quando a ficha não volta igual (atividade fora da lista,
  condomínio que a empresa não atende, sem módulo), não grava e pede para usar a ficha.
- Sininho: nada.
"""
import hashlib, sys, pathlib

pasta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
arq = pasta / 'index.html'
t = arq.read_text(encoding='utf-8')
BASE = 'fa720cbca38c'
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
assert h.startswith(BASE), 'base não é o site 1.124 (sha ' + h[:12] + '); parar e refazer sobre a versão no ar'

def uma(velho, novo, nome):
    global t
    n = t.count(velho)
    assert n == 1, nome + ': esperado 1 trecho, achei ' + str(n)
    t = t.replace(velho, novo)

uma("var VERSAO_SITE = '1.124';", "var VERSAO_SITE = '1.125';", 'versão')

# 1) estilos (tokens do bloco v1.30)
uma(".cd-bloco h3{margin:0 0 .6em;font-family:var(--fonte-titulo);letter-spacing:var(--trk-titulo);font-size:1.0625em;color:var(--azul);font-weight:var(--peso-titulo)}\n",
    ".cd-bloco h3{margin:0 0 .6em;font-family:var(--fonte-titulo);letter-spacing:var(--trk-titulo);font-size:1.0625em;color:var(--azul);font-weight:var(--peso-titulo)}\n"
    "/* v1.125: aba Equipe local (versão mínima) */\n"
    ".cdel{display:flex;flex-direction:column;gap:.875em}\n"
    ".cdel-intro{margin:0;font-size:.875em;line-height:1.45;color:var(--suave2)}\n"
    ".cdel-grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,22em),1fr));gap:.875em;align-items:start}\n"
    ".cdel-grade .cd-bloco{display:flex;flex-direction:column;gap:.25em}\n"
    ".cdel-cab{display:flex;align-items:center;gap:.5em}.cdel-cab h3{flex:1;margin:0}.cdel-cab span{font-size:.8125em;color:var(--suave)}\n"
    ".cdel-dica{margin:.25em 0 .375em;font-size:.8125em;line-height:1.4;color:var(--suave)}\n"
    ".cdel-lin{display:flex;align-items:center;gap:.75em;padding:.625em 0;border-top:1px solid var(--linha2)}\n"
    ".cdel-tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:.25em}.cdel-tx b{font-size:.9375em;color:var(--azul);overflow-wrap:anywhere}\n"
    ".cdel-selos{display:flex;flex-wrap:wrap;gap:.375em}\n"
    ".cdel-selo{font-size:.75em;font-weight:600;color:var(--azul);border:1.5px solid var(--ouro);border-radius:999px;padding:.1em .6em}\n"
    ".cdel-selo.cob{border-color:transparent;background:var(--ouro-fundo);color:#5A4318}.cdel-selo.conta{border-color:transparent;background:#E7ECF4;color:var(--azul2)}\n"
    ".cdel-tirar{flex:none;min-height:44px;padding:0 .75em;border-radius:.75em;border:1px solid var(--linha);background:#fff;color:var(--vinho);font-weight:600;font-size:.8125em;white-space:nowrap}\n"
    ".cdel-tirar.conf{background:var(--vinho);border-color:var(--vinho);color:#fff}\n"
    ".cdel-abrir{flex:none;min-height:44px;padding:0 .25em;border:0;background:none;color:var(--azul);font-weight:600;font-size:.8125em;white-space:nowrap}\n"
    ".cdel .bt.cdel-assoc{width:100%;margin-top:.5em;min-height:48px}\n"
    ".cdel-vazio{margin:.25em 0;font-size:.875em;color:var(--suave)}\n"
    ".cdel-jan{display:flex;flex-direction:column;gap:.75em}\n"
    ".cdel-ops{display:flex;flex-direction:column;gap:.5em;max-height:50vh;overflow-y:auto;overscroll-behavior:contain}\n"
    ".cdel-op{display:flex;align-items:center;gap:.75em;width:100%;text-align:left;min-height:56px;padding:.5em .75em;border-radius:.75em;border:1px solid var(--linha2);background:#fff;color:var(--texto)}\n"
    ".cdel-op[aria-checked=\"true\"]{border:2px solid var(--ouro);background:#FBF6EC;padding:calc(.5em - 1px) calc(.75em - 1px)}\n"
    ".cdel-op .tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:.125em}.cdel-op b{color:var(--azul);font-size:.9375em}.cdel-op small{color:var(--suave);font-size:.8125em}\n"
    ".cdel-jan .conf-rodape .bt{min-height:44px}\n"
    ".cdel-aviso{background:var(--ouro-fundo);color:#5A4318;border-radius:.75em;padding:.625em .75em;font-size:.8125em;line-height:1.4}\n",
    'css')

# 2) aba nova, logo depois de Cadastro
uma("var CD_ABAS = [['cadastro', 'Cadastro'], ['estrutura', 'Estrutura'],",
    "var CD_ABAS = [['cadastro', 'Cadastro'], ['equipe', 'Equipe local'], ['estrutura', 'Estrutura'],", 'abas')

# 3) conteúdo da aba e carga
uma("  switch (CD.aba) {\n", "  switch (CD.aba) {\n    case 'equipe': return cdelHtml(p.codigo); // v1.125\n", 'cdAba')
uma("  if (CD.aba === 'cadastro') cdPerfilCarregar(p.codigo);\n",
    "  if (CD.aba === 'cadastro') cdPerfilCarregar(p.codigo);\n  if (CD.aba === 'equipe') cdelCarregar(p.codigo); // v1.125\n", 'carga')
uma("  if (b.hasAttribute('data-cmq')) { cmqClique(b); return; } // v1.121 (Canal do morador E2)\n",
    "  if (b.hasAttribute('data-cmq')) { cmqClique(b); return; } // v1.121 (Canal do morador E2)\n"
    "  if (b.hasAttribute('data-cdel')) { cdelClique(b); return; } // v1.125\n", 'clique')

# 4) Configurações › Pessoas pode abrir já com uma pessoa escolhida (botão "Abrir ficha" da aba)
uma("function abrirGestao(aba) {\n", "function abrirGestao(aba, selEmail) {\n", 'abrirGestao assinatura')
uma("      carregarGestao();\n    });\n}\nfunction carregarGestao(manterSel) {",
    "      carregarGestao().then(function () { // v1.125: abre já na ficha pedida\n"
    "        if (!selEmail || !G || !G.dados) return;\n"
    "        var u = G.dados.usuarios.filter(function (x) { return x.email === selEmail; })[0];\n"
    "        if (!u) return;\n"
    "        G.situ = u.status; G.sel = u.email; G.form = formDePessoa(u); desenharGestao();\n"
    "      });\n    });\n}\nfunction carregarGestao(manterSel) {", 'abrirGestao seleção')

# 5) o bloco da aba
uma("/* ---------- C3: parceira (termo, abas ligadas, sugerir correção, menu) ---------- */",
r"""/* ================= v1.125: aba Equipe local (versão mínima, Frente D) =================
   Só com o que já existe: postos (coluna POSTO NO CONDOMÍNIO) e contas com perfil Equipe local. Lê portal.gestao e grava
   por portal.salvarUsuario (os dois exigem o Master no motor), com a ficha da pessoa como está, mudando só os postos.
   Depois do corte da Manutenção vêm: tipo do posto, Subsíndico e Conselho com termo, funções por pessoa e Convidar. */
var CDEL = { dados: null, erro: '', tirar: '', escolhido: '', cod: '' };
function cdelCarregar(cod) {
  CDEL.cod = cod; CDEL.tirar = '';
  return api('portal.gestao').then(function (r) {
    if (r && r.ok) { CDEL.dados = r; CDEL.erro = ''; } else if (!CDEL.dados) CDEL.erro = (r && r.mensagem) || 'Não foi possível carregar a equipe.';
    cdelDesenhar(cod);
    return r;
  }, function () { if (!CDEL.dados) { CDEL.erro = 'Sem conexão. Tente de novo.'; cdelDesenhar(cod); } });
}
function cdelHtml(cod) {
  return '<div class="cdel" id="cdEl" data-cod="' + esc(cod) + '">' + (CDEL.dados ? cdelCorpo(cod) : '<p class="vazio">Carregando…</p>') + '</div>';
}
function cdelDesenhar(cod) {
  var el = $('cdEl'); if (!el || el.getAttribute('data-cod') !== cod || CD.aba !== 'equipe') return;
  el.innerHTML = CDEL.dados ? cdelCorpo(cod) : '<p class="vazio">' + esc(CDEL.erro || 'Carregando…') + '</p>';
}
function cdelEmp(ape) { return ((CDEL.dados && CDEL.dados.empresas) || []).filter(function (e) { return e.apelido === ape; })[0] || null; }
function cdelNomeEmp(ape) { return ehCasa(ape) ? 'Carvalho & Abreu' : ape; }
function cdelNomeCondo(cod) { var c = ((CDEL.dados && CDEL.dados.condos) || []).filter(function (x) { return x.codigo === cod; })[0]; return c ? c.nome : cod; }
/** Agentes são apelidos "+" do e-mail do Master (ex.: nome+agente@…): não entram como posto. Nenhum nome no código. */
function cdelEhAgente(u, mestre) {
  if (!mestre || !u.email) return false;
  var a = String(u.email).toLowerCase().split('@'), m = String(mestre).toLowerCase().split('@');
  return a.length === 2 && m.length === 2 && a[1] === m[1] && a[0].indexOf('+') > 0 && a[0].split('+')[0] === m[0];
}
function cdelGrupos(cod) {
  var us = (CDEL.dados && CDEL.dados.usuarios) || [];
  var mestre = (us.filter(function (u) { return u.master; })[0] || {}).email;
  var ativos = us.filter(function (u) { return u.status === 'Ativo' && !u.master; });
  return {
    postos: ativos.filter(function (u) { return !u.equipeLocal && (u.postos || []).indexOf(cod) >= 0; }),
    contas: ativos.filter(function (u) { return u.equipeLocal && u.papeis && u.papeis[cod]; }),
    candidatos: ativos.filter(function (u) { return !u.equipeLocal && u.papeis && u.papeis[cod] && (u.postos || []).indexOf(cod) < 0 && !cdelEhAgente(u, mestre); })
  };
}
function cdelCorpo(cod) {
  var d = CDEL.dados, g = cdelGrupos(cod), ligado = !!(d.posto && d.posto.ligado), cob = !!(d.posto && d.posto.cobertura);
  var h = '<p class="cdel-intro">Quem trabalha fixo no condomínio. Os postos aparecem em “Direcionada para” nas tarefas de todas as empresas daqui.</p><div class="cdel-grade">';
  h += '<section class="cd-bloco"><div class="cdel-cab"><h3>Postos</h3><span>' + g.postos.length + '</span></div>';
  if (!g.postos.length) h += '<p class="cdel-vazio">Ninguém marcado como posto aqui ainda.</p>';
  h += g.postos.map(function (u) {
    var k = u.postos.indexOf(cod), conf = CDEL.tirar === u.email;
    return '<div class="cdel-lin">' + avatarDe(null, u.nome) + '<div class="cdel-tx"><b>' + esc(u.nome) + '</b><span class="cdel-selos">' +
      '<span class="cdel-selo">Posto de ' + esc(cdelNomeEmp(u.empresa)) + '</span>' + (cob && k > 0 ? '<span class="cdel-selo cob">Cobertura</span>' : '') + '</span></div>' +
      (ligado ? '<button class="cdel-tirar' + (conf ? ' conf' : '') + '" data-cdel="tirar" data-email="' + esc(u.email) + '" aria-label="' + esc((conf ? 'Confirmar: tirar ' : 'Tirar ') + u.nome + ' do posto') + '"><span>' + (conf ? 'Confirmar' : 'Tirar') + '</span></button>' : '') + '</div>';
  }).join('');
  if (ligado) h += '<button class="bt cdel-assoc" data-cdel="associar"><span>+ Associar pessoa</span></button>';
  else h += '<p class="cdel-dica">O campo de posto ainda não existe nesta base.</p>';
  h += '</section>';
  h += '<section class="cd-bloco"><div class="cdel-cab"><h3>Contas do posto</h3><span>' + g.contas.length + '</span></div>' +
    '<p class="cdel-dica">Perfil Equipe local: conta da portaria ou da administração. Converter e desfazer continuam na ficha da pessoa.</p>';
  if (!g.contas.length) h += '<p class="cdel-vazio">Nenhuma conta do posto neste condomínio.</p>';
  h += g.contas.map(function (u) {
    return '<div class="cdel-lin">' + avatarDe(null, u.nome) + '<div class="cdel-tx"><b>' + esc(u.nome) + '</b><span class="cdel-selos"><span class="cdel-selo conta">Conta do posto</span></span></div>' +
      '<button class="cdel-abrir" data-cdel="ficha" data-email="' + esc(u.email) + '" aria-label="' + esc('Abrir a ficha de ' + u.nome) + '">Abrir ficha ›</button></div>';
  }).join('');
  return h + '</section></div>';
}
function cdelClique(b) {
  var a = b.getAttribute('data-cdel'), email = b.getAttribute('data-email') || '', cod = CDEL.cod;
  if (a === 'ficha') { abrirGestao('pessoas', email); return; }
  if (a === 'associar') { cdelAbrirAssociar(cod); return; }
  if (a === 'tirar') {
    if (CDEL.tirar !== email) { CDEL.tirar = email; cdelDesenhar(cod); var nb = document.querySelector('[data-cdel="tirar"][data-email="' + email.replace(/"/g, '') + '"]'); if (nb) nb.focus(); return; }
    cdelGravar(email, cod, false, b);
  }
}
function cdelAbrirAssociar(cod) {
  CDEL.escolhido = '';
  var g = cdelGrupos(cod), cob = !!(CDEL.dados.posto && CDEL.dados.posto.cobertura);
  var nome = cdelNomeCondo(cod);
  var h = '<div class="jan-corpo cdel-jan"><p class="cdel-dica" style="margin:0">Pessoas ativas que já têm acesso ao ' + esc(nome) + ' e ainda não são posto aqui.</p>';
  if (!g.candidatos.length) h += '<p class="cdel-vazio">Ninguém para associar agora.</p>';
  else h += '<div class="cdel-ops" role="radiogroup" aria-label="Pessoa">' + g.candidatos.map(function (u) {
    var outro = (u.postos || []).length ? 'posto em ' + u.postos.map(cdelNomeCondo).join(', ') : '';
    var perf = u.perfil === 'Operador' && ehCasa(u.empresa) ? 'Colaborador' : u.perfil;
    return '<button type="button" class="cdel-op" role="radio" aria-checked="false" data-cdel-op="' + esc(u.email) + '">' + avatarDe(null, u.nome) +
      '<span class="tx"><b>' + esc(u.nome) + '</b><small>' + esc([cdelNomeEmp(u.empresa), perf, outro].filter(Boolean).join(' · ')) + '</small></span></button>';
  }).join('') + '</div>';
  h += '<div class="cdel-aviso" id="cdelCob" hidden>Já é posto em outro condomínio: entra aqui como <b>cobertura</b>; a casa (posto fixo) continua a mesma.</div>';
  h += '<p class="cdel-dica" style="margin:0">Não achou? Dê acesso ao ' + esc(nome) + ' na ficha da pessoa (Configurações › Pessoas e empresas) e volte aqui.</p>';
  h += '<div class="entrada-msg" id="cdelErro" role="alert" hidden></div>';
  h += '<div class="conf-rodape"><button class="bt claro" data-acao="fecharJan">Cancelar</button><button class="bt" id="cdelOk" disabled><span>Escolha uma pessoa</span></button></div></div>';
  abrirJanela('Associar pessoa ao posto', nome, h, 'centro', function (raiz) {
    raiz.addEventListener('click', function (e) {
      var op = e.target.closest('[data-cdel-op]');
      if (op) {
        CDEL.escolhido = op.getAttribute('data-cdel-op');
        raiz.querySelectorAll('[data-cdel-op]').forEach(function (x) { x.setAttribute('aria-checked', String(x === op)); });
        var u = cdelUsuario(CDEL.escolhido), ok = $('cdelOk');
        if ($('cdelCob')) $('cdelCob').hidden = !(cob && u && (u.postos || []).length);
        if (ok && u) { ok.disabled = false; ok.innerHTML = '<span>' + esc('Associar ' + String(u.nome).split(' ')[0]) + '</span>'; }
        return;
      }
      if (e.target.closest('#cdelOk') && CDEL.escolhido) cdelGravar(CDEL.escolhido, cod, true, $('cdelOk'));
    });
  });
}
function cdelUsuario(email) { return ((CDEL.dados && CDEL.dados.usuarios) || []).filter(function (x) { return x.email === email; })[0] || null; }
/** Monta o mesmo pedido da ficha (Configurações › Pessoas), mudando só os postos. Devolve texto de erro quando a ficha não
    voltaria igual: aí não grava e pede para usar a ficha. */
function cdelMontar(d, u, cod, por) {
  if (!u || u.status !== 'Ativo' || u.master || u.equipeLocal) return { erro: 'Este cadastro mudou. Abra a ficha da pessoa.' };
  var emp = (d.empresas || []).filter(function (e) { return e.apelido === u.empresa; })[0];
  var papeis = u.papeis || {}, cods = Object.keys(papeis);
  var nAtiv = String(u.atividade || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').trim().toUpperCase();
  var ativOk = !nAtiv || !emp || !emp.casa || (d.atividades || []).some(function (a) { return String(a).normalize('NFD').replace(/[\u0300-\u036f]/g, '').trim().toUpperCase() === nAtiv; });
  if (!emp || !emp.ativa || !ativOk || !(u.modulos || []).length || cods.some(function (c) { return emp.condos.indexOf(c) < 0; }))
    return { erro: 'Para mudar o posto de ' + u.nome + ', use a ficha da pessoa: o cadastro tem algo que a ficha precisa ajustar antes.' };
  if (por && !papeis[cod]) return { erro: u.nome + ' não tem mais acesso a este condomínio. Dê acesso na ficha primeiro.' };
  var postos = (u.postos || []).filter(function (c) { return papeis[c] && c !== cod; });
  var casa = postos[0] || '';
  if (por) { postos.push(cod); if (!casa) casa = cod; }
  return { pedido: { email: u.email, novo: false, nome: '', empresa: u.empresa, perfil: u.perfil, atividade: u.atividade, modulos: u.modulos, papeis: papeis,
    postos: postos, postoCasa: d.posto && d.posto.cobertura ? casa : undefined } };
}
function cdelGravar(email, cod, por, bt) {
  var erroEl = function (m) { var e = $('cdelErro'); if (e && por) { e.textContent = m; e.hidden = false; } else avisar(m, true); };
  umaVez('cdel:' + email + ':' + cod, bt, por ? 'Associando…' : 'Tirando…', function () {
    return api('portal.gestao').then(function (r) { // a ficha lida de novo na hora: nada do que mudou em outro lugar se perde
      if (!r || !r.ok) return r || { ok: false, mensagem: 'Não foi possível conferir o cadastro. Tente de novo.' };
      CDEL.dados = r;
      var m = cdelMontar(r, cdelUsuario(email), cod, por);
      if (m.erro) return { ok: false, mensagem: m.erro, local: true };
      return api('portal.salvarUsuario', m.pedido);
    });
  }).then(function (r) {
    if (!r || r.ignorado) return;
    if (!r.ok) { if (r.mensagem) erroEl(r.mensagem); if (!por) { CDEL.tirar = ''; cdelDesenhar(cod); } return; }
    var u = cdelUsuario(email), nome = u ? u.nome : email;
    if (por) fecharCamadas();
    CDEL.tirar = '';
    avisar(por ? nome + ' agora é posto do ' + cdelNomeCondo(cod) : nome + ' saiu do posto do ' + cdelNomeCondo(cod));
    cdelCarregar(cod);
  }, function () { erroEl('Não foi salvo. Tente de novo.'); });
}

/* ---------- C3: parceira (termo, abas ligadas, sugerir correção, menu) ---------- */""", 'bloco')

arq.write_text(t, encoding='utf-8')
print('ok · index.html sha', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16])

v = pasta / 'versao.json'
v.write_text('{"versao": "1.125"}\n', encoding='utf-8')
print('ok · versao.json 1.125')
