#!/usr/bin/env python3
"""Site 1.119: módulo Contatos (C3 etapa 1). Uso: python3 aplicar_contatos_119.py index.html [saida]. Confere que cada âncora aparece uma vez."""
import sys, os
AQ = sys.argv[1]; SAI = sys.argv[2] if len(sys.argv) > 2 else AQ
D = os.path.dirname(os.path.abspath(__file__))
t = open(AQ, encoding='utf-8').read()
js = open(os.path.join(D, 'contatos_119.js'), encoding='utf-8').read()
css = open(os.path.join(D, 'contatos_119.css'), encoding='utf-8').read()
def uma(a, n=''):
    assert t.count(a) == 1, 'âncora não única (%d): %s' % (t.count(a), a[:70]); return a
def sub(a, b):
    global t; uma(a); t = t.replace(a, b)
sub("VERSAO_SITE = '1.118'", "VERSAO_SITE = '1.119'")
sub("</style>\n<", css + "</style>\n<") if t.count("</style>\n<") == 1 else sub("</style>", css + "</style>")
sub("  evolucao: { pode: function () { return !!(S.portal && S.portal.usuario && S.portal.usuario.master); }, abrir: function () { evoMontar(); } },\n",
    "  evolucao: { pode: function () { return !!(S.portal && S.portal.usuario && S.portal.usuario.master); }, abrir: function () { evoMontar(); } },\n  contatos: { pode: function () { return temContatos(); }, abrir: function () { cntMontar(); } }, // v1.119\n")
sub(" evolucao.lista ressarcimentos.config ", " evolucao.lista contatos.buscar contatos.ficha contatos.resumo contatos.naoIdentificados contatos.estado ressarcimentos.config ")
sub("['portal.lerAvisos', 'tarefas.lerAlertas', 'portal.registrarPush'].forEach", "['portal.lerAvisos', 'tarefas.lerAlertas', 'portal.registrarPush', 'contatos.atualizarAgora'].forEach")
sub("      mpLin('evolucao', IC.evolucaoOuro.replace(/#E3C894/g, '#0F2646'), 'Evolução',",
    "      (temContatos() ? mpLin('contatos', ICO_CONT, 'Contatos', 'Moradores e unidades do Google') : '') + // v1.119\n      mpLin('evolucao', IC.evolucaoOuro.replace(/#E3C894/g, '#0F2646'), 'Evolução',")
sub("    var temRs = temRess(), nr = rsBadge();\n    var temCd = temCondominios(); // v1.36\n",
    "    var temRs = temRess(), nr = rsBadge();\n    var temCd = temCondominios(), temCt = temContatos(); // v1.36 / v1.119\n")
sub("(temEvo || temRs || temPerfil() || temCd) ?", "(temEvo || temRs || temPerfil() || temCd || temCt) ?")
sub("      (temEvo ? '<button class=\"lat-item\" data-acao=\"evolucao\">'",
    "      (temCt ? '<button class=\"lat-item\" data-acao=\"contatos\" data-mod=\"contatos\">' + ICO_CONT + '<span style=\"flex:1\">Contatos</span></button>' : '') + // v1.119\n      (temEvo ? '<button class=\"lat-item\" data-acao=\"evolucao\">'")
sub("    case 'evolucao': fecharCamadas(); abrirEvolucao(); break;\n", "    case 'evolucao': fecharCamadas(); abrirEvolucao(); break;\n    case 'contatos': fecharCamadas(); ir('contatos'); break; // v1.119\n")
sub("function evoDecidirN() {", js + "\nfunction evoDecidirN() {")
open(SAI, 'w', encoding='utf-8').write(t)
print('ok', len(t))
