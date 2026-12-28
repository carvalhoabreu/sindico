"""Site 1.127 (termo de confidencialidade aceito no primeiro acesso; motor 1.01.0). Base: site 1.126 (commit c7aef1b).
Uso: python3 aplicar_versao_127.py <pasta do site>
- Primeiro acesso de Subsíndico(a) ou Conselheiro(a) da Equipe local: o motor manda termoLocal no portal e o site mostra só
  o termo (texto em Configurações), o campo "Seu nome completo" e "Li e aceito" (liberado com duas palavras ou mais).
  Enquanto não aceita, o app não abre (o motor recusa tudo com TERMO_LOCAL; o site volta para o termo). "Sair da conta".
- Pedidos de acesso: Subsíndico(a)/Conselheiro(a) não pedem mais a marca "termo assinado"; aparece o aviso de que o termo
  é aceito no primeiro acesso (motor 1.00.0, sem termoNoApp: a marca continua como na 1.126).
- Ficha da pessoa (Gestão): bloco "Termo de confidencialidade" com a situação (aceito por quem e quando, ou pendente) e o
  botão "Pedir novo aceite" (dois toques), para quando a pessoa da conta mudar. Histórico com rótulos Termo e Papel.
"""
import hashlib, sys, pathlib

pasta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
arq = pasta / 'index.html'
t = arq.read_text(encoding='utf-8')
BASE = '54204b3da1e3'
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
assert h.startswith(BASE), 'base não é o site 1.126 (sha ' + h[:12] + '); parar e refazer sobre a versão no ar'

def uma(velho, novo, nome):
    global t
    n = t.count(velho)
    assert n == 1, nome + ': esperado 1 trecho, achei ' + str(n)
    t = t.replace(velho, novo)

uma("var VERSAO_SITE = '1.126';", "var VERSAO_SITE = '1.127';", 'versão')

# 1) estilos
uma("@media (prefers-reduced-motion:reduce){.cmq-sw span,.cmq-sw span::after{transition:none}}\n</style>",
    "@media (prefers-reduced-motion:reduce){.cmq-sw span,.cmq-sw span::after{transition:none}}\n"
    "/* v1.127: termo de confidencialidade no primeiro acesso */\n"
    "#tl{min-height:100vh;min-height:100dvh;background:var(--creme);color:var(--texto);box-sizing:border-box}\n"
    ".tl-topo{background:var(--azul);color:#fff;display:flex;align-items:center;gap:.625em;padding:calc(.75em + var(--topo-seg)) 1em .75em}\n"
    ".tl-topo img{width:2em;height:2em;border-radius:.5em;background:#fff}.tl-topo b{font-size:1em}\n"
    ".tl-corpo{max-width:40em;margin:0 auto;padding:1.25em 1em calc(1.75em + var(--baixo-seg));display:flex;flex-direction:column;gap:.875em}\n"
    ".tl-sobre{font-size:.75em;font-weight:700;letter-spacing:.08em;color:#7A5B22;margin:0}\n"
    ".tl-corpo h1{font-size:1.25em;margin:0;color:var(--azul);line-height:1.3}\n"
    ".tl-papel{margin:0;font-size:.875em;color:var(--suave)}\n"
    ".tl-tx{background:#fff;border:1px solid var(--linha);border-radius:.875em;padding:1em;max-height:min(29.5em,55vh);overflow:auto}\n"
    ".tl-tx p{margin:0 0 .7em;font-size:.875em;line-height:1.55;color:#24324A}.tl-tx p:last-child{margin:0}\n"
    ".tl-campo{display:flex;flex-direction:column;gap:.375em;font-size:.875em;font-weight:600;color:var(--azul)}\n"
    ".tl-campo input{min-height:48px;border:1.5px solid #C9BFA9;border-radius:.75em;padding:0 .875em;font-size:16px;color:var(--texto);background:#fff;box-sizing:border-box;font-family:inherit}\n"
    ".tl-campo input:focus{outline:2px solid var(--ouro);outline-offset:1px}\n"
    ".tl-dica{margin:0;font-size:.8125em;color:var(--suave);line-height:1.45}\n"
    ".tl-corpo .bt.grande{min-height:52px}\n"
    ".tl-sair{align-self:center;min-height:44px}\n"
    ".ped-info{display:flex;gap:.625em;align-items:flex-start;padding:.625em .75em;border:1px solid var(--linha);border-radius:.75em;font-size:.875em;line-height:1.45;color:var(--texto)}\n"
    ".ped-info i{width:1.375em;height:1.375em;border-radius:50%;background:var(--creme2);color:var(--azul);display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:700;font-size:.8125em;flex:none}\n"
    ".ges-termo p{margin:0;font-size:.875em;line-height:1.45}.ges-termo .ok{color:var(--verde);font-weight:600}.ges-termo .pend{color:#7A5B22;font-weight:600}\n"
    "</style>", 'css')

