"""Site 1.126 (Convite com condomínios; motor 1.00.0). Base: site 1.125 (commit 769c629).
Uso: python3 aplicar_versao_126.py <pasta do site>
- Convidar pessoas em 3 passos: de onde é a pessoa (empresas + "Do condomínio", esta só para quem o motor manda
  condosLocais, hoje o master) → perfil (casa: Colaborador/Supervisor; parceira: Operador/Gestor) ou papel no condomínio
  → condomínios com acesso (Sem/Operador/Líder) ou um condomínio só. A mensagem leva os condomínios. O código é pedido só
  ao enviar ou copiar (um link novo por convite); mudar qualquer escolha depois descarta o código.
- Pedidos de acesso: o pedido que veio do convite chega pré-marcado ("Veio do convite: …"). Pedido "Do condomínio" mostra
  papel e condomínio; Subsíndico(a) e Conselheiro(a) só aprovam com "Termo de confidencialidade assinado e arquivado".
- Aba Equipe local (1.125): a conta com papel no condomínio mostra o papel no selo (no lugar de "Conta do posto").
- Motor com versão anterior à 1.00.0 (sem perfis nas empresas): o convite volta ao jeito antigo (só a empresa).
"""
import hashlib, sys, pathlib

pasta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
arq = pasta / 'index.html'
t = arq.read_text(encoding='utf-8')
BASE = '7bad62b6a475'
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
assert h.startswith(BASE), 'base não é o site 1.125 (sha ' + h[:12] + '); parar e refazer sobre a versão no ar'

def uma(velho, novo, nome):
    global t
    n = t.count(velho)
    assert n == 1, nome + ': esperado 1 trecho, achei ' + str(n)
    t = t.replace(velho, novo)

uma("var VERSAO_SITE = '1.125';", "var VERSAO_SITE = '1.126';", 'versão')

# 1) estilos
uma(".msg-zap.vazia{background:var(--creme);color:var(--suave)}\n",
    ".msg-zap.vazia{background:var(--creme);color:var(--suave)}\n"
    "/* v1.126: convite com condomínios */\n"
    ".cvt .pill,.cvt .seg button,.ped-loc .pill{min-height:44px}\n"
    ".cvt .linha-condo{border-top:1px solid var(--linha2);padding:.25em 0}.cvt .linha-condo b{flex:1;min-width:8em}\n"
    ".cvt-passo{margin-top:.5em}\n"
    ".cvt-condos{display:flex;flex-direction:column;gap:.375em}\n"
    ".cvt-op{display:flex;align-items:center;gap:.6em;min-height:44px;padding:0 .75em;border:1.5px solid var(--linha);border-radius:.625em;background:#fff;color:var(--azul);font-weight:600;font-size:.875em;text-align:left;width:100%}\n"
    ".cvt-op[aria-checked=\"true\"]{border:2px solid var(--ouro);background:#FBF6EC}\n"
    ".cvt-op .radio{width:1.125em;height:1.125em;border-radius:50%;border:2px solid #9AA3B8;flex:none;box-sizing:border-box}\n"
    ".cvt-op[aria-checked=\"true\"] .radio,.op-emp[aria-pressed=\"true\"] .radio{border-color:var(--azul);background:radial-gradient(var(--azul) 45%,transparent 50%)}\n"
    ".cvt-aviso{background:var(--ouro-fundo);color:#5A4318;border-radius:.75em;padding:.625em .75em;font-size:.8125em;line-height:1.45}\n"
    ".ped-termo{display:flex;align-items:flex-start;gap:.6em;min-height:44px;padding:.625em .75em;border:1.5px solid var(--linha);border-radius:.75em;font-size:.875em;line-height:1.4;color:var(--texto)}\n"
    ".ped-termo input{width:1.25em;height:1.25em;margin:0;flex:none}\n", 'css')

