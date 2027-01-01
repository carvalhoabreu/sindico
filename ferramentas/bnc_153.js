/* ================= v1.153 (Migração da Manutenção · M6 · Fase B · lote 1, ação 2): concluir e reabrir gravam direto no banco =================
   Só para quem o motor põe no canário de gravação (portal.banco devolve gravar com 'concluir' e 'reabrir') e só em tarefa de
   Manutenção. Num lote só: o status da tarefa, a linha de histórico, o aviso da caixa de saída e, ao concluir, a solução. Em
   seguida o app avisa o motor (portal.bancoReagir), que leva à planilha, resolve os avisos e responde o resultado.
   Antes de o lote sair, qualquer dúvida (banco fora do ar, tarefa que ele não tem ou já em outro status) manda pelo caminho de
   hoje. O banco recusou: nada foi gravado, vai pelo caminho de hoje. O lote saiu e a resposta não voltou: fica guardado neste
   aparelho e é reenviado com o MESMO id (o banco aceita no máximo uma vez); nunca há segunda via pelo motor.
   O motor pode dizer depois que não valeu (já concluída por outra pessoa, aguardando inspeção): a tarefa volta à lista com o
   motivo, e a solução escrita fica no campo para não se perder. Nada aqui é fixo de uma empresa. */
var BNC = { k: 'bncPend1', pend: null, voando: {}, cut: {}, espera: {}, sol: {}, LENTO: 8000, LER_MS: 2500, DIAS: 3, DESF_MS: 30000 };
function bncLer() {
  if (BNC.pend) return BNC.pend;
  var l = []; try { l = JSON.parse(localStorage.getItem(BNC.k) || '[]'); } catch (e) { l = []; }
  var lim = Date.now() - BNC.DIAS * 864e5;
  BNC.pend = (Array.isArray(l) ? l : []).filter(function (p) { return p && p.doc && p.tarefa && p.u && (p.acao === 'concluir' || p.acao === 'reabrir') && p.em > lim; });
  return BNC.pend;
}
function bncSalvar() { try { if (BNC.pend && BNC.pend.length) localStorage.setItem(BNC.k, JSON.stringify(BNC.pend)); else localStorage.removeItem(BNC.k); } catch (e) {} }
function bncApagarTudo() { BNC.pend = []; BNC.sol = {}; BNC.espera = {}; try { localStorage.removeItem(BNC.k); } catch (e) {} }
function bncTirar(p) { var l = bncLer(), i = l.indexOf(p); if (i >= 0) { l.splice(i, 1); bncSalvar(); } }
function bncTemEnviando() { var eu = bngEu(); return bncLer().some(function (p) { return p.u === eu && p.estado === 'enviando'; }); }
function bncPode(t, acao) {
  if (!t || !cnrEhMan(t) || (CNR.gravar || []).indexOf(acao) < 0 || !bngPronto() || MIG.cod || navigator.onLine === false) return false;
  if (Date.now() - (CNR.gravarEm || 0) > 600000) bngRenovarLista(); // desligar o canário vale em até 10 min para quem está com o app aberto
  return true;
}
/* A tarefa que está sendo concluída por aqui não volta à lista enquanto o motor ainda não a recebeu (senão sumiria e voltaria). */
function bncEsconder() {
  var d = S.dados, eu = bngEu(); if (!d || !d.tarefas || !bncLer().length) return;
  var fora = {}; bncLer().forEach(function (p) { if (p.u === eu && p.acao === 'concluir' && p.estado !== 'parado') fora[p.tarefa] = 1; });
  d.tarefas = d.tarefas.filter(function (t) {
    if (!fora[t.id]) return true;
    var c = (d.condos || []).filter(function (x) { return x.codigo === t.condo; })[0]; if (c) c.pendentes = Math.max(0, c.pendentes - 1);
    return false;
  });
}
function bncLote(p) {
  var F = CNR.F, lote = F.writeBatch(CNR.db), fecha = p.acao === 'concluir', agora = F.serverTimestamp;
  lote.update(F.doc(CNR.db, 'tarefas', p.tarefa), { status: fecha ? 'concluida' : 'aberta', concluidoEm: fecha ? agora() : F.deleteField(), concluidoPor: fecha ? CNR.uid : F.deleteField(),
    atualizadoEm: agora(), reacao: 'pendente', ultimaMudancaId: p.doc });
  lote.set(F.doc(CNR.db, 'tarefas', p.tarefa, 'historico', p.doc), { em: agora(), campo: 'status', de: fecha ? 'aberta' : 'concluida', para: fecha ? 'concluida' : 'aberta', quem: CNR.uid });
  if (fecha) lote.set(F.doc(CNR.db, 'tarefas', p.tarefa, 'followups', p.doc), { ambienteId: p.amb, condominioId: p.cond, autor: CNR.uid, texto: p.texto, tipo: 'solucao', criadoEm: agora(), reacao: 'pendente' });
  lote.set(F.doc(CNR.db, 'saida', p.doc), { tarefaId: p.tarefa, tipo: 'tarefa_mudou', refId: p.doc, por: CNR.uid, em: agora(), estado: 'pendente' });
  return lote.commit();
}
/* O lote chegou? Pela própria tarefa; quem conclui e não vê concluídas não consegue mais ler a tarefa: aí quem responde é o motor. */
function bncChegou(p) {
  var F = CNR.F;
  return F.getDocFromServer(F.doc(CNR.db, 'tarefas', p.tarefa)).then(function (d) { return d.exists() && d.data().ultimaMudancaId === p.doc; }, function (e) {
    if (!/permission-denied/.test(bngCod(e))) throw e;
    return bncMotor(p).then(function (r) { if (!r || !r.ok) throw new Error('sem-resposta'); if (r.existe === false) return false; if (r.feito) return true; throw new Error('sem-resposta'); });
  });
}
function bncMotor(p) { return chamar({ fn: 'api', sessao: S.sessao, acao: 'portal.bancoReagir', dados: { id: p.doc } }); }

