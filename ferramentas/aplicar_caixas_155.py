#!/usr/bin/env python3
"""Site 1.55 — SUG-0023: caixas de texto com altura automática (mínimo do campo, máximo 60% da tela, depois rola)
e redimensionar vertical; dica "Prefere falar? Use o microfone do teclado" na Sugestão (celular).
BASE: site 1.54 (rascunho SUG-0016). Só site; motor não muda.
Uso: python3 aplicar_caixas_155.py caminho/index.html   (confere o hash da base 1.54)"""
import sys, hashlib
BASE_SHA = "b4b2be7fa101554c1c2672db5a28d208d74d8b3f4280ba50484052ed260ce7b7"
p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(p, encoding='utf8').read()
h = hashlib.sha256(s.encode('utf8')).hexdigest()
if h != BASE_SHA:
    sys.exit('ABORTA: index.html não é o da versão 1.54 (hash %s). Refazer o rascunho sobre a versão no ar.' % h)
trocas = [
 ("var VERSAO_SITE = '1.54';", "var VERSAO_SITE = '1.55';"),
 ("/* v1.54 (SUG-0016): Acompanhamento em cartões",
  "/* v1.55 (SUG-0023): caixas de texto crescem com o conteúdo; redimensionar vertical */\ntextarea.campo,.cd-sug textarea{resize:vertical;max-height:60vh;overflow-y:auto}\n.dica-voz{font-size:.8125em;color:var(--suave2);margin:.1em 0 0;line-height:1.4}\n/* v1.54 (SUG-0016): Acompanhamento em cartões"),
 ("function ajustarAltura(el) {",
  """/* v1.55: altura automática das caixas de texto (exceto o follow-up, que tem teto próprio em ajustarAltura) */
function autoCresce(el) {
  if (!el || el.id === 'txtObs') return;
  var min = parseFloat(getComputedStyle(el).minHeight) || 0;
  el.style.height = 'auto';
  el.style.height = Math.min(Math.max(el.scrollHeight + 2, min), Math.round(window.innerHeight * 0.6)) + 'px';
}
document.addEventListener('input', function (e) { var t = e.target; if (t && t.tagName === 'TEXTAREA' && (t.classList.contains('campo') || t.closest('.cd-sug'))) autoCresce(t); });
document.addEventListener('focusin', function (e) { var t = e.target; if (t && t.tagName === 'TEXTAREA' && t.value && (t.classList.contains('campo') || t.closest('.cd-sug'))) autoCresce(t); });
function ajustarAltura(el) {"""),
 ("""      '<textarea class="campo" id="sugTexto" rows="3" maxlength="1000" placeholder="O botão de concluir poderia ficar maior"></textarea>' +""",
  """      '<textarea class="campo" id="sugTexto" rows="3" maxlength="1000" placeholder="O botão de concluir poderia ficar maior"></textarea>' +
      (faixa() === 'celular' ? '<p class="dica-voz">Prefere falar? Use o microfone do teclado.</p>' : '') +"""),
]
for a, b in trocas:
    if s.count(a) != 1:
        sys.exit('ABORTA: trecho não encontrado (ou repetido): ' + a[:70])
    s = s.replace(a, b)
open(p, 'w', encoding='utf8').write(s)
print('OK: site 1.55 aplicado. Novo hash:', hashlib.sha256(s.encode('utf8')).hexdigest())
