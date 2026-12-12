#!/usr/bin/env python3
"""Site 1.104 · Desempenho Etapa 2A-mini (só site; motor sem mudança).

Uso:  python3 ferramentas/aplicar_desempenho_1104.py [pasta_do_site]
Confere o hash do index.html 1.103 (commit 236b33a) antes de mexer; para se divergir.
Gera index.html 1.104 e versao.json. Não toca sw.js, privacidade.html nem o motor.

O que muda (doc do projeto: claude/app-desempenho-etapa2a-mini):
 1) Atualização automática: para em segundo plano (o relógio é desligado), ao voltar só sincroniza se passaram
    60 s desde a última, e com o app aberto a sincronização passa de 2 para 5 min. Os dois valores podem vir do motor
    em portal.inicio -> atualizacao: { min, voltarS } (emenda pronta para a Etapa 3A); sem isso valem 5 e 60.
 2) Aviso de nova versão lê versao.json (~25 bytes) em vez do index.html inteiro (333 KB na rede).
 3) Fonte do Google sem bloquear a pintura (fonte do sistema até chegar); script do Google Login só quando a
    tela de entrada aparece.
 4) portal.inicio, tarefas.inicio e config com tempo limite de 25 s e 1 nova tentativa; se falhar com o app aberto,
    a faixa "Conexão lenta · mostrando o que já estava salvo" (ou "Sem conexão · …") no lugar do aviso vermelho.
 5) Log da Etapa 1 continua igual; os eventos ganham marcas no campo det (int, pv, tl), sem evento novo
    (o motor 0.80.0 só aceita os 5 eventos da Etapa 1).
"""
import hashlib, json, sys, pathlib

BASE_HASH = '3d7febf9b6d58a0f36abfe72dec25493cef7c345cdc8844ee163df5478e2a43f'  # index.html 1.103 (236b33a)
NOVA = '1.104'

TROCAS = []
def troca(nome, antes, depois):
    TROCAS.append((nome, antes, depois))

# ---------------------------------------------------------------- 0) versão
troca('versao', "var VERSAO_SITE = '1.103';", "var VERSAO_SITE = '1.104';")

# ---------------------------------------------------------------- 3a) fonte sem bloquear
troca('fonte',
'<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">',
'<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" onload="this.onload=null;this.rel=\'stylesheet\'"><!-- v1.104: fonte sem bloquear a pintura (fonte do sistema até chegar) -->\n'
'<noscript><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet"></noscript>')

# ---------------------------------------------------------------- 4) CSS da faixa
troca('css-faixa',
'@media (min-width:1024px){.ptr{display:none}}',
'@media (min-width:1024px){.ptr{display:none}}\n'
'/* v1.104: faixa "Conexão lenta · mostrando o que já estava salvo": cartão fino embaixo, mesmo lugar e linguagem do aviso de nova versão, sem cobrir o topo; some na próxima sincronização */\n'
'.lenta{position:fixed;left:.75em;right:.75em;bottom:calc(6.25em + var(--baixo-seg,0px));margin:0 auto;max-width:30em;z-index:69;display:flex;align-items:center;gap:.75em;background:var(--creme);color:var(--azul);border:1px solid var(--ouro-claro);border-left:3px solid var(--ouro);border-radius:.875em;padding:.5em .5em .5em .875em;box-shadow:0 6px 20px rgba(15,38,70,.16)}\n'
'.lenta[hidden]{display:none}\n'
'.lenta svg{flex:none;color:#9A5B16}\n'
'.lenta .lenta-tx{flex:1;min-width:0;font-size:.875em;line-height:1.35;color:var(--suave2)}\n'
'.lenta .lenta-tx b{color:var(--azul);font-weight:600}\n'
'.lenta button{flex:none;min-height:44px;min-width:44px;padding:0 1em;border:1px solid var(--ouro);border-radius:.6em;background:none;color:var(--azul);font:inherit;font-size:.8125em;font-weight:600;cursor:pointer;white-space:nowrap}\n'
'.lenta button:disabled{opacity:.6;cursor:default}\n'
'@media (prefers-reduced-motion:no-preference){.lenta{animation:lentaEntra .18s ease}}\n'
'@keyframes lentaEntra{from{opacity:0;transform:translateY(.5em)}to{opacity:1;transform:none}}\n'
'@media (min-width:1024px){.lenta{left:calc(var(--lateral,0px) + 2em);right:auto;margin:0;bottom:1.5em;width:26em;max-width:calc(100vw - var(--lateral,0px) - 18em)}}')

