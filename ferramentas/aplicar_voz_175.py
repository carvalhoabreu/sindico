#!/usr/bin/env python3
"""Aplica o site 1.75 (microfone em TODO campo de texto) sobre o index.html 1.74.
Uso: aplicar_voz_175.py <index_1.74.html> <saida.html>
Confere o hash da base e que cada trecho a trocar existe uma única vez; se algo não bater, para sem escrever."""
import sys, hashlib
BASE_HASH16 = '441b169d26812a79'
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
h = hashlib.sha256(open(src, 'rb').read()).hexdigest()[:16]
if h != BASE_HASH16: sys.exit('Base diferente da 1.74 (hash %s). Parar e reaplicar com cuidado.' % h)
def sub(old, new):
    global s
    if s.count(old) != 1: sys.exit('Trecho não encontrado exatamente uma vez: ' + old[:70])
    s = s.replace(old, new)

sub("var VERSAO_SITE = '1.74';", "var VERSAO_SITE = '1.75';")

# CSS: botão fixo em cada campo
sub(".mic.ouvindo svg{stroke:#fff}\n",
""".mic.ouvindo svg{stroke:#fff}
/* v1.75: microfone visível em todo campo de texto (camada própria, sem mexer no layout das telas) */
#vozCamada{position:fixed;left:0;top:0;width:0;height:0;z-index:130}
.voz-bt{position:fixed;pointer-events:auto;box-shadow:0 1px 6px rgba(15,38,70,.18)}
.voz-bt svg{pointer-events:none}
.voz-reserva{padding-right:3.6em !important}
""")

# todos os perfis veem o microfone (basta o navegador oferecer reconhecimento de voz)
sub("function temMicro() { var u = (S.dados && S.dados.usuario) || {}; return !!(u.microfone && (window.SpeechRecognition || window.webkitSpeechRecognition)); }",
    "function temMicro() { return !!(window.SpeechRecognition || window.webkitSpeechRecognition); } // v1.75: todos os perfis")
sub("var temMic = u.microfone && (window.SpeechRecognition || window.webkitSpeechRecognition);",
    "var temMic = !!(window.SpeechRecognition || window.webkitSpeechRecognition); // v1.75: todos os perfis")

# campos que já têm botão próprio ficam marcados
sub("op = op || {}; var maxMic = op.max || 120, rotMic = op.rot || 'Ditar o título';",
    "op = op || {}; var maxMic = op.max || 120, rotMic = op.rot || 'Ditar o título';\n  campo.setAttribute('data-mic', '1'); // v1.75: já tem botão próprio")

