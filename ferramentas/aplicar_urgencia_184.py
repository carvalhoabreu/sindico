#!/usr/bin/env python3
# Site 1.84: Prioridade x Urgência. Uso: python3 aplicar_urgencia_184.py <index.html 1.83> <saida>
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
H183 = None  # preencher com o sha256 do 1.83 no commit 28128f5, se quiser travar
def um(a, b, n=1):
    global t
    assert t.count(a) == n, (a[:70], t.count(a))
    t = t.replace(a, b)

um("var VERSAO_SITE = '1.83';", "var VERSAO_SITE = '1.84';")

um(".grupo-urg svg{flex:none}\n", """.grupo-urg svg{flex:none}
/* v1.84: Urgência (bordô profundo) acima da Prioridade (ouro). Urgência = emergência; prioridade = o que se faz antes da fila */
:root{--urgencia:#5E1A2C;--urgencia-fundo:#FBF0F2;--urgencia-linha:#E7C9D0}
.secao.urgencia h2{color:var(--urgencia)}
.secao.urgencia .cartao,.cartao.k-urgencia{border-color:var(--urgencia-linha);border-left:4px solid var(--urgencia);background:var(--urgencia-fundo);box-shadow:none}
.secao.urgencia .cartao-titulo,.cartao.k-urgencia .cartao-titulo{font-weight:600;color:var(--azul)}
.secao.urgencia .concluir,.cartao.k-urgencia .concluir{border:2.5px solid var(--urgencia)}
.secao.urgencia .concluir svg,.cartao.k-urgencia .concluir svg{stroke:var(--urgencia)}
.selo-urgencia{display:inline-flex;align-items:center;align-self:flex-start;font-size:.75em;font-weight:700;color:#fff;background:var(--urgencia);border-radius:999px;padding:.25em .75em;margin-top:.35em}
.pilula.urgencia{font-weight:700;color:#fff;background:var(--urgencia)}
.grupo-urg.u{color:#fff;background:var(--urgencia)}
.bt.urgencia{background:#fff;color:var(--urgencia);border:1.5px solid var(--urgencia)}
.caixa-creme .bt.ouro,.caixa-creme .bt.urgencia{min-height:44px}
.bt.urgencia.ativa{background:var(--urgencia);color:#fff}
""")

# cartão
um("""  var pos = ord && t.urgente ? ord.k + 1 : t.posicao;
""", """  if (t.urgencia && !ord) k = ' k-urgencia'; // v1.84
  var pos = ord && t.urgente ? ord.k + 1 : t.posicao;
""")
um("""(t.urgente ? '<div class="posicao" aria-label="Urgente ' + pos + '">' + pos + '</div>' : '')""",
   """(t.urgente && !(t.urgencia && !ord) ? '<div class="posicao" aria-label="Prioridade ' + pos + '">' + pos + '</div>' : '')""")
um("      htmlSeloTriagem(t) + // v1.83\n", "      htmlSeloTriagem(t) + // v1.83\n      (t.urgencia && !ord ? seloUrgencia(t) : '') + // v1.84\n")
um("function cartao(t, agrupado, ord) {", """/* v1.84: há quanto tempo a urgência foi marcada (minutos, horas ou dias) */
function haQuantoHora(iso) {
  var d = iso ? new Date(iso) : null; if (!d || isNaN(d)) return '';
  var min = Math.max(0, Math.round((Date.now() - d.getTime()) / 60000));
  if (min < 1) return 'agora';
  if (min < 60) return 'há ' + min + ' min';
  var h = Math.floor(min / 60), m = min % 60;
  if (h < 24) return 'há ' + h + ' h' + (m && h < 6 ? ' ' + (m < 10 ? '0' : '') + m : '');
  var dias = Math.floor(h / 24); return 'há ' + dias + (dias === 1 ? ' dia' : ' dias');
}
function seloUrgencia(t) {
  return '<span class="selo-urgencia">Urgência' + (t.urgenciaEm ? ' · ' + haQuantoHora(t.urgenciaEm) : '') + (t.urgenciaAvisos ? ' · sem resposta' : '') + '</span>';
}

function cartao(t, agrupado, ord) {""")

