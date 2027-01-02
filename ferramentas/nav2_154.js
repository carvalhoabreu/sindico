/* ================= v1.154 (Navegação nova · N1d, preparação): medir, Criar direto e Roteiro =================
   Decisões do Willian de 01/01/2027, 19h59. Doc: claude/app-navegacao-nova-n1d-rascunho. Sem CSS, sem motor novo, sem chamada nova.
   1) MEDIR, nas duas navegações e sem nada na tela: toques e tempo até o formulário de criar abrir, tempo do formulário até a tarefa
      criada, e desistência. Vai pelo log de desempenho que já existe (evento "modulo", módulo "chamado"; mesmo código no lugar do
      e-mail; mesmo parâmetro "Log de desempenho"). NÃO guarda título, texto, condomínio, tarefa nem o que foi tocado.
      det: nav:1|2 (antiga|nova) ; pap:papel ; ori:de onde partiu ; cat:módulo ; forma:escrever|voz|midia ; t:toques ; s1:ms ; s2:ms
      Zera a contagem: voltar ao app, abrir uma tarefa, criar ou desistir, 1 min parado, toque fora da navegação.
   2) CRIAR DIRETO (só na navegação nova): no módulo em uso, quando só há "Escrever", o Criar abre o formulário no 1º toque.
      Outro módulo: "Trocar categoria" no formulário, ou tocar e segurar (como na N1b).
   3) ROTEIRO (só na navegação nova): quem hoje abre o app no Roteiro continua abrindo nele; o Início fica a 1 toque.
      Exceção (Willian, 01/01/2027, 21h16): quem é posto fixo no condomínio (papel equipeLocal) abre no Início, com Abrir chamado.
   Não edita nada do que existe: embrulha abrirNova, abrirDitado, abrirVideoTarefa, abrirTarefa, fecharCamadas, gravar, nav2Criar e nav2Aplicar. */
var NAVM = { n: 0, t0: 0, ult: 0, ori: '', f: null, adia: null };
var NAVM_NAV = '.barra-baixo, .coluna-icones, .lateral, #btMarca, #btNova, #cats, #camadas, #n2Ini, #n2Mod, #modHost .mod-cab';
var NAVM_ACOES = { 'tarefas.criar': 1, 'tarefas.ditar': 1, 'tarefas.video': 1, 'tarefas.insCriar': 1 };
var NAVM_PAPEIS = ['sindico', 'adjunto', 'colaborador', 'equipeLocal', 'gestor', 'lider', 'operador'];
function navmZera() { NAVM.n = 0; NAVM.t0 = 0; NAVM.ult = 0; NAVM.ori = ''; }
function navmConta() {
  var ag = Date.now();
  if (NAVM.ult && ag - NAVM.ult > 60000) navmZera();
  if (!NAVM.n) { NAVM.t0 = ag; NAVM.ori = modAtual === 'inicio' ? 'inicio' : modAtual !== 'tarefas' ? 'outro' : document.body.classList.contains('rot-on') ? 'roteiro' : 'lista'; }
  NAVM.n++; NAVM.ult = ag;
}
function navmModulo(nome) { // só nomes conhecidos (categoria criada pelo ambiente vira "outro")
  var n = norm(nome);
  return /^MANUTEN/.test(n) ? 'manutencao' : /OCORR/.test(n) ? 'ocorrencia' : /AQUISI/.test(n) ? 'aquisicoes' : /COTA|PEDIDO/.test(n) ? 'cotacao' : /INSPE/.test(n) ? 'inspecao' : 'outro';
}
function navmJanela(forma) { return !!$('camadas').querySelector(forma === 'escrever' ? '#formNova' : '.janela'); }
function navmAbriu(forma) {
  if (NAVM.adia) { clearTimeout(NAVM.adia); NAVM.adia = null; }
  if (NAVM.f) { NAVM.f.forma = forma; return; } // trocou a forma (voz → escrever): é o mesmo chamado
  var ag = Date.now(), vale = NAVM.n && ag - NAVM.ult <= 60000;
  NAVM.f = { t: vale ? NAVM.n : 0, t0: vale ? NAVM.t0 : ag, tf: ag, ori: (vale && NAVM.ori) || 'outro', nav: NAV2.on ? 2 : 1, forma: forma, env: 0 };
  navmZera();
}
function navmFim(res) {
  var f = NAVM.f; if (!f) return;
  NAVM.f = null; if (NAVM.adia) { clearTimeout(NAVM.adia); NAVM.adia = null; }
  navmZera();
  try {
    var ag = Date.now(), rd = dspRede(), ap = dspAparelho(), pap = (S.portal && S.portal.nav && S.portal.nav.papel) || '', R = f.forma === 'escrever' ? null : dtRegras();
    dspGuardar({ id: dspId(), ts: f.t0, ev: 'modulo', res: res, cli: ag - f.t0, srv: '', ch: '', by: '', fx: faixa(), vs: VERSAO_SITE, mod: 'chamado',
      rede: rd.rede, rtt: rd.rtt, dl: rd.dl, eco: rd.eco, so: ap.so, nav: ap.nav, inst: ap.inst,
      det: 'nav:' + f.nav + ';pap:' + (NAVM_PAPEIS.indexOf(pap) >= 0 ? pap : 'nd') + ';ori:' + f.ori + ';cat:' + navmModulo(R ? R.categoria : (S.nova && S.nova.cat)) + ';forma:' + f.forma +
        ';t:' + f.t + ';s1:' + (f.tf - f.t0) + ';s2:' + (ag - f.tf) });
  } catch (e) {}
}
window.addEventListener('click', function (e) { // 1 clique = 1 toque; window em captura: antes de qualquer botão do app
  try {
    if (!e.isTrusted || !S.sessao || NAVM.f || NAV2B.engole || !e.target || !e.target.closest) return;
    if (e.target.closest(NAVM_NAV)) navmConta(); else navmZera();
  } catch (x) {}
}, true);
document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible' && !NAVM.f) navmZera(); });
window.addEventListener('pagehide', function () { if (NAVM.f) navmFim('abandono'); });