# 2) tela do termo: abrirApp, recarregar e api
uma("function abrirApp() {\n  $('entrada').hidden = true; $('app').hidden = false;",
    "function abrirApp() {\n  if (S.portal && S.portal.termoLocal) { tlMostrar(); return; } // v1.127: termo pendente = só a tela do termo\n  tlEsconder();\n  $('entrada').hidden = true; $('app').hidden = false;", 'abrirApp')
uma("    if (rs[0] && rs[0].ok) { S.portal = rs[0]; if (!$('app').hidden) desenharPortal(); guardarSessaoLocal(S.sessao, S.google); } // v1.52: renova os 7 dias no uso",
    "    if (rs[0] && rs[0].ok && rs[0].termoLocal) { S.portal = rs[0]; S.dados = null; guardarSessaoLocal(S.sessao, S.google); tlMostrar(); dspFimRecarga(med, rs); return; } // v1.127\n"
    "    if (rs[0] && rs[0].ok) { S.portal = rs[0]; if (!$('app').hidden) desenharPortal(); guardarSessaoLocal(S.sessao, S.google); } // v1.52: renova os 7 dias no uso", 'recarregar')
uma("      sair(r.codigo === 'SESSAO' ? 'Sua sessão expirou. Entre de novo.' : r.mensagem);\n      throw r;\n    }\n    return r;",
    "      sair(r.codigo === 'SESSAO' ? 'Sua sessão expirou. Entre de novo.' : r.mensagem);\n      throw r;\n    }\n"
    "    if (!r.ok && r.codigo === 'TERMO_LOCAL') tlRecarregar(); // v1.127: termo pedido de novo (versão nova ou novo aceite)\n    return r;", 'api')
uma("function sair(msg) {\n", "function sair(msg) {\n  tlEsconder(); // v1.127\n", 'sair')