# 2) Convidar pessoas (troca a função inteira)
ini = t.index("function abrirConvidar() {")
fim = t.index("/* ================= Pedidos de acesso (master) ================= */")
t = t[:ini] + r"""function abrirConvidar() {
  var g = S.portal && S.portal.gestao;
  if (!g || !g.convidar) return;
  var emps = g.empresasConvite || [];
  var novo = emps.some(function (e) { return e.perfis && e.condos; }); // v1.126: motor 1.00.0 manda perfis e condomínios
  var locais = novo ? (g.condosLocais || []) : [];
  var papeisLoc = g.papeisLocais || [], comTermo = g.papeisComTermo || [];
  var dias = g.validadeConviteDias || 7;
  var st = { emp: null, perfil: '', papeis: {}, papel: '', condo: '', codigo: '', gerando: false };
  var empDe = function (a) { return emps.filter(function (e) { return e.apelido === a; })[0] || null; };
  var rotPerfil = function (e, p) { return e && e.casa && p === 'Operador' ? 'Colaborador' : p; };
  var linkDoCodigo = function (c) { return location.origin + location.pathname + '?c=' + encodeURIComponent(c); };
  var nomeCondoCv = function (cod) { var c = (locais.concat.apply(locais, emps.map(function (e) { return e.condos || []; }))).filter(function (x) { return x.codigo === cod; })[0]; return c ? c.nome : cod; };
  var pronto = function () {
    if (!st.emp) return false;
    if (!novo) return true;
    if (st.emp === '__local') return !!(st.papel && st.condo);
    return st.perfil === 'Gestor' || Object.keys(st.papeis).length > 0;
  };
  var textoDe = function (codigo) {
    var link = codigo ? linkDoCodigo(codigo) : '[o link é gerado ao enviar]';
    var fim2 = 'Toque no link, entre com a sua conta Google e solicite o acesso (o convite vale por ' + dias + ' dias):\n' + link;
    if (st.emp === '__local') return 'Olá! Você foi convidado(a) para o app Síndico, da Carvalho & Abreu, como ' + st.papel.toLowerCase() + ' do ' + nomeCondoCv(st.condo) + '.\n' + fim2;
    var marc = Object.keys(st.papeis).map(nomeCondoCv).sort(function (a, b) { return a.localeCompare(b); });
    var juntar = function (l) { return l.length <= 1 ? l.join('') : l.slice(0, -1).join(', ') + ' e ' + l[l.length - 1]; };
    var onde = novo ? ', para atuar em ' + (marc.length ? juntar(marc) : 'todos os condomínios da ' + (ehCasa(st.emp) ? 'Carvalho & Abreu' : st.emp)) : '';
    return 'Olá! Você foi convidado(a) para o app Síndico, da Carvalho & Abreu' + (ehCasa(st.emp) ? '' : ', pela ' + st.emp) + onde + '.\n' + fim2;
  };
  var corpo = function () {
    var e = empDe(st.emp), h = '<div class="jan-corpo cvt">';
    h += '<span class="rotulo">' + (novo ? '1 · De onde é a pessoa?' : 'De qual empresa é a pessoa?') + '</span><div class="mp-lista">' + emps.map(function (x) {
      return '<button class="op-emp" data-cvemp="' + esc(x.apelido) + '" aria-pressed="' + (st.emp === x.apelido) + '"><span class="radio" aria-hidden="true"></span>' +
        '<span style="flex:1;min-width:0"><b>' + esc(ehCasa(x.apelido) ? 'Carvalho & Abreu' : x.apelido) + '</b><small>' +
        esc(ehCasa(x.apelido) ? 'Colaboradores da casa' : (x.atende && x.atende.length ? 'Atende ' + listaNomes(x.atende) : 'Ainda sem condomínio')) + '</small></span></button>';
    }).join('') + (locais.length ? '<button class="op-emp" data-cvemp="__local" aria-pressed="' + (st.emp === '__local') + '"><span class="radio" aria-hidden="true"></span>' +
      '<span style="flex:1;min-width:0"><b>Do condomínio</b><small>Funcionário orgânico, subsíndico ou conselho · um condomínio só</small></span></button>' : '') + '</div>';
    if (novo && st.emp === '__local') {
      h += '<span class="rotulo cvt-passo">2 · Papel no condomínio</span><div class="pills" role="radiogroup" aria-label="Papel no condomínio">' + papeisLoc.map(function (p) {
        return '<button class="pill" role="radio" data-cvpapel="' + esc(p) + '" aria-checked="' + (st.papel === p) + '" aria-pressed="' + (st.papel === p) + '">' + esc(p) + '</button>';
      }).join('') + '</div>';
      h += '<span class="rotulo cvt-passo">3 · Condomínio (só um)</span><div class="cvt-condos" role="radiogroup" aria-label="Condomínio">' + locais.map(function (c) {
        return '<button class="cvt-op" role="radio" data-cvcondo="' + esc(c.codigo) + '" aria-checked="' + (st.condo === c.codigo) + '"><span class="radio" aria-hidden="true"></span>' + esc(c.nome) + '</button>';
      }).join('') + '</div>';
      h += '<div class="cvt-aviso">Começa com o acesso da Equipe local: registrar e acompanhar ocorrências só deste condomínio. Você habilita ou desabilita o resto depois.' +
        (comTermo.indexOf(st.papel) >= 0 ? ' Morador ou conselheiro: o termo de confidencialidade precisa estar assinado antes de aprovar.' : '') + '</div>';
    } else if (novo && e) {
      h += '<span class="rotulo cvt-passo">2 · Perfil ' + (e.casa ? 'na Carvalho &amp; Abreu' : 'na ' + esc(e.apelido)) + '</span><div class="pills" role="radiogroup" aria-label="Perfil">' + (e.perfis || []).map(function (p) {
        return '<button class="pill" role="radio" data-cvperfil="' + esc(p) + '" aria-checked="' + (st.perfil === p) + '" aria-pressed="' + (st.perfil === p) + '">' + esc(rotPerfil(e, p)) + '</button>';
      }).join('') + '</div>';
      h += '<p class="dica-campo">' + (st.perfil === 'Gestor' ? 'Gestor vê todos os condomínios da empresa. Marque só onde ele também atua.' : st.perfil === 'Supervisor' ? 'Supervisor vê as tarefas de todas as empresas nos condomínios marcados.' : 'Vê as tarefas dos condomínios marcados.') + '</p>';
      h += '<span class="rotulo cvt-passo">3 · Condomínios</span>';
      if (!(e.condos || []).length) h += '<p class="dica-campo">A empresa ainda não atende nenhum condomínio (aba Empresas da Base Portal).</p>';
      h += '<div>' + (e.condos || []).map(function (c) {
        var v = st.papeis[c.codigo] || '';
        return '<div class="linha-condo"><b>' + esc(c.nome) + '</b><div class="seg" role="group" aria-label="Acesso em ' + esc(c.nome) + '">' +
          [['', 'Sem'], ['O', 'Operador'], ['L', 'Líder']].map(function (o) {
            return '<button data-cvpap="' + esc(c.codigo) + '|' + o[0] + '" aria-pressed="' + (v === o[0]) + '">' + o[1] + '</button>';
          }).join('') + '</div></div>';
      }).join('') + '</div>';
    }
    var ok = pronto();
    h += '<span class="rotulo cvt-passo">Mensagem que vai junto</span>' +
      '<div class="msg-zap' + (ok ? '' : ' vazia') + '" id="msgConvite">' + esc(ok ? textoDe(st.codigo) : (!st.emp ? 'Escolha de onde é a pessoa para montar o convite.' : st.emp === '__local' ? 'Escolha o papel e o condomínio para montar o convite.' : 'Marque pelo menos um condomínio para montar o convite.')) + '</div>';
    if (novo) h += '<p class="dica-campo">Um link novo por convite: quem entrar por ele já chega com o que você marcou. Você confere e aprova.</p>';
    h += '<div class="entrada-msg" id="convMsg" role="alert" hidden></div>' +
      '<a class="bt grande zap" id="btZap" href="#" target="_blank" rel="noopener" aria-disabled="' + (!ok) + '">' + IC.zapBranco + '<span>Enviar pelo WhatsApp</span></a>' +
      '<button class="bt grande claro" id="btCopiarConvite"' + (ok ? '' : ' disabled') + '>' + IC.link + '<span>Copiar link</span></button></div>';
    return h;
  };
  var pedido = function () {
    if (!novo) return { empresa: st.emp };
    if (st.emp === '__local') return { local: { papel: st.papel, condo: st.condo } };
    return { empresa: st.emp, perfil: st.perfil, papeis: st.papeis };
  };
  abrirJanela('Convidar pessoas', 'O convite vale por ' + dias + ' dias', corpo(), 'centro', function (raiz) {
    var redesenhar = function () {
      var c = raiz.querySelector('.jan-corpo'), top = c.scrollTop;
      var tmp = document.createElement('div'); tmp.innerHTML = corpo();
      c.innerHTML = tmp.firstChild.innerHTML; c.scrollTop = top;
    };
    var mudou = function () { st.codigo = ''; redesenhar(); };
    var erroMsg = function (m) { var er = raiz.querySelector('#convMsg'); if (er) { er.textContent = m; er.hidden = false; } };
    // pede o código uma vez por combinação; devolve Promise<texto>
    var gerar = function () {
      if (st.codigo) return Promise.resolve(textoDe(st.codigo));
      var chave = JSON.stringify(pedido());
      return umaVez('convidar:' + chave, null, null, function () { return api('portal.convidar', pedido()); }).then(function (r) {
        if (!r || r.ignorado) return null;
        if (!r.ok) { erroMsg(r.mensagem || 'Não foi possível gerar o convite.'); return null; }
        if (JSON.stringify(pedido()) !== chave) return null; // mudou no meio
        st.codigo = r.codigo;
        var m = raiz.querySelector('#msgConvite'); if (m) m.textContent = textoDe(st.codigo);
        return textoDe(st.codigo);
      });
    };
    raiz.addEventListener('click', function (e) {
      var b;
      if ((b = e.target.closest('[data-cvemp]'))) {
        var em = b.getAttribute('data-cvemp');
        if (em !== st.emp) { st.emp = em; var x = empDe(em); st.perfil = x && x.perfis ? x.perfis[0] : ''; st.papeis = {}; st.papel = ''; st.condo = ''; if (x && x.condos && x.condos.length === 1) st.papeis[x.condos[0].codigo] = 'O'; }
        mudou(); return;
      }
      if ((b = e.target.closest('[data-cvperfil]'))) { st.perfil = b.getAttribute('data-cvperfil'); mudou(); return; }
      if ((b = e.target.closest('[data-cvpapel]'))) { st.papel = b.getAttribute('data-cvpapel'); mudou(); return; }
      if ((b = e.target.closest('[data-cvcondo]'))) { st.condo = b.getAttribute('data-cvcondo'); mudou(); return; }
      if ((b = e.target.closest('[data-cvpap]'))) {
        var pr = b.getAttribute('data-cvpap').split('|');
        if (pr[1]) st.papeis[pr[0]] = pr[1]; else delete st.papeis[pr[0]];
        mudou(); return;
      }
      var zap = e.target.closest('#btZap');
      if (zap) {
        e.preventDefault();
        if (zap.getAttribute('aria-disabled') === 'true') return;
        if (st.codigo) { window.open('https://wa.me/?text=' + encodeURIComponent(textoDe(st.codigo)), '_blank', 'noopener'); return; }
        var w = null; try { w = window.open('', '_blank'); } catch (er) { w = null; } // abre já no toque (o navegador bloqueia janela aberta depois)
        gerar().then(function (txt) {
          if (!txt) { if (w) w.close(); return; }
          var url = 'https://wa.me/?text=' + encodeURIComponent(txt);
          if (w) { try { w.opener = null; } catch (er) {} w.location.href = url; } else { var a = raiz.querySelector('#btZap'); if (a) a.href = url; avisar('Convite pronto: toque de novo em Enviar pelo WhatsApp'); }
        });
        return;
      }
      if (e.target.closest('#btCopiarConvite')) {
        gerar().then(function (txt) {
          if (!txt) return;
          var ok = function () { avisar('Convite copiado'); };
          var reserva = function () {
            var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select();
            try { document.execCommand('copy'); ok(); } catch (er) { avisar('Não foi possível copiar.', true); }
            document.body.removeChild(ta);
          };
          if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(ok, reserva); else reserva();
        });
      }
    });
    if (emps.length === 1 && !locais.length) { var b0 = raiz.querySelector('[data-cvemp]'); if (b0) b0.click(); }
  });
}

""" + t[fim:]