var navmNovaBase = abrirNova;
abrirNova = function (opcoes) { // só o Criar de sempre: o que vem pronto de outro lugar (compartilhar, Conversas, duplicar) não entra na medida
  var livre = !opcoes || Object.keys(opcoes).every(function (k) { return k === 'categoria'; }), r = navmNovaBase.apply(this, arguments);
  try { if (!livre) { NAVM.f = null; navmZera(); } else if ($('formNova')) navmAbriu('escrever'); } catch (e) {}
  return r;
};
var navmDitBase = abrirDitado;
abrirDitado = function () { var r = navmDitBase.apply(this, arguments); try { if (!$('formNova') && navmJanela('voz')) navmAbriu('voz'); } catch (e) {} return r; };
var navmVidBase = abrirVideoTarefa;
abrirVideoTarefa = function () { var r = navmVidBase.apply(this, arguments); try { if (!$('formNova') && navmJanela('midia')) navmAbriu('midia'); } catch (e) {} return r; };
var navmTarBase = abrirTarefa;
abrirTarefa = function (id, silencioso) { if (!NAVM.f && !silencioso) navmZera(); return navmTarBase.apply(this, arguments); };
var navmFecBase = fecharCamadas;
fecharCamadas = function () {
  var r = navmFecBase.apply(this, arguments), f = NAVM.f;
  if (f && !f.env && !NAVM.adia) NAVM.adia = setTimeout(function () { NAVM.adia = null; if (NAVM.f === f && !f.env && !navmJanela(f.forma)) navmFim('abandono'); }, 500); // voz e mídia trocam de janela no meio
  return r;
};
var navmGravarBase = gravar;
gravar = function (acao) { // toda escrita passa por aqui; só observa a resposta; quem chamou recebe a mesma promessa
  var p = navmGravarBase.apply(this, arguments), f = NAVM.f;
  if (f && NAVM_ACOES[acao] && p && p.then) {
    f.env = 1;
    var fim = function (r) { f.env = 0; if (NAVM.f !== f) return; if (r && r.ok && r.aviso !== 'DUPLICADA') navmFim('ok'); else if (!navmJanela(f.forma)) navmFim('abandono'); };
    p.then(fim, function () { fim(null); });
  }
  return p;
};

/* ---- 2) Criar direto ---- */
var navmCriarBase = nav2Criar;
nav2Criar = function (outros) {
  if (outros && Date.now() - NAV2B.lpFez < 300 && Date.now() - NAVM.ult > 300) navmConta(); // tocar e segurar também é um toque
  if (!outros) {
    var aqui = nav2CriarAqui(nav2Onde()), ops = aqui ? nav2ComoCriar(aqui.nome) : [];
    if (ops.length === 1 && ops[0].k === 'escrever') { nav2Fazer('escrever', aqui.nome); return; }
  }
  return navmCriarBase.apply(this, arguments);
};

/* ---- 3) quem abre no Roteiro continua abrindo nele ---- */
var navmAplicarBase = nav2Aplicar;
nav2Aplicar = function () {
  try { if (NAV2C.primeira && !$('app').hidden && nav2Deve() && modAtual === 'tarefas' && rotAtivo() && nav2cNav().inicio !== 'local') NAV2C.primeira = false; } catch (e) {}
  return navmAplicarBase.apply(this, arguments);
};
