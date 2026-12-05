#!/usr/bin/env python3
"""Aplica o site 1.72 (botão "Copiar comando de comunicado" na tarefa concluída) sobre o index.html 1.71.
Uso: aplicar_comunicado_172.py <index_1.71.html> <saida.html>
Confere o hash da base e que cada trecho a trocar existe uma única vez; se algo não bater, para sem escrever."""
import sys, hashlib
BASE_HASH16 = '8e900724aae5ce1c'
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
h = hashlib.sha256(open(src, 'rb').read()).hexdigest()[:16]
if h != BASE_HASH16: sys.exit('Base diferente da 1.71 (hash %s). Parar e reaplicar com cuidado.' % h)
def sub(old, new):
    global s
    if s.count(old) != 1: sys.exit('Trecho não encontrado exatamente uma vez: ' + old[:70])
    s = s.replace(old, new)

sub("var VERSAO_SITE = '1.71';", "var VERSAO_SITE = '1.72';")

# ícone do megafone, no mesmo traço do compartilhar
sub("var IC = {\n", "var IC = {\n  megafone: '<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M18 8a3 3 0 0 1 0 6\"/><path d=\"M10 8v11a1 1 0 0 1-1 1h-1a1 1 0 0 1-1-1v-5\"/><path d=\"M12 8h0l4.524-3.77A.9.9 0 0 1 18 4.922v12.156a.9.9 0 0 1-1.476.692L12 14H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1h8\"/></svg>', // v1.72\n")

# botão no cabeçalho do detalhe, à esquerda do compartilhar
sub("""  var h = '<div class="det-topo">' + cabDetalheVoltar() +
    (podeCompartilhar(t.condo) ?""", """  var h = '<div class="det-topo">' + cabDetalheVoltar() +
    (podeComunicado(t) ? '<button class="bt-compart bt-comunic" data-acao="comunicDet" aria-label="Copiar comando de comunicado" title="Copiar comando de comunicado">' + IC.megafone + '<span>Comunicado</span></button>' : '') + // v1.72
    (podeCompartilhar(t.condo) ?""")

# regra de quem vê e texto do comando
sub("function podeCompartilhar(cod) {", """/* v1.72: copiar o comando de comunicado a partir da tarefa concluída de manutenção.
   Quem vê: perfis em regras.comunicado.perfis (Configurações, quando o motor enviar); até lá, Master e Síndico.
   Texto: regras.comunicado.texto com {id}; até lá, "Maestro, comunicado da tarefa {id}". */
var COMUNIC_PADRAO = { perfis: ['Master', 'Síndico'], texto: 'Maestro, comunicado da tarefa {id}' };
function cfgComunicado() {
  var r = (S.dados && S.dados.regras && S.dados.regras.comunicado) || {};
  return { perfis: Array.isArray(r.perfis) ? r.perfis : COMUNIC_PADRAO.perfis, texto: String(r.texto || '').indexOf('{id}') >= 0 ? String(r.texto) : COMUNIC_PADRAO.texto };
}
function podeComunicado(t) {
  if (!t || (t.status !== 'Concluída' && !t.concluidoEm)) return false;
  if (t.tituloUnidade || t.inspecao) return false; // comunicado não expõe unidade; inspeção tem relatório próprio
  if (['', 'Geral', 'Manutenção'].indexOf(t.categoria || '') < 0 && t.codigoCategoria !== 'CAT-001') return false;
  var u = (S.dados && S.dados.usuario) || {}, perfis = cfgComunicado().perfis;
  return (u.master && perfis.indexOf('Master') >= 0) || perfis.indexOf(u.perfil) >= 0;
}
function copiarComunicado(t) { copiarTexto(cfgComunicado().texto.split('{id}').join(t.id), 'Comando copiado. Cole no chat do Maestro.'); }
function podeCompartilhar(cod) {""")

sub("    case 'compartDet': if (S.det) compartilhar(S.det.id); break;",
    "    case 'compartDet': if (S.det) compartilhar(S.det.id); break;\n    case 'comunicDet': if (S.det) copiarComunicado(S.det); break; // v1.72")

# estilo: o primeiro botão leva o espaço automático; o compartilhar encosta nele
sub(".bt-compart:hover{border-color:var(--ouro)}", ".bt-compart:hover{border-color:var(--ouro)}\n.bt-comunic{width:2.75em;flex-shrink:0;padding:0;justify-content:center}.bt-comunic span{display:none}.bt-comunic+.bt-compart{margin-left:.5em} /* v1.72: só o ícone, para caber no celular */\n@media (max-width:380px){.bt-comunic+.bt-compart{width:2.75em;flex-shrink:0;padding:0;justify-content:center}.bt-comunic+.bt-compart span{display:none}} /* v1.72: em telas estreitas o compartilhar também vira ícone */")

open(out, 'w', encoding='utf-8').write(s)
print('OK', hashlib.sha256(s.encode('utf-8')).hexdigest()[:16])
