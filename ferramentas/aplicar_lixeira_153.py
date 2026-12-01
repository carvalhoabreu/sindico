#!/usr/bin/env python3
"""Site 1.53 — lixeira dos anexos: o 1º toque mostra o botão "Excluir?" (antes: só um fundo rosa claro).
Uso: python3 aplicar_lixeira_153.py caminho/index.html   (confere o hash da base 1.52 antes de mexer)"""
import sys, hashlib
BASE_SHA = "2914b347e9902f3681f2e0728b21ca43390240334fdc14b945c0b099d7772c71"
p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(p, encoding='utf8').read()
h = hashlib.sha256(s.encode('utf8')).hexdigest()
if h != BASE_SHA:
    sys.exit('ABORTA: index.html não é o da versão 1.52 (hash %s). Refazer o rascunho sobre a versão no ar.' % h)
trocas = [
 ("var VERSAO_SITE = '1.52';", "var VERSAO_SITE = '1.53';"),
 (".anx-x.confirmar{background:var(--vinho-fundo)}",
  ".anx-x.confirmar{width:auto;min-width:44px;height:44px;padding:0 1em;border-radius:999px;background:var(--vinho);color:#fff;font:inherit;font-size:.8125em;font-weight:600;white-space:nowrap}\n.anx-x-txt{pointer-events:none}"),
 ("""    var antes = sp ? sp.textContent : '';
    if (sp) sp.textContent = 'Toque de novo para excluir'; else bt.setAttribute('aria-label', 'Toque de novo para excluir');
    bt.classList.add('confirmar');
    setTimeout(function () { if (document.body.contains(bt)) { bt.removeAttribute('data-confirmar'); bt.classList.remove('confirmar'); if (sp) sp.textContent = antes; } }, 3500);""",
  """    var antes = sp ? sp.textContent : bt.innerHTML, rotulo = bt.getAttribute('aria-label');
    if (sp) sp.textContent = 'Toque de novo para excluir';
    else { bt.innerHTML = '<span class="anx-x-txt">Excluir?</span>'; bt.setAttribute('aria-label', 'Toque de novo para excluir'); } /* v1.52: o aviso fica visível também no botão só com ícone */
    bt.classList.add('confirmar');
    setTimeout(function () { if (document.body.contains(bt)) { bt.removeAttribute('data-confirmar'); bt.classList.remove('confirmar'); if (sp) sp.textContent = antes; else { bt.innerHTML = antes; if (rotulo) bt.setAttribute('aria-label', rotulo); } } }, 5000);"""),
 ("/* v1.51 (SUG-0006): Relatório das listas */", "/* v1.53: lixeira dos anexos com confirmação visível */\n/* v1.51 (SUG-0006): Relatório das listas */"),
]
for a, b in trocas:
    if s.count(a) != 1:
        sys.exit('ABORTA: trecho não encontrado (ou repetido): ' + a[:60])
    s = s.replace(a, b)
open(p, 'w', encoding='utf8').write(s)
print('OK: site 1.53 aplicado. Novo hash:', hashlib.sha256(s.encode('utf8')).hexdigest())
