#!/usr/bin/env python3
"""Site 1.43 - Bom dia, etapa 3: Cobrar / Esperar mais / Ja fiz / Encerrar nos acompanhamentos "Com voce".
Pareia com o Motor 0.41.0 (bomdia.decidirAcomp). Base: site 1.42 (hash e227beea7e539977).
Uso: aplicar_bomdia_143.py <index.html 1.42> <index.html 1.43>"""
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

troca(".bd-feito{", """.bd-ad{display:flex;flex-direction:column;gap:var(--esp-2);margin-top:var(--esp-2)}
.bd-ad p{margin:0;font-size:.8125em;line-height:1.4;color:var(--azul)}
.bd-ad .bd-feito{font-size:.8125em;padding:.55em .7em}
.bd-ad small.bd-pend{color:#2E6B3F;font-weight:600}
.bd-feito{""")

troca("var BDS = { aba: 'voce', todos: false, dec: null, feitos: {} };", "var BDS = { aba: 'voce', todos: false, dec: null, feitos: {}, ad: null }; // ad = { id, modo: 'm'|'e'|'x', erro }")

# item: bloco de decisão (só em "Com você")
troca("""    '<small class="' + pz.c + '">' + esc(l1) + '</small>' + (x.proximo ? '<small>' + esc(x.proximo) + '</small>' : '') + '</div>' +
    (gm ?""", """    '<small class="' + pz.c + '">' + esc(l1) + '</small>' + (x.proximo ? '<small>' + esc(x.proximo) + '</small>' : '') +
    (aguardando ? '' : bdHtmlDecAc(x)) + '</div>' +
    (gm ?""")

troca("function bdHtmlItem(x, aguardando) {", r"""var BD_AC_MSG = { 'Cobrar': 'Cobrança registrada.', 'Esperar mais': 'Espera registrada.', 'Já fiz': 'Registrado: você já fez.', 'Encerrar': 'Encerramento registrado.' };
function bdHtmlDecAc(x) {
  var id = esc(x.id), ad = BDS.ad && BDS.ad.id === x.id ? BDS.ad : null, feito = BDS.feitos[x.id];
  if (feito) return '<div class="bd-ad"><p class="bd-feito" role="status">✓ ' + esc(feito) + ' O Maestro executa depois.</p></div>';
  if (x.decidido) return '<div class="bd-ad"><small class="bd-pend">✓ ' + esc(x.decidido) + ' · aguardando o Maestro</small></div>';
  var erro = ad && ad.erro ? '<p class="bd-alerta">' + esc(ad.erro) + '</p>' : '';
  var cancel = '<button class="bd-bt suave" data-bdacancelar>Cancelar</button>';
  var bt = function (rot, dec, pri) { return '<button class="bd-bt' + (pri ? ' pri' : '') + '" data-bdac="' + esc(dec) + '" data-id="' + id + '">' + esc(rot) + '</button>'; };
  if (ad && ad.modo === 'e') {
    return '<div class="bd-ad"><p>Esperar por quanto tempo? O Maestro ajusta o prazo.</p>' + erro + '<div class="bd-acoes">' +
      ['1|1 dia', '3|3 dias', '7|1 semana'].map(function (o) { var p = o.split('|'); return '<button class="bd-bt" data-bdadias="' + p[0] + '" data-id="' + id + '">' + p[1] + '</button>'; }).join('') + cancel + '</div></div>';
  }
  if (ad && ad.modo === 'x') {
    return '<div class="bd-ad"><p>Encerrar este acompanhamento? Fica registrado e o Maestro encerra depois.</p>' + erro +
      '<div class="bd-acoes"><button class="bd-bt pri" data-bdaok data-id="' + id + '">Confirmar encerramento</button>' + cancel + '</div></div>';
  }
  if (ad && ad.modo === 'm') {
    return '<div class="bd-ad">' + erro + '<div class="bd-acoes">' + bt('Cobrar', 'Cobrar', true) + bt('Esperar mais', 'Esperar mais') + bt('Já fiz', 'Já fiz') + bt('Encerrar', 'Encerrar') + cancel + '</div></div>';
  }
  return '<div class="bd-ad"><div class="bd-acoes"><button class="bd-bt pri" data-bdad="' + id + '">Decidir</button></div></div>';
}
function bdDecidirAc(id, decisao, dias) {
  return gravar('bomdia.decidirAcomp', { id: id, decisao: decisao, dias: dias || 0 }).then(function (r) {
    if (r && r.ok) { BDS.feitos[id] = BD_AC_MSG[decisao] || 'Registrado.'; BDS.ad = null; bdDesenhar(); setTimeout(function () { bdCarregar(true); }, 1200); return; }
    if (r && r.ignorado) return;
    var msg = (r && r.mensagem) || 'Não consegui registrar agora. Tente de novo.';
    if (r && (r.codigo === 'CONFLITO' || r.codigo === 'NAO_ENCONTRADO')) { BDS.ad = null; bdCarregar(true); return; } // já mudou por outro caminho: a lista se atualiza
    if (BDS.ad && BDS.ad.id === id) BDS.ad.erro = msg;
    bdDesenhar();
  }, function () { if (BDS.ad && BDS.ad.id === id) BDS.ad.erro = 'Sem conexão agora. Tente de novo.'; bdDesenhar(); });
}
function bdHtmlItem(x, aguardando) {""")

troca("  if (b.hasAttribute('data-bdaprovar'))", """  if (b.hasAttribute('data-bdad')) { BDS.ad = { id: b.getAttribute('data-bdad'), modo: 'm' }; bdDesenhar(); return; }
  if (b.hasAttribute('data-bdacancelar')) { BDS.ad = null; bdDesenhar(); return; }
  if (b.hasAttribute('data-bdac')) {
    var dc = b.getAttribute('data-bdac'), ida = b.getAttribute('data-id');
    if (dc === 'Esperar mais') BDS.ad = { id: ida, modo: 'e' };
    else if (dc === 'Encerrar') BDS.ad = { id: ida, modo: 'x' };
    else { bdDecidirAc(ida, dc); return; }
    bdDesenhar(); return;
  }
  if (b.hasAttribute('data-bdadias')) { bdDecidirAc(b.getAttribute('data-id'), 'Esperar mais', Number(b.getAttribute('data-bdadias'))); return; }
  if (b.hasAttribute('data-bdaok')) { bdDecidirAc(b.getAttribute('data-id'), 'Encerrar'); return; }
  if (b.hasAttribute('data-bdaprovar'))""")

troca("Aprovar e Questionar só registram a sua decisão. O pagamento em si é feito depois, pelo Maestro.", "As decisões só ficam registradas. Quem executa (pagar, cobrar, encerrar) é o Maestro.")
troca("BDS.dec = null; BDS.feitos = {};", "BDS.dec = null; BDS.ad = null; BDS.feitos = {};")
open(out, 'w', encoding='utf-8').write(t)
print('OK: site 1.43 gerado em', out, 'hash', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16])
