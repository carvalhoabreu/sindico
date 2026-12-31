/* ================= v1.147 (Migração da Manutenção · M6 · Fase B · lote 1): o follow-up simples grava direto no banco =================
   Só para quem o motor põe no canário de gravação (portal.banco devolve gravar: ['followup']), em tarefa de Manutenção,
   sem foto ou arquivo no clipe e sem pessoas chamadas. O app grava no banco novo, num lote só, o follow-up e o aviso da
   caixa de saída; o follow-up aparece na hora ("Enviando…" até o banco confirmar). Em seguida avisa o motor
   (portal.bancoReagir), que leva à planilha, dispara os avisos de sempre e devolve o número OBS- e a janela para excluir.
   Antes de enviar, se o banco não estiver à mão (sem conexão com ele, tarefa que ele não tem ou não está aberta), o
   follow-up vai pelo caminho de hoje. Recusa do banco: nada foi gravado, então vai pelo caminho de hoje também. Depois que
   o lote saiu do aparelho sem resposta, NÃO há segunda via pelo motor (duplicaria): fica guardado neste aparelho e é
   reenviado com o MESMO id (no máximo uma vez no banco) até o banco confirmar. Nada aqui é fixo de uma empresa. */
var BNG = { k: 'bngPend1', pend: null, emCurso: {}, voando: {}, cut: {}, LENTO: 8000, LER_MS: 2500, DIAS: 3, CASA_MS: 900000, renovando: false };
function bngEu() { return String((S.portal && S.portal.usuario && S.portal.usuario.email) || '').toLowerCase(); }
function bngLer() {
  if (BNG.pend) return BNG.pend;
  var l = []; try { l = JSON.parse(localStorage.getItem(BNG.k) || '[]'); } catch (e) { l = []; }
  var lim = Date.now() - BNG.DIAS * 864e5;
  BNG.pend = (Array.isArray(l) ? l : []).filter(function (p) { return p && p.doc && p.tarefa && p.u && typeof p.texto === 'string' && p.em > lim; });
  return BNG.pend;
}
function bngSalvar() { try { if (BNG.pend && BNG.pend.length) localStorage.setItem(BNG.k, JSON.stringify(BNG.pend)); else localStorage.removeItem(BNG.k); } catch (e) {} }
function bngApagarTudo() { BNG.pend = []; try { localStorage.removeItem(BNG.k); } catch (e) {} }
function bngTirar(p) { var l = bngLer(), i = l.indexOf(p); if (i >= 0) { l.splice(i, 1); bngSalvar(); } }
function bngTemEnviando() { var eu = bngEu(); return bngLer().some(function (p) { return p.u === eu && p.estado === 'enviando'; }); }
function bngId() {
  var a = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789', s = '', b = null, i;
  try { b = new Uint8Array(20); crypto.getRandomValues(b); } catch (e) { b = null; }
  for (i = 0; i < 20; i++) s += a.charAt(b ? b[i] % 62 : Math.floor(Math.random() * 62));
  return s;
}
/* O mesmo acerto de texto que o motor faz ao gravar (quebras de linha, caracteres de controle, 1.000 caracteres). */
function bngTexto(v) {
  return String(v == null ? '' : v).replace(/\r\n?/g, '\n').replace(/[\u0000-\u0009\u000B-\u001F\u007F]/g, ' ').replace(/\n{3,}/g, '\n\n').trim().slice(0, 1000).trim();
}
function bngCod(e) { return String((e && (e.code || e.message)) || e).slice(0, 40); }
function bngPronto() { return CNR.estado === 'pronto' && !!(CNR.F && CNR.db && CNR.auth && CNR.auth.currentUser && CNR.auth.currentUser.uid === CNR.uid); }
/* Este follow-up pode ir direto ao banco? (quem decide quem está no canário é o motor; aqui só as condições do aparelho) */
function bngPode(t) {
  if (!t || !cnrEhMan(t) || !(t.pode && t.pode.observar)) return false;
  if ((CNR.gravar || []).indexOf('followup') < 0 || !bngPronto() || MIG.cod || navigator.onLine === false) return false;
  if (Date.now() - (CNR.gravarEm || 0) > 600000) bngRenovarLista(); // desligar o canário vale em até 10 min para quem está com o app aberto
  return true;
}
function bngRenovarLista() {
  if (BNG.renovando) return; BNG.renovando = true;
  api('portal.banco').then(function (r) { if (r && r.ok) { CNR.gravar = r.canario ? (r.gravar || []) : []; CNR.gravarEm = Date.now(); } })
    .catch(function () {}).then(function () { BNG.renovando = false; });
}
/* O lote: follow-up + aviso da caixa de saída, com o mesmo id (é o que as regras do banco exigem). */
function bngLote(p) {
  var F = CNR.F, lote = F.writeBatch(CNR.db);
  lote.set(F.doc(CNR.db, 'tarefas', p.tarefa, 'followups', p.doc), { ambienteId: p.amb, condominioId: p.cond, autor: CNR.uid, texto: p.texto, criadoEm: F.serverTimestamp(), reacao: 'pendente' });
  lote.set(F.doc(CNR.db, 'saida', p.doc), { tarefaId: p.tarefa, tipo: 'followup', refId: p.doc, por: CNR.uid, em: F.serverTimestamp(), estado: 'pendente' });
  return lote.commit();
}
function bngChegou(p) { var F = CNR.F; return F.getDocFromServer(F.doc(CNR.db, 'tarefas', p.tarefa, 'followups', p.doc)).then(function (d) { return d.exists(); }); }