# 3) Pedidos: pré-marcado pelo convite, caso "Do condomínio" com termo
uma("  if (p.gestor) { st.perfil = p.perfil || 'Operador'; st.papeis = JSON.parse(JSON.stringify(p.papeis || {})); }\n",
    "  if (p.gestor) { st.perfil = p.perfil || 'Operador'; st.papeis = JSON.parse(JSON.stringify(p.papeis || {})); }\n"
    "  var dc = p.doConvite || null; // v1.126: o que o convite marcou\n"
    "  if (dc && !dc.papelLocal) { st.perfil = dc.perfil || st.perfil; st.papeis = JSON.parse(JSON.stringify(dc.papeis || {})); }\n"
    "  if (dc && dc.papelLocal) { st.local = dc; st.termo = false; }\n", 'prefill')
uma("""  var desenharForm = function () {
    var em = empDe(st.empresa);""", """  var desenharForm = function () {
    if (st.local) { desenharLocal(); return; }
    var em = empDe(st.empresa);""", 'desenhar local')
uma("""        : p.gestor ? '<div class="alerta-ouro">Já vem preenchido com o que o gestor pediu. Confira e ajuste se precisar antes de aprovar.</div>' : '');""",
    """        : p.gestor ? '<div class="alerta-ouro">Já vem preenchido com o que o gestor pediu. Confira e ajuste se precisar antes de aprovar.</div>'
        : dc ? '<div class="alerta-ouro"><b>Veio do convite:</b> ' + esc(dc.perfil + (Object.keys(dc.papeis || {}).length ? ' · ' + Object.keys(dc.papeis).map(function (c) { var x = (em && em.condos || []).filter(function (k) { return k.codigo === c; })[0]; return (x ? x.nome : c) + ' (' + (dc.papeis[c] === 'L' ? 'Líder' : 'Operador') + ')'; }).join(', ') : '')) + '. Confira e ajuste se precisar antes de aprovar.</div>' : '');""", 'alerta convite')
