"""Site 1.123 (Migração da Manutenção · M6, passo 1): o app informa a versão ao motor e trata as travas da migração.
Base: site 1.121 (commit 7fe44c4; rebase em 27/12 sobre a 1.120). Uso: python3 aplicar_versao_123.py <pasta do site>
- Toda chamada fn=api leva v = VERSAO_SITE (o motor 0.85.0+ usa na trava de versão mínima; sem v = app antigo).
- Códigos EM_MUDANCA, VERSAO e FONTE (só aparecem com as travas ligadas no motor, no dia do corte):
  faixa própria; anexos e fotos ficam na fila do aparelho (não apagam) e seguem depois; VERSAO/FONTE pedem Atualizar.
Com as travas desligadas (hoje) nada muda na tela.
"""
import hashlib, sys, pathlib

pasta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
arq = pasta / 'index.html'
t = arq.read_text(encoding='utf-8')
BASE = 'd4ed81f7002db212'
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
assert h.startswith(BASE), 'base não é o site 1.121 (sha ' + h[:16] + '); parar e refazer sobre a versão no ar'

def uma(velho, novo, nome):
    global t
    n = t.count(velho)
    assert n == 1, nome + ': esperado 1 trecho, achei ' + str(n)
    t = t.replace(velho, novo)

uma("var VERSAO_SITE = '1.121';", "var VERSAO_SITE = '1.123';", 'versão')

# 1) versão em toda chamada ao motor
uma("""  try { if (corpo && corpo.fn === 'api' && corpo.sessao) { lote = dspLote(); if (lote) { envio = {}; for (var k in corpo) envio[k] = corpo[k]; envio._m = lote.ev; } } } catch (e) { lote = null; envio = corpo; }""",
    """  try { if (corpo && corpo.fn === 'api' && corpo.sessao) { lote = dspLote(); if (lote) { envio = {}; for (var k in corpo) envio[k] = corpo[k]; envio._m = lote.ev; } } } catch (e) { lote = null; envio = corpo; }
  try { if (corpo && corpo.fn === 'api') { if (envio === corpo) { envio = {}; for (var k2 in corpo) envio[k2] = corpo[k2]; } envio.v = VERSAO_SITE; } } catch (e) {} // v1.123 (M6): versão do app para a trava de versão mínima""",
    'chamarUma: v')

# 2) gravar(): trava da migração mostra a faixa e devolve o botão sem perder o que foi digitado
uma("""    delete GV.repetir[chave];
    solta(!!r.ok);
    return r;
  }, function (e) { fim(); solta(false); throw e; });""",
    """    delete GV.repetir[chave];
    if (!r.ok && MIG.COD[r.codigo]) { solta(false); migAviso(r.codigo); return r; } // v1.123 (M6)
    if (r.ok && MIG.cod) migFechar(); // gravou: não há trava ativa
    solta(!!r.ok);
    return r;
  }, function (e) { fim(); solta(false); throw e; });""",
    'gravar: travas')

# 3) fila de anexos: trava da migração não apaga a foto; ela fica guardada e segue depois
uma("""  if (!r.ok && ENV_PASSA[r.codigo]) {""",
    """  if (!r.ok && MIG.COD[r.codigo]) { // v1.123 (M6): Manutenção mudando de lugar ou app antigo: a foto fica guardada no aparelho
    tmp.estado = 'aguardando'; tmp.progresso = 0;
    desenharAnexos(); migAviso(r.codigo);
    if (r.codigo === 'EM_MUDANCA' && !MIG.timer) MIG.timer = setTimeout(function () { MIG.timer = null; processarFila(); }, 60000);
    return { ok: false, codigo: 'REDE', travado: r.codigo }; // para a fila: igual a sem sinal (para e espera)
  }
  if (!r.ok && ENV_PASSA[r.codigo]) {""",
    'fila: travas')

# 4) faixa da migração (mesmo desenho da faixa de nova versão)
uma("""function nvVerificar(forcar) {""",
    """/* ================= v1.123 (Migração da Manutenção · M6): travas do dia do corte =================
   Só aparecem quando o motor liga as travas (domingo do corte). EM_MUDANCA: a Manutenção está mudando de lugar por
   alguns minutos; fotos e anexos ficam guardados e vão sozinhos; o texto digitado continua na tela para salvar de novo.
   VERSAO / FONTE: este app ficou para trás; Atualizar (com o mesmo cuidado da faixa de nova versão). */
var MIG = { COD: { EM_MUDANCA: 1, VERSAO: 1, FONTE: 1 }, cod: '', timer: null, aviso: false };
var MIG_TX = {
  EM_MUDANCA: 'A Manutenção está mudando de lugar por alguns minutos. Fotos ficam guardadas; salve o texto de novo em instantes.',
  VERSAO: 'Atualize o app para continuar. Fotos e anexos guardados seguem depois da atualização.',
  FONTE: 'A Manutenção mudou de lugar. Atualize o app para continuar.'
};
function migAviso(cod) {
  if (!MIG.COD[cod]) return;
  var el = document.getElementById('mig');
  if (!el) {
    el = document.createElement('div'); el.id = 'mig'; el.className = 'nv'; el.setAttribute('role', 'alert');
    el.innerHTML = '<span id="migTx"></span><button type="button" class="nv-ok" id="migOk">Atualizar</button><button type="button" class="nv-dep" id="migFechar">Fechar</button>';
    document.body.appendChild(el);
    document.getElementById('migOk').addEventListener('click', migAtualizar);
    document.getElementById('migFechar').addEventListener('click', migFechar);
  }
  if (MIG.cod === 'FONTE' || MIG.cod === 'VERSAO') { if (cod === 'EM_MUDANCA') cod = MIG.cod; } // pedido de atualizar não volta a "mudando"
  MIG.cod = cod; MIG.aviso = false; el.hidden = false;
  document.getElementById('migTx').textContent = MIG_TX[cod];
  var ok = document.getElementById('migOk'); ok.hidden = cod === 'EM_MUDANCA'; ok.disabled = false; ok.textContent = 'Atualizar';
  var nv = document.getElementById('nv'); if (nv) nv.hidden = true; // uma faixa por vez
}
function migFechar() { var el = document.getElementById('mig'); if (el) el.hidden = true; MIG.cod = ''; }
function migAtualizar() {
  var bt = document.getElementById('migOk'), tx = document.getElementById('migTx');
  if (!bt) return;
  if (nvGravando()) { bt.disabled = true; bt.textContent = 'Salvando…'; setTimeout(function () { bt.disabled = false; migAtualizar(); }, 1500); return; }
  if (nvTemTextoNaoSalvo() && !MIG.aviso) { MIG.aviso = true; tx.textContent = 'Há texto ainda não salvo. Ele se perde se atualizar agora.'; bt.textContent = 'Atualizar mesmo assim'; return; }
  bt.disabled = true; bt.textContent = 'Atualizando…';
  location.reload();
}
function nvVerificar(forcar) {""",
    'faixa da migração')

arq.write_text(t, encoding='utf-8')
(pasta / 'versao.json').write_text('{"versao": "1.123"}\n', encoding='utf-8')
print('ok · sha256 index.html =', hashlib.sha256(t.encode('utf-8')).hexdigest())