# ---------------------------------------------------------------- 4) chamar() com tempo limite e 1 nova tentativa
troca('chamar',
"""function chamar(corpo) {
  var t0 = dspAgora(), lote = null, envio = corpo; // v1.98: log de desempenho (sem viagem extra: o lote vai junto)
  try { if (corpo && corpo.fn === 'api' && corpo.sessao) { lote = dspLote(); if (lote) { envio = {}; for (var k in corpo) envio[k] = corpo[k]; envio._m = lote.ev; } } } catch (e) { lote = null; envio = corpo; }
  return fetch(MOTOR, { method: 'POST', body: JSON.stringify(envio), redirect: 'follow' })
    .then(function (r) { return r.text(); })
    .then(function (txt) { var r = JSON.parse(txt); dspChamada(corpo, t0, txt.length, r, lote); return r; })
    .catch(function () { dspChamada(corpo, t0, 0, null, lote); return { ok: false, codigo: 'REDE', mensagem: 'Sem conexão. Confira a internet e tente de novo.' }; });
}""",
"""/* v1.104 (Desempenho 2A-mini): só as leituras de abrir e sincronizar (config, portal.inicio, tarefas.inicio) têm tempo
   limite de 25 s e 1 nova tentativa. Gravações e outras leituras (relatórios, PDFs) seguem sem limite, como antes. */
var TL = { MS: 25000, ACOES: { 'portal.inicio': 1, 'tarefas.inicio': 1 } };
function tlVale(corpo) {
  try { return !!(corpo && (corpo.fn === 'config' || (corpo.fn === 'api' && TL.ACOES[corpo.acao])) && window.AbortController); } catch (e) { return false; }
}
function chamar(corpo) {
  if (!tlVale(corpo)) return chamarUma(corpo, 0);
  return chamarUma(corpo, TL.MS).then(function (r) {
    if (!r || r.codigo !== 'TEMPO') return r;
    return chamarUma(corpo, TL.MS).then(function (r2) { // 1 nova tentativa
      if (r2 && r2.codigo === 'TEMPO') return { ok: false, codigo: 'LENTO', mensagem: 'A conexão está lenta. Tente de novo em instantes.' };
      return r2;
    });
  });
}
function chamarUma(corpo, limite) {
  var t0 = dspAgora(), lote = null, envio = corpo, ctl = null, relogio = null, estourou = false; // v1.98: log de desempenho (sem viagem extra: o lote vai junto)
  try { if (corpo && corpo.fn === 'api' && corpo.sessao) { lote = dspLote(); if (lote) { envio = {}; for (var k in corpo) envio[k] = corpo[k]; envio._m = lote.ev; } } } catch (e) { lote = null; envio = corpo; }
  var op = { method: 'POST', body: JSON.stringify(envio), redirect: 'follow' };
  if (limite) { try { ctl = new AbortController(); op.signal = ctl.signal; relogio = setTimeout(function () { estourou = true; try { ctl.abort(); } catch (e) {} }, limite); } catch (e) { ctl = null; } }
  return fetch(MOTOR, op)
    .then(function (r) { return r.text(); })
    .then(function (txt) { clearTimeout(relogio); var r = JSON.parse(txt); dspChamada(corpo, t0, txt.length, r, lote); return r; })
    .catch(function () {
      clearTimeout(relogio);
      if (estourou) { dspChamada(corpo, t0, 0, null, lote, 'TEMPO'); return { ok: false, codigo: 'TEMPO', mensagem: 'A conexão está lenta. Tente de novo em instantes.' }; }
      dspChamada(corpo, t0, 0, null, lote); return { ok: false, codigo: 'REDE', mensagem: 'Sem conexão. Confira a internet e tente de novo.' };
    });
}""")

troca('dspChamada-assinatura',
"function dspChamada(corpo, t0, chars, r, lote) {",
"function dspChamada(corpo, t0, chars, r, lote, codFalha) { // v1.104: codFalha = 'TEMPO' quando o tempo limite estourou")
troca('dspChamada-cod',
"ok: !!(r && r.ok), cod: r ? (r.ok ? '' : String(r.codigo || 'ERRO')) : 'REDE' };",
"ok: !!(r && r.ok), cod: r ? (r.ok ? '' : String(r.codigo || 'ERRO')) : (codFalha || 'REDE') };")