uma("function papelTexto(u) {",
    "/* ================= v1.127: termo de confidencialidade no primeiro acesso (motor 1.01.0, Portal_TermoLocal.gs) =================\n"
    "   Subsíndico(a) e Conselheiro(a) da Equipe local: o motor manda portal.termoLocal { versao, texto, papel, condo } e recusa\n"
    "   tudo com TERMO_LOCAL até o aceite. A tela só tem o termo, o nome completo e \"Li e aceito\" (portal.termoAceitar). */\n"
    "var TLS = { nome: '', carregando: false };\n"
    "function tlNomeOk(n) { return String(n || '').trim().split(/\\s+/).filter(function (x) { return x.replace(/[^A-Za-zÀ-ÿ]/g, '').length > 1; }).length >= 2; }\n"
    "function tlEsconder() { var x = $('tl'); if (x) x.remove(); }\n"
    "function tlMostrar() {\n"
    "  var tm = S.portal && S.portal.termoLocal; if (!tm) return;\n"
    "  fecharCamadas();\n"
    "  $('entrada').hidden = true; $('app').hidden = true;\n"
    "  var x = $('tl');\n"
    "  if (!x) { x = document.createElement('section'); x.id = 'tl'; x.setAttribute('aria-labelledby', 'tlTit'); document.body.insertBefore(x, $('app')); }\n"
    "  var par = String(tm.texto || '').split(/\\n{2,}/).map(function (b) { return '<p>' + esc(b).replace(/\\n/g, '<br>') + '</p>'; }).join('');\n"
    "  var app = (S.portal && S.portal.app) || {};\n"
    "  x.innerHTML = '<div class=\"tl-topo\"><img src=\"logo.png\" alt=\"\" width=\"32\" height=\"32\"><b>' + esc(((app.nomeCurto || 'Síndico').split('·')[0] || 'Síndico').trim()) + '</b></div>' +\n"
    "    '<div class=\"tl-corpo\"><p class=\"tl-sobre\">ANTES DE COMEÇAR</p><h1 id=\"tlTit\">Termo de confidencialidade</h1>' +\n"
    "    '<p class=\"tl-papel\">' + esc(tm.papel || '') + (tm.condo ? ' · ' + esc(tm.condo) : '') + '</p>' +\n"
    "    '<div class=\"tl-tx\" tabindex=\"0\" aria-label=\"Texto do termo\">' + par + '</div>' +\n"
    "    '<label class=\"tl-campo\">Seu nome completo<input id=\"tlNome\" autocomplete=\"name\" maxlength=\"120\" placeholder=\"Como no documento\" value=\"' + esc(TLS.nome) + '\"></label>' +\n"
    "    '<p class=\"tl-dica\">O aceite fica registrado com data e hora, esta conta, o nome digitado, o condomínio e a versão ' + esc(tm.versao) + ' do termo.</p>' +\n"
    "    '<div class=\"entrada-msg\" id=\"tlErro\" role=\"alert\" hidden></div>' +\n"
    "    '<button class=\"bt grande\" id=\"tlAceitar\"' + (tlNomeOk(TLS.nome) ? '' : ' disabled') + '>Li e aceito</button>' +\n"
    "    '<p class=\"tl-dica\" style=\"text-align:center\">Sem aceitar, o app não abre.</p>' +\n"
    "    '<button class=\"bt-link tl-sair\" id=\"tlSair\">Sair da conta</button></div>';\n"
    "  x.hidden = false;\n"
    "  var inp = $('tlNome');\n"
    "  inp.oninput = function () { TLS.nome = inp.value; $('tlAceitar').disabled = !tlNomeOk(inp.value); $('tlErro').hidden = true; };\n"
    "  inp.onkeydown = function (e) { if (e.key === 'Enter' && !$('tlAceitar').disabled) $('tlAceitar').click(); };\n"
    "  $('tlSair').onclick = function () { TLS.nome = ''; sair(); };\n"
    "  $('tlAceitar').onclick = function () { tlAceitar(this, tm.versao); };\n"
    "  try { window.scrollTo(0, 0); } catch (e) {}\n"
    "}\n"
    "function tlAceitar(b, versao) {\n"
    "  var nome = String(TLS.nome || '').replace(/\\s+/g, ' ').trim();\n"
    "  if (!tlNomeOk(nome)) return;\n"
    "  umaVez('tl:aceitar', b, 'Salvando…', function () { return api('portal.termoAceitar', { versao: versao, nome: nome }); }).then(function (r) {\n"
    "    if (!r || r.ignorado) return;\n"
    "    var er = $('tlErro');\n"
    "    if (!r.ok) {\n"
    "      if (er) { er.textContent = r.mensagem || 'Não foi possível. Tente de novo.'; er.hidden = false; }\n"
    "      if (r.codigo === 'VALIDACAO' && /atualizado/.test(r.mensagem || '')) tlRecarregar();\n"
    "      return;\n"
    "    }\n"
    "    TLS.nome = '';\n"
    "    S.portal = r; S.dados = r.tarefas || null;\n"
    "    tlEsconder(); avisar('Termo aceito. Bem-vinda(o)!');\n"
    "    abrirApp();\n"
    "  });\n"
    "}\n"
    "function tlRecarregar() {\n"
    "  if (TLS.carregando || !S.sessao) return;\n"
    "  TLS.carregando = true;\n"
    "  api('portal.inicio').then(function (r) {\n"
    "    TLS.carregando = false;\n"
    "    if (r && r.ok) { S.portal = r; if (r.termoLocal) { S.dados = null; tlMostrar(); } }\n"
    "  }).catch(function () { TLS.carregando = false; });\n"
    "}\n"
    "function papelTexto(u) {", 'bloco tl')

# 3) aprovação: o termo é aceito no primeiro acesso (motor 1.01.0 manda termoNoApp)
uma("    if (st.local.termo) h += '<label class=\"ped-termo\"><input type=\"checkbox\" data-ptermo' + (st.termo ? ' checked' : '') + '> Termo de confidencialidade assinado e arquivado na pasta do condomínio</label>';",
    "    if (st.local.termo && st.local.termoNoApp) h += '<div class=\"ped-info\"><i aria-hidden=\"true\">i</i><span>O termo de confidencialidade será aceito pela pessoa no <b>primeiro acesso</b>. Enquanto não aceitar, o app não abre nada.</span></div>'; // v1.127\n"
    "    else if (st.local.termo) h += '<label class=\"ped-termo\"><input type=\"checkbox\" data-ptermo' + (st.termo ? ' checked' : '') + '> Termo de confidencialidade assinado e arquivado na pasta do condomínio</label>';", 'aprovação aviso')