sub("/* ================= Sugerir melhoria ================= */",
r"""/* ================= v1.75: microfone em todo campo de texto =================
   Cada textarea e input de texto/busca ganha um microfone visível no canto inferior direito, inclusive os criados depois.
   Ficam de fora: número, data, hora, e-mail, senha, código (inputmode numérico/tel/e-mail/url), só leitura, campo
   estreito demais, data-semmic e os que já têm microfone próprio (data-mic). Os botões vivem numa camada à parte
   (#vozCamada) e acompanham o campo; se algo cobre o campo (janela, aviso), o botão some. O toque não abre o teclado. */
var VOZ = { camada: null, mapa: null, rec: null, campo: null, pend: null, agenda: 0 };
function vozElegivel(el) {
  if (!el || el.nodeType !== 1 || el.disabled || el.readOnly) return false;
  if (el.hasAttribute('data-mic') || el.hasAttribute('data-semmic') || (el.closest && el.closest('[data-semmic]'))) return false;
  if (el.tagName === 'TEXTAREA') return true;
  if (el.tagName !== 'INPUT') return false;
  var tp = (el.getAttribute('type') || 'text').toLowerCase();
  if (tp !== 'text' && tp !== 'search') return false;
  var im = (el.getAttribute('inputmode') || '').toLowerCase();
  if (im === 'numeric' || im === 'decimal' || im === 'tel' || im === 'email' || im === 'url') return false;
  var ac = (el.getAttribute('autocomplete') || '').toLowerCase();
  if (/one-time-code|password|email|username/.test(ac)) return false;
  return true;
}
function vozBotaoDe(c) {
  var b = VOZ.mapa.get(c);
  if (b) return b;
  b = document.createElement('button');
  b.type = 'button'; b.className = 'mic voz-bt'; b.tabIndex = -1;
  b.setAttribute('aria-label', 'Ditar neste campo'); b.innerHTML = IC.mic;
  var segura = function (e) { e.preventDefault(); }; // não tira o foco nem abre o teclado
  b.addEventListener('pointerdown', segura); b.addEventListener('mousedown', segura);
  b.addEventListener('click', function () { vozAlternar(c, b); });
  b._campo = c; VOZ.camada.appendChild(b); VOZ.mapa.set(c, b);
  return b;
}
function vozSincronizar() {
  VOZ.agenda = 0;
  if (!temMicro()) return;
  var vv = window.visualViewport;
  var vT = vv ? vv.offsetTop : 0, vA = vv ? vv.height : window.innerHeight, vE = vv ? vv.offsetLeft : 0, vL = vv ? vv.width : window.innerWidth;
  var campos = document.querySelectorAll('textarea, input'), vivos = [];
  for (var i = 0; i < campos.length; i++) {
    var c = campos[i];
    if (!vozElegivel(c) || !c.getClientRects().length) continue;
    var r = c.getBoundingClientRect();
    if (r.width < 140 || r.height < 28 || r.bottom < vT + 4 || r.top > vT + vA - 4 || r.right < vE || r.left > vE + vL) continue;
    var px = Math.min(Math.max(r.left + 10, vE + 1), vE + vL - 1), py = Math.min(Math.max(r.top + Math.min(r.height / 2, 20), vT + 1), vT + vA - 1);
    var topo = document.elementFromPoint(px, py);
    if (!topo || !(topo === c || c.contains(topo) || (topo.closest && topo.closest('label') && topo.closest('label').contains(c)))) continue;
    var b = vozBotaoDe(c), tam = Math.round(Math.min(44, Math.max(32, r.height - 4)));
    var y = c.tagName === 'TEXTAREA' ? r.bottom - tam - 6 : r.top + (r.height - tam) / 2;
    y = Math.max(vT + 2, Math.min(y, vT + vA - tam - 2, r.bottom - tam / 2));
    var x = Math.max(vE + 2, Math.min(r.right - tam - 6, vE + vL - tam - 2));
    b.style.width = b.style.height = tam + 'px'; b.style.top = Math.round(y) + 'px'; b.style.left = Math.round(x) + 'px';
    c.classList.add('voz-reserva'); vivos.push(c);
  }
  var todos = VOZ.camada.children;
  for (var k = todos.length - 1; k >= 0; k--) {
    var bt = todos[k], dono = bt._campo;
    if (dono && vivos.indexOf(dono) >= 0) continue;
    if (dono === VOZ.campo && VOZ.rec) { try { VOZ.rec.stop(); } catch (e) {} }
    if (dono) { dono.classList.remove('voz-reserva'); VOZ.mapa.delete(dono); }
    bt.remove();
  }
}
function vozAgendar() { if (!VOZ.agenda) VOZ.agenda = requestAnimationFrame(vozSincronizar); }
function vozAlternar(c, b) {
  var Rec = window.SpeechRecognition || window.webkitSpeechRecognition; if (!Rec) return;
  if (VOZ.rec) { VOZ.pend = (VOZ.campo === c) ? null : { c: c, b: b }; try { VOZ.rec.stop(); } catch (e) {} return; }
  var rec = new Rec();
  rec.lang = 'pt-BR'; rec.interimResults = true; rec.maxAlternatives = 1;
  var max = c.maxLength > 0 ? c.maxLength : 2000;
  var base = c.value ? c.value.replace(/\s+$/, '') + ' ' : '';
  VOZ.rec = rec; VOZ.campo = c; b.classList.add('ouvindo'); b.setAttribute('aria-label', 'Parar de ditar');
  rec.onresult = function (e) {
    var txt = '';
    for (var i = 0; i < e.results.length; i++) txt += e.results[i][0].transcript;
    c.value = (base + txt).slice(0, max);
    c.dispatchEvent(new Event('input', { bubbles: true }));
  };
  rec.onerror = function (e) {
    if (e && (e.error === 'not-allowed' || e.error === 'service-not-allowed')) avisar('Permita o microfone neste navegador para ditar.', true);
  };
  rec.onend = function () {
    VOZ.rec = null; VOZ.campo = null; b.classList.remove('ouvindo'); b.setAttribute('aria-label', 'Ditar neste campo');
    var p = VOZ.pend; VOZ.pend = null;
    if (p && p.c.isConnected) vozAlternar(p.c, p.b);
  };
  try { rec.start(); } catch (e) { VOZ.rec = null; VOZ.campo = null; b.classList.remove('ouvindo'); }
}
function vozIniciar() {
  VOZ.camada = document.createElement('div'); VOZ.camada.id = 'vozCamada'; VOZ.camada.setAttribute('role', 'presentation');
  VOZ.mapa = new WeakMap();
  document.body.appendChild(VOZ.camada);
  new MutationObserver(function (ms) {
    for (var i = 0; i < ms.length; i++) if (!VOZ.camada.contains(ms[i].target)) { vozAgendar(); return; } // ignora o que a própria camada muda
  }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden', 'disabled', 'readonly', 'type'] });
  window.addEventListener('scroll', vozAgendar, true);
  window.addEventListener('resize', vozAgendar);
  document.addEventListener('input', vozAgendar, true);
  document.addEventListener('focusin', vozAgendar);
  if (window.visualViewport) { window.visualViewport.addEventListener('resize', vozAgendar); window.visualViewport.addEventListener('scroll', vozAgendar); }
  setInterval(vozAgendar, 700);
  vozAgendar();
}
if (document.body) vozIniciar(); else document.addEventListener('DOMContentLoaded', vozIniciar);

/* ================= Sugerir melhoria ================= */""")
open(out, 'w', encoding='utf-8').write(s)
print('OK', hashlib.sha256(s.encode('utf-8')).hexdigest()[:16])