# ---------------------------------------------------------------- 5) marcas no det do log
troca('dspFechar-det',
"    if (cod) det.push('cod:' + cod);\n    ev.det = det.join(';').slice(0, 400);",
"    if (cod) det.push('cod:' + cod);\n    try { det = det.concat(atzDet(m)); } catch (e) {} // v1.104: int (min), pv (voltas puladas), tl (tempos limite)\n    ev.det = det.join(';').slice(0, 400);")

# ---------------------------------------------------------------- 1) e 4) recarregar com relógio e faixa
troca('recarregar',
"""/* ================= Dados ================= */
var recarregando = false;
function recarregar() {
  if (recarregando || !S.sessao) return Promise.resolve();
  recarregando = true;
  var med = dspInicioRecarga(); // v1.98: log de desempenho
  return Promise.all([api('portal.inicio'), api('tarefas.inicio', S.cat ? { categoria: S.cat } : {})]).then(function (rs) {
    recarregando = false;
    if (rs[0] && rs[0].ok) { S.portal = rs[0]; if (!$('app').hidden) desenharPortal(); guardarSessaoLocal(S.sessao, S.google); } // v1.52: renova os 7 dias no uso
    if (rs[1] && rs[1].ok) { S.dados = rs[1]; if ($('app').hidden) abrirApp(); else desenhar(); }
    else if (rs[1]) avisar(rs[1].mensagem, true);
    dspFimRecarga(med, rs);
  }).catch(function (e) { recarregando = false; dspFimRecarga(med, e && e.codigo ? [null, e] : null); });
}""",
"""/* ================= v1.104 (Desempenho 2A-mini): atualização automática mais econômica =================
   Log de 09 a 11/12: a sincronização de 2 min era a maior fonte de "lento" (54 de 112) e custava 7 a 11 s de servidor.
   - Em segundo plano o relógio é desligado (nada é buscado com o app escondido).
   - Ao voltar ao app só sincroniza se a última sincronização (de qualquer tipo, inclusive depois de gravar) tiver
     mais de 60 s; se não, conta uma "volta pulada" (marca pv no log).
   - Com o app aberto e parado, sincroniza a cada 5 min (antes 2).
   Os dois números podem vir do motor (portal.inicio -> atualizacao: { min, voltarS }; parâmetros "Atualização
   automática (min)" e "Sincronizar ao voltar só após (s)" em Configurações, previstos para a Etapa 3A). Sem isso
   valem 5 e 60. Aviso urgente continua chegando pelo push, que não depende deste relógio. */
var ATZ = { ultima: 0, relogio: null, pulados: 0, tl: 0, PADRAO_MIN: 5, PADRAO_VOLTAR: 60 };
function atzNum(v, min, max, padrao) { var n = Number(v); return isFinite(n) && n >= min && n <= max ? n : padrao; }
function atzMin() { var a = S.portal && S.portal.atualizacao; return atzNum(a && a.min, 1, 60, ATZ.PADRAO_MIN); }
function atzVoltar() { var a = S.portal && S.portal.atualizacao; return atzNum(a && a.voltarS, 0, 3600, ATZ.PADRAO_VOLTAR); }
function atzPode() { return !!(S.sessao && !$('app').hidden && document.visibilityState === 'visible'); }
function atzArmar() {
  clearInterval(ATZ.relogio); ATZ.relogio = null;
  if (document.visibilityState !== 'visible') return; // segundo plano: relógio parado
  ATZ.relogio = setInterval(atzTique, 30000);
}
function atzTique() {
  if (!atzPode() || S.carregandoDet || recarregando) return;
  if (Date.now() - ATZ.ultima < atzMin() * 60000) return;
  DSP.proximo = 'sync'; recarregar();
}
function atzAoVoltar() {
  if (!atzPode()) return;
  if (ATZ.ultima && Date.now() - ATZ.ultima < atzVoltar() * 1000) { ATZ.pulados++; return; } // voltou logo: a tela já está em dia
  if (!recarregando) DSP.proximo = 'voltar';
  recarregar();
}
/** Marcas no campo det do log (mesmo formato da Etapa 1; sem conteúdo): int:5 · pv:2 · tl:1 */
function atzDet(m) {
  var d = [];
  if (!m) return d;
  if (m.ev === 'sync' || m.ev === 'voltar') d.push('int:' + atzMin());
  if (m.ev !== 'modulo' && ATZ.pulados) { d.push('pv:' + ATZ.pulados); ATZ.pulados = 0; }
  var tl = 0; (m.calls || []).forEach(function (c) { if (c.cod === 'TEMPO') tl++; });
  if (tl) d.push('tl:' + tl);
  return d;
}
/* Faixa "Conexão lenta · mostrando o que já estava salvo": aparece quando a sincronização falha com o app aberto
   (no lugar do aviso vermelho); some sozinha na próxima sincronização que der certo. "Tentar" busca de novo. */
function lentaMostrar(cod) {
  var el = document.getElementById('lenta');
  if (!el) {
    el = document.createElement('div'); el.id = 'lenta'; el.className = 'lenta'; el.setAttribute('role', 'status'); el.setAttribute('aria-live', 'polite');
    el.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.55a11 11 0 0 1 14.08 0"/><path d="M8.53 16.11a6 6 0 0 1 6.95 0"/><path d="M12 20h.01"/></svg>' +
      '<span class="lenta-tx"></span><button type="button" id="lentaBt">Tentar</button>';
    document.body.appendChild(el);
    document.getElementById('lentaBt').addEventListener('click', function () {
      var b = this; if (recarregando) return;
      b.disabled = true; b.textContent = '…'; DSP.proximo = 'recarga';
      recarregar().then(function () { b.disabled = false; b.textContent = 'Tentar'; });
    });
  }
  el.querySelector('.lenta-tx').innerHTML = '<b>' + (cod === 'REDE' ? 'Sem conexão' : 'Conexão lenta') + '</b> · mostrando o que já estava salvo';
  el.hidden = false;
}
function lentaEsconder() { var el = document.getElementById('lenta'); if (el) el.hidden = true; }

/* ================= Dados ================= */
var recarregando = false;
function recarregar() {
  if (recarregando || !S.sessao) return Promise.resolve();
  recarregando = true;
  var med = dspInicioRecarga(); // v1.98: log de desempenho
  return Promise.all([api('portal.inicio'), api('tarefas.inicio', S.cat ? { categoria: S.cat } : {})]).then(function (rs) {
    recarregando = false; ATZ.ultima = Date.now(); // v1.104
    if (rs[0] && rs[0].ok) { S.portal = rs[0]; if (!$('app').hidden) desenharPortal(); guardarSessaoLocal(S.sessao, S.google); } // v1.52: renova os 7 dias no uso
    if (rs[1] && rs[1].ok) { S.dados = rs[1]; lentaEsconder(); if ($('app').hidden) abrirApp(); else desenhar(); }
    else if (rs[1] && (rs[1].codigo === 'LENTO' || rs[1].codigo === 'REDE') && !$('app').hidden) lentaMostrar(rs[1].codigo); // v1.104: a tela fica como estava
    else if (rs[1] && (rs[1].codigo === 'LENTO' || rs[1].codigo === 'REDE')) { // v1.104: abertura sem nada na tela
      $('entradaTexto').textContent = rs[1].codigo === 'LENTO' ? 'A conexão está lenta.' : 'Sem conexão.';
      avisar(rs[1].mensagem, true, { rotulo: 'Tentar de novo', seg: 120, fn: function () { $('entradaTexto').textContent = 'Abrindo…'; recarregar(); } });
    }
    else if (rs[1]) avisar(rs[1].mensagem, true);
    dspFimRecarga(med, rs);
  }).catch(function (e) { recarregando = false; ATZ.ultima = Date.now(); dspFimRecarga(med, e && e.codigo ? [null, e] : null); });
}""")

