#!/usr/bin/env python3
"""Site 1.54 — SUG-0016: Ressarcimentos › Acompanhamento sem rolagem lateral no celular.
No celular (até 767 px) a tabela vira lista de cartões: total no topo, os 3 mais recentes e "Ver todos (N)".
Computador e tablet (768+): tabela como antes. Só site; motor não muda.
Uso: python3 aplicar_acomp_154.py caminho/index.html   (confere o hash da base 1.53 antes de mexer)"""
import sys, hashlib
BASE_SHA = "7ad6613c750375d725e773fd3ab8a936ebe5d7634315776937b32d7bbbd41f8b"
p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(p, encoding='utf8').read()
h = hashlib.sha256(s.encode('utf8')).hexdigest()
if h != BASE_SHA:
    sys.exit('ABORTA: index.html não é o da versão 1.53 (hash %s). Refazer o rascunho sobre a versão no ar.' % h)

CSS = """/* v1.54 (SUG-0016): Acompanhamento em cartões no celular, sem rolagem lateral */
.rs-cards{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:.6em}
.rs-card{background:#fff;border-radius:1em;box-shadow:var(--sombra);padding:.9em 1em;display:flex;flex-direction:column;gap:.45em}
.rs-card .l1{display:flex;justify-content:space-between;align-items:center;gap:.6em}
.rs-card .l2{font-weight:600;color:var(--azul);line-height:1.3;overflow-wrap:anywhere}
.rs-card .l3{font-size:.875em;color:var(--suave2);line-height:1.4;overflow-wrap:anywhere}
.rs-card .l4{display:flex;justify-content:space-between;align-items:baseline;gap:.6em;font-size:.875em;color:var(--suave2)}
.rs-card .l4 b{font-size:1.0625rem;color:var(--azul);font-weight:700;white-space:nowrap}
.rs-card .bt{min-height:44px;width:100%;font-size:.875em}
.rs-card .rs-baixa{display:flex;flex-direction:column;gap:.5em}
.rs-card .rs-baixa input{min-height:44px}
.rs-cards-mais{align-self:stretch;min-height:44px;width:100%}
"""
trocas = [
 ("var VERSAO_SITE = '1.53';", "var VERSAO_SITE = '1.54';"),
 ("/* v1.53: lixeira dos anexos com confirmação visível */", CSS + "/* v1.53: lixeira dos anexos com confirmação visível */"),
 # tabela só quando não é celular; celular = cartões
 ("""  h += '<div class="rs-tab"><table><thead><tr><th>Documento</th>""",
  """  if (rsCelular()) return h + rsCartoesAcomp(lista, ver);
  h += '<div class="rs-tab"><table><thead><tr><th>Documento</th>"""),
 ("  else if (a === 'cancBaixa') { RS.baixa = null; rsDesenhar(); }",
  "  else if (a === 'cancBaixa') { RS.baixa = null; rsDesenhar(); }\n  else if (a === 'acompTodos') { var vv = b.getAttribute('data-rsver2'); RS.acompTodos = RS.acompTodos || {}; RS.acompTodos[vv] = !RS.acompTodos[vv]; rsDesenhar(); }"),
 ("function rsHtmlAcomp() {",
  """function rsCelular() { try { return window.matchMedia('(max-width:767px)').matches; } catch (e) { return false; } }
try { window.matchMedia('(max-width:767px)').addEventListener('change', function () { if (RS && RS.aba === 'acomp' && $('rs')) rsDesenhar(); }); } catch (e) {}
function rsPillAcomp(l) { return l.situacao === 'CONCLUÍDO' ? 'verde' : l.situacao === 'GERAR' ? 'ouro' : l.atrasado ? '' : 'azul'; }
function rsTxtAcomp(l) { return l.situacao === 'GERAR' ? 'Aguardando envio' : l.situacao === 'CONCLUÍDO' ? 'Concluído' : l.atrasado ? 'Há ' + l.dias + ' dias' : 'Enviado'; }
/* v1.54: cartões no celular; 3 mais recentes + "Ver todos (N)" (expande no lugar, sem rolagem interna) */
function rsCartoesAcomp(lista, ver) {
  var tudo = !!(RS.acompTodos && RS.acompTodos[ver]), vis = tudo ? lista : lista.slice(0, 3);
  var h = '<ul class="rs-cards">';
  vis.forEach(function (l) {
    var pode = ver === 'abertos' && l.situacao !== 'GERAR', bx = RS.baixa && RS.baixa.linha === l.linha;
    h += '<li class="rs-card"><div class="l1"><span class="numdoc cartao-meta">' + esc(l.numDoc || '—') + '</span><span class="rs-selo ' + rsPillAcomp(l) + '">' + esc(rsTxtAcomp(l)) + '</span></div>' +
      '<div class="l2">' + esc(rsNomeCondo(l.codigo)) + '</div>' +
      '<div class="l3">' + esc(l.tipo) + (l.descricao ? ' · ' + esc(l.descricao) : '') + '</div>' +
      '<div class="l4"><span>' + (ver === 'abertos' ? 'Enviado em ' : 'Recebido em ') + esc(rsData(ver === 'abertos' ? l.enviadoEm : l.recebidoEm) || '—') + '</span><b>' + esc(rsMoeda(l.valor)) + '</b></div>';
    if (pode && bx) h += '<span class="rs-baixa"><label class="sr" for="rsDataBaixa">Data do recebimento</label><input type="date" id="rsDataBaixa" max="' + rsHoje() + '" value="' + esc(RS.baixa.data) + '">' +
      '<button class="bt-link" data-rs="cancBaixa" style="min-height:44px">Cancelar</button><button class="bt" data-rs="baixa">Confirmar</button></span>';
    else if (pode) h += '<button class="bt claro" data-rs="abrirBaixa" data-rslinha="' + l.linha + '">Caiu na conta</button>';
    h += '</li>';
  });
  h += '</ul>';
  if (lista.length > 3) h += '<button class="bt claro rs-cards-mais" data-rs="acompTodos" data-rsver2="' + ver + '" aria-expanded="' + tudo + '">' + (tudo ? 'Mostrar só os 3 mais recentes' : 'Ver todos (' + lista.length + ')') + '</button>';
  return h;
}
function rsHtmlAcomp() {"""),
]
for a, b in trocas:
    if s.count(a) != 1:
        sys.exit('ABORTA: trecho não encontrado (ou repetido): ' + a[:70])
    s = s.replace(a, b)
open(p, 'w', encoding='utf8').write(s)
print('OK: site 1.54 (parte 1) aplicado. Novo hash:', hashlib.sha256(s.encode('utf8')).hexdigest())
