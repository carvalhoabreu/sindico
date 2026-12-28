#!/usr/bin/env python3
"""Site 1.132 (Migração da Manutenção · M6 · Fase A): "mostra primeiro, confirma depois".
Aplica sobre o site 1.131 (index.html sha256 começa por 77c2631f3e63). Uso: python3 ferramentas/aplicar_versao_132.py
(Nasceu como 1.131 sobre a 1.130; outra sessão publicou a 1.131 no meio do caminho: rebase, regra 6.)
- Com o motor em BN_FASEA = 'mostrar': o app abre na hora com a última tela guardada no aparelho, troca as tarefas de
  Manutenção pelas abertas do banco novo (consulta pelo escopo da pessoa) e o motor confirma por trás (linha dourada no topo).
- Tarefa de Manutenção aberta: título, descrição e follow-ups aparecem pelo banco; botões quando o motor responde.
- 'comparar': todos com vínculo comparam em silêncio (só o grupo do canário vê o selo) e registram no Portal - Desempenho.
"""
import hashlib, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
s = P.read_text(encoding='utf-8')
BASE = '77c2631f3e63'
if hashlib.sha256(s.encode('utf-8')).hexdigest()[:12] != BASE:
    sys.exit('index.html não é o 1.131 esperado (' + BASE + '): pare e faça o rebase.')

def troca(velho, novo, n=1):
    global s
    if s.count(velho) != n:
        sys.exit('trecho esperado %dx, achado %dx: %s' % (n, s.count(velho), velho[:90]))
    s = s.replace(velho, novo)

troca("var VERSAO_SITE = '1.131';", "var VERSAO_SITE = '1.132';")

# ---- CSS: linha dourada e prévia da tarefa
troca("@media (min-width:1024px){.cnr-selo{left:auto;right:16px;bottom:16px}}",
"@media (min-width:1024px){.cnr-selo{left:auto;right:16px;bottom:16px}}\n"
"/* v1.132 (M6 Fase A): linha dourada enquanto o motor confere; prévia da tarefa pelo banco */\n"
".fa-linha{position:fixed;top:0;left:0;right:0;height:2px;z-index:70;pointer-events:none;background:linear-gradient(90deg,rgba(201,164,106,0) 0%,#C9A46A 50%,rgba(201,164,106,0) 100%);background-size:200% 100%;animation:faCorre 1.2s linear infinite}\n"
"@keyframes faCorre{0%{background-position:100% 0}100%{background-position:-100% 0}}\n"
"@media (prefers-reduced-motion:reduce){.fa-linha{animation:none;background:#C9A46A}}\n"
".fa-prev{padding:4px 0 24px}.fa-prev h2{font:600 1.25rem/1.3 Lora,Georgia,serif;color:#0F2646;margin:8px 0 4px}\n"
".fa-prev .fa-meta{color:#5B6577;font-size:.875rem;margin:0 0 12px}.fa-prev .fa-desc{white-space:pre-wrap;margin:0 0 16px;line-height:1.5}\n"
".fa-prev .fa-acoes{height:44px;border-radius:10px;background:#F3EFE6;margin:0 0 20px}\n"
".fa-prev .fa-fu{border-top:1px solid #ECE6DA;padding:10px 0}.fa-prev .fa-fu b{font-weight:600;color:#0F2646}.fa-prev .fa-fu small{color:#7A8394;margin-left:6px}\n"
".fa-prev .fa-fu p{margin:4px 0 0;white-space:pre-wrap;line-height:1.45}.fa-prev .fa-anx{color:#5B6577;font-size:.875rem;margin:4px 0 12px}")

# ---- boot: abre na hora com a tela guardada (só no modo 'mostrar')
troca("""  if (S.sessao) {
    $('entradaTexto').textContent = 'Abrindo…';
    recarregar(); // a casca abre assim que o portal e as tarefas chegam
  }""",
"""  if (S.sessao) {
    $('entradaTexto').textContent = 'Abrindo…';
    try { faAbrirInstantaneo(); } catch (e) {} // v1.132 (M6 Fase A): abre na hora com a última tela + banco novo
    recarregar(); // a casca abre assim que o portal e as tarefas chegam
  }""")

