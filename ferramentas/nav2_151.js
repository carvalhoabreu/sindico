/* ================= v1.151 (Navegação nova · ajustes do Willian de 01/01/2027, 03h23): atrás do MESMO interruptor (nav.json) =================
   1) A tela Módulos não rolava (desde a 1.149): correção só no CSS (.n2-tela passa a ser a área que rola).
   2) Na barra (celular) e na coluna (tablet), em Manutenção o 2º destino passa a ser Conversas para quem tem o módulo Conversas;
      quem não tem continua com Agenda (ou Concluídas), como antes. A Agenda segue na tela Módulos e na lateral.
   3) No celular, o módulo Conversas abre sem o cabeçalho do topo (logo, lupa, sininho, foto): só CSS, em body.nav2.cnv-tela.
   Não edita a N1a nem o módulo Conversas: embrulha nav2Par. Sem chamada ao motor. */
var nav2ParBase = nav2Par;
nav2Par = function (inv, ctx) {
  var par = nav2ParBase(inv, ctx);
  try {
    if (ctx.indexOf('cat:') === 0 && (ctx === 'cat:' || norm(ctx.slice(4)) === 'MANUTENCAO')) {
      var c = inv.filter(function (x) { return x.acao === 'conversas'; })[0];
      if (c) par[1] = nav2ItemAcao(c);
    }
  } catch (e) {}
  return par;
};
