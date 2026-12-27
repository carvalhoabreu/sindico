"""Site 1.124 (Migração da Manutenção · M6, passos 3 e 4): canário em MODO COMPARAÇÃO + rolagem do Contatos + recarga
automática quando há versão obrigatória. Base: site 1.123 (commit adf395e). Uso: python3 aplicar_versao_124.py <pasta do site>
- Canário (só para quem o motor 0.99.0 disser que está no canário, via portal.banco): o app continua mostrando tudo pelo
  caminho de hoje; em segundo plano lê do banco novo as tarefas de Manutenção abertas (e, ao abrir uma tarefa, a própria
  tarefa, os follow-ups e os anexos), compara com o que o motor mostrou e mede o tempo. Selo discreto "Banco novo · …"
  (toque mostra as diferenças). O resultado vai para o log de desempenho (evento modulo, módulo "banco").
  A biblioteca do Firebase só é baixada por quem está no canário. Nada é gravado no banco pelo app.
- Contatos: a área do módulo ganha a rolagem própria que os outros módulos têm (no celular nada passava da tela).
- versao.json pode trazer "obrigatoria": abaixo dela, ao voltar ao app, ele recarrega sozinho se nada estiver sendo
  salvo nem digitado (vazio = desligado).
"""
import hashlib, sys, pathlib, json

pasta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
arq = pasta / 'index.html'
t = arq.read_text(encoding='utf-8')
BASE = '0794163984ee'
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
assert h.startswith(BASE), 'base não é o site 1.123 (sha ' + h[:12] + '); parar e refazer sobre a versão no ar'

def uma(velho, novo, nome):
    global t
    n = t.count(velho)
    assert n == 1, nome + ': esperado 1 trecho, achei ' + str(n)
    t = t.replace(velho, novo)

uma("var VERSAO_SITE = '1.123';", "var VERSAO_SITE = '1.124';", 'versão')

# 1) Contatos: rolagem própria (como .cd, .bd, .rs, .pc)
uma(".cnt{max-width:60rem;display:flex;flex-direction:column;gap:14px;padding:0 24px 24px;box-sizing:border-box}",
    ".cnt{max-width:60rem;display:flex;flex-direction:column;gap:14px;padding:0 24px 24px;box-sizing:border-box;flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch} /* v1.124: rolagem própria, como os outros módulos */",
    'contatos rolagem')

# 2) estilo do selo do canário
uma(".janela.integrada>.mod-cab{background:none;",
    ".cnr-selo{position:fixed;left:12px;bottom:calc(var(--baixo-h,0px) + 12px);z-index:60;max-width:calc(100vw - 24px);min-height:44px;display:inline-flex;align-items:center;gap:8px;padding:0 14px;border-radius:22px;border:1px solid #C9A46A;background:#fff;color:#0F2646;font:600 .8125rem/1.2 Inter,system-ui,sans-serif;box-shadow:0 2px 10px rgba(15,38,70,.12);cursor:pointer;text-align:left}\n"
    ".cnr-selo .cnr-pt{width:8px;height:8px;border-radius:50%;background:#C9A46A;flex:none}.cnr-selo.ok .cnr-pt{background:#2E7D4F}.cnr-selo.dif .cnr-pt{background:#B7791F}.cnr-selo.erro .cnr-pt{background:#9AA3B2}\n"
    "@media (min-width:1024px){.cnr-selo{left:auto;right:16px;bottom:16px}}\n"
    ".janela.integrada>.mod-cab{background:none;", 'css selo')

# 3) liga a comparação depois de cada recarga
uma("    if (rs[1] && rs[1].ok) { S.dados = rs[1]; lentaEsconder(); if ($('app').hidden) abrirApp(); else desenhar(); }\n",
    "    if (rs[1] && rs[1].ok) { S.dados = rs[1]; lentaEsconder(); if ($('app').hidden) abrirApp(); else desenhar(); try { cnrDepoisRecarga(); } catch (e) {} } // v1.124 (M6): canário\n",
    'recarga → canário')

