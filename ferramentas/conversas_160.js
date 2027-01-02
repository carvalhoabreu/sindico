/* ================= v1.160: Conversas em tela ampla (computador) =================
   Pedido do Willian Carvalho, 02/01/2027. Atrás do MESMO interruptor da navegação nova (NAV2.on). Só site.
   Em Conversas, na faixa computador, o cabeçalho do app sai e os botões DE VERDADE (marca, sininho, conta) mudam para
   o menu lateral; ao sair do módulo, estreitar a janela ou desligar a navegação nova, voltam ao cabeçalho.
   São os mesmos elementos: id, contador e ações não mudam. O menu lateral fica aberto ou recolhido como a pessoa deixou.
   O tamanho de tela vai para o menu da foto enquanto o cabeçalho está fora. Janela separada (cnv-solta) não muda. */
function cnlDeve() { return NAV2.on && modAtual === 'conversas' && faixa() === 'computador' && !cnvSolta() && !$('app').hidden; }
function cnlOn() { return document.body.classList.contains('cnl'); }
function cnlAjustar() {
  var deve = cnlDeve(); if (deve === cnlOn()) return;
  var topo = document.querySelector('.topo'), lat = document.querySelector('.lateral'), marca = $('btMarca'), sino = $('btSino'), conta = $('btPerfil'), rec = $('btLateral');
  if (!topo || !lat || !marca || !sino || !conta || !rec) return;
  var foco = document.activeElement, a, p;
  if ($('camadas').querySelector('.menu')) fecharCamadas(); // menu aberto perderia a âncora
  if (deve) {
    a = document.createElement('div'); a.id = 'cnlAlto'; p = document.createElement('div'); p.id = 'cnlPe';
    marca.insertAdjacentHTML('afterbegin', '<span class="cnl-simb" aria-hidden="true"><img src="simbolo.png" alt="" width="35" height="34"></span>');
    sino.insertBefore(cnlRot('Avisos'), $('seloSino'));
    a.appendChild(marca); p.appendChild(sino); p.appendChild(conta);
    lat.insertBefore(a, lat.firstChild); lat.insertBefore(p, rec);
  } else {
    Array.prototype.forEach.call(document.querySelectorAll('.cnl-simb,.cnl-rot'), function (x) { x.remove(); });
    topo.insertBefore(marca, topo.firstChild); topo.appendChild(sino); topo.appendChild(conta);
    ['cnlAlto', 'cnlPe'].forEach(function (id) { var e = $(id); if (e) e.remove(); });
  }
  document.body.classList.toggle('cnl', deve);
  if (deve) setTimeout(cnlAtualAVista, 0);
  if (foco && foco !== document.body && document.contains(foco) && document.activeElement !== foco) foco.focus({ preventScroll: true });
}
/* menu mais comprido que a tela: o item do módulo aberto não fica escondido atrás do pé do menu */
function cnlAtualAVista() {
  var l = document.querySelector('.lateral'), i = l && l.querySelector('.lat-item[aria-current="page"]'), p = $('cnlPe'); if (!i || !p || !i.offsetHeight) return;
  var d = i.getBoundingClientRect().bottom + 8 - p.getBoundingClientRect().top; if (d > 0) l.scrollTop += d;
}
function cnlRot(t) { var s = document.createElement('span'); s.className = 'cnl-rot'; s.setAttribute('aria-hidden', 'true'); s.textContent = t; return s; }

/* medirCasca já roda em toda troca de módulo, de faixa, de janela e de interruptor */
var cnlMedirBase = medirCasca;
var cnlAltura = 0;
medirCasca = function () {
  try { cnlAjustar(); } catch (e) {}
  cnlMedirBase();
  var h = cnlOn() ? document.querySelector('.lateral').clientHeight : 0; // a faixa de aviso ou a janela mudou a altura do menu
  if (h !== cnlAltura) { cnlAltura = h; if (h) cnlAtualAVista(); }
};

/* sininho e conta no pé do menu: a caixa abre ao lado, alinhada por baixo */
var cnlMenuBase = abrirMenu;
abrirMenu = function (ancora) {
  cnlMenuBase.apply(this, arguments);
  if (!cnlOn() || !ancora || !ancora.closest || !ancora.closest('#cnlPe')) return;
  var m = $('camadas').querySelector('.menu'), l = document.querySelector('.lateral').getBoundingClientRect(); if (!m) return;
  m.style.top = 'auto'; m.style.right = 'auto'; m.style.left = (l.right + 8) + 'px'; m.style.bottom = '12px';
  m.style.maxHeight = (window.innerHeight - 24) + 'px'; if (!m.classList.contains('sino')) m.style.overflowY = 'auto';
};
var cnlContaBase = abrirMenuConta;
abrirMenuConta = function () {
  cnlContaBase.apply(this, arguments);
  if (!cnlOn()) return;
  var rot = $('camadas').querySelector('.menu.conta .mc-rot');
  if (rot) rot.insertAdjacentHTML('beforebegin', '<div class="mc-rot" id="cnlTelaRot">Tamanho de tela</div><div class="cnl-tela" role="group" aria-labelledby="cnlTelaRot"><div class="telas-grupo">' + $('telas').innerHTML + '</div></div><div class="mc-sep"></div>');
};
/* mudou o tamanho: marca a escolha nova nos botões do menu e refaz as medidas */
var cnlTelaBase = aplicarTela;
aplicarTela = function () {
  cnlTelaBase.apply(this, arguments);
  var g = $('camadas').querySelector('.cnl-tela .telas-grupo'); if (!g) return;
  var f = document.activeElement, t = f && g.contains(f) ? f.getAttribute('data-tela') : '';
  g.innerHTML = $('telas').innerHTML; medirCasca();
  if (t) g.querySelector('[data-tela="' + t + '"]').focus();
};
/* menu recolhido: nome ao passar o mouse, como nos módulos */
['mouseover', 'focusin'].forEach(function (ev) {
  document.addEventListener(ev, function (e) { var b = cnlOn() && e.target.closest && e.target.closest('#cnlPe>button,#cnlAlto>button'); if (b) mostrarDica(b); });
});