troca('foco-e-relogio',
"""document.addEventListener('visibilitychange', function () {
  if (document.visibilityState === 'visible' && S.sessao && !$('app').hidden) { if (!recarregando) DSP.proximo = 'voltar'; recarregar(); } // v1.98: motivo para o log
});
setInterval(function () { if (document.visibilityState === 'visible' && S.sessao && !$('app').hidden && !S.carregandoDet) { if (!recarregando) DSP.proximo = 'sync'; recarregar(); } }, 120000);""",
"""document.addEventListener('visibilitychange', function () { // v1.104: relógio só com o app à vista; volta só sincroniza depois de 60 s
  atzArmar();
  if (document.visibilityState === 'visible') atzAoVoltar();
});
atzArmar();""")

# ---------------------------------------------------------------- 3b) script do Google Login só na tela de entrada
troca('gsi-carregar',
"""function carregarScriptGoogle() {
  var s = document.createElement('script');""",
"""var GSI = { carregado: false, semAuto: false }; // v1.104: script do Google Login só quando a tela de entrada aparece
function carregarScriptGoogle() {
  if (GSI.carregado) return;
  GSI.carregado = true;
  var s = document.createElement('script');""")
troca('gsi-config',
"""    S.cfg = c;
    carregarScriptGoogle();
    verificarPush();""",
"""    S.cfg = c;
    verificarPush(); // v1.104: o script do Google Login carrega em iniciarGoogle(), só se a entrada aparecer""")