# lista principal
um("""  var urg = vis.filter(function (t) { return t.urgente; });
  var voce = vis.filter(function (t) { return !t.urgente && t.paraVoce; });
  var eq = vis.filter(function (t) { return !t.urgente && !t.paraVoce; });
  var html = htmlFiltroEmp() + htmlAgrupar() + topo;
  if (urg.length) html += '<section class="secao urg"><h2>Urgentes</h2>' + urg.map(function (t) { return cartao(t); }).join('') + '</section>';""",
"""  var emerg = vis.filter(function (t) { return t.urgencia; }); // v1.84
  var urg = vis.filter(function (t) { return t.urgente && !t.urgencia; });
  var voce = vis.filter(function (t) { return !t.urgente && !t.urgencia && t.paraVoce; });
  var eq = vis.filter(function (t) { return !t.urgente && !t.urgencia && !t.paraVoce; });
  var html = htmlFiltroEmp() + htmlAgrupar() + topo;
  if (emerg.length) html += '<section class="secao urgencia"><h2>Urgências</h2>' + emerg.map(function (t) { return cartao(t); }).join('') + '</section>';
  if (urg.length) html += '<section class="secao urg"><h2>Prioridades</h2>' + urg.map(function (t) { return cartao(t); }).join('') + '</section>';""")

# listas agrupadas
um("g.urg = g.tarefas.filter(function (t) { return t.urgente; }).length;", "g.urg = g.tarefas.filter(function (t) { return t.urgencia; }).length;")
um("var grupos = gruposPorAssunto(vis), fech = gruposFechados();\n  var nUrg = vis.filter(function (t) { return t.urgente; }).length;",
   "var grupos = gruposPorAssunto(vis), fech = gruposFechados();\n  var nUrg = vis.filter(function (t) { return t.urgencia; }).length;")
um("  var fech = gruposFechados();\n  var nUrg = vis.filter(function (t) { return t.urgente; }).length;",
   "  var fech = gruposFechados();\n  var nUrg = vis.filter(function (t) { return t.urgencia; }).length;")
um("return { cod: cod, tarefas: ts, urg: ts.filter(function (t) { return t.urgente; }).length };", "return { cod: cod, tarefas: ts, urg: ts.filter(function (t) { return t.urgencia; }).length };")
um("(nUrg === 1 ? ' urgente' : ' urgentes')", "(nUrg === 1 ? ' urgência' : ' urgências')", 2)
um("(g.urg === 1 ? ' urgente' : ' urgentes')", "(g.urg === 1 ? ' urgência' : ' urgências')", 3)
um("""var ts = g.tarefas.slice().sort(function (a, b) { return (a.urgente ? 0 : a.paraVoce ? 1 : 2) - (b.urgente ? 0 : b.paraVoce ? 1 : 2); });""",
   """var ts = g.tarefas.slice().sort(function (a, b) { return (a.urgencia ? -1 : a.urgente ? 0 : a.paraVoce ? 1 : 2) - (b.urgencia ? -1 : b.urgente ? 0 : b.paraVoce ? 1 : 2); });""")
um("var pa = a.urgente ? 0 : a.paraVoce ? 1 : 2, pb = b.urgente ? 0 : b.paraVoce ? 1 : 2;",
   "var pa = a.urgencia ? -1 : a.urgente ? 0 : a.paraVoce ? 1 : 2, pb = b.urgencia ? -1 : b.urgente ? 0 : b.paraVoce ? 1 : 2;")
um("""    if (a.urgente !== b.urgente) return a.urgente ? -1 : 1;
    if (a.urgente) return (a.posicao - b.posicao) || ordCmpTxt(a.condo + a.empresa, b.condo + b.empresa);
    if (a.paraVoce !== b.paraVoce)""", """    if (!!a.urgencia !== !!b.urgencia) return a.urgencia ? -1 : 1; // v1.84
    if (a.urgencia) return ordCmpTxt(a.urgenciaEm || '', b.urgenciaEm || '') || ordCmpTxt(a.criadoEm, b.criadoEm);
    if (a.urgente !== b.urgente) return a.urgente ? -1 : 1;
    if (a.urgente) return (a.posicao - b.posicao) || ordCmpTxt(a.condo + a.empresa, b.condo + b.empresa);
    if (a.paraVoce !== b.paraVoce)""")
# "Alterar ordem": textos de prioridade
um("(o.urg.length ? 'As urgentes ficam sempre no bloco de cima. ' : '')", "(o.urg.length ? 'As prioridades ficam sempre no bloco de cima. ' : '')")
um("bloco('urg', 'Urgentes · ficam sempre no topo', ' urg')", "bloco('urg', 'Prioridades · ficam sempre no topo', ' urg')")