# ---- recarregar: o motor confirmou → guarda a tela, apaga a linha
troca("if (rs[1] && rs[1].ok) { S.dados = rs[1]; lentaEsconder(); if ($('app').hidden) abrirApp(); else desenhar(); try { cnrDepoisRecarga(); } catch (e) {} } // v1.124 (M6): canário",
      "if (rs[1] && rs[1].ok) { S.dados = rs[1]; lentaEsconder(); if ($('app').hidden) abrirApp(); else desenhar(); try { faDepoisMotor(); } catch (e) {} try { cnrDepoisRecarga(); } catch (e) {} } // v1.124 (M6): canário · v1.132: Fase A")
troca("    dspFimRecarga(med, rs);\n  }).catch(function (e) { recarregando = false; ATZ.ultima = Date.now(); dspFimRecarga(med, e && e.codigo ? [null, e] : null); });",
      "    dspFimRecarga(med, rs); faLinha(false);\n  }).catch(function (e) { recarregando = false; ATZ.ultima = Date.now(); faLinha(false); dspFimRecarga(med, e && e.codigo ? [null, e] : null); });")

# ---- sair: nada da tela de uma pessoa fica no aparelho
troca("  S.sessao = null; S.dados = null; S.det = null; S.selId = null; S.roteado = false;",
      "  try { localStorage.removeItem(FA.k); localStorage.removeItem(FA.kc); if (CNR.auth && CNR.A) CNR.A.signOut(CNR.auth); } catch (e) {} // v1.132\n  S.sessao = null; S.dados = null; S.det = null; S.selId = null; S.roteado = false;")

# ---- tarefa aberta: prévia pelo banco enquanto o motor abre
troca("""    S.det = null;
    $('detalhe').innerHTML = cabDetalheVoltar() + '<div class="carregando">Abrindo…</div>';
  }
  api('tarefas.abrir', { id: id }).then(function (r) {""",
"""    S.det = null;
    $('detalhe').innerHTML = cabDetalheVoltar() + '<div class="carregando">Abrindo…</div>';
    try { faDetalhePrevia(id); } catch (e) {} // v1.132 (M6 Fase A)
  }
  api('tarefas.abrir', { id: id }).then(function (r) {""")
troca("    try { cnrDetalhe(r.tarefa); } catch (e) {} // v1.124 (M6): canário compara a tarefa aberta",
      "    try { faDetalheConfirmado(id); cnrDetalhe(r.tarefa); } catch (e) {} // v1.124 (M6): canário compara a tarefa aberta · v1.132: fim da prévia")

# ---- canário: um app Firebase só (sessão guardada no aparelho), escopo por pessoa, selo só para o grupo
troca("""    CNR.uid = r.uid; CNR.amb = r.ambienteId; CNR.web = r.web; CNR.token = r.token; CNR.ate = Date.now() + ((r.validadeS || 3600) - 300) * 1000;
    CNR.estado = 'conectando'; cnrSelo('Banco novo · conectando…', '');""",
"""    CNR.uid = r.uid; CNR.amb = r.ambienteId; CNR.web = r.web; CNR.token = r.token; CNR.ate = Date.now() + ((r.validadeS || 3600) - 300) * 1000;
    CNR.grupo = r.grupo !== false; CNR.fasea = r.fasea || ''; CNR.escopo = r.escopo || { livres: 'todos', daEmpresa: [], postoCondominios: [] }; CNR.nomes = r.nomes || {}; // v1.132
    try { faCfgGuardar(r); faInstGuardar(); } catch (e) {}
    CNR.estado = 'conectando'; if (CNR.grupo) cnrSelo('Banco novo · conectando…', '');""")
troca("""    if (!r || !r.ok || !r.canario) { CNR.estado = 'fora'; return; }""",
      """    if (!r || !r.ok || !r.canario) { CNR.estado = 'fora'; try { faCfgGuardar(null); } catch (e) {} return; }""")