uma("    h += '<button class=\"bt grande\" id=\"btAprovar\"' + (st.local.termo && !st.termo ? ' disabled' : '') + '>Aprovar acesso</button>';",
    "    h += '<button class=\"bt grande\" id=\"btAprovar\"' + (st.local.termo && !st.local.termoNoApp && !st.termo ? ' disabled' : '') + '>Aprovar acesso</button>';", 'aprovação botão')

# 4) ficha: situação do termo e "Pedir novo aceite"
uma("function rodapeFicha(f, u) {\n  var h = '';\n  if (u) {",
    "function rodapeFicha(f, u) {\n  var h = '';\n"
    "  if (u && u.termoLocal) { // v1.127: Subsíndico(a)/Conselheiro(a)\n"
    "    var tl = u.termoLocal, dtl = tl.data ? new Date(tl.data) : null, conf2 = G.conf === 'termo';\n"
    "    var qd = dtl ? dtl.toLocaleDateString('pt-BR') + ' ' + dtl.toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' }) : '';\n"
    "    h += '<div class=\"ges-zona ges-termo\"><span class=\"rotulo\">Termo de confidencialidade</span>' +\n"
    "      (tl.aceito ? '<p><span class=\"ok\">Aceito</span> por ' + esc(tl.nome) + (qd ? ' · ' + esc(qd) : '') + ' · versão ' + esc(tl.versao) + '</p>'\n"
    "        : '<p><span class=\"pend\">Pendente</span> · ' + (tl.novoPedido ? 'novo aceite pedido; ' : '') + 'a pessoa aceita no próximo acesso (versão ' + esc(tl.versao) + ').</p>') +\n"
    "      (tl.aceito ? '<p class=\"dica-campo\" style=\"margin:0\">A pessoa da conta mudou? Peça um novo aceite: no próximo acesso ela lê o termo e digita o próprio nome. O aceite anterior fica no histórico.</p>' +\n"
    "        '<button class=\"bt claro\" id=\"gesTermo\">' + (conf2 ? 'Confirmar: pedir novo aceite' : 'Pedir novo aceite') + '</button>' : '') + '</div>';\n"
    "  }\n"
    "  if (u) {", 'ficha termo')
uma("  if (b.id === 'gesStatus') { statusPessoaGestao(b); return; }",
    "  if (b.id === 'gesStatus') { statusPessoaGestao(b); return; }\n  if (b.id === 'gesTermo') { termoNovoGestao(b); return; } // v1.127", 'ficha clique')
uma("function statusPessoaGestao(bt) {",
    "function termoNovoGestao(bt) { // v1.127\n"
    "  var f = G.form, u = G.dados.usuarios.filter(function (x) { return x.email === f.email; })[0];\n"
    "  if (!u) return;\n"
    "  if (G.conf !== 'termo') { G.conf = 'termo'; var h = $('gesHist'); if (h) f.histHtml = h.innerHTML; desenharGesFicha(); return; }\n"
    "  umaVez('gesTermo:' + u.email, bt, 'Pedindo…', function () { return api('portal.termoPedirNovo', { email: u.email }); }).then(function (r) {\n"
    "    if (!r.ok) return gesErro(r.mensagem);\n"
    "    avisar('Novo aceite pedido: no próximo acesso a conta lê o termo de novo');\n"
    "    carregarGestao(true).then(function () {\n"
    "      var nu = G.dados && G.dados.usuarios.filter(function (x) { return x.email === u.email; })[0];\n"
    "      G.form = nu ? formDePessoa(nu) : null; G.conf = '';\n"
    "      desenharGestao();\n"
    "    });\n"
    "  });\n"
    "}\n"
    "function statusPessoaGestao(bt) {", 'termoNovoGestao')
uma("'ATIVA': 'Ativa', 'EQUIPE LOCAL': 'Equipe local' };",
    "'ATIVA': 'Ativa', 'EQUIPE LOCAL': 'Equipe local', 'TERMO DE CONFIDENCIALIDADE': 'Termo', 'PAPEL NO CONDOMÍNIO': 'Papel no condomínio' }; // v1.127", 'rótulos')

arq.write_text(t, encoding='utf-8')
print('ok', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16])
