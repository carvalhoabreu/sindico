#!/usr/bin/env python3
"""Site 1.43 - aviso "Nova versão disponível · Atualizar" (app instalado na tela inicial fica com código antigo).
So site; o motor (0.40.0) nao muda. Base: site 1.42 (hash e227beea7e539977).
Uso: aplicar_atualizacao_143.py <index.html 1.42> <index.html 1.43>"""
import sys, hashlib
BASE = 'e227beea7e539977'
src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
if not h.startswith(BASE):
    sys.exit('PARADO: o index nao e a 1.42 (hash %s). Refazer sobre o site novo.' % h[:16])
def troca(a, b):
    global t
    if t.count(a) != 1: sys.exit('PARADO: trecho nao encontrado uma vez so: ' + a[:70])
    t = t.replace(a, b)

troca("var VERSAO_SITE = '1.42';", "var VERSAO_SITE = '1.43';")

CSS = r""".nv{position:fixed;left:.75em;right:.75em;bottom:calc(6.25em + var(--baixo-seg,0px));margin:0 auto;max-width:30em;z-index:70;background:var(--azul);color:#fff;border-radius:.875em;border-bottom:3px solid var(--ouro);padding:.55em .55em .55em 1em;display:flex;align-items:center;gap:.6em;box-shadow:0 6px 20px rgba(15,38,70,.28)}
.nv[hidden]{display:none}
.nv span{flex:1;min-width:0;font-size:.875em;line-height:1.35}
.nv button{min-height:44px;padding:0 1em;border-radius:.6em;font:inherit;font-size:.8125em;font-weight:600;cursor:pointer;white-space:nowrap}
.nv .nv-ok{background:none;color:#fff;border:1px solid var(--ouro)}
.nv .nv-dep{background:none;color:#C9D1DF;border:0;font-weight:500}
@media (min-width:768px){.nv{left:auto;right:1.5em;bottom:1.5em;margin:0;width:26em}}"""
troca(".bd-tile{position:relative}", ".bd-tile{position:relative}\n" + CSS)

JS = r"""
/* ================= v1.43: aviso de nova versão =================
   O app instalado na tela inicial fica vivo em segundo plano e segue com o código antigo depois de uma publicação.
   Ao voltar para o app (e a cada 10 min) lê o index.html publicado; se a versão for maior, mostra a faixa
   "Nova versão disponível · Atualizar". Nunca recarrega sozinho: quem decide é a pessoa. Com gravação em curso
   o botão espera terminar; com texto digitado e não salvo pede um segundo toque. */
var NV = { ultimo: 0, vista: '', depois: '', buscando: false, espera: null };
function nvMaior(a, b) { // b é maior que a? ("1.43" > "1.42"; "1.10" > "1.9")
  var x = String(a).split('.'), y = String(b).split('.');
  for (var i = 0; i < Math.max(x.length, y.length); i++) {
    var p = parseInt(x[i] || '0', 10), q = parseInt(y[i] || '0', 10);
    if (q !== p) return q > p;
  }
  return false;
}
function nvTemTextoNaoSalvo() {
  try {
    var campos = document.querySelectorAll('textarea, input[type="text"], input[type="search"]');
    for (var i = 0; i < campos.length; i++) if (!campos[i].closest('.nv') && String(campos[i].value || '').trim()) return true;
    var r = S.rascunhoObs || {}; for (var k in r) if (String(r[k] || '').trim()) return true;
  } catch (e) {}
  return false;
}
function nvGravando() { try { return Object.keys(GV.emCurso || {}).length > 0; } catch (e) { return false; } }
function nvMostrar(v) {
  if (NV.depois === v) return;
  var el = document.getElementById('nv');
  if (!el) {
    el = document.createElement('div'); el.id = 'nv'; el.className = 'nv'; el.setAttribute('role', 'status');
    el.innerHTML = '<span id="nvTx"></span><button type="button" class="nv-ok" id="nvOk">Atualizar</button><button type="button" class="nv-dep" id="nvDep">Depois</button>';
    document.body.appendChild(el);
    document.getElementById('nvOk').addEventListener('click', nvAtualizar);
    document.getElementById('nvDep').addEventListener('click', function () { NV.depois = NV.vista; el.hidden = true; });
  }
  NV.vista = v; el.hidden = false; el.setAttribute('data-aviso', '0');
  document.getElementById('nvTx').textContent = 'Nova versão disponível (v' + v + ').';
  document.getElementById('nvOk').textContent = 'Atualizar'; document.getElementById('nvOk').disabled = false;
}
function nvAtualizar() {
  var el = document.getElementById('nv'), bt = document.getElementById('nvOk'), tx = document.getElementById('nvTx');
  if (!el || !bt) return;
  if (nvGravando()) { // espera terminar de salvar (até ~20 s), sem recarregar no meio
    bt.disabled = true; bt.textContent = 'Salvando…'; tx.textContent = 'Terminando de salvar antes de atualizar.';
    var n = 0; clearInterval(NV.espera);
    NV.espera = setInterval(function () { n++; if (!nvGravando() || n > 20) { clearInterval(NV.espera); bt.disabled = false; nvAtualizar(); } }, 1000);
    return;
  }
  if (nvTemTextoNaoSalvo() && el.getAttribute('data-aviso') !== '1') {
    el.setAttribute('data-aviso', '1'); tx.textContent = 'Há texto ainda não salvo. Ele se perde se atualizar agora.';
    bt.textContent = 'Atualizar mesmo assim'; return;
  }
  bt.disabled = true; bt.textContent = 'Atualizando…';
  location.reload();
}
function nvVerificar(forcar) {
  if (NV.buscando || document.visibilityState !== 'visible') return;
  if (!forcar && Date.now() - NV.ultimo < 120000) return; // no máximo 1 leitura a cada 2 min
  NV.ultimo = Date.now(); NV.buscando = true;
  var url = location.pathname.replace(/[^\/]*$/, '') + 'index.html?_=' + Date.now();
  fetch(url, { cache: 'no-store' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (txt) {
    NV.buscando = false;
    var m = /var VERSAO_SITE = '([0-9.]+)'/.exec(txt || '');
    if (m && nvMaior(VERSAO_SITE, m[1])) nvMostrar(m[1]);
  }).catch(function () { NV.buscando = false; });
}
document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') setTimeout(function () { nvVerificar(false); }, 1500); });
window.addEventListener('pageshow', function () { setTimeout(function () { nvVerificar(false); }, 1500); });
setInterval(function () { nvVerificar(false); }, 600000);
setTimeout(function () { nvVerificar(false); }, 8000);
"""
troca("\niniciar();\n})();", JS + "\niniciar();\n})();")
open(out, 'w', encoding='utf-8').write(t)
print('OK 1.43 gravado em', out, hashlib.sha256(t.encode('utf-8')).hexdigest()[:16])