troca("""  }).catch(function (e) { CNR.estado = 'falha'; CNR.erro = String((e && (e.code || e.message)) || e).slice(0, 60); cnrSelo('Banco novo · indisponível (o app segue pelo caminho de hoje)', 'erro'); cnrLog('falha', 0, 'cmp:conexao;erro:' + CNR.erro); });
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
  if (Date.now() < CNR.ate) return Promise.resolve();""",
"""  }).catch(function (e) { CNR.estado = 'falha'; CNR.erro = String((e && (e.code || e.message)) || e).slice(0, 60); if (CNR.grupo) cnrSelo('Banco novo · indisponível (o app segue pelo caminho de hoje)', 'erro'); cnrLog('falha', 0, 'cmp:conexao;erro:' + CNR.erro); });
}
/* v1.132: o app Firebase nasce uma vez; a sessão do banco fica guardada no aparelho (aberturas seguintes não esperam o motor) */
function cnrApp() {
  if (CNR.pApp) return CNR.pApp;
  var b = 'https://www.gstatic.com/firebasejs/' + CNR.VER + '/';
  CNR.pApp = Promise.all([import(b + 'firebase-app.js'), import(b + 'firebase-auth.js'), import(b + 'firebase-firestore.js')]).then(function (m) {
    var app = m[0].initializeApp(CNR.web, 'canario');
    CNR.A = m[1]; CNR.F = m[2]; CNR.auth = m[1].getAuth(app); CNR.db = m[2].getFirestore(app);
    if (CNR.web.emulador) { m[1].connectAuthEmulator(CNR.auth, 'http://127.0.0.1:9099', { disableWarnings: true }); m[2].connectFirestoreEmulator(CNR.db, '127.0.0.1', 8080); } // só no teste (o motor nunca manda)
    return new Promise(function (res) { var off = m[1].onAuthStateChanged(CNR.auth, function (u) { try { off(); } catch (e) {} res(u); }); });
  });
  CNR.pApp.catch(function () { CNR.pApp = null; });
  return CNR.pApp;
}
function cnrConectar() {
  return cnrApp().then(function (u) {
    if (u && u.uid === CNR.uid) return u;
    return CNR.A.signInWithCustomToken(CNR.auth, CNR.token);
  });
}
function cnrRenovar() {
  if (CNR.auth && CNR.auth.currentUser && CNR.auth.currentUser.uid === CNR.uid) return Promise.resolve(); // v1.132: o Firebase renova sozinho
  if (Date.now() < CNR.ate && CNR.token) return CNR.A.signInWithCustomToken(CNR.auth, CNR.token);""")
troca("""    var q = F.query(F.collection(CNR.db, 'tarefas'), F.where('ambienteId', '==', CNR.amb), F.where('modulo', '==', 'manutencao'), F.where('status', '==', 'aberta'));
    return F.getDocsFromServer(q);
  }).then(function (s) {
    var ms = Math.round(dspAgora() - t0), ban = {}, dif = [];
    s.docs.forEach(function (d) { var x = d.data(); ban[x.codigo || d.id] = x; });""",
"""    return faLer(CNR.escopo, true); // v1.132: consulta pelo escopo da pessoa (o banco não filtra sozinho)
  }).then(function (docs) {
    var ms = Math.round(dspAgora() - t0), ban = {}, dif = [], s = { size: 0 };
    docs.forEach(function (d) { var x = d.data(); ban[x.codigo || d.id] = x; }); s.size = Object.keys(ban).length;""")
troca("""    cnrSelo('Banco novo · não respondeu agora (o app segue pelo caminho de hoje)', 'erro'); cnrLog('falha', Math.round(dspAgora() - t0), 'cmp:lista;erro:' + CNR.erro);""",
      """    if (CNR.grupo) cnrSelo('Banco novo · não respondeu agora (o app segue pelo caminho de hoje)', 'erro'); cnrLog('falha', Math.round(dspAgora() - t0), 'cmp:lista;erro:' + CNR.erro);""")
troca("""function cnrMostrar() {
  var r = CNR.res,""", """function cnrMostrar() {
  if (!CNR.grupo) return; // v1.132: na Fase A, só o grupo do canário vê o selo; os demais só registram
  var r = CNR.res,""")

