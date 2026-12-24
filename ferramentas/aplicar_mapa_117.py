#!/usr/bin/env python3
"""Site 1.117 (SUG-0026): mapa do Como chegar sem saída acidental do app. Uso: aplicar_mapa_117.py <index_1.116.html> <saida.html>
Confere o hash da base (1.116) e que cada trecho existe uma única vez; se algo não bater, para sem escrever."""
import sys, hashlib
BASE_SHA256 = 'bf52464a358034c4b92b4b6bd6d32562d3ed85b1d7c0369d65c4d4e1727b9aa4'
src, out = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != BASE_SHA256: sys.exit('Base diferente da 1.116 (hash %s). Parar e reaplicar com cuidado.' % hashlib.sha256(raw).hexdigest())
s = raw.decode('utf-8')
def sub(old, new):
    global s
    if s.count(old) != 1: sys.exit('Trecho não encontrado exatamente uma vez: ' + old[:70])
    s = s.replace(old, new)
sub("var VERSAO_SITE = '1.116';", "var VERSAO_SITE = '1.117';")
# 1) o mapa deixa de ser um link inteiro; o iframe fica sem permissão de abrir janela/navegar o app (sandbox sem allow-popups/allow-top-navigation)
sub("""src="' + esc(r.mapa.embedUrl) + '" loading="lazy" referrerpolicy="no-referrer"></iframe>' +
          '<a class="cc-mapa-link" href="' + esc(alvo) + '" target="_blank" rel="noopener" aria-label="Abrir a rota no app"></a><span class="cc-atrib">'""",
    """src="' + esc(r.mapa.embedUrl) + '" loading="lazy" referrerpolicy="no-referrer" sandbox="allow-scripts allow-same-origin"></iframe>' +
          '<span class="cc-atrib">'""")
sub(".cc-mapa-link{position:absolute;inset:0}\n", "")
# 2) a variável alvo (destino do link removido) deixa de existir
sub("var pref = appRota(), alvo = pref === 'waze' ? r.wazeUrl : r.mapsUrl;", "var pref = appRota();")
open(out, 'w', encoding='utf-8', newline='').write(s)
print('ok', hashlib.sha256(s.encode()).hexdigest())