/* Começo comum: confere a tarefa no banco e manda. voltar(motivo) = caminho de hoje (nada saiu do aparelho). */
function bncMandar(p, tela) {
  var F = CNR.F, t0 = dspAgora(), quer = p.acao === 'concluir' ? 'aberta' : 'concluida';
  var voltar = function (motivo) { bncTirar(p); cnrLog('ok', Math.round(dspAgora() - t0), 'bng:volta;' + p.acao + ';' + motivo); tela.hoje(); };
  var limite = new Promise(function (res) { setTimeout(function () { res(null); }, BNC.LER_MS); });
  Promise.race([F.getDocFromServer(F.doc(CNR.db, 'tarefas', p.tarefa)), limite]).then(function (d) {
    if (!d) { voltar('tempo'); return; }
    var b = d.exists() ? d.data() : null;
    if (!b || b.modulo !== 'manutencao' || b.status !== quer || !b.ambienteId || !b.condominioId) { voltar(b ? 'estado' : 'sem-tarefa'); return; }
    p.amb = b.ambienteId; p.cond = b.condominioId; p.estado = 'enviando'; bncSalvar();
    bncEnviar(p, tela, t0, 0);
  }).catch(function (e) { voltar('leitura:' + bngCod(e)); });
}
function bncEnviar(p, tela, t0, n) {
  if (BNC.voando[p.doc] || bncLer().indexOf(p) < 0 || !bngPronto()) return;
  BNC.voando[p.doc] = 1; p.estado = 'enviando'; bncSalvar();
  var lento = setTimeout(function () { if (bncLer().indexOf(p) >= 0 && p.estado === 'enviando') avisar((p.acao === 'concluir' ? 'Ainda concluindo' : 'Ainda reabrindo') + '… a internet está lenta. Fica guardado neste aparelho e segue sozinho.'); }, BNC.LENTO);
  var feito = function () {
    p.estado = 'enviado'; bncSalvar(); if (t0) cnrLog('ok', Math.round(dspAgora() - t0), 'bng:' + p.acao + ';banco');
    bncCutucar(p, 0); if (tela && tela.pronto) tela.pronto();
  };
  bncLote(p).then(function () { clearTimeout(lento); delete BNC.voando[p.doc]; feito(); }, function (e) {
    clearTimeout(lento); delete BNC.voando[p.doc];
    var cod = bngCod(e), recusa = /permission-denied|invalid-argument|failed-precondition|not-found|unauthenticated|out-of-range/.test(cod);
    bncChegou(p).then(function (chegou) {
      if (chegou) { feito(); return; }
      if (recusa) { cnrLog('falha', t0 ? Math.round(dspAgora() - t0) : 0, 'bng:recusa;' + p.acao + ';' + cod); bncPeloMotor(p, tela); return; }
      bncDeNovo(p, tela, t0, n);
    }, function () { bncDeNovo(p, tela, t0, n); });
  });
}
function bncDeNovo(p, tela, t0, n) {
  if (n < 5) { setTimeout(function () { bncEnviar(p, tela, t0, n + 1); }, [3000, 8000, 20000, 45000, 90000][n]); return; }
  p.estado = 'parado'; bncSalvar(); if (tela && tela.fim) tela.fim(); // volta à vista; segue na próxima abertura ou quando o sinal voltar
  avisar((p.acao === 'concluir' ? 'A conclusão' : 'A reabertura') + ' de "' + p.titulo + '" ainda não foi enviada. Ela segue sozinha quando o sinal voltar.', true); recarregar();
}
/* O banco recusou (nada gravado): o mesmo pedido pelo caminho de hoje. Numa retomada não há tela: chama direto. */
function bncPeloMotor(p, tela) {
  bncTirar(p); if (tela && tela.hoje) { tela.hoje(); return; }
  api('tarefas.' + p.acao, p.acao === 'concluir' ? { id: p.tarefa, solucao: p.texto, desfecho: '' } : { id: p.tarefa }).then(function (r) {
    if (r.ignorado) return;
    if (!r.ok && !r.jaConcluida) { if (p.texto) BNC.sol[p.tarefa] = p.texto; avisar(r.mensagem, true); }
    recarregar();
  }).catch(function () {});
}
/* Cutucão: o motor leva à planilha e diz se valeu. Sem resposta, a rodada de 10 min faz o mesmo. */
function bncCutucar(p, n) {
  if (BNC.cut[p.doc] || !S.sessao) return; BNC.cut[p.doc] = 1;
  var t0 = dspAgora(), deNovo = function () { delete BNC.cut[p.doc]; if (n < 4) setTimeout(function () { if (bncLer().indexOf(p) >= 0) bncCutucar(p, n + 1); }, [4000, 15000, 45000, 120000][n]); };
  bncMotor(p).then(function (r) {
    if (r && !r.ok && r.codigo === 'SESSAO') { delete BNC.cut[p.doc]; return; }
    var m = r && r.ok && r.mudanca, res = m ? m.resultado : '';
    if (r && r.ok && r.existe === false) { delete BNC.cut[p.doc]; bncFim(p, false); return; } // não está no banco: a lista do motor é a verdade
    if (!res || res === 'pendente') { deNovo(); return; }
    delete BNC.cut[p.doc]; cnrLog('ok', Math.round(dspAgora() - t0), 'bng:' + p.acao + ';planilha;' + res);
    if (res === 'feito') { bncFim(p, true); return; }
    fecharConclusaoDe(p.tarefa);
    if (res === 'ja_concluida') avisar('Essa tarefa já tinha sido concluída' + (m.por ? ' por ' + m.por : '') + '.');
    else if (res === 'ja_aberta') avisar('Esta tarefa já estava aberta.');
    else { if (p.texto) BNC.sol[p.tarefa] = p.texto; avisar(m.mensagem || (p.acao === 'concluir' ? 'A tarefa não pôde ser concluída.' : 'A tarefa não pôde ser reaberta.'), true); }
    bncFim(p, false);
  }, deNovo);
}
function bncFim(p, valeu) {
  bncTirar(p); var e = BNC.espera[p.tarefa]; if (e && e.doc === p.doc) { e.res(valeu); if (!valeu) delete BNC.espera[p.tarefa]; }
  if (p.acao === 'reabrir' || !valeu) { invalidarConcluidas(); if (S.visao === 'concluidas') carregarConcluidas(); if (S.selId === p.tarefa) abrirTarefa(p.tarefa, true); recarregar(); }
}
/* Fecha a folha "Tarefa concluída" se ela ainda for desta tarefa (o motor disse que não valeu). */
function fecharConclusaoDe(id) { if (document.querySelector('.fc-corpo[data-tarefa="' + id + '"]')) fecharCamadas(); }