# 4) compara a tarefa aberta
uma("    S.det = r.tarefa;\n    (S.det.observacoes || []).forEach(function (o) { if (novasAntes[o.id]) o.nova = true; }); // v1.56: o destaque fica até fechar a tarefa\n",
    "    S.det = r.tarefa;\n    (S.det.observacoes || []).forEach(function (o) { if (novasAntes[o.id]) o.nova = true; }); // v1.56: o destaque fica até fechar a tarefa\n"
    "    try { cnrDetalhe(r.tarefa); } catch (e) {} // v1.124 (M6): canário compara a tarefa aberta\n",
    'detalhe → canário')

# 5) portal.banco é leitura
uma("('portal.inicio portal.postosFicha ", "('portal.inicio portal.banco portal.postosFicha ", 'API_LEITURA')

# 6) o bloco do canário (antes da faixa da migração da 1.123)
uma("/* ================= v1.123 (Migração da Manutenção · M6): travas do dia do corte =================",
r"""/* ================= v1.124 (Migração da Manutenção · M6): canário em MODO COMPARAÇÃO =================
   Só para quem o motor diz que está no canário (portal.banco). O app segue mostrando tudo pelo caminho de hoje; em segundo
   plano lê do banco novo as tarefas de Manutenção abertas e a tarefa aberta, compara e mede o tempo. Nada é gravado no banco. */
var CNR = { estado: '', VER: '13.5.1', ultimo: 0, rodando: false, ate: 0, res: null, det: null, timer: null };
function cnrDepoisRecarga() {
  if (!S.sessao || !S.portal) return;
  if (!CNR.estado) { cnrIniciar(); return; }
  cnrComparar(false);
}
function cnrIniciar() {
  if (CNR.estado) return;
  CNR.estado = 'pedindo';
  api('portal.banco').then(function (r) {
    if (!r || !r.ok || !r.canario) { CNR.estado = 'fora'; return; }
    CNR.uid = r.uid; CNR.amb = r.ambienteId; CNR.web = r.web; CNR.token = r.token; CNR.ate = Date.now() + ((r.validadeS || 3600) - 300) * 1000;
    CNR.estado = 'conectando'; cnrSelo('Banco novo · conectando…', '');
    return cnrConectar().then(function () { CNR.estado = 'pronto'; cnrComparar(true); });
  }).catch(function (e) { CNR.estado = 'falha'; CNR.erro = String((e && (e.code || e.message)) || e).slice(0, 60); cnrSelo('Banco novo · indisponível (o app segue pelo caminho de hoje)', 'erro'); cnrLog('falha', 0, 'cmp:conexao;erro:' + CNR.erro); });
}
function cnrConectar() {
  var b = 'https://www.gstatic.com/firebasejs/' + CNR.VER + '/';
  return Promise.all([import(b + 'firebase-app.js'), import(b + 'firebase-auth.js'), import(b + 'firebase-firestore.js')]).then(function (m) {
    var app = m[0].initializeApp(CNR.web, 'canario');
    CNR.A = m[1]; CNR.F = m[2]; CNR.auth = m[1].getAuth(app); CNR.db = m[2].getFirestore(app);
    if (CNR.web.emulador) { m[1].connectAuthEmulator(CNR.auth, 'http://127.0.0.1:9099', { disableWarnings: true }); m[2].connectFirestoreEmulator(CNR.db, '127.0.0.1', 8080); } // só no teste (o motor nunca manda)
    return m[1].signInWithCustomToken(CNR.auth, CNR.token);
  });
}
function cnrRenovar() {
  if (Date.now() < CNR.ate) return Promise.resolve();
  return api('portal.banco').then(function (r) {
    if (!r || !r.canario) { CNR.estado = 'fora'; cnrSeloFechar(); throw new Error('saiu do canário'); }
    CNR.token = r.token; CNR.ate = Date.now() + ((r.validadeS || 3600) - 300) * 1000;
    return CNR.A.signInWithCustomToken(CNR.auth, r.token);
  });
}
function cnrEhMan(x) { return norm(x && x.categoria) === 'MANUTENCAO'; }
function cnrComparar(forcar) {
  if (CNR.estado !== 'pronto' || CNR.rodando || !S.dados) return;
  if (S.cat && norm(S.cat) !== 'MANUTENCAO') return;                 // a lista do motor está filtrada em outra categoria
  if (!forcar && Date.now() - CNR.ultimo < 120000) return;
  CNR.rodando = true; CNR.ultimo = Date.now();
  var mot = {}; ((S.dados && S.dados.tarefas) || []).filter(cnrEhMan).forEach(function (x) { mot[x.id] = x; });
  var F = CNR.F, t0 = dspAgora();
  cnrRenovar().then(function () {
    var q = F.query(F.collection(CNR.db, 'tarefas'), F.where('ambienteId', '==', CNR.amb), F.where('modulo', '==', 'manutencao'), F.where('status', '==', 'aberta'));
    return F.getDocsFromServer(q);
  }).then(function (s) {
    var ms = Math.round(dspAgora() - t0), ban = {}, dif = [];
    s.docs.forEach(function (d) { var x = d.data(); ban[x.codigo || d.id] = x; });
    Object.keys(mot).forEach(function (id) {
      var b = ban[id];
      if (!b) { dif.push(id + ': só no caminho de hoje'); return; }
      if (String(b.titulo || '') !== String(mot[id].titulo || '')) dif.push(id + ': título diferente');
      var cb = String(b.codigo || '').split('-T-')[0];
      if (cb && mot[id].condo && cb !== mot[id].condo) dif.push(id + ': condomínio diferente');
    });
    Object.keys(ban).forEach(function (id) { if (!mot[id]) dif.push(id + ': só no banco novo'); });
    CNR.res = { n: Object.keys(mot).length, nb: s.size, ms: ms, dif: dif, em: Date.now() };
    cnrMostrar();
    cnrLog(dif.length ? 'falha' : 'ok', ms, 'cmp:lista;n:' + CNR.res.n + ';nb:' + s.size + ';dif:' + dif.length);
  }).catch(function (e) {
    CNR.erro = String((e && (e.code || e.message)) || e).slice(0, 60);
    cnrSelo('Banco novo · não respondeu agora (o app segue pelo caminho de hoje)', 'erro'); cnrLog('falha', Math.round(dspAgora() - t0), 'cmp:lista;erro:' + CNR.erro);
  }).then(function () { CNR.rodando = false; });
}
function cnrDetalhe(t) {
  if (CNR.estado !== 'pronto' || !t || !cnrEhMan(t)) return;
  var F = CNR.F, t0 = dspAgora(), id = t.id, ref = F.doc(CNR.db, 'tarefas', id);
  cnrRenovar().then(function () {
    return Promise.all([F.getDocFromServer(ref), F.getDocsFromServer(F.collection(ref, 'followups')), F.getDocsFromServer(F.collection(ref, 'anexos'))]);
  }).then(function (r) {
    var ms = Math.round(dspAgora() - t0), dif = [];
    if (!r[0].exists()) dif.push(id + ': tarefa não está no banco novo');
    else {
      var b = r[0].data();
      if (String(b.titulo || '') !== String(t.titulo || '')) dif.push(id + ': título diferente');
      var fb = r[1].docs.filter(function (d) { return !d.data().excluidoEm; }).length;
      var fm = (t.observacoes || []).filter(function (o) { return !o.excluida && norm(o.tipo) !== 'ANEXO'; }).length;
      if (fb !== fm) dif.push(id + ': follow-ups ' + fm + ' × ' + fb);
      var ab = r[2].docs.filter(function (d) { return !d.data().excluidoEm; }).length, am = (t.anexos || []).filter(function (a) { return !a.excluido; }).length;
      if (ab !== am) dif.push(id + ': fotos e anexos ' + am + ' × ' + ab);
    }
    CNR.det = { id: id, ms: ms, dif: dif, em: Date.now() };
    cnrMostrar();
    cnrLog(dif.length ? 'falha' : 'ok', ms, 'cmp:tarefa;dif:' + dif.length);
  }).catch(function (e) { cnrLog('falha', Math.round(dspAgora() - t0), 'cmp:tarefa;erro:' + String((e && (e.code || e.message)) || e).slice(0, 60)); });
}
function cnrMostrar() {
  var r = CNR.res, d = CNR.det, n = (r ? r.dif.length : 0) + (d ? d.dif.length : 0), seg = function (ms) { return (ms / 1000).toFixed(1).replace('.', ',') + ' s'; };
  var tx = 'Banco novo · ' + (n ? n + (n === 1 ? ' diferença' : ' diferenças') : 'igual') + (r ? ' · ' + r.n + ' abertas · ' + seg(r.ms) : '') + (d ? ' · tarefa ' + seg(d.ms) : '');
  cnrSelo(tx, n ? 'dif' : 'ok');
}
function cnrSelo(tx, cls) {
  var el = document.getElementById('cnrSelo');
  if (!el) {
    el = document.createElement('button'); el.type = 'button'; el.id = 'cnrSelo'; el.className = 'cnr-selo';
    el.setAttribute('aria-live', 'polite');
    el.addEventListener('click', function () {
      var l = [].concat(CNR.res ? CNR.res.dif : [], CNR.det ? CNR.det.dif : []);
      el.hidden = true; setTimeout(function () { if (CNR.estado === 'pronto' || CNR.estado === 'falha') el.hidden = false; }, 7000); // o aviso aparece sem o selo por cima
      avisar(l.length ? 'Diferenças: ' + l.slice(0, 6).join(' · ') + (l.length > 6 ? ' · e mais ' + (l.length - 6) : '') : 'O banco novo mostrou o mesmo que o caminho de hoje. Leitura só para conferência; tudo continua salvando como hoje.', false);
    });
    document.body.appendChild(el);
  }
  el.className = 'cnr-selo' + (cls ? ' ' + cls : '');
  el.innerHTML = '<span class="cnr-pt" aria-hidden="true"></span><span>' + esc(tx) + '</span>';
  el.hidden = false;
}
function cnrSeloFechar() { var el = document.getElementById('cnrSelo'); if (el) el.hidden = true; }
function cnrLog(res, ms, det) {
  try {
    var rd = dspRede(), ap = dspAparelho();
    dspGuardar({ id: dspId(), ts: Date.now(), ev: 'modulo', res: res, cli: ms, srv: '', ch: 1, by: 0, fx: faixa(), vs: VERSAO_SITE, mod: 'banco',
      rede: rd.rede, rtt: rd.rtt, dl: rd.dl, eco: rd.eco, so: ap.so, nav: ap.nav, inst: ap.inst, det: String(det || '').slice(0, 400) });
  } catch (e) {}
}

/* ================= v1.123 (Migração da Manutenção · M6): travas do dia do corte =================""",
    'bloco canário')
