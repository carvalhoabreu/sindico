# Site 1.137: botão Nova abre três ícones (Escrever, Áudio, Mídia); tela do áudio só com ícones; galeria aceita foto.
# Com o motor 1.09.0, "Vai para": empresa falada ou tocada no áudio e no vídeo, ou sem empresa.
# Uso: python3 aplicar_site_137.py <pasta do site>   (sobre a 1.136; cada troca por âncora com exatamente 1 ocorrência)
import sys, pathlib, json
site = pathlib.Path(sys.argv[1])
s = (site / 'index.html').read_text(encoding='utf-8')
ini = s.index("""    '<div class="dit-mic-w"><button type="button" class="dit-mic" data-dit="mic">'""")
fim = s.index("""    '</div></div>';\n  abrirJanela('Diga o que precisa'""")
s = s[:ini] + """    '<div class="dit-mini" id="ditMini"></div>' +
    '<div class="dit-rod"><label class="dit-rb" title="Anexar foto ou vídeo" aria-label="Anexar foto ou vídeo">' + VT_IC.galeria + '<input type="file" accept="image/*,video/*" multiple data-dit-arq="1"></label>' +
    '<div class="dit-mic-w"><button type="button" class="dit-mic" data-dit="mic">' + DIT_IC.mic + '</button><span class="dit-tempo"></span></div>' +
    '<button type="button" class="dit-rb" data-dit="enviar" title="Enviar" aria-label="Enviar"><svg viewBox="0 0 24 24" fill="none" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></div>' + // v1.137: só ícones
""" + s[fim:]
a0 = s.index("      else if (a === 'form') { parar(); fecharCamadas(); abrirNova(); }\n")
a1 = s.index("      else if (a === 'maisCondos')", a0)
s = s[:a0] + s[a1:]
T = [
("var VERSAO_SITE = '1.136';", "var VERSAO_SITE = '1.137';"),
("function abrirDitado() {\n", """/** v1.137: o botão Nova pergunta como abrir: Escrever, Áudio ou Mídia (só o que a pessoa pode usar aqui). */
function novaComoAbrir(bt) {
  if (document.body.classList.contains('nova-ab')) { fecharCamadas(); return; }
  var ops = [['escrever', 'Escrever', DIT_IC.lapis]];
  if (dtPodeDitar()) ops.push(['audio', 'Áudio', DIT_IC.mic]);
  if (dtNaCategoria() && vtPode()) ops.push(['midia', 'Mídia', VT_IC.video]);
  if (ops.length < 2) { abrirNova(); return; }
  fecharCamadas();
  var fx = faixa(), r = bt.getBoundingClientRect();
  $('camadas').innerHTML = '<div class="fundo' + (fx === 'computador' ? ' nv-claro' : '') + '" data-acao="fecharJan"></div><div class="nv-op" role="menu" aria-label="Como abrir a tarefa">' +
    ops.map(function (o) { return '<button type="button" role="menuitem" data-nv="' + o[0] + '"><i>' + o[2] + '</i>' + o[1] + '</button>'; }).join('') + '</div>';
  var m = $('camadas').querySelector('.nv-op');
  if (fx === 'computador') { m.style.top = (r.bottom + 8) + 'px'; m.style.right = Math.max(12, window.innerWidth - r.right) + 'px'; }
  else if (bt.id === 'icNova') { m.style.top = r.top + 'px'; m.style.left = (r.right + 8) + 'px'; }
  else m.classList.add('nv-baixo');
  document.body.classList.add('nova-ab');
  m.addEventListener('click', function (e) {
    var b = e.target.closest('[data-nv]'); if (!b) return;
    var k = b.getAttribute('data-nv');
    fecharCamadas();
    if (k === 'audio') abrirDitado(); else if (k === 'midia') abrirVideoTarefa(''); else abrirNova();
  });
  m.addEventListener('keydown', function (e) {
    var d = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0; if (!d) return;
    var l = Array.prototype.slice.call(m.querySelectorAll('[data-nv]'));
    e.preventDefault(); l[(l.indexOf(document.activeElement) + d + l.length) % l.length].focus();
  });
  document.addEventListener('keydown', escFecha);
  m.querySelector('[data-nv]').focus({ preventScroll: true });
}
/** v1.137: da galeria, vídeo vira tarefa por vídeo; só foto abre o áudio com as fotos já anexadas. */
function midiaDaGaleria(texto, antes) {
  escolherArquivos(temMicro() && dtPodeDitar() ? 'midiagal' : 'videogal', function (fs) {
    var fotos = fs.filter(function (f) { return /^image\\//.test(f.type || ''); });
    if (fotos.length && !fs.some(ehVideoArq) && dtPodeDitar()) { antes(); abrirDitado(texto(), fotos); return; }
    var v = vtPrimeiroVideo(fs); if (!v) return;
    antes(); vtDaGaleria(v, 'galeria', texto());
  });
}
function abrirDitado(textoInicial, fotosIniciais) {
"""),
("  var cat = faixaAtiva() ? S.cat : null;\n  return !cat || cat === R.categoria;\n}\n", "  return dtNaCategoria();\n}\n/** A categoria em vista é a das tarefas por áudio e vídeo (ou nenhuma). */\nfunction dtNaCategoria() {\n  var R = dtRegras(), cat = faixaAtiva() ? S.cat : null;\n  return !cat || !!R && cat === R.categoria;\n}\n"),
("  x: '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke-width=\"2.5\" stroke-linecap=\"round\" aria-hidden=\"true\"><path d=\"M18 6L6 18M6 6l12 12\"/></svg>'\n};", "  baixo: '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke-width=\"2.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M6 9l6 6 6-6\"/></svg>',\n  lapis: '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 20h4L19 9l-4-4L4 16z\"/><path d=\"M13 7l4 4\"/></svg>',\n  x: '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke-width=\"2.5\" stroke-linecap=\"round\" aria-hidden=\"true\"><path d=\"M18 6L6 18M6 6l12 12\"/></svg>'\n};"),
("abrirJanela('Diga o que precisa', vtPode() ? 'Ou grave um vídeo mostrando' : 'Onde é e o que está acontecendo'", "abrirJanela('Fale o que precisa', 'Onde é e o que está acontecendo'"),
("'<p class=\"dit-dica\">Toque no texto para corrigir uma palavra.</p>'", "'<p class=\"dit-dica\" id=\"ditDica\" hidden>Toque no texto para corrigir.</p>'"),
("      raiz.querySelector('#ditParc').textContent = D.parcial;\n", "      raiz.querySelector('#ditParc').textContent = D.parcial; raiz.querySelector('#ditDica').hidden = !ta.value || !ta.readOnly;\n"),
("      miniaturas();\n    });\n    pintar();\n    ouvir();", "      miniaturas();\n    });\n    ta.value = String(textoInicial || ''); // v1.137: fotos escolhidas em Mídia\n    if ((fotosIniciais || []).length > DIT_MAX_FOTOS) avisar('Até ' + DIT_MAX_FOTOS + ' fotos.', true);\n    (fotosIniciais || []).slice(0, DIT_MAX_FOTOS).forEach(function (f) { D.arqs.push({ file: f, url: URL.createObjectURL(f) }); });\n    miniaturas(); pintar();\n    ouvir();"),
("""    escolherArquivos('videogal', function (fs) {
      var f = vtPrimeiroVideo(fs); if (!f) return;
      fechar();
      vtDaGaleria(f, 'galeria', V.texto);
    });
""", "    midiaDaGaleria(function () { return V.texto; }, function () { if (el) fechar(); }); // v1.137: vídeo ou foto\n"),
("  var el = document.createElement('div');\n  el.className = 'grav vt';", "  el = document.createElement('div');\n  el.className = 'grav vt';"),
("  var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;\n  var V = {", "  var Rec = window.SpeechRecognition || window.webkitSpeechRecognition, el = null;\n  var V = {"),
("escolha um vídeo da galeria.'); galeria(); return; }", "escolha da galeria.'); galeria(); return; }"),
("  else if (tipo === 'videogal') { inp.accept", "  else if (tipo === 'midiagal') { inp.accept = 'image/*,video/*'; inp.multiple = true; } // v1.137\n  else if (tipo === 'videogal') { inp.accept"),
("if (dtPodeDitar()) abrirDitado(); else abrirNova(); break; // v1.88: Nova = ditar (piloto)", "novaComoAbrir(b); break; // v1.137: Escrever, Áudio ou Mídia"),
("function fecharCamadas() { $('camadas').innerHTML = ''; document.body.classList.remove('janela-aberta');", "function fecharCamadas() { $('camadas').innerHTML = ''; document.body.classList.remove('janela-aberta', 'nova-ab');"),
("/* v1.92: Tarefa por vídeo */\n", """/* v1.137: Nova abre três ícones; rodapé do áudio só com ícones */
.nv-op{position:fixed;z-index:95;display:flex;gap:.5em;padding:1em .75em;background:#fff;border:1px solid var(--linha2);border-radius:1.25em;box-shadow:var(--sombra-alta);animation:nvAbre .18s ease-out}
.nv-op.nv-baixo{left:1em;right:1em;bottom:calc(5.5em + var(--baixo-seg));justify-content:space-around}
.nv-op button{display:flex;flex-direction:column;align-items:center;gap:.5em;width:6em;padding:.25em 0;border:none;background:none;border-radius:.9em;color:var(--azul);font:inherit;font-size:.9375em;font-weight:600;cursor:pointer}
.nv-op i{width:4em;height:4em;border-radius:50%;background:var(--azul);display:flex;align-items:center;justify-content:center}
.nv-op button:hover i{background:var(--azul2)}
.nv-op button:focus-visible{outline:2px solid var(--ouro);outline-offset:2px}
.nv-op svg{width:1.75em;height:1.75em;stroke:var(--ouro-claro)}
.fundo.nv-claro{background:transparent}
#btNova svg,#icNova svg,.bb.nova svg{transition:transform .2s}
.nova-ab #btNova svg,.nova-ab #icNova svg,.nova-ab .bb.nova svg{transform:rotate(45deg)}
.nova-ab .barra-baixo{z-index:85}
.nova-ab .barra-baixo .bb:not(.nova){pointer-events:none}
@keyframes nvAbre{from{opacity:0;transform:translateY(8px)}}
@media (prefers-reduced-motion:reduce){.nv-op{animation:none}#btNova svg,#icNova svg,.bb.nova svg{transition:none}}
.dit-rod{display:flex;align-items:center;justify-content:space-around;margin-top:auto}
.dit-rod .dit-mic-w{margin:0}
.dit-rb{position:relative;flex:none;width:3.5em;height:3.5em;border-radius:50%;border:1.5px solid var(--ouro);background:transparent;display:inline-flex;align-items:center;justify-content:center;cursor:pointer}
.dit-rb svg{width:1.6em;height:1.6em;stroke:var(--ouro-claro)}
.dit-rb:disabled{opacity:.6}
.dit-rb:focus-visible,.dit-rb:focus-within{outline:2px solid #F8F4EC;outline-offset:2px}
.dit-rb input{position:absolute;width:1px;height:1px;opacity:0}
/* v1.92: Tarefa por vídeo */
"""),
("ou grave pelo botão Vídeo.' };\n    fecharCamadas();", "ou grave na hora em Mídia.' };\n    fecharCamadas();"),
]
T.append(("abrirDitado(condoAtual()); return; } // v1.83", "abrirDitado(); return; } // v1.83"))
T += [
("function dtPalavra(txt) {", """/* v1.137: para qual empresa vai (motor 1.09.0: dados.empresa ou a citada no texto; mesma regra de dtdEmpresaDoTexto_) */
function dtChave(s) { return ' ' + semAcento(s).replace(/[^a-z0-9 ]/g, ' ').replace(/\\s+/g, ' ').trim() + ' '; }
function dtEmpresas(cod) {
  var R = dtRegras() || vtRegras() || {}, cat = (dtRegras() || {}).categoria || R.categoria, out = [];
  ((S.dados && S.dados.condos) || []).forEach(function (c) {
    if (cod ? c.codigo !== cod : !(c.ditar || c.video)) return;
    (((c.porCategoria || {})[cat] || {}).empresas || []).forEach(function (e) { if (out.indexOf(e) < 0) out.push(e); });
  });
  return out.filter(function (e) { return !ehCasa(e); }).concat(out.filter(ehCasa));
}
function dtEmpDoTexto(txt) {
  var s = dtChave(txt), l = dtEmpresas('');
  if (/ (sem|nenhuma|para nenhuma|pra nenhuma) empresa /.test(s)) return l.filter(ehCasa)[0] || '';
  var a = l.filter(function (e) {
    var n = dtChave(e).trim(); if (ehCasa(e) || !n) return false;
    var k = n.length <= 4 && n.indexOf(' ') < 0 ? n.split('').join(' ?') : n;
    return new RegExp(' (para|pra|pro|(deixar?|ficar?|fica) com|empresa)( a| o)?( empresa)? ' + k + ' ').test(s);
  });
  return a.length === 1 ? a[0] : '';
}
/** Condomínio citado no texto, só para mostrar as empresas certas (quem decide é o motor). */
function dtCondoDoTexto(txt) {
  var s = dtChave(txt), gen = ['condominio', 'cond', 'residencial', 'edificio', 'ed', 'conjunto', 'do', 'da', 'dos', 'das', 'de', 'e'];
  var a = (S.dados.condos || []).filter(function (c) {
    if (!c.ditar) return false;
    var w = dtChave(c.nome).trim().split(' ').filter(function (x) { return gen.indexOf(x) < 0; }), r = w.slice(1);
    return s.indexOf(dtChave(c.codigo)) >= 0 || (w.length && s.indexOf(' ' + w.join(' ') + ' ') >= 0) || (r.join('').length >= 5 && s.indexOf(' ' + r.join(' ') + ' ') >= 0);
  });
  return a.length === 1 ? a[0].codigo : '';
}
/** Linha "Vai para": mostra a empresa entendida e troca com um toque. op: { texto(), condo() }. */
function dtVaiPara(el, op) {
  var P = { mao: '', aberto: false, msg: '' }, antes = null;
  var rot = function (e) { return ehCasa(e) ? 'Sem empresa' : e; };
  P.valor = function () { return P.mao || dtEmpDoTexto(op.texto()); };
  P.pintar = function () {
    var cod = op.condo(), l = dtEmpresas(cod), v = P.valor(), fora = !!v && l.indexOf(v) < 0;
    var nome = v ? rot(v) : cod ? rot(l[0] || '') : 'empresa do condomínio';
    var h = l.length < 2 ? '' : '<button type="button" class="dit-para" data-para="abrir" aria-expanded="' + (P.aberto || fora) + '"><span>Vai para</span><b>' + esc(nome) + '</b>' + DIT_IC.baixo + '</button>' +
      (P.aberto || fora ? '<div class="dit-condo dit-paral">' + (P.msg || fora ? '<p>' + esc(P.msg || v + ' não atende ' + nomeCondo(cod) + '. Vai para:') + '</p>' : '') + '<div class="dit-ops">' +
        l.map(function (e) { return '<button type="button" class="dit-op" data-para-emp="' + esc(e) + '" aria-pressed="' + (e === v || (!v && !!cod && e === l[0])) + '">' + esc(rot(e)) + '</button>'; }).join('') + '</div></div>' : '');
    if (h !== antes) { el.innerHTML = h; antes = h; }
  };
  P.perguntar = function (msg) { P.msg = msg || ''; P.aberto = true; P.pintar(); var b = el.querySelector('[data-para-emp]'); if (b) b.focus(); };
  el.addEventListener('click', function (e) {
    var o = e.target.closest('[data-para-emp]');
    if (o) { P.mao = o.getAttribute('data-para-emp'); P.aberto = false; P.msg = ''; P.pintar(); el.querySelector('[data-para]').focus(); return; }
    if (e.target.closest('[data-para]')) { P.aberto = !P.aberto; P.msg = ''; P.pintar(); }
  });
  return P;
}
/** " · SJC" no aviso de tarefa aberta. */
function dtComQuem(t) { return !dtDireto() || !t || !t.empresa ? '' : ' · ' + (ehCasa(t.empresa) ? 'sem empresa' : t.empresa); }
function dtPalavra(txt) {"""),
("'<div id=\"ditUrg\"></div><div id=\"ditCondo\"></div>", "'<div id=\"ditUrg\"></div><div id=\"ditPara\"></div><div id=\"ditCondo\"></div>"),
("    var pintar = function () {\n      raiz.querySelector('#ditParc')", "    var condosD = (S.dados.condos || []).filter(function (c) { return c.ditar; });\n    var para = dtVaiPara(raiz.querySelector('#ditPara'), { texto: junta, condo: function () { return D.condo || (condosD.length === 1 ? condosD[0].codigo : dtCondoDoTexto(junta())); } });\n    var pintar = function () {\n      para.pintar();\n      raiz.querySelector('#ditParc')"),
("      if (condo) dados.condo = condo;\n", "      if (condo) D.condo = condo;\n      if (D.condo) dados.condo = D.condo;\n      if (para.valor()) dados.empresa = para.valor();\n"),
("        if (!r.ok) { er.textContent = r.codigo === 'REDE' ? 'Sem internet. O texto continua aqui", "        if (!r.ok && r.codigo === 'PRECISA_EMPRESA') { D.condo = r.condo || D.condo; raiz.querySelector('#ditCondo').innerHTML = ''; para.perguntar(r.mensagem); return; }\n        if (!r.ok) { er.textContent = r.codigo === 'REDE' ? 'Sem internet. O texto continua aqui"),
("if (e.target === ta) { ajustarAltura(ta); raiz", "if (e.target === ta) { ajustarAltura(ta); D.condo = ''; raiz"),
("'Tarefa aberta') + ' no ' + nomeCondo(r.tarefa.condo) + quando", "'Tarefa aberta') + ' no ' + nomeCondo(r.tarefa.condo) + dtComQuem(r.tarefa) + quando"),
("'Tarefa aberta') + ' no ' + nomeCondo(r.tarefa.condo) + (dtDireto()", "'Tarefa aberta') + ' no ' + nomeCondo(r.tarefa.condo) + dtComQuem(r.tarefa) + (dtDireto()"),
("(d.direto ? 'já está com a empresa' : 'confirmada')", "(d.direto ? (ehCasa(t.empresa) ? 'sem empresa' : 'já está com a empresa') : 'confirmada')"),
("data-vt=\"maisCondos\">Outros…</button>' : '') + '</div>' : '') +\n", "data-vt=\"maisCondos\">Outros…</button>' : '') + '</div>' : '') +\n    '<div id=\"vtPara\"></div>' +\n"),
("(dtDireto() ? ' · a empresa recebe ao enviar' : ' · a equipe faz o resto')", "(dtDireto() ? '' : ' · a equipe faz o resto')"),
("    var urg = function () { var p = dtPalavra(ta.value);", "    var para = dtVaiPara(raiz.querySelector('#vtPara'), { texto: function () { return ta.value; }, condo: function () { return escolha; } }); // v1.137\n    var urg = function () { para.pintar(); var p = dtPalavra(ta.value);"),
("      if (escolha) dados.condo = escolha;\n", "      if (escolha) dados.condo = escolha;\n      if (para.valor()) dados.empresa = para.valor();\n"),
("{ er.textContent = 'Escolha o condomínio.'; er.hidden = false; return; }\n        if (!r.ok)", "{ er.textContent = 'Escolha o condomínio.'; er.hidden = false; return; }\n        if (!r.ok && r.codigo === 'PRECISA_EMPRESA') { para.perguntar(r.mensagem); return; }\n        if (!r.ok)"),
("String(x === bc)); }); er.hidden = true; return; }", "String(x === bc)); }); er.hidden = true; para.pintar(); return; }"),
("/* v1.137: Nova abre três ícones;", """/* v1.137: Vai para */
.dit-para{align-self:flex-start;display:inline-flex;align-items:center;gap:.45em;min-height:max(2.75em,44px);padding:0 1em;border-radius:999px;border:1.5px solid var(--ouro);background:transparent;color:inherit;font:inherit;font-size:.9375em;cursor:pointer}
.dit-para svg{width:1.1em;height:1.1em;stroke:currentColor;flex:none}
.dit-paral{margin-top:.6em}
.dit-para span,.dit-para b{white-space:nowrap}
.dit-jan .dit-ouvir{flex:none}
.dit-paral .dit-op[aria-pressed="true"]{border-color:var(--ouro);background:var(--ouro);color:var(--azul)}
.vt-conf .dit-paral .dit-op{color:var(--azul);border-color:var(--linha);background:#fff}
.vt-conf .dit-paral .dit-op[aria-pressed="true"]{background:var(--azul);border-color:var(--azul);color:#fff}
/* v1.137: Nova abre três ícones;"""),
]
for a, b in T:
    if s.count(a) != 1: sys.exit('PARAR: %d ocorrência(s) de %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
s = s.replace('ou grave pelo botão Vídeo.', 'ou grave na hora em Mídia.')
s = ''.join(l for l in s.splitlines(True) if not l.startswith(('.dit-acoes', '.dit-novo', '.dit-link', '/* v1.94: Vídeo da galeria */')))  # estilos sem uso
(site / 'index.html').write_text(s, encoding='utf-8')
v = json.loads((site / 'versao.json').read_text()); v['versao'] = '1.137'
(site / 'versao.json').write_text(json.dumps(v) + '\n')
print('site 1.137 aplicado')