function bngComentar(id, texto) {
  texto = bngTexto(texto);
  var chave = id + '|' + texto; if (!texto || BNG.emCurso[chave]) return; // clique duplo: o primeiro já está a caminho
  BNG.emCurso[chave] = 1;
  var el = $('txtObs'), bt = document.querySelector('[data-acao="enviarObs"]'), solta = ocupar(bt, 'Enviando…'), t0 = dspAgora();
  if (el) el.disabled = true;
  var fim = function (ok) { delete BNG.emCurso[chave]; solta(ok === true); var e2 = $('txtObs'); if (e2) e2.disabled = false; };
  var voltar = function (motivo) { fim(false); cnrLog('ok', Math.round(dspAgora() - t0), 'bng:volta;' + motivo); enviarObsMotor(id, texto, null, []); };
  var F = CNR.F, limite = new Promise(function (res) { setTimeout(function () { res(null); }, BNG.LER_MS); });
  Promise.race([F.getDocFromServer(F.doc(CNR.db, 'tarefas', id)), limite]).then(function (d) {
    if (!d) { voltar('tempo'); return; }
    var b = d.exists() ? d.data() : null;
    if (!b || b.modulo !== 'manutencao' || b.status !== 'aberta' || !b.ambienteId || !b.condominioId) { voltar(b ? 'estado' : 'sem-tarefa'); return; }
    // ja: follow-ups meus com o MESMO texto que o motor já mostrava antes deste (não são este; ver bngLista)
    var ja = S.det && S.det.id === id ? (S.det.observacoes || []).filter(function (o) { return o.minha && String(o.texto) === texto; }).map(function (o) { return o.id; }) : [];
    var p = { u: bngEu(), uid: CNR.uid, tarefa: id, doc: bngId(), amb: b.ambienteId, cond: b.condominioId, texto: texto, em: Date.now(), estado: 'enviando', ja: ja };
    bngLer().push(p); bngSalvar();
    S.rascunhoObs[id] = ''; fim(false); // sem o ✓ de "Salvo": o follow-up aparece na lista marcado "Enviando…" até o banco confirmar
    if (S.det && S.det.id === id) desenharDetalhe(); // aparece na hora, marcado "Enviando…"
    bngEnviar(p, t0, 0);
  }).catch(function (e) { voltar('leitura:' + bngCod(e)); });
}
function bngEnviar(p, t0, n) {
  if (BNG.voando[p.doc] || bngLer().indexOf(p) < 0) return;
  if (!bngPronto()) return; // sem sessão no banco agora: bngRetomar tenta de novo quando ela voltar
  BNG.voando[p.doc] = 1;
  var lento = setTimeout(function () {
    if (p.estado === 'enviando' && bngLer().indexOf(p) >= 0) avisar('Ainda enviando o follow-up… a internet está lenta. Ele fica guardado neste aparelho e segue sozinho.');
  }, BNG.LENTO);
  var feito = function () {
    p.estado = 'enviado'; bngSalvar();
    if (t0) cnrLog('ok', Math.round(dspAgora() - t0), 'bng:fu;banco');
    bngMarcar(p); bngCutucar(p, 0);
  };
  bngLote(p).then(function () { clearTimeout(lento); delete BNG.voando[p.doc]; feito(); }, function (e) {
    clearTimeout(lento); delete BNG.voando[p.doc];
    var cod = bngCod(e), recusa = /permission-denied|invalid-argument|failed-precondition|not-found|unauthenticated|out-of-range/.test(cod);
    bngChegou(p).then(function (chegou) {
      if (chegou) { feito(); return; } // a resposta se perdeu, mas o lote entrou (ou é um reenvio do mesmo id)
      if (recusa) { cnrLog('falha', t0 ? Math.round(dspAgora() - t0) : 0, 'bng:recusa;' + cod); bngPeloMotor(p); return; } // o banco recusou: nada foi gravado, vai pelo caminho de hoje
      bngDeNovo(p, t0, n);
    }, function () { bngDeNovo(p, t0, n); });
  });
}
function bngDeNovo(p, t0, n) { if (n < 5) setTimeout(function () { bngEnviar(p, t0, n + 1); }, [3000, 8000, 20000, 45000, 90000][n]); } // depois disso, na próxima abertura ou quando o sinal voltar
/* O banco recusou (nada gravado): o mesmo texto segue pelo caminho de hoje. Se o motor também recusar, fica na tela como "não enviado". */
function bngPeloMotor(p) {
  p.estado = 'motor'; bngSalvar(); bngMarcar(p);
  api('tarefas.observar', { id: p.tarefa, texto: p.texto }).then(function (r) {
    if (r.ignorado) return;
    if (!r.ok) { p.estado = 'falhou'; p.msg = String(r.mensagem || '').slice(0, 200); bngSalvar(); bngMarcar(p); avisar(r.mensagem, true); return; }
    bngConcluir(p, r.observacao);
  }).catch(function () { p.estado = 'falhou'; bngSalvar(); bngMarcar(p); });
}
function bngTentar(doc) {
  var p = bngLer().filter(function (x) { return x.doc === doc && x.u === bngEu(); })[0];
  if (p && p.estado === 'falhou') bngPeloMotor(p);
}
function bngDescartar(doc) {
  var p = bngLer().filter(function (x) { return x.doc === doc && x.u === bngEu(); })[0];
  if (!p || p.estado !== 'falhou') return;
  if (S.det && S.det.id === p.tarefa && !String(S.rascunhoObs[p.tarefa] || '').trim()) S.rascunhoObs[p.tarefa] = p.texto; // o texto volta ao campo, se ele estiver vazio
  bngTirar(p); if (S.det && S.det.id === p.tarefa) desenharDetalhe();
}
/* Cutucão: o motor reage, espelha na planilha e devolve o follow-up com o número OBS-. Se não vier, a rodada de 10 min
   faz o mesmo e a tela acerta na próxima vez que a tarefa for lida do motor (bngLista casa pelo texto e pela hora). */