uma("""    corpoJanela(raiz, em ? em.apelido : 'Escolha a empresa', h);
  };
  desenharForm();""", """    corpoJanela(raiz, em ? em.apelido : 'Escolha a empresa', h);
  };
  var desenharLocal = function () { // v1.126: pedido do convite "Do condomínio"
    var cod = Object.keys(st.local.papeis || {})[0] || '';
    var nomeC = cod ? (typeof nomeCondo === 'function' && nomeCondo(cod)) || cod : '';
    var h = '';
    if (varios) h += '<button class="bt-link" data-pvoltar style="align-self:flex-start">‹ Voltar aos pedidos</button>';
    h += '<div class="conta-box">' + avatarDe(null, p.nome) + '<span class="tx"><b>' + esc(p.nome) + '</b><small>' + esc(p.email) + ' · Do condomínio</small>' +
      '<small>' + (p.convidadoPor ? 'Convite de ' + esc(p.convidadoPor) : 'Convite') + ' · ' + esc(haQuanto(p.em)) + '</small></span></div>';
    h += '<div class="alerta-ouro"><b>Veio do convite:</b> ' + esc(st.local.papelLocal + ' do ' + nomeC) + ' · Equipe local (registrar e acompanhar ocorrências só deste condomínio). Confira e aprove.</div>';
    h += '<span class="rotulo">Papel e condomínio</span><div class="linha-condo ped-loc"><b style="flex:1">' + esc(nomeC) + '</b><span class="cdel-selo">' + esc(st.local.papelLocal) + '</span></div>';
    if (st.local.termo) h += '<label class="ped-termo"><input type="checkbox" data-ptermo' + (st.termo ? ' checked' : '') + '> Termo de confidencialidade assinado e arquivado na pasta do condomínio</label>';
    h += '<div class="entrada-msg" id="pedErro" role="alert" hidden></div>';
    h += '<button class="bt grande" id="btAprovar"' + (st.local.termo && !st.termo ? ' disabled' : '') + '>Aprovar acesso</button>';
    h += '<button class="bt grande claro" id="btRecusar" style="border-color:#8A2E2E;color:#8A2E2E">' + (st.recusar ? 'Confirmar recusa' : 'Recusar') + '</button>';
    corpoJanela(raiz, 'Do condomínio', h);
  };
  desenharForm();""", 'desenharLocal')