/* ---- concluir: chamada por concluir() já com a tarefa fora da lista ---- */
function bncConcluir(id, texto, titulo, hoje, pronto, fim) {
  var eu = bngEu(), velho = bncLer().filter(function (x) { return x.u === eu && x.tarefa === id; })[0];
  if (velho) bncTirar(velho); // um envio parado desta tarefa: se tiver chegado, o banco já diz "concluida" e segue pelo motor, que responde "já concluída"
  var p = { acao: 'concluir', u: eu, uid: CNR.uid, tarefa: id, doc: bngId(), texto: bngTexto(texto), titulo: String(titulo || '').slice(0, 80), em: Date.now(), estado: 'novo' };
  var e = { doc: p.doc }; e.p = new Promise(function (res) { e.res = res; }); BNC.espera[id] = e;
  bncLer().push(p); // entra na memória já: esconde a tarefa se a lista chegar no meio (só vai ao aparelho quando o lote sai)
  bncMandar(p, { hoje: function () { delete BNC.espera[id]; hoje(); }, pronto: pronto, fim: fim });
}
/* Desfazer: é do motor (tira a solução, devolve a urgência). Só depois que ele recebeu a conclusão. */
function bncDesfazer(id, desfaz) {
  var e = BNC.espera[id]; if (!e) return false;
  avisar('Desfazendo…');
  Promise.race([e.p, new Promise(function (res) { setTimeout(function () { res(null); }, BNC.DESF_MS); })]).then(function (valeu) {
    if (valeu) { delete BNC.espera[id]; desfaz(); return; }
    if (valeu === null) avisar('Não deu para desfazer agora: a internet está lenta. Para voltar atrás, é preciso reabrir a tarefa.', true);
  });
  return true;
}
/* ---- reabrir: a tela mostra a tarefa aberta assim que o banco confirma; as ações chegam com a resposta do motor ---- */
function bncReabrir(t, el, hoje) {
  if (emCurso['reabrir:' + t.id]) return;
  var p = { acao: 'reabrir', u: bngEu(), uid: CNR.uid, tarefa: t.id, doc: bngId(), titulo: String(t.titulo || '').slice(0, 80), em: Date.now(), estado: 'novo' };
  bncLer().push(p);
  umaVez('reabrir:' + t.id, el, 'Reabrindo…', function () {
    return new Promise(function (res) { bncMandar(p, { hoje: function () { res({ ok: false, hoje: true }); }, pronto: function () { res({ ok: true }); }, fim: function () { res({ ok: false }); } }); });
  }).then(function (r) {
    if (r.ignorado) return;
    if (r.hoje) { hoje(); return; }
    if (!r.ok) { if (S.det && S.det.id === t.id) desenharDetalhe(); return; }
    avisar('Tarefa reaberta');
    if (S.det && S.det.id === t.id && S.det.status !== 'Pendente') { S.det.status = 'Pendente'; S.det.concluidoPor = ''; S.det.concluidoEm = null; if (S.det.pode) S.det.pode.reabrir = false; desenharDetalhe(); }
  });
}
/* Ao conectar no banco e quando o sinal volta: termina o que ficou guardado. */
function bncRetomar() {
  var eu = bngEu(); if (!eu || !bngPronto()) return;
  bncLer().slice().forEach(function (p) {
    if (p.u !== eu || p.uid !== CNR.uid || BNC.voando[p.doc]) return;
    if (p.estado === 'enviado') { bncCutucar(p, 0); return; }
    if (p.estado !== 'enviando' && p.estado !== 'parado') return; // 'novo' = ainda conferindo nesta página
    bncChegou(p).then(function (chegou) {
      if (bncLer().indexOf(p) < 0 || BNC.voando[p.doc]) return;
      if (chegou) { p.estado = 'enviado'; bncSalvar(); bncCutucar(p, 0); } else bncEnviar(p, null, 0, 0);
      if (!$('app').hidden) desenhar();
    }, function () {});
  });
}
window.addEventListener('online', function () { try { bncRetomar(); } catch (e) {} });