function bngCutucar(p, n) {
  if (BNG.cut[p.doc] || !S.sessao) return; BNG.cut[p.doc] = 1;
  var t0 = dspAgora();
  chamar({ fn: 'api', sessao: S.sessao, acao: 'portal.bancoReagir', dados: { id: p.doc } }).then(function (r) {
    delete BNG.cut[p.doc];
    if (r && r.ok && r.observacao && r.observacao.id) { cnrLog('ok', Math.round(dspAgora() - t0), 'bng:fu;planilha'); bngConcluir(p, r.observacao); return; }
    if (r && !r.ok && r.codigo === 'SESSAO') return;
    if (n < 3) setTimeout(function () { if (bngLer().indexOf(p) >= 0) bngCutucar(p, n + 1); }, [15000, 45000, 120000][n]);
  }, function () { delete BNG.cut[p.doc]; });
}
/* O follow-up já tem número: sai da lista deste aparelho e entra na tarefa aberta como qualquer outro. */
function bngConcluir(p, o) {
  bngTirar(p);
  if (o && o.id) { var outros = bngLer().filter(function (x) { return x.tarefa === p.tarefa && x.texto === p.texto; }); // outro follow-up igual ainda a caminho: este número não é o dele
    if (outros.length) { outros.forEach(function (x) { x.ja = (x.ja || []).concat([o.id]); }); bngSalvar(); } }
  if (S.det && S.det.id === p.tarefa && o && o.id) {
    if (!(S.det.observacoes || []).some(function (x) { return x.id === o.id; })) S.det.observacoes = (S.det.observacoes || []).concat([o]);
    var el = document.querySelector('[data-obs="bn-' + p.doc + '"]'), campo = $('txtObs');
    if (el && campo && (document.activeElement === campo || String(campo.value || '').trim())) { // a pessoa está escrevendo o próximo: troca só este follow-up, sem redesenhar a tela
      el.setAttribute('data-obs', o.id); el.classList.remove('bng-env');
      var selo = el.querySelector('.bng-est'); if (selo) selo.remove();
      if (o.podeExcluir && !el.querySelector('.obs-excluir')) {
        var b = document.createElement('button'); b.className = 'obs-excluir'; b.setAttribute('data-excluirobs', o.id);
        b.textContent = o.excluirAte ? 'Excluir (até ' + horaSP(new Date(o.excluirAte)) + ')' : 'Excluir';
        el.querySelector('.obs-caixa').appendChild(b);
      }
    } else desenharDetalhe();
  }
  recarregar();
}
/* Atualiza na tela o estado de um follow-up guardado (sem redesenhar a tarefa enquanto a pessoa escreve). */
function bngMarcar(p) {
  if (!S.det || S.det.id !== p.tarefa) return;
  var el = document.querySelector('[data-obs="bn-' + p.doc + '"]'), campo = $('txtObs');
  if (el && p.estado !== 'falhou' && campo && (document.activeElement === campo || String(campo.value || '').trim())) {
    el.classList.toggle('bng-env', p.estado !== 'enviado');
    var selo = el.querySelector('.bng-est'); if (selo && p.estado === 'enviado') selo.remove();
    return;
  }
  desenharDetalhe();
}
function bngSelo(o) {
  if (o.bng === 'enviado') return '';
  if (o.bng === 'falhou') return '<span class="obs-aviso bng-est falhou" role="status">Não foi enviado' + (o.bngMsg ? ': ' + esc(o.bngMsg) : '.') + '</span>' +
    '<span class="bng-acoes"><button type="button" class="bt-link" data-bngtentar="' + esc(o.bngDoc) + '">Tentar de novo</button><button type="button" class="bt-link" data-bngdescartar="' + esc(o.bngDoc) + '">Descartar</button></span>';
  return '<span class="obs-aviso bng-est" role="status">Enviando…</span>';
}
/* Follow-ups da tarefa para desenhar: os do motor + os deste aparelho que o motor ainda não mostrou. Quando o motor passa a
   mostrar um deles (mesmo texto, desta pessoa, hora próxima, e que o motor NÃO mostrava antes de ele ser escrito), ele sai
   da lista do aparelho: não some e volta, nem duplica. O que ainda está "enviando" nunca sai por aqui (só o banco confirma). */