uma("""        return api('portal.aprovar', { id: p.id, empresa: st.empresa, perfil: st.perfil, atividade: st.atividade, modulos: mods, papeis: st.papeis });""",
    """        if (st.local) return api('portal.aprovar', { id: p.id, perfil: 'Operador', modulos: ['tarefas'], papeis: st.local.papeis || {}, termoAssinado: !!st.termo }); // v1.126
        return api('portal.aprovar', { id: p.id, empresa: st.empresa, perfil: st.perfil, atividade: st.atividade, modulos: mods, papeis: st.papeis });""", 'aprovar local')
uma("""  corpo.onchange = function (e) {
    var m = e.target.getAttribute && e.target.getAttribute('data-pmod');""", """  corpo.onchange = function (e) {
    if (e.target.hasAttribute && e.target.hasAttribute('data-ptermo')) { st.termo = e.target.checked; var ba = corpo.querySelector('#btAprovar'); if (ba) ba.disabled = !st.termo; return; } // v1.126
    var m = e.target.getAttribute && e.target.getAttribute('data-pmod');""", 'termo change')

# 4) aba Equipe local: o papel no selo da conta
uma("""'</b><span class="cdel-selos"><span class="cdel-selo conta">Conta do posto</span></span></div>' +""",
    """'</b><span class="cdel-selos"><span class="cdel-selo conta">' + esc(u.papelLocal || 'Conta do posto') + '</span></span></div>' + // v1.126: papel no condomínio""", 'selo papel')

arq.write_text(t, encoding='utf-8')
print('ok · index.html sha', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16])
(pasta / 'versao.json').write_text('{"versao": "1.126"}\n', encoding='utf-8')
print('ok · versao.json 1.126')
