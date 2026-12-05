#!/usr/bin/env python3
"""Aplica o site 1.73 (botão Comunicado sempre pede a versão de impressão; ECO-0030) sobre o index.html 1.72.
Uso: aplicar_comunicado_173.py <index_1.72.html> <saida.html>
Confere o hash da base e que cada trecho a trocar existe uma única vez; se algo não bater, para sem escrever."""
import sys, hashlib
BASE_HASH16 = '4abe774a3133b4dc'
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
h = hashlib.sha256(open(src, 'rb').read()).hexdigest()[:16]
if h != BASE_HASH16: sys.exit('Base diferente da 1.72 (hash %s). Parar e reaplicar com cuidado.' % h)
def sub(old, new):
    global s
    if s.count(old) != 1: sys.exit('Trecho não encontrado exatamente uma vez: ' + old[:70])
    s = s.replace(old, new)

sub("var VERSAO_SITE = '1.72';", "var VERSAO_SITE = '1.73';")
sub("""   Texto: regras.comunicado.texto com {id}; até lá, "Maestro, comunicado da tarefa {id}". */
var COMUNIC_PADRAO = { perfis: ['Master', 'Síndico'], texto: 'Maestro, comunicado da tarefa {id}' };""",
"""   Texto: regras.comunicado.texto com {id}; até lá, "Maestro, comunicado da tarefa {id} · impressão".
   v1.73 (ECO-0030): o padrão pede sempre a versão de impressão direto (texto + PDF/PNG numa entrega só). */
var COMUNIC_PADRAO = { perfis: ['Master', 'Síndico'], texto: 'Maestro, comunicado da tarefa {id} · impressão' };""")
open(out, 'w', encoding='utf-8').write(s)
print('OK', hashlib.sha256(s.encode('utf-8')).hexdigest()[:16])