troca('gsi-iniciar',
"""function iniciarGoogle() {
  if (!S.cfg || $('entrada').hidden) return;
  if (!window.google || !google.accounts || !google.accounts.id) { setTimeout(iniciarGoogle, 150); return; }""",
"""function iniciarGoogle() {
  if (!S.cfg || $('entrada').hidden) return;
  carregarScriptGoogle(); // v1.104
  if (!window.google || !google.accounts || !google.accounts.id) { setTimeout(iniciarGoogle, 150); return; }""")
troca('gsi-semauto',
"""  $('e2G').classList.add('pronto');
  google.accounts.id.prompt();""",
"""  $('e2G').classList.add('pronto');
  if (GSI.semAuto) { GSI.semAuto = false; try { google.accounts.id.disableAutoSelect(); } catch (e) {} } // v1.104: saiu antes do script carregar
  google.accounts.id.prompt();""")
troca('gsi-trocar',
"""function trocarConta() {
  try { google.accounts.id.disableAutoSelect(); } catch (e) {}""",
"""function trocarConta() {
  GSI.semAuto = true; // v1.104
  try { google.accounts.id.disableAutoSelect(); } catch (e) {}""")
troca('gsi-sair',
"""  guardar('sessao', null); guardar('google', null); guardarSessaoLocal(null);
  try { google.accounts.id.disableAutoSelect(); } catch (e) {}""",
"""  guardar('sessao', null); guardar('google', null); guardarSessaoLocal(null);
  GSI.semAuto = true; // v1.104: se o script ainda não carregou, desliga a entrada automática quando carregar
  try { google.accounts.id.disableAutoSelect(); } catch (e) {}""")

# ---------------------------------------------------------------- 2) versao.json
troca('nv-json',
"""  var url = location.pathname.replace(/[^\\/]*$/, '') + 'index.html?_=' + Date.now();
  fetch(url, { cache: 'no-store' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (txt) {
    NV.buscando = false;
    var m = /var VERSAO_SITE = '([0-9.]+)'/.exec(txt || '');
    if (m && nvMaior(VERSAO_SITE, m[1])) nvMostrar(m[1]);
  }).catch(function () { NV.buscando = false; });""",
"""  var url = location.pathname.replace(/[^\\/]*$/, '') + 'versao.json?_=' + Date.now(); // v1.104: ~25 bytes no lugar do index.html (333 KB)
  fetch(url, { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
    NV.buscando = false;
    var v = j && /^[0-9]+(\\.[0-9]+)+$/.test(String(j.versao || '')) ? String(j.versao) : '';
    if (v && nvMaior(VERSAO_SITE, v)) nvMostrar(v);
  }).catch(function () { NV.buscando = false; });""")
troca('nv-comentario',
"   Ao voltar para o app (e a cada 10 min) lê o index.html publicado; se a versão for maior, mostra a faixa",
"   Ao voltar para o app (e a cada 10 min) lê o versao.json publicado (v1.104; antes o index.html); se a versão for maior, mostra a faixa")


def main():
    pasta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
    idx = pasta / 'index.html'
    dados = idx.read_bytes()
    h = hashlib.sha256(dados).hexdigest()
    if h != BASE_HASH:
        sys.exit('PARADO: index.html não é o 1.103 esperado (%s). Refazer o rebase com conferência de âncoras.' % h)
    txt = dados.decode('utf-8')
    for nome, antes, depois in TROCAS:
        n = txt.count(antes)
        if n != 1:
            sys.exit('PARADO: âncora "%s" aparece %d vez(es).' % (nome, n))
        txt = txt.replace(antes, depois)
    idx.write_bytes(txt.encode('utf-8'))
    (pasta / 'versao.json').write_text(json.dumps({'versao': NOVA}) + '\n', encoding='utf-8')
    print('ok: %d trocas' % len(TROCAS))
    for f in ('index.html', 'versao.json'):
        print(f, hashlib.sha256((pasta / f).read_bytes()).hexdigest(), (pasta / f).stat().st_size)


if __name__ == '__main__':
    main()
