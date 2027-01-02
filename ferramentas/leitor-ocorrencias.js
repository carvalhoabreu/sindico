/* leitor-ocorrencias.js — Conversas (site 1.158, motor 1.25.0). Roda DENTRO da página inicial do eCondos ou da Nitidez (mesma plataforma), no navegador do síndico.
 * Só lê: abre cada ocorrência da lista "Ocorrências abertas" e fecha. Nunca responde, encerra, exclui, aprova nem muda nada lá.
 * Anexos: leva só o endereço de cada arquivo (foto, vídeo ou documento); o arquivo continua lá. Para vídeo e documento, abre a visualização e fecha.
 * As ocorrências vão direto desta aba para a aba do app (postMessage, só para o endereço do app). Fora dela só saem contagens.
 * Uso: ocoLeitor.ler({ desde: '2027-01-01', app: 'https://…/sindico/', condominio: 'Max Clube' }) → acompanhe ocoLeitor.estado(). Com algo para entregar aparece um botão
 * no alto da página; um clique de verdade nele abre o app (o navegador só deixa abrir janela com clique).
 * Guarda neste navegador só um código por ocorrência entregue, sem nome nem texto, para não abrir de novo no dia seguinte.
 */
(function () {
  if (window.ocoLeitor && window.ocoLeitor.estado().lendo) return;
  var S = { fase: 'parado', lendo: false, naLista: 0, desdeData: 0, jaEntregues: 0, abertas: 0, falhas: 0, listaCheia: false, erro: '', feito: null }, itens = [], cod = [], dest = '';
  var K = 'ocoLeitor:entregues', espera = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };
  var txt = function (e) { return e ? String(e.textContent || '').replace(/\s+/g, ' ').trim() : ''; };
  var MES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];
  var todos = function (s, d) { return Array.prototype.slice.call((d || document).querySelectorAll(s)); };
  async function ate(fn, ms) { for (var t = Date.now(); Date.now() - t < ms;) { var v = fn(); if (v) return v; await espera(200); } return null; }
  function hash(t) { for (var h = 5381, i = 0, g = 52711; i < t.length; i++) { h = (h * 33) ^ t.charCodeAt(i); g = (g * 31) ^ t.charCodeAt(i); } return (h >>> 0).toString(36) + (g >>> 0).toString(36); }
  function guardados() { try { return JSON.parse(localStorage.getItem(K) || '[]'); } catch (e) { return []; } }
  function bloco() { return todos('.pending-card').filter(function (c) { return /^Ocorrências abertas/.test(txt(c.querySelector('h4'))) && c.querySelector('.onboarding-card--pending-item'); })[0]; }
  function dia(t) { var m = /(\d{1,2}) de ([a-zç]+) de (\d{4})/i.exec(t), i = m ? MES.indexOf(m[2].toLowerCase()) : -1; return i < 0 ? '' : m[3] + '-' + ('0' + (i + 1)).slice(-2) + '-' + ('0' + m[1]).slice(-2); }
  function modal() { return document.querySelector('app-home-open-occurrence-modal'); }
  async function fechar() { var b = document.querySelector('modal-container .btn-close'); if (b) b.click(); return ate(function () { return !modal(); }, 6000); }

  /* anexos da ocorrência, sem os das mensagens nem o botão de enviar */
  function anexosLi(m) { return todos('ul.files-scroll > li', m).filter(function (li) { return !li.closest('.home-occurrence-chat-area') && !li.querySelector('upload-button') && li.querySelector('a, img'); }); }
  function certo(u) { u = String(u || '').split(/[?#]/)[0]; return /^https:\/\/files\.econdos\.com\.br\/./.test(u) ? u : ''; }
  function sairVisor() { var f = todos('.close-lightbox').filter(function (e) { return e.offsetParent; })[0]; if (f) f.click(); return !f; }
  async function arquivo(li) {
    var img = li && li.querySelector('img'), a = li && li.querySelector('a'), s = certo(img && img.src); if (!li) return '';
    if (/-thumbnail\.[a-z0-9]+$/i.test(s) && !li.querySelector('.play-icon')) return s.replace(/-thumbnail(\.[a-z0-9]+)$/i, '$1'); // foto: o original é o mesmo nome sem "-thumbnail"
    if (!a || a.getAttribute('href')) return '';
    a.click(); // só o próprio arquivo: Apagar e Encerrar ficam ao lado e nunca são tocados
    var u = await ate(function () { return todos('video, video source, .media-view a[href]').filter(function (e) { return e.tagName === 'SOURCE' || e.offsetParent; }).map(function (e) { return certo(e.src || e.href || e.currentSrc); }).filter(Boolean)[0]; }, 6000);
    if (!(await ate(sairVisor, 6000))) throw new Error('A visualização de um anexo não fechou.');
    await espera(200); return u || '';
  }

  async function abrir(el, x) {
    el.querySelector('.home-pending-item-row-hit').click();
    var m = await ate(function () { var d = modal(); return d && txt(d.querySelector('.home-occurrence-title')) && /\d{2}\/\d{2}\/\d{2,4} \d{2}:\d{2}/.test(txt(d)) ? d : null; }, 12000); if (!m) return null;
    await ate(function () { var d = modal(); return d && txt(d.querySelector('.home-occurrence-description')); }, 4000); await espera(300); m = modal(); if (!m) return null; // a página redesenha a janela quando o texto chega
    var de = m.querySelector('.home-occurrence-description'), mais = de && todos('.btn-link', de).filter(function (b) { return /^ver mais/i.test(txt(b)); })[0]; if (mais) { mais.click(); await espera(250); }
    var q = todos('.home-occurrence-meta-row', m).map(txt).map(function (t) { return /Aberta em.*?(\d{2}\/\d{2}\/\d{2,4} \d{2}:\d{2})/.exec(t); }).filter(Boolean)[0];
    var lis = anexosLi(m), arqs = []; for (var i = 0; i < Math.min(lis.length, 10); i++) { var u = await arquivo(anexosLi(modal())[i]); if (u) arqs.push({ u: u }); }
    return { condominio: x.condominio, unidade: x.unidade, autor: x.autor, quando: q ? q[1] : '', titulo: txt(m.querySelector('.home-occurrence-title')), texto: de ? (de.innerText.trim() || de.textContent).replace(/\n?\s*ver (mais|menos)\s*$/i, '').trim().slice(0, 6000) : '', anexos: lis.length, arquivos: arqs };
  }

  /* o bloco de ocorrências só existe quando o condomínio escolhido no alto usa ocorrências: troca para ele, lê e volta ao que estava */
  function noAlto() { return txt(document.querySelector('.condoname')); }
  async function trocar(nome) {
    if (noAlto().toUpperCase() === nome.toUpperCase()) return;
    var a = todos('a[data-testid^=navbar-user-condo]').filter(function (x) { return txt(x).toUpperCase() === nome.toUpperCase(); })[0]; if (!a) throw new Error('Não achei ' + nome + ' na lista de condomínios.');
    a.click(); if (!(await ate(function () { return noAlto().toUpperCase() === nome.toUpperCase(); }, 20000))) throw new Error('O condomínio não trocou.');
    await espera(4000);
  }
  async function rodar(o) {
    if (modal()) throw new Error('Há uma janela aberta na página. Feche e leia de novo.');
    var antes = noAlto(); if (!antes) throw new Error('Página sem acesso aberto. Entre no sistema e leia de novo.');
    if (o.condominio) { S.fase = 'escolhendo o condomínio'; await trocar(o.condominio); }
    try { await ler(o); } finally { if (noAlto() !== antes) await trocar(antes); }
  }
  async function ler(o) {
    var tudo = todos('button').filter(function (b) { return /^Filtrar pendências de todos/.test(txt(b)); })[0];
    if (tudo) { S.fase = 'juntando os condomínios'; tudo.click(); await espera(1500); await ate(function () { return !/Carregando pendências/.test(document.body.textContent); }, 60000); }
    else if (!todos('button').some(function (b) { return /^Filtrar apenas/.test(txt(b)); })) throw new Error('Não achei o filtro de todos os condomínios. Abra a página inicial.');
    S.fase = 'lendo a lista'; var b = await ate(bloco, 20000);
    if (!b) throw new Error('Sem a lista "Ocorrências abertas". Ela só aparece quando o condomínio escolhido no alto usa ocorrências.');
    var vis = guardados(), vez = {}, l = todos('.onboarding-card--pending-item', b).map(function (el) {
      var p = el.querySelector('p'), s = p && p.querySelector('span'), un = txt(s).replace(/^·\s*/, ''), x = { el: el, dia: dia(txt(p)), condominio: txt(el.querySelector('.pendency-condo-badge')), unidade: un, autor: txt(el.querySelector('.onboarding-card-meta')), titulo: txt(el.querySelector('h4')) };
      var c = hash([x.condominio, x.dia, x.unidade, x.autor, x.titulo].join('|')); vez[c] = (vez[c] || 0) + 1; x.cod = c + (vez[c] > 1 ? '-' + vez[c] : ''); return x;
    });
    S.naLista = l.length; if (l.some(function (x) { return !x.dia || !x.condominio || !x.titulo; })) throw new Error('A lista mudou de formato. Nada foi lido.');
    var novas = l.filter(function (x) { return x.dia >= o.desde; }); S.desdeData = novas.length; S.listaCheia = !!l.length && novas.length === l.length;
    novas = novas.filter(function (x) { return vis.indexOf(x.cod) < 0; }); S.jaEntregues = S.desdeData - novas.length;
    for (var i = 0; i < novas.length; i++) {
      S.fase = 'abrindo ' + (i + 1) + ' de ' + novas.length; var r = null; try { r = await abrir(novas[i].el, novas[i]); } catch (e) { r = null; }
      if (!(await fechar())) throw new Error('Uma ocorrência não fechou. Parei para não mexer em nada.');
      if (r && r.quando) { itens.push(r); cod.push(novas[i].cod); S.abertas++; } else S.falhas++;
    }
    if (!itens.length) { S.fase = 'pronto'; return; }
    S.resumo = { comTexto: itens.filter(function (x) { return x.texto; }).length, comUnidade: itens.filter(function (x) { return x.unidade; }).length, comAutor: itens.filter(function (x) { return x.autor; }).length, anexos: itens.reduce(function (t, x) { return t + x.anexos; }, 0), arquivos: itens.reduce(function (t, x) { return t + x.arquivos.length; }, 0), condominios: itens.map(function (x) { return x.condominio; }).filter(function (x, i, l) { return l.indexOf(x) === i; }) };
    botao(o); S.fase = 'esperando o clique para entregar';
  }
  function botao(o) {
    var v = document.getElementById('ocoBt'); if (v) v.remove();
    var b = document.createElement('button'); b.id = 'ocoBt'; b.type = 'button'; b.textContent = 'Entregar ' + itens.length + ' ao app Síndico';
    b.style.cssText = 'position:fixed;top:12px;left:50%;transform:translateX(-50%);z-index:2147483647;padding:12px 20px;border:1px solid #C9A46A;border-radius:10px;background:#0F2646;color:#fff;font:600 15px sans-serif;cursor:pointer';
    b.addEventListener('click', function () {
      var w = window.open(dest + '?m=conversas&receber=' + o.canal, 'ocoApp'), org = new URL(dest).origin, prazo;
      if (!w) { S.erro = 'O navegador bloqueou a janela do app.'; return; }
      b.remove(); S.fase = 'entregando';
      var ouve = function (e) {
        if (e.source !== w || e.origin !== org || !e.data) return;
        if (e.data.t === 'cnv-pronto') w.postMessage({ t: 'cnv-itens', itens: itens }, org);
        if (e.data.t !== 'cnv-feito') return;
        fim(); S.feito = e.data.feito || null; if (!e.data.ok) { S.erro = e.data.mensagem || 'O app não recebeu.'; S.fase = 'falhou'; return; }
        if (S.feito && !S.feito.falhas) { try { localStorage.setItem(K, JSON.stringify(guardados().concat(cod).slice(-1000))); } catch (x) {} }
        itens = []; S.fase = 'pronto';
      }, fim = function () { clearTimeout(prazo); window.removeEventListener('message', ouve); };
      prazo = setTimeout(function () { fim(); S.erro = 'O app não respondeu. Confira se ele está com acesso aberto neste navegador.'; S.fase = 'falhou'; }, 180000);
      window.addEventListener('message', ouve);
    });
    document.body.appendChild(b);
  }
  window.ocoLeitor = {
    ler: function (o) {
      if (S.lendo) return 'já está lendo';
      var canal = { 'app.econdos.com.br': 'econdos', 'app.nitidezsecurity.com.br': 'nitidez' }[location.hostname] || (o && o.canal); dest = String(o && o.app || '');
      if (!canal || !/^\d{4}-\d{2}-\d{2}$/.test(o.desde || '') || !/^https?:\/\/[^?#]+\/$/.test(dest)) return 'faltam desde e app';
      itens = []; cod = []; S.lendo = true; S.erro = ''; S.feito = null; S.resumo = null; S.abertas = S.falhas = S.naLista = S.desdeData = S.jaEntregues = 0;
      rodar({ desde: o.desde, canal: canal, condominio: o.condominio || '' }).catch(function (e) { S.erro = e.message; S.fase = 'falhou'; }).then(function () { S.lendo = false; }); return 'lendo';
    },
    estado: function () { return JSON.parse(JSON.stringify(S)); }
  };
})();