# 7) versão obrigatória: ao voltar ao app, recarrega sozinho se estiver abaixo dela e nada estiver sendo salvo nem digitado
uma("    if (v && nvMaior(VERSAO_SITE, v)) nvMostrar(v);\n  }).catch(function () { NV.buscando = false; });",
    "    if (v && nvMaior(VERSAO_SITE, v)) nvMostrar(v);\n"
    "    var ob = j && /^[0-9]+(\\.[0-9]+)+$/.test(String(j.obrigatoria || '')) ? String(j.obrigatoria) : ''; // v1.124 (M6): versão obrigatória\n"
    "    if (ob && nvMaior(VERSAO_SITE, ob) && !nvGravando() && !nvTemTextoNaoSalvo() && (function () { try { return sessionStorage.getItem('nvObrigatoria') !== ob; } catch (e) { return false; } })()) { try { sessionStorage.setItem('nvObrigatoria', ob); } catch (e) {} location.reload(); } // 1 recarga por sessão: sem laço se o servidor ainda entregar a versão antiga\n"
    "  }).catch(function () { NV.buscando = false; });", 'versão obrigatória')
arq.write_text(t, encoding='utf-8')
(pasta / 'versao.json').write_text('{"versao": "1.124"}\n', encoding='utf-8')
print('ok · sha256 index.html =', hashlib.sha256(t.encode('utf-8')).hexdigest())
