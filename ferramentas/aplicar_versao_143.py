#!/usr/bin/env python3
"""Site 1.143 (endereço próprio · faixa de aviso): faixa dourada fixa acima do topo, com título, texto e datas lidos do arquivo
aviso.json (não do versao.json, que cada versão regrava). "Entendi" esconde até o dia seguinte. Sem aviso.json, fora das datas ou
com o arquivo inválido, nada aparece. Para desligar: "ligado": false no aviso.json (não precisa de versão nova).
Aplica sobre o site 1.142 (index f96ea7039e7e). Só site; motor 1.15.0 sem mudança."""
import hashlib, pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
s = P.read_text(encoding='utf-8')
BASE = 'f96ea7039e7e'
if hashlib.sha256(s.encode('utf-8')).hexdigest()[:12] != BASE:
    sys.exit('index.html não é o 1.142 esperado (' + BASE + '): pare e faça o rebase.')
def troca(velho, novo, n=1):
    global s
    if s.count(velho) != n: sys.exit('trecho esperado %dx, achado %dx: %s' % (n, s.count(velho), velho[:90]))
    s = s.replace(velho, novo)
troca("var VERSAO_SITE = '1.142';", "var VERSAO_SITE = '1.143';")
troca(".nv[hidden]{display:none}", """.nv[hidden]{display:none}
/* v1.143: faixa de aviso geral (aviso.json), acima do topo */
.av-f{background:#C9A46A;color:#0F2646;display:flex;align-items:center;gap:.75em;padding:calc(.6em + var(--topo-seg)) 1.75em .6em;position:sticky;top:0;z-index:21}
.av-f[hidden]{display:none}
.av-f svg{flex:none}
.av-f p{flex:1;min-width:0;margin:0;font-size:.9375em;line-height:1.4;overflow-wrap:anywhere}
.av-f button{flex:none;min-height:44px;padding:0 1.1em;border:1px solid #0F2646;border-radius:.6em;background:none;color:#0F2646;font:inherit;font-size:.875em;font-weight:600;cursor:pointer}
.av-f button:focus-visible{outline:2px solid #0F2646;outline-offset:2px}
html[data-av] .topo{--topo-seg:0px;top:var(--av-h,0px)}
@media (max-width:767px){.av-f{flex-wrap:wrap;gap:.5em;padding-left:1em;padding-right:1em}.av-f svg{display:none}.av-f p{flex:1 1 100%}.av-f button{width:100%}}""")
troca("""<div id="app" hidden>
  <header class="topo">""", """<div id="app" hidden>
  <div class="av-f" id="avFaixa" role="region" aria-label="Aviso" hidden>
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0F2646" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>
    <p><b id="avTit"></b> <span id="avTx"></span></p>
    <button type="button" id="avOk">Entendi</button>
  </div>
  <header class="topo">""")
troca("  st.setProperty('--topo-h', t.offsetHeight + 'px');",
"""  var av = $('avFaixa'), avH = av && !av.hidden ? av.offsetHeight : 0; // v1.143
  st.setProperty('--av-h', avH + 'px');
  st.setProperty('--topo-h', (t.offsetHeight + avH) + 'px');""")
troca("setTimeout(function () { nvVerificar(false); }, 8000);\n", """setTimeout(function () { nvVerificar(false); }, 8000);

/* ================= v1.143: faixa de aviso geral =================
   Lê aviso.json: { id, ligado, de, ate, titulo, texto }. "Entendi" vale até o dia seguinte, por aviso. */
var AV = { a: null, ultimo: 0, buscando: false, visto: '' };
function avDia() { var d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
function avDesenhar() {
  var el = $('avFaixa'); if (!el) return;
  var a = AV.a, ag = Date.now(), visto = AV.visto;
  try { visto = visto || localStorage.getItem('avisoVisto') || ''; } catch (e) {}
  var mostrar = !!(a && a.ligado === true && a.id && a.titulo && ag >= Date.parse(a.de) && ag < Date.parse(a.ate) && visto !== a.id + '|' + avDia());
  if (mostrar) { $('avTit').textContent = String(a.titulo); $('avTx').textContent = String(a.texto || ''); }
  if (el.hidden === !mostrar) return;
  el.hidden = !mostrar;
  document.documentElement.toggleAttribute('data-av', mostrar);
  medirCasca();
}
function avVerificar() {
  avDesenhar();
  if (AV.buscando || document.visibilityState !== 'visible' || (AV.ultimo && Date.now() - AV.ultimo < 120000)) return;
  AV.ultimo = Date.now(); AV.buscando = true;
  fetch(location.pathname.replace(/[^\\/]*$/, '') + 'aviso.json?_=' + Date.now(), { cache: 'no-store' })
    .then(function (r) { if (r.status === 404) return {}; return r.ok ? r.json() : null; })
    .then(function (j) { AV.buscando = false; if (j) { AV.a = j; avDesenhar(); } })
    .catch(function () { AV.buscando = false; });
}
$('avOk').addEventListener('click', function () {
  AV.visto = (AV.a ? AV.a.id : '') + '|' + avDia();
  try { localStorage.setItem('avisoVisto', AV.visto); } catch (e) {}
  avDesenhar();
});
window.addEventListener('resize', function () { if (!$('avFaixa').hidden) medirCasca(); });
document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') setTimeout(avVerificar, 1500); });
setInterval(avVerificar, 60000);
setTimeout(avVerificar, 1500);
""")
P.write_text(s, encoding='utf-8')
(P.parent / 'versao.json').write_text('{"versao": "1.143", "obrigatoria": "1.136"}\n', encoding='utf-8')
(P.parent / 'aviso.json').write_text('''{
  "id": "endereco-novo-2027-01",
  "ligado": true,
  "de": "2027-01-01T00:00:00-03:00",
  "ate": "2027-01-04T23:00:00-03:00",
  "titulo": "O app muda de endereço na noite de 04/01.",
  "texto": "O novo será app.carvalhoabreu.com.br. Você vai precisar entrar de novo uma vez."
}
''', encoding='utf-8')
print('ok · index.html sha256', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