function bngLista(t) {
  var obs = t.observacoes || [], eu = bngEu();
  var meus = bngLer().filter(function (p) { return p.tarefa === t.id && p.u === eu; });
  if (!meus.length) return obs;
  var usados = {}, fica = [], mudou = false;
  meus.forEach(function (p) {
    var par = p.estado === 'enviando' ? null : obs.filter(function (o) { return !usados[o.id] && (p.ja || []).indexOf(o.id) < 0 && o.minha && !o.tipo && String(o.texto) === p.texto && Math.abs(Date.parse(o.em) - p.em) < BNG.CASA_MS; })[0];
    if (par) { usados[par.id] = 1; bngLer().splice(bngLer().indexOf(p), 1); mudou = true; } else fica.push(p);
  });
  if (mudou) bngSalvar();
  if (!fica.length) return obs;
  var nome = (S.portal && S.portal.usuario && S.portal.usuario.nome) || 'Você';
  return obs.concat(fica.map(function (p) {
    return { id: 'bn-' + p.doc, tipo: '', autor: nome, minha: true, em: new Date(p.em).toISOString(), texto: p.texto, excluida: false, podeExcluir: false, bng: p.estado, bngDoc: p.doc, bngMsg: p.msg || '' };
  })).sort(function (a, z) { return (Date.parse(a.em) || 0) - (Date.parse(z.em) || 0); });
}
/* Ao conectar no banco (abertura do app) e quando o sinal volta: termina o que ficou guardado. */
function bngRetomar() {
  var eu = bngEu(); if (!eu || !bngPronto()) return;
  bngLer().slice().forEach(function (p) {
    if (p.u !== eu || p.uid !== CNR.uid) return;
    if (p.estado === 'enviado') { bngCutucar(p, 0); return; }
    if (p.estado === 'motor') { p.estado = 'falhou'; bngSalvar(); return; } // a página fechou com o envio pelo motor no meio: se entrou, bngLista tira ao ler a tarefa; se não, fica o "Tentar de novo"
    if (p.estado !== 'enviando' || BNG.voando[p.doc]) return;
    bngChegou(p).then(function (chegou) {
      if (bngLer().indexOf(p) < 0) return;
      if (chegou) { p.estado = 'enviado'; bngSalvar(); bngMarcar(p); bngCutucar(p, 0); } else bngEnviar(p, 0, 0);
    }, function () {});
  });
}
window.addEventListener('online', function () { try { bngRetomar(); } catch (e) {} });
document.addEventListener('click', function (e) {
  var b = e.target && e.target.closest ? e.target.closest('[data-bngtentar],[data-bngdescartar]') : null; if (!b) return;
  if (b.hasAttribute('data-bngtentar')) bngTentar(b.getAttribute('data-bngtentar')); else bngDescartar(b.getAttribute('data-bngdescartar'));
});

