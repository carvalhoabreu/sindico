#!/usr/bin/env python3
"""Site 1.153 sobre o 1.152 (commit 1ccd139, index sha256 5cc58e29053d…), com conferência de hash.
Migração da Manutenção · M6 · Fase B · lote 1 · passo 2 · ação 2: concluir e reabrir gravam direto no banco (canário de gravação).
Uso: aplicar_versao_153.py <index.html 1.152> <bnc_153.js> <pasta de saída> [hash da base] [versão da base]
(os dois últimos servem ao rebase sobre a 1.152: todas as trocas têm de casar 1 vez)"""
import sys, hashlib, os, re
src, bloco, dst = sys.argv[1], sys.argv[2], sys.argv[3]
BASE = sys.argv[4] if len(sys.argv) > 4 else '5cc58e29053d'; DE = sys.argv[5] if len(sys.argv) > 5 else '1.152'; PARA = '1.153'
s = open(src, encoding='utf-8').read(); h = hashlib.sha256(s.encode()).hexdigest()
if h[:12] != BASE: sys.exit(f'index.html diferente da base {DE} conferida: {h[:12]}. Refazer sobre o que está no ar.')
bnc = open(bloco, encoding='utf-8').read(); antes = s
def troca(a, c, nome):
    global s
    if s.count(a) != 1: sys.exit(f'troca "{nome}": casou {s.count(a)} vez(es), esperado 1')
    s = s.replace(a, c)
troca(f"var VERSAO_SITE = '{DE}';", f"var VERSAO_SITE = '{PARA}';", 'versão')

# concluir: o caminho de hoje vira "hoje" (sem mudar nada nele) e serve de volta ao caminho novo
troca("""  desenhar();
  api('tarefas.concluir', { id: id, solucao: solucao || '', desfecho: desfecho || '' }).then(function (r) {
    delete emCurso['concluir:' + id];
""", """  desenhar();
  // v1.153 (M6 Fase B): Manutenção, de quem está no canário de gravação → direto no banco; hoje() = o caminho de sempre
  var hoje = function () {
  api('tarefas.concluir', { id: id, solucao: solucao || '', desfecho: desfecho || '' }).then(function (r) {
    delete emCurso['concluir:' + id];
""", 'concluir: caminho de hoje')
troca("""    if (!r.ok) { avisar(r.mensagem, true); recarregar(); return; }
    var seg = r.desfazerSeg || (S.dados.regras && S.dados.regras.desfazerSeg) || 5;
    if (S.dados.regras && S.dados.regras.avisoZap === false)""", """    if (!r.ok) { if (solucao) BNC.sol[id] = solucao; avisar(r.mensagem, true); recarregar(); return; } // v1.153: a solução escrita não se perde
    pronto(r.desfazerSeg);
  });
  };
  var pronto = function (segR) {
    var seg = segR || (S.dados.regras && S.dados.regras.desfazerSeg) || 5; delete BNC.sol[id];
    if (S.dados.regras && S.dados.regras.avisoZap === false)""", 'concluir: depois de gravar')
troca("""    else folhaConclusao(snap, seg, textoZap);
    setTimeout(recarregar, (seg + 1) * 1000);
  });
}
function desfazer(id) {
""", """    else folhaConclusao(snap, seg, textoZap);
    setTimeout(recarregar, (seg + 1) * 1000);
  };
  if (!desfecho && bncPode(t, 'concluir')) bncConcluir(id, solucao, t.titulo, hoje, function () { delete emCurso['concluir:' + id]; pronto(); }, function () { delete emCurso['concluir:' + id]; });
  else hoje();
}
function desfazer(id, semBanco) {
  if (!semBanco && bncDesfazer(id, function () { desfazer(id, true); })) return; // v1.153: concluída pelo banco: espera o motor receber
""", 'concluir: escolha do caminho e desfazer')
troca("""  var h = '<div class="jan-corpo fc-corpo">' +""", """  var h = '<div class="jan-corpo fc-corpo" data-tarefa="' + esc(id) + '">' +""", 'folha da conclusão')
troca("    tx.addEventListener('input', confere); confere();\n    var solMic", "    if (BNC.sol[id]) tx.value = BNC.sol[id]; // v1.153: a solução de uma conclusão que não valeu\n    tx.addEventListener('input', confere); confere();\n    var solMic", 'solução guardada')

