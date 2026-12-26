#!/usr/bin/env python3
"""Site 1.120: unidade da base de Contatos na nova tarefa, Conferir e botões da ficha. Uso: python3 aplicar_contatos_120.py index.html [saida]. Cada âncora deve aparecer uma vez."""
import sys, os
AQ = sys.argv[1]; SAI = sys.argv[2] if len(sys.argv) > 2 else AQ
D = os.path.dirname(os.path.abspath(__file__))
t = open(AQ, encoding='utf-8').read()
js = open(os.path.join(D, 'contatos_120.js'), encoding='utf-8').read()
css = open(os.path.join(D, 'contatos_120.css'), encoding='utf-8').read()
def sub(a, b):
    global t; assert t.count(a) == 1, 'âncora não única (%d): %s' % (t.count(a), a[:80]); t = t.replace(a, b)
sub("VERSAO_SITE = '1.119'", "VERSAO_SITE = '1.120'")
sub("</style>\n<", css + "</style>\n<") if t.count("</style>\n<") == 1 else sub("</style>", css + "</style>")
# leitura sem travar botão
sub(" contatos.buscar contatos.ficha contatos.resumo contatos.naoIdentificados contatos.estado ", " contatos.buscar contatos.ficha contatos.resumo contatos.naoIdentificados contatos.estado contatos.unidadesParaConferir tarefas.unidadesBuscar ")
# abrirNova aceita condomínio, torre e unidade
sub("S.nova = { cat: (inicial || usaveis[0]).nome, condo: null, itens: [novoItemCompra()], quando: 'Sem pressa', data: '', motivo: '', assunto: '', assuntoNovo: '', bloco: '', unidade: '',",
    "S.nova = { cat: (inicial || usaveis[0]).nome, condo: opcoes.condo || null, itens: [novoItemCompra()], quando: 'Sem pressa', data: '', motivo: '', assunto: '', assuntoNovo: '', bloco: opcoes.bloco || '', unidade: opcoes.unidade || '',")
# espaço para as sugestões abaixo dos campos
sub("</label>') + '</div>'; // v1.63: uma torre só = sem Bloco", "</label>') + '</div><div id=\"novaUnidSug\" class=\"nus\" aria-live=\"polite\"></div>'; // v1.63: uma torre só = sem Bloco; v1.120: sugestões da base de Contatos")
# busca ao desenhar e ao digitar
sub("else if (insp) montarInspecaoNova(raiz, S.nova.condo); else montarSimples();\n      raiz.querySelector('#novaCriar')", "else if (insp) montarInspecaoNova(raiz, S.nova.condo); else { montarSimples(); if (S.nova.unidade || S.nova.bloco) nusAgenda(raiz, 0); }\n      raiz.querySelector('#novaCriar')")
sub("      if (el.id === 'novaTitulo' || el.id === 'novaUnid' || el.id === 'novaBloco') tituloFinalNova(raiz); // v1.62\n",
    "      if (el.id === 'novaTitulo' || el.id === 'novaUnid' || el.id === 'novaBloco') tituloFinalNova(raiz); // v1.62\n      if (el.id === 'novaUnid' || el.id === 'novaBloco') nusAgenda(raiz, 300); // v1.120\n")
sub("    raiz.addEventListener('click', function (e) {\n      var c = e.target.closest('.cat-op');", "    raiz.addEventListener('click', function (e) {\n      if (nusClique(raiz, e)) return; // v1.120\n      var c = e.target.closest('.cat-op');")
# Contatos: rótulo AP 72G, Conferir, botões da ficha
sub("'<span class=\"cnt-sub\">' + esc(cntNome(c.codigo)) + ' · ' + esc(c.unidade) +", "'<span class=\"cnt-sub\">' + esc(cntNome(c.codigo)) + ' · ' + esc(nusRotulo(c.unidade)) +")
sub("<h2>' + esc(cntNome(u.codigo)) + ' · ' + esc(u.unidade) + '</h2>", "<h2>' + esc(cntNome(u.codigo)) + ' · ' + esc(nusRotulo(u.unidade)) + '</h2>")
sub("    (u.observacao ? '<p class=\"cnt-nota\">' + esc(u.observacao) + '</p>' : '') + '</div>';\n  h += '<div class=\"cnt-lista\">' + f.vinculos.map",
    "    (u.observacao ? '<p class=\"cnt-nota\">' + esc(u.observacao) + '</p>' : '') + '</div>' + cntHtmlAcoesFicha(u);\n  h += '<div class=\"cnt-lista\">' + f.vinculos.map")
sub("' · Unidade ' + esc(x.unidade) + (x.torre", "' · Unidade ' + esc(nusRotulo(x.unidade)) + (x.torre")
sub("  var cs = (CNT.resumo && CNT.resumo.condominios) || [];\n  var h = '<form class=\"cnt-busca\"", "  var cs = (CNT.resumo && CNT.resumo.condominios) || [];\n  var h = cntHtmlConferir() + '<form class=\"cnt-busca\"")
sub("    CNT.resumo = r[0]; CNT.estado = r[1]; cntDesenhar();\n  });", "    CNT.resumo = r[0]; CNT.estado = r[1]; cntDesenhar(); cntCarregarConferir();\n  });")
sub("[data-cnt-ign],[data-cnt-sel]'); if (!b) return;", "[data-cnt-ign],[data-cnt-sel],[data-cnt-conf],[data-cnt-nova]'); if (!b) return;")
sub("  if (d.cntFicha) { cntAbrirFicha(d.cntFicha); return; }\n", "  if (d.cntFicha) { cntAbrirFicha(d.cntFicha); return; }\n  if (d.cntConf) { cntConferir(d.cntConf, b); return; }\n  if (d.cntNova) { cntNovaTarefa(d.cntNova); return; }\n")
sub("function evoDecidirN() {", js + "\nfunction evoDecidirN() {")
open(SAI, 'w', encoding='utf-8').write(t)
print('ok', len(t))