# ---- o bloco da Fase A
BLOCO = r"""
/* ================= v1.132 (Migração da Manutenção · M6 · Fase A): mostra primeiro, confirma depois =================
   Motor com BN_FASEA = 'mostrar': ao abrir, o app desenha na hora a última tela guardada no aparelho (só desta sessão,
   3 dias no máximo), troca as tarefas de Manutenção pelas abertas do banco novo e pede ao motor como sempre. Quando o motor
   responde, a tela passa a ser a dele (palavra final). Tarefa de Manutenção aberta: título, descrição e follow-ups pelo
   banco; botões quando o motor responde. Sem banco ou sem tela guardada: igual a hoje. Nada é gravado no banco. */
var FA = { k: 'faInst1', kc: 'faCfg1', t0: 0, det: null };
function faCfgLer() { try { var o = JSON.parse(localStorage.getItem(FA.kc) || 'null'); if (o && o.t === S.sessao && o.exp > Date.now()) return o; } catch (e) {} return null; }
function faCfgGuardar(r) {
  try {
    if (!r || !r.canario || !r.fasea) { localStorage.removeItem(FA.kc); localStorage.removeItem(FA.k); return; }
    localStorage.setItem(FA.kc, JSON.stringify({ t: S.sessao, fasea: r.fasea, escopo: r.escopo || null, nomes: r.nomes || {}, uid: r.uid, amb: r.ambienteId, web: r.web, grupo: r.grupo !== false, exp: Date.now() + 3 * 864e5 }));
  } catch (e) {}
}
function faInstGuardar() {
  var c = faCfgLer();
  try { if (!c || c.fasea !== 'mostrar' || !S.dados || !S.portal || S.dados.__inst || S.portal.termoLocal) return;
    var j = JSON.stringify({ t: S.sessao, em: Date.now(), portal: S.portal, dados: S.dados });
    if (j.length > 2500000) { localStorage.removeItem(FA.k); return; }
    localStorage.setItem(FA.k, j);
  } catch (e) { try { localStorage.removeItem(FA.k); } catch (x) {} }
}
function faInstLer() { try { var o = JSON.parse(localStorage.getItem(FA.k) || 'null'); if (o && o.t === S.sessao && Date.now() - o.em < 3 * 864e5 && o.dados && o.portal) return o; } catch (e) {} return null; }
function faLinha(lig) {
  var el = document.getElementById('faLinha');
  if (lig) { if (!el) { el = document.createElement('div'); el.id = 'faLinha'; el.className = 'fa-linha'; el.setAttribute('aria-hidden', 'true'); document.body.appendChild(el); } el.hidden = false; }
  else if (el) el.hidden = true;
}
function faAbrirInstantaneo() {
  var c = faCfgLer(); if (!c || c.fasea !== 'mostrar' || !c.escopo) return false;
  var o = faInstLer(); if (!o || o.portal.termoLocal) return false;
  FA.t0 = dspAgora();
  S.portal = o.portal; S.dados = o.dados; S.dados.__inst = true;
  CNR.uid = c.uid; CNR.amb = c.amb; CNR.web = c.web; CNR.escopo = c.escopo; CNR.nomes = c.nomes || {}; CNR.grupo = c.grupo; CNR.fasea = c.fasea;
  faLinha(true); abrirApp();
  var msInst = Math.round(dspAgora() - FA.t0);
  cnrApp().then(function (u) {
    if (!u || u.uid !== c.uid) throw new Error('sem-sessao-banco');
    return faLer(c.escopo, false);
  }).then(function (docs) {
    if (!S.dados || !S.dados.__inst) { cnrLog('ok', msInst, 'fa:inst;banco:tarde'); return; } // o motor chegou antes
    var n = faMesclar(docs); FA.msInst = msInst; FA.nBanco = n; FA.msBanco = Math.round(dspAgora() - FA.t0);
    cnrLog('ok', Math.round(dspAgora() - FA.t0), 'fa:inst;ms:' + msInst + ';banco:' + n);
  }).catch(function (e) { cnrLog('falha', msInst, 'fa:inst;erro:' + String((e && (e.code || e.message)) || e).slice(0, 60)); });
  return true;
}
function faDepoisMotor() { faLinha(false); faInstGuardar(); }
/** Consultas do jeito que a regra do banco aceita: ambiente inteiro, ou por condomínio (livre / só a empresa / o que o posto vê). */
function faConsultas(e) {
  var F = CNR.F, col = F.collection(CNR.db, 'tarefas'), qs = [];
  var base = function () { return [F.where('ambienteId', '==', CNR.amb), F.where('modulo', '==', 'manutencao'), F.where('status', '==', 'aberta')]; };
  var add = function (cs, emp) {
    for (var i = 0; i < (cs || []).length; i += 10) {
      var l = cs.slice(i, i + 10), f = base();
      f.push(l.length === 1 ? F.where('condominioId', '==', l[0]) : F.where('condominioId', 'in', l));
      if (emp) f.push(F.where('empresaId', '==', emp));
      qs.push(F.query.apply(null, [col].concat(f)));
    }
  };
  e = e || {};
  if (e.livres === 'todos') qs.push(F.query.apply(null, [col].concat(base())));
  else { add(e.livres); if (e.empresaId) add(e.daEmpresa, e.empresaId); add(e.postoCondominios); }
  return qs;
}
/** Lê todas as consultas (servidor; se uma for recusada, nada é usado) e junta sem repetir. */
function faLer(e, servidor) {
  var F = CNR.F, qs = faConsultas(e);
  if (!qs.length) return Promise.resolve([]);
  return Promise.all(qs.map(function (q) { return servidor ? F.getDocsFromServer(q) : F.getDocs(q); })).then(function (rs) {
    var vis = {}, out = [];
    rs.forEach(function (s) { s.docs.forEach(function (d) { if (!vis[d.id]) { vis[d.id] = 1; out.push(d); } }); });
    return out;
  });
}
function faCondo(b) { return String((b && b.condominioId) || '').replace(/^cnd_/i, '').toUpperCase(); }
/** Troca, na tela guardada, as tarefas de Manutenção pelas abertas do banco. Devolve quantas vieram do banco. */
function faMesclar(docs) {
  var ban = {}, vistos = {}, nova = [], condos = {};
  docs.forEach(function (d) { var x = d.data(); ban[x.codigo || d.id] = x; });
  ((S.dados && S.dados.condos) || []).forEach(function (c) { condos[c.codigo] = c; });
  (S.dados.tarefas || []).forEach(function (t) {
    if (!cnrEhMan(t)) { nova.push(t); return; }
    var b = ban[t.id]; if (!b) return; // concluída ou fora da vista: some
    vistos[t.id] = 1;
    var x = Object.assign({}, t);
    x.titulo = b.titulo || x.titulo; x.temDescricao = !!b.descricao; x.urgente = (b.prioridade || 0) > 0;
    if (x.urgente) x.posicao = b.prioridade || x.posicao;
    nova.push(x);
  });
  var cat = ((S.dados.catalogo || []).filter(function (c) { return norm(c.nome) === 'MANUTENCAO'; })[0]) || { nome: 'Manutenção' };
  Object.keys(ban).forEach(function (id) {
    if (vistos[id]) return;
    var b = ban[id], cod = faCondo(b); if (!condos[cod]) return;
    nova.push({ id: id, condo: cod, empresa: '', titulo: b.titulo || '', temDescricao: !!b.descricao, categoria: cat.nome, codigoCategoria: cat.codigo || '', fluxo: cat.fluxo || '',
      assunto: b.assuntoId || '', assuntoNome: '', bloco: (b.local && b.local.bloco) || '', unidade: (b.local && b.local.unidade) || '', fase: '', prazo: '',
      direcionado: 'Equipe', direcionadoNome: (b.direcionadoUid && CNR.nomes[b.direcionadoUid]) || 'Equipe', empresaRotulo: '', paraVoce: b.direcionadoUid === CNR.uid,
      urgente: (b.prioridade || 0) > 0, posicao: b.prioridade || 0, nObs: 0, nAntes: 0, nDurante: 0, nDepois: 0, nDocs: 0, provisorio: true });
  });
  S.dados.tarefas = nova;
  desenhar();
  return Object.keys(ban).length;
}
/* ---- tarefa aberta: prévia pelo banco ---- */
function faModoMostrar() { var c = faCfgLer(); return !!(c && c.fasea === 'mostrar' && CNR.F && CNR.db && CNR.auth && CNR.auth.currentUser); }
function faDetalhePrevia(id) {
  var tl = ((S.dados && S.dados.tarefas) || []).filter(function (x) { return x.id === id; })[0];
  if (!tl || !cnrEhMan(tl) || !faModoMostrar()) return;
  FA.det = { id: id, t0: dspAgora() };
  var F = CNR.F, ref = F.doc(CNR.db, 'tarefas', id);
  Promise.all([F.getDoc(ref), F.getDocs(F.collection(ref, 'followups')), F.getDocs(F.collection(ref, 'anexos'))]).then(function (r) {
    if (S.selId !== id || S.det || !FA.det || FA.det.id !== id || !r[0].exists()) return;
    var b = r[0].data(), c = ((S.dados.condos || []).filter(function (x) { return x.codigo === tl.condo; })[0]) || {};
    var fus = r[1].docs.map(function (d) { return d.data(); }).filter(function (f) { return !f.excluidoEm && f.tipo !== 'sistema'; })
      .sort(function (a, z) { return faMs(a.criadoEm) - faMs(z.criadoEm); });
    var nAnx = r[2].docs.filter(function (d) { return !d.data().excluidoEm; }).length;
    var h = '<div class="fa-prev" aria-busy="true"><h2>' + esc(b.titulo || tl.titulo) + '</h2>' +
      '<p class="fa-meta">' + esc(c.nome || tl.condo) + (tl.direcionadoNome ? ' · ' + esc(tl.direcionadoNome) : '') + '</p>' +
      (b.descricao ? '<p class="fa-desc">' + esc(b.descricao) + '</p>' : '') +
      '<div class="fa-acoes" aria-label="Carregando as ações"></div>' +
      (nAnx ? '<p class="fa-anx">' + nAnx + (nAnx === 1 ? ' foto ou anexo' : ' fotos e anexos') + ' · carregando</p>' : '') +
      fus.map(function (f) {
        return '<div class="fa-fu"><b>' + esc(CNR.nomes[f.autorUid] || (f.tipo === 'solucao' ? 'Solução' : 'Follow-up')) + '</b><small>' + esc(faQuando(f.criadoEm)) + '</small><p>' + esc(f.texto || '') + '</p></div>';
      }).join('') + '</div>';
    $('detalhe').innerHTML = cabDetalheVoltar() + h;
    faLinha(true);
    FA.det.prev = Math.round(dspAgora() - FA.det.t0);
  }).catch(function (e) { cnrLog('falha', 0, 'fa:tarefa;erro:' + String((e && (e.code || e.message)) || e).slice(0, 60)); });
}
function faDetalheConfirmado(id) {
  if (!FA.det || FA.det.id !== id) return;
  if (!recarregando) faLinha(false);
  if (FA.det.prev !== undefined) cnrLog('ok', FA.det.prev, 'fa:tarefa;motor:' + Math.round(dspAgora() - FA.det.t0));
  FA.det = null;
}
function faMs(x) { return x && x.toMillis ? x.toMillis() : (typeof x === 'number' ? x : (x ? Date.parse(x) || 0 : 0)); }
function faQuando(x) {
  var ms = faMs(x); if (!ms) return '';
  var d = new Date(ms), p = function (n) { return (n < 10 ? '0' : '') + n; };
  return p(d.getDate()) + '/' + p(d.getMonth() + 1) + ' ' + p(d.getHours()) + ':' + p(d.getMinutes());
}
"""
troca("/* ================= v1.123 (Migração da Manutenção · M6): travas do dia do corte =================",
      BLOCO.lstrip('\n') + "\n/* ================= v1.123 (Migração da Manutenção · M6): travas do dia do corte =================")

P.write_text(s, encoding='utf-8')
(P.parent / 'versao.json').write_text('{"versao": "1.132"}\n', encoding='utf-8')
print('ok · index.html sha256', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