m_css = ".bng-acoes .bt-link{min-height:2.75rem;padding:.4em 0} /* v1.147 */\n"
troca(m_css, m_css + ".fc-pe .bt-link::after{content:\"\";position:absolute;inset:-11px -8px} /* v1.153: alvo de toque de 44 px em Agora não e Desfazer, sem mudar o desenho */\n", 'alvo de toque')

# reabrir
troca("    case 'reabrir': acaoDetalhe('reabrir', {}, function () { avisar('Tarefa reaberta'); invalidarConcluidas(); if (S.visao === 'concluidas') carregarConcluidas(); }, b, 'Reabrindo…'); break;\n",
      "    case 'reabrir': // v1.153 (M6 Fase B): direto no banco para quem está no canário de gravação; senão, o caminho de sempre\n"
      "      var reabreHoje = function () { acaoDetalhe('reabrir', {}, function () { avisar('Tarefa reaberta'); invalidarConcluidas(); if (S.visao === 'concluidas') carregarConcluidas(); }, document.querySelector('#detalhe [data-acao=\"reabrir\"]') || b, 'Reabrindo…'); };\n"
      "      if (bncPode(S.det, 'reabrir')) bncReabrir(S.det, b, reabreHoje); else reabreHoje(); break;\n", 'reabrir')

# lista, retomada, sair e texto não salvo
troca("function desenhar() {\n  if (!S.dados) return;\n", "function desenhar() {\n  if (!S.dados) return;\n  bncEsconder(); // v1.153: a conclusão a caminho não volta à lista\n", 'lista')
troca("try { bngRetomar(); } catch (e) {} }); // v1.147: retoma o follow-up guardado\n", "try { bngRetomar(); } catch (e) {} try { bncRetomar(); } catch (e) {} }); // v1.147: retoma o follow-up guardado · v1.153: e a conclusão\n", 'retomar')
troca("  try { bngApagarTudo(); CNR.gravar = []; } catch (e) {} // v1.147\n", "  try { bngApagarTudo(); CNR.gravar = []; } catch (e) {} // v1.147\n  try { bncApagarTudo(); } catch (e) {} // v1.153\n", 'sair')
troca("    if (bngTemEnviando()) return true; // v1.147: follow-up ainda a caminho do banco\n", "    if (bngTemEnviando() || bncTemEnviando()) return true; // v1.147: follow-up ainda a caminho do banco · v1.153: conclusão também\n", 'texto não salvo')

m = '/* ================= v1.147 (Migração da Manutenção'
if s.count(m) != 1: sys.exit('marca do bloco v1.147 não achada')
s = s.replace(m, bnc + m)
# os blocos das outras frentes ficam byte a byte
for nome, ini, fim in [('BNG', m, '/* ================= v1.143: faixa de aviso geral'), ('enviarObs', 'function enviarObs(', '\nfunction enviarObsMotor('), ('navegação nova', '/* ================= v1.149 (Navegação nova · N1a)', '\niniciar();\n')]:
    a, b = antes.find(ini), s.find(ini); ta, tb = antes[a:antes.find(fim, a)], s[b:s.find(fim, b)]
    if a < 0 or b < 0 or ta != tb or not ta: sys.exit('bloco mudou: ' + nome)
    print('  igual à base:', nome, hashlib.sha256(ta.encode()).hexdigest()[:12])
os.makedirs(dst, exist_ok=True)
open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(s)
open(os.path.join(dst, 'versao.json'), 'w', encoding='utf-8').write('{"versao": "%s", "obrigatoria": "1.136"}\n' % PARA)
print('index.html', PARA, '· sha256', hashlib.sha256(s.encode()).hexdigest()[:12], '·', len(s.encode()), 'bytes (base', h[:12] + ')')
