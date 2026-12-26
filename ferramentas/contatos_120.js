/* ---------- v1.120: unidade da base de Contatos na nova tarefa, Conferir e botões da ficha ---------- */
var NUS = { t: null, seq: 0, off: {}, res: null };
/* "AP72G" na base, "AP 72G" para quem lê. */
function nusRotulo(un) { return String(un || '').replace(/^AP(?=\d)/, 'AP '); }
/* Número (ou lote) como o campo Unidade da tarefa o guarda: AP72G com torre G → 72; Q4L72 → 72. */
function nusNumero(cod, u) {
  var un = String(u.unidade || ''), t = String(u.torre || ''), m;
  if (rotCondo(cod).unidade === 'Lote') { m = un.match(/L(\d+)$/); return m ? m[1] : un; }
  un = un.replace(/^AP/, '');
  if (t && un.slice(-t.length) === t) un = un.slice(0, -t.length);
  return un;
}
/* Torre (ou quadra) de uma unidade da ficha. */
function nusTorreDe(cod, un, id) {
  if (rotCondo(cod).unidade === 'Lote') { var m = String(un || '').match(/^Q(.+)L\d+$/); return m ? m[1] : ''; }
  return cntTorreDoId(id);
}
function nusTorreNorm(cod, t) {
  t = String(t || '').trim();
  if (rotCondo(cod).unidade === 'Lote') t = t.replace(/^q(uadra)?\.?\s*/i, '');
  t = t.toUpperCase().replace(/[^A-Z0-9]/g, '');
  return rotCondo(cod).unidade === 'Lote' ? t : t.replace(/^T(?=[A-Z0-9]{1,2}$)/, '');
}
function nusAgenda(raiz, ms) { clearTimeout(NUS.t); NUS.t = setTimeout(function () { nusBuscar(raiz); }, ms); }
function nusBuscar(raiz) {
  var box = raiz.querySelector('#novaUnidSug'), uEl = raiz.querySelector('#novaUnid');
  if (!box || !uEl) return;
  var cod = (S.nova || {}).condo, bEl = raiz.querySelector('#novaBloco');
  var q = uEl.value.replace(/[^0-9]/g, ''), tor = bEl ? bEl.value : '';
  if (!cod || (!q && !String(tor).trim()) || NUS.off[cod]) { box.innerHTML = ''; NUS.res = null; return; }
  var seq = ++NUS.seq;
  api('tarefas.unidadesBuscar', { codigo: cod, q: q, torre: nusTorreNorm(cod, tor) }).then(function (r) {
    if (seq !== NUS.seq || !raiz.contains(box)) return;
    if (!r || !r.ok) { if (r && r.codigo === 'NAO_AUTORIZADO') NUS.off[cod] = 1; box.innerHTML = ''; NUS.res = null; return; } // sem permissão ou base ainda não instalada: só digitação
    NUS.res = r; nusDesenhar(raiz, box, r, q, tor);
  }).catch(function () { box.innerHTML = ''; });
}
function nusPrevia(cod, f, q, t) {
  if (f.modo === 'LOTE') return t && q ? 'Q' + t + 'L' + q : '';
  if (f.modo === 'TORRES') return t && q ? 'AP ' + q + t : '';
  return q ? 'AP ' + q : '';
}
function nusDesenhar(raiz, box, r, q, tor) {
  var cod = S.nova.condo, f = r.formato || {}, un = r.unidades || [], t = nusTorreNorm(cod, tor), h = '';
  if (un.length) {
    h += '<p class="nus-rot">Na base de Contatos' + (r.total > un.length ? ' · primeiras ' + un.length + ' de ' + r.total : '') + '</p><div class="nus-lista" role="listbox" aria-label="Unidades da base de Contatos">' +
      un.map(function (u, i) {
        return '<button type="button" class="nus-op" role="option" aria-selected="false" data-nus="' + i + '"><b>' + esc(nusRotulo(u.unidade)) + '</b><span>' +
          (u.torre ? esc(f.rotuloTorre || 'Torre') + ' ' + esc(u.torre) + ' · ' : '') + (u.moradores ? u.moradores + (u.moradores > 1 ? ' moradores' : ' morador') : 'sem morador') + (u.conferida ? '' : ' · nova') + '</span></button>';
      }).join('') + '</div>';
  }
  var exato = !!q && un.some(function (u) { return nusNumero(cod, u) === q && (!f.usaTorre || String(u.torre).toUpperCase() === t); });
  var previa = nusPrevia(cod, f, q, t);
  if (r.podeCadastrar && q && !exato) {
    if (previa) h += '<button type="button" class="nus-cad" data-nus-cad="1">Não está na lista? Cadastrar <b>' + esc(nusRotulo(previa.replace(/ /g, ''))) + '</b> na base de Contatos</button>' +
      '<p class="nus-dica">Entra para conferência do Master. Você continua nesta tarefa.</p>';
    else if (f.usaTorre) h += '<p class="nus-dica">Informe ' + (f.modo === 'LOTE' ? 'a quadra' : 'a torre') + ' para cadastrar a unidade que não está na lista.</p>';
  }
  box.innerHTML = h;
}
function nusEscolher(raiz, u) {
  var cod = S.nova.condo, uEl = raiz.querySelector('#novaUnid'), bEl = raiz.querySelector('#novaBloco'), box = raiz.querySelector('#novaUnidSug');
  uEl.value = nusNumero(cod, u); S.nova.unidade = uEl.value;
  if (bEl) { bEl.value = u.torre || ''; S.nova.bloco = bEl.value; }
  tituloFinalNova(raiz);
  box.innerHTML = '<p class="nus-ok" role="status">' + IC.okAzul + '<span><b>' + esc(nusRotulo(u.unidade)) + '</b> da base de Contatos' + (u.conferida ? '' : ' · aguarda conferência') + '</span></p>';
}
function nusCadastrar(raiz, b) {
  var cod = S.nova.condo, uEl = raiz.querySelector('#novaUnid'), bEl = raiz.querySelector('#novaBloco'), box = raiz.querySelector('#novaUnidSug');
  var q = uEl.value.replace(/[^0-9]/g, ''), t = nusTorreNorm(cod, bEl ? bEl.value : '');
  return api('tarefas.unidadeCadastrar', { codigo: cod, torre: t, numero: q }).then(function (r) {
    if (!raiz.contains(box)) return;
    if (!r || !r.ok) { box.insertAdjacentHTML('beforeend', '<p class="cnt-erro" role="alert">' + esc((r && r.mensagem) || 'Não foi possível cadastrar a unidade.') + '</p>'); return; }
    nusEscolher(raiz, r.unidade);
    box.insertAdjacentHTML('beforeend', '<p class="nus-dica">' + (r.jaExistia ? 'Esta unidade já estava na base.' : 'Unidade cadastrada. O Master vai conferir.') + '</p>');
  });
}
/* Clique nas sugestões e no botão de cadastrar (dentro da janela "Nova tarefa"). */
function nusClique(raiz, e) {
  var op = e.target.closest('[data-nus]'), cad = e.target.closest('[data-nus-cad]');
  if (op && NUS.res) { var u = (NUS.res.unidades || [])[Number(op.getAttribute('data-nus'))]; if (u) nusEscolher(raiz, u); return true; }
  if (cad) { nusCadastrar(raiz, cad); return true; }
  return false;
}
/* ---------- Conferir (Master): unidades cadastradas pelo app ---------- */
function cntHtmlConferir() {
  var l = CNT.uc || []; if (!l.length) return '';
  return '<details class="cnt-uc" open><summary>Unidades novas para conferir · ' + l.length + '</summary><p class="cnt-nota">Cadastradas pelo posto ou pelo síndico, direto da tarefa. Confira se a torre e o número estão certos.</p><div class="cnt-lista">' +
    l.slice(0, 50).map(function (x) {
      return '<div class="cnt-card"><b>' + esc(nusRotulo(x.unidade)) + '</b><span class="cnt-sub">' + esc(x.condominio || cntNome(x.codigo)) + (x.torre ? ' · ' + (rotCondo(x.codigo).unidade === 'Lote' ? 'Quadra ' : 'Torre ') + esc(x.torre) : '') + ' · ' + esc(String(x.criadaEm || '').slice(0, 10).split('-').reverse().join('/')) + '</span>' +
        '<button type="button" class="bt-pil" data-cnt-conf="' + esc(x.id) + '">Conferido</button></div>';
    }).join('') + (l.length > 50 ? '<p class="cnt-nota">Mostrando 50 de ' + l.length + '.</p>' : '') + '</div></details>';
}
function cntCarregarConferir() {
  return api('contatos.unidadesParaConferir').then(function (r) { if (!$('cnt')) return; if (r && r.ok) { CNT.uc = r.unidades || []; cntDesenhar(); } });
}
function cntConferir(id, b) {
  return umaVez('cntConf' + id, b, 'Salvando…', function () { return api('contatos.conferirUnidade', { id: id }); }).then(function (r) {
    if (r && r.ok) { CNT.uc = (CNT.uc || []).filter(function (x) { return x.id !== id; }); cntDesenhar(); }
  });
}
/* ---------- Botões da ficha: abrir a tarefa já com a unidade ---------- */
function cntHtmlAcoesFicha(u) {
  return '<div class="cnt-acoes" role="group" aria-label="Abrir tarefa para esta unidade"><p class="cnt-rot">Abrir para ' + esc(nusRotulo(u.unidade)) + '</p>' +
    ['Ocorrência', 'Manutenção', 'Inspeção'].map(function (c) { return '<button type="button" class="bt-pil" data-cnt-nova="' + esc(c) + '">' + esc(c) + '</button>'; }).join('') + '</div>';
}
function cntNovaTarefa(cat) {
  var f = CNT.ficha, u = f && f.unidade; if (!u || !S.dados) { avisar('Abra as tarefas uma vez e tente de novo.', true); return; }
  var c = (typeof catalogoDaTela === 'function' ? catalogoDaTela() : []).filter(function (x) { return x.nome === cat; })[0];
  var op = { categoria: cat, condo: u.codigo };
  if (cat !== 'Inspeção') {
    op.bloco = nusTorreDe(u.codigo, u.unidade, u.id); op.unidade = nusNumero(u.codigo, { unidade: u.unidade, torre: op.bloco });
    if (c && !c.unidade) op.titulo = nusRotulo(u.unidade) + ' - ';
  }
  abrirNova(op);
}