# detalhe
um("""    (t.urgente ? '<span class="pilula urg">Urgente ' + t.posicao + '</span>' : '') +""",
   """    (t.urgencia ? '<span class="pilula urgencia">Urgência' + (t.urgenciaEm ? ' · ' + esc(haQuantoHora(t.urgenciaEm)) : '') + (t.urgenciaPor ? ' · por ' + esc(t.urgenciaPor) : '') + '</span>' : '') +
    (t.urgente ? '<span class="pilula urg">Prioridade ' + t.posicao + '</span>' : '') +""")
um("""      '<button class="bt ouro" data-acao="urgente">' + (t.urgente ? 'Tirar das urgentes' : 'Marcar urgente') + '</button></div>';
  }
""", """      '<button class="bt ouro" data-acao="urgente">' + (t.urgente ? 'Tirar das prioridades' : 'Marcar prioridade') + '</button></div>';
  }
  if (pode.urgencia) { // v1.84: emergência; avisa a empresa na hora, a qualquer hora
    h += '<div class="caixa-creme"><span>Urgência (emergência: avisa na hora)</span>' +
      '<button class="bt urgencia' + (t.urgencia ? ' ativa' : '') + '" data-acao="urgencia">' + (t.urgencia ? 'Tirar urgência' : 'Marcar urgência') + '</button></div>';
  }
""")
um("    case 'urgente': marcarUrgente(); break;\n", "    case 'urgente': marcarUrgente(); break;\n    case 'urgencia': alternarUrgencia(); break; // v1.84\n")
um("function escolherUrgente(t, r) {", """/* v1.84: urgência (sem limite). Marcar pede um toque de confirmação: o aviso sai na hora, mesmo fora do horário. */
function alternarUrgencia() {
  var t = S.det; if (!t) return;
  var bt = document.querySelector('[data-acao="urgencia"]');
  if (t.urgencia) { acaoDetalhe('tirarUrgencia', {}, function () { avisar('Urgência retirada', false); }, bt); return; }
  var h = '<div class="jan-corpo"><p style="margin:0">A empresa é avisada agora, mesmo fora do horário, e o síndico também. Use para emergência (vazamento, sem água ou luz, elevador parado, portão travado).</p>' +
    '<div class="linha-campos" style="justify-content:flex-end"><button class="bt claro" data-acao="fecharJan">Cancelar</button><button class="bt urgencia ativa" id="btConfUrg">Marcar urgência</button></div></div>';
  abrirJanela('Marcar urgência?', t.titulo, h, 'centro', function (raiz) {
    raiz.querySelector('#btConfUrg').addEventListener('click', function () {
      fecharCamadas();
      acaoDetalhe('urgencia', {}, function () { avisar('Urgência marcada e aviso enviado', false); }, bt);
    });
  });
}

function escolherUrgente(t, r) {""")
um("Já existem ' + r.limite + ' urgentes neste condomínio para ' + esc(rotEmpT(t)) + '. Qual delas sai das urgentes?</p>'",
   "Já existem ' + r.limite + ' prioridades neste condomínio para ' + esc(rotEmpT(t)) + '. Qual delas sai das prioridades?</p>'")
um("abrirJanela('Escolha qual sai', 'Limite de urgentes', h, 'centro'", "abrirJanela('Escolha qual sai', 'Limite de prioridades', h, 'centro'")

# ditar tarefa
um("""a tarefa nasce <b>Urgente</b> e o aviso sai na hora.""", """a tarefa nasce como <b>Urgência</b> e o aviso sai na hora.""")
um("""'<span class="dit-chip urg">Urgente · "' + esc(p) + '"</span>'""", """'<span class="dit-chip urg">Urgência · "' + esc(p) + '"</span>'""", 2)
um("""tem.textContent = 'Urgente · "' + p + '"';""", """tem.textContent = 'Urgência · "' + p + '"';""")
um("'Tarefa aberta como Urgente e aviso enviado'", "'Tarefa aberta como Urgência e aviso enviado'")

# perfis
um("Líder também organiza a fila e marca urgente.", "Líder também organiza a fila e marca prioridade.", 2)

open(dst, 'w', encoding='utf-8').write(t)
print('ok', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16], len(t))
