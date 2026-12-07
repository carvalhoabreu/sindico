#!/usr/bin/env python3
"""Site 1.91 — tela enxuta da tarefa (Ocorrência + "!" e sirene na Manutenção).
Aplica trechos com conferência de ocorrência única; reaplicável sobre um site mais novo.
Uso: python3 patch_191_tela_enxuta.py index.html
"""
import sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def troca(velho, novo, nome):
    global s
    n = s.count(velho)
    if n != 1:
        sys.exit('ERRO: trecho "%s" encontrado %d vezes' % (nome, n))
    s = s.replace(velho, novo)


# 0) versão
troca("VERSAO_SITE = '1.89'", "VERSAO_SITE = '1.91'", 'versao')

# 1) CSS novo (depois das regras do lápis do título)
troca(".edit-tit:hover,.edit-tit:focus-visible{color:var(--azul2);background:#EEF1F6}\n",
      ".edit-tit:hover,.edit-tit:focus-visible{color:var(--azul2);background:#EEF1F6}\n"
      "/* v1.91: tela enxuta — marcas no título, lápis na descrição, Registros, Mais ações */\n"
      ".det-marcas{display:flex;gap:.5em;align-items:center;flex-wrap:wrap}\n"
      ".ic-marca{width:44px;height:44px;border-radius:22px;border:1px solid #DED6C6;background:#fff;color:var(--azul);display:inline-flex;align-items:center;justify-content:center;padding:0;cursor:pointer;flex:0 0 auto}\n"
      ".ic-marca svg{width:20px;height:20px}\n"
      ".ic-marca.urg{color:var(--urgencia)}\n"
      ".ic-marca.prio.on{background:var(--ouro);border-color:var(--ouro);color:var(--azul)}\n"
      ".ic-marca.urg.on{background:var(--urgencia);border-color:var(--urgencia);color:#fff}\n"
      ".ic-marca.so-ver{cursor:default}\n"
      ".ic-marca:hover:not(.so-ver){border-color:var(--ouro)}\n"
      ".ic-marca:focus-visible{outline:2px solid var(--azul2);outline-offset:2px}\n"
      ".rot-lapis{display:flex;align-items:center;justify-content:space-between;gap:.5em}\n"
      ".rot-lapis .edit-tit{width:44px;height:40px;margin:0}\n"
      ".rot-lapis .edit-tit svg{width:18px;height:18px}\n"
      ".com-ro{gap:.25em}\n"
      ".com-ro .com-nome{font-weight:600;color:var(--azul)}\n"
      ".bt-mais{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;padding:0;border-radius:22px;border:1px solid #DED6C6;background:#fff;color:var(--azul);cursor:pointer}\n"
      ".bt-mais svg{width:20px;height:20px}\n"
      ".jan-corpo .menu-item{min-height:52px;border:1px solid #E7E0D2;margin-top:.5em}\n"
      ".jan-corpo .menu-item small{display:block;color:var(--texto2,#5B6475);font-weight:400}\n",
      'css')

# 2) helpers antes de desenharDetalhe
troca("function desenharDetalhe() {\n",
      "/* v1.91: tela enxuta. Cada categoria tem seus blocos no código (decisão do Willian, 07/12/2026: regra fixa por categoria). */\n"
      "var IC_EXCL = '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.4\" stroke-linecap=\"round\" aria-hidden=\"true\"><path d=\"M12 5.5v8.5\"/><path d=\"M12 18.6h.01\"/></svg>';\n"
      "var IC_SIRENE = '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M7 18v-5a5 5 0 0 1 10 0v5\"/><path d=\"M5 18h14v3H5z\"/><path d=\"M12 3v2M4.5 6.5l1.4 1.4M19.5 6.5l-1.4 1.4\"/></svg>';\n"
      "var IC_MAIS3 = '<svg viewBox=\"0 0 24 24\" fill=\"currentColor\" aria-hidden=\"true\"><circle cx=\"5\" cy=\"12\" r=\"1.9\"/><circle cx=\"12\" cy=\"12\" r=\"1.9\"/><circle cx=\"19\" cy=\"12\" r=\"1.9\"/></svg>';\n"
      "function ehOcorrT(t) { return !!t && (t.codigoCategoria === 'CAT-006' || (t.categoria === 'Ocorrência' && !!t.codigoCategoria)); }\n"
      "function ehManutT(t) { return !!t && !t.compra && !t.pedido && !t.inspecao && (t.codigoCategoria === 'CAT-001' || (!t.codigoCategoria || t.codigoCategoria === 'CAT-001') && ['', 'Geral', 'Manutenção'].indexOf(t.categoria || '') >= 0); }\n"
      "/* \"!\" (prioridade) e sirene (urgência) ao lado do lápis do título: vazio = desmarcado, preenchido = marcado. null = categoria sem marcas (fica o cartão antigo). */\n"
      "function htmlMarcas(t, pode) {\n"
      "  if (!ehOcorrT(t) && !ehManutT(t)) return null;\n"
      "  var h = '';\n"
      "  if (pode.titulo && !S.editandoTitulo) h += '<button class=\"ic-marca\" data-acao=\"editarTitulo\" aria-label=\"Corrigir título\" title=\"Corrigir título\">' + IC.lapis + '</button>';\n"
      "  if (pode.ordenar) h += '<button class=\"ic-marca prio' + (t.urgente ? ' on' : '') + '\" data-acao=\"urgente\" aria-pressed=\"' + !!t.urgente + '\" aria-label=\"' + (t.urgente ? 'Tirar das prioridades' : 'Marcar prioridade') + '\" title=\"' + (t.urgente ? 'Tirar das prioridades' : 'Marcar prioridade') + '\">' + IC_EXCL + '</button>';\n"
      "  else if (t.urgente) h += '<span class=\"ic-marca prio on so-ver\" role=\"img\" aria-label=\"Prioridade\" title=\"Prioridade\">' + IC_EXCL + '</span>';\n"
      "  if (pode.urgencia) h += '<button class=\"ic-marca urg' + (t.urgencia ? ' on' : '') + '\" data-acao=\"urgencia\" aria-pressed=\"' + !!t.urgencia + '\" aria-label=\"' + (t.urgencia ? 'Tirar urgência' : 'Marcar urgência (emergência: avisa na hora)') + '\" title=\"' + (t.urgencia ? 'Tirar urgência' : 'Marcar urgência') + '\">' + IC_SIRENE + '</button>';\n"
      "  else if (t.urgencia) h += '<span class=\"ic-marca urg on so-ver\" role=\"img\" aria-label=\"Urgência\" title=\"Urgência\">' + IC_SIRENE + '</span>';\n"
      "  return h ? '<div class=\"det-marcas\">' + h + '</div>' : '';\n"
      "}\n"
      "/* Menu ⋯ da ocorrência: ações raras (trocar condomínio, mudar categoria, copiar link). */\n"
      "function abrirMaisDet() {\n"
      "  var t = S.det; if (!t) return;\n"
      "  var p = t.pode || {}, h = '<div class=\"jan-corpo\">';\n"
      "  if (p.trocarCondominio && (t.condosParaTrocar || []).length > 1)\n"
      "    h += '<label class=\"rotulo\" for=\"selCondo\">Trocar condomínio</label><select class=\"campo\" id=\"selCondo\">' +\n"
      "      t.condosParaTrocar.map(function (c) { return '<option value=\"' + esc(c.codigo) + '\"' + (c.codigo === t.condo ? ' selected' : '') + '>' + esc(c.nome) + '</option>'; }).join('') + '</select>';\n"
      "  if (p.mudarCategoria) h += '<button class=\"menu-item\" data-acao=\"mudarCatMenu\"><span><b>Mudar categoria</b><small>Hoje: ' + esc(t.categoria) + '</small></span></button>';\n"
      "  h += '<button class=\"menu-item\" data-acao=\"copiarLinkDet\"><span><b>Copiar link da tarefa</b><small>Para colar no WhatsApp ou no e-mail</small></span></button></div>';\n"
      "  abrirJanela('Mais ações', nomeCondo(t.condo) + ' · ' + t.id, h, 'centro');\n"
      "}\n"
      "function desenharDetalhe() {\n",
      'helpers')

# 3) variáveis no começo de desenharDetalhe
troca("  var pend = t.status !== 'Concluída' && !t.concluidoEm;\n  var h = '<div class=\"det-topo\">' + cabDetalheVoltar() +\n",
      "  var pend = t.status !== 'Concluída' && !t.concluidoEm;\n"
      "  var ocorr = ehOcorrT(t), marcasH = htmlMarcas(t, pode), usaMarcas = marcasH !== null; // v1.91\n"
      "  var gAssPre = ocorr ? htmlAssuntoDet(t) : '';\n"
      "  var h = '<div class=\"det-topo\">' + cabDetalheVoltar() +\n",
      'vars')

# 4) botão ⋯ no topo da ocorrência
troca("    '<button class=\"bt-fechar\" data-acao=\"fecharDet\" aria-label=\"Fechar tarefa\" title=\"Fechar\">' + IC.xEscuro + '</button></div>';\n  h += '<div class=\"bloco\" style=\"gap:.5em\"><span class=\"det-condo\">'",
      "    (ocorr ? '<button class=\"bt-mais\" data-acao=\"maisDet\" aria-label=\"Mais ações\" title=\"Mais ações\">' + IC_MAIS3 + '</button>' : '') + // v1.91\n"
      "    '<button class=\"bt-fechar\" data-acao=\"fecharDet\" aria-label=\"Fechar tarefa\" title=\"Fechar\">' + IC.xEscuro + '</button></div>';\n  h += '<div class=\"bloco\" style=\"gap:.5em\"><span class=\"det-condo\">'",
      'mais')

# 5) título: lápis vai para a linha das marcas
troca("        (pode.titulo ? '<button class=\"edit-tit\" data-acao=\"editarTitulo\" aria-label=\"Corrigir título\" title=\"Corrigir título\">' + IC.lapis + '</button>' : '') + '</h2>') +",
      "        (pode.titulo && !usaMarcas ? '<button class=\"edit-tit\" data-acao=\"editarTitulo\" aria-label=\"Corrigir título\" title=\"Corrigir título\">' + IC.lapis + '</button>' : '') + '</h2>' + (usaMarcas ? marcasH : '')) +",
      'titulo')

# 6) pílulas: na ocorrência saem empresa (vai para "Tarefa está com:"), assunto e direcionada quando há seletor
troca("    '<span class=\"pilula forte\">' + (imgDaEmpresa(t.empresa) ?",
      "    (ocorr ? '' : '<span class=\"pilula forte\">') + (ocorr ? '' : imgDaEmpresa(t.empresa) ?", 'pilula-emp-a')
troca(" + esc(rotEmpT(t)) + '</span>' +\n    (temCategoria(t) || faixaAtiva() || t.assuntoNome ? '<span class=\"pilula\">'",
      " + (ocorr ? '' : esc(rotEmpT(t)) + '</span>') +\n    (!(ocorr && gAssPre) && (temCategoria(t) || faixaAtiva() || t.assuntoNome) ? '<span class=\"pilula\">'",
      'pilula-emp-b')
troca("    '<span class=\"pilula\">' + esc(t.paraVoce ? 'Direcionada a você'",
      "    (ocorr && pode.direcionar ? '' : '<span class=\"pilula\">' + esc(t.paraVoce ? 'Direcionada a você'", 'pilula-dir-a')
troca(": 'Para ') + t.direcionadoNome) + '</span>' +\n    '<span class=\"pilula\">Criada por",
      ": 'Para ') + t.direcionadoNome) + '</span>') +\n    '<span class=\"pilula\">Criada por", 'pilula-dir-b')

# 7) cartões grandes de prioridade e urgência só nas categorias sem marcas
troca("  if (pode.ordenar) {\n    h += '<div class=\"caixa-creme\"><span>Prioridade</span>'",
      "  if (pode.ordenar && !usaMarcas) { // v1.91: Ocorrência e Manutenção usam o \"!\" no título\n    h += '<div class=\"caixa-creme\"><span>Prioridade</span>'",
      'cartao-prio')
troca("  if (pode.urgencia) { // v1.84",
      "  if (pode.urgencia && !usaMarcas) { // v1.91: Ocorrência e Manutenção usam a sirene no título · v1.84",
      'cartao-urg')

# 8) "Empresa" → "Tarefa está com:"; ordem da ocorrência; ⋯ leva condomínio e categoria
troca("    gEmp = '<div><label class=\"rotulo\" for=\"selEmp\">Empresa</label>",
      "    gEmp = '<div><label class=\"rotulo\" for=\"selEmp\">Tarefa está com:</label>", 'rotulo-emp')
troca("  var gAss = htmlAssuntoDet(t);\n  if (gCondo || gDir || gEmp || gAss) h += '<div class=\"grade2\">' + gCondo + gAss + gDir + gEmp + '</div>';\n  if (pode.mudarCategoria) h += '<button class=\"bt-link bt-mudarcat\" data-acao=\"mudarCat\">Mudar categoria · ' + esc(t.categoria) + '</button>';\n",
      "  var gAss = ocorr ? gAssPre : htmlAssuntoDet(t);\n"
      "  if (ocorr) { // v1.91: morador → Tarefa está com: → assunto e direcionada; condomínio e categoria no ⋯\n"
      "    h += htmlContato(t);\n"
      "    h += gEmp || '<div class=\"bloco com-ro\"><span class=\"rotulo\">Tarefa está com:</span><span class=\"com-nome\">' + esc(rotEmpT(t)) + '</span></div>';\n"
      "    if (gAss || gDir) h += '<div class=\"grade2\">' + gAss + gDir + '</div>';\n"
      "  } else {\n"
      "    if (gCondo || gDir || gEmp || gAss) h += '<div class=\"grade2\">' + gCondo + gAss + gDir + gEmp + '</div>';\n"
      "    if (pode.mudarCategoria) h += '<button class=\"bt-link bt-mudarcat\" data-acao=\"mudarCat\">Mudar categoria · ' + esc(t.categoria) + '</button>';\n"
      "  }\n",
      'grade')

# 9) descrição: lápis ao lado do subtítulo (todas as categorias)
troca("    h += '<div class=\"bloco\"><span class=\"rotulo\">Descrição</span><p class=\"desc\">' + esc(t.descricao) + '</p>' +",
      "    h += '<div class=\"bloco\"><div class=\"rot-lapis\"><span class=\"rotulo\">Descrição</span>' + (pode.descricao ? '<button class=\"edit-tit\" data-acao=\"editarDesc\" aria-label=\"Editar descrição\" title=\"Editar descrição\">' + IC.lapis + '</button>' : '') + '</div><p class=\"desc\">' + esc(t.descricao) + '</p>' +",
      'desc-a')
troca("      (pode.descricao ? '<button class=\"bt-link\" data-acao=\"editarDesc\" style=\"align-self:flex-start\">Editar descrição</button>' : '') + '</div>';\n",
      "      '</div>'; // v1.91: \"Editar descrição\" virou o lápis ao lado do subtítulo\n", 'desc-b')

# 10) blocos abaixo da descrição: na ocorrência o follow-up sobe; sem Execução e sem Pedir inspeção
troca("  h += htmlSolicitacoes(t); // v1.70 (Ocorrências, etapa 3)\n"
      "  h += htmlInspecaoPedida(t); // v1.71 (pedir inspeção a partir de uma tarefa)\n"
      "  h += htmlExecucao(t); // v1.56 (SUG-0014)\n"
      "  h += htmlContato(t); // v1.57 (SUG-0014 etapa 2)\n"
      "  h += '<div id=\"blocoAnexos\">' + htmlAnexos(t) + '</div>';\n"
      "  h += '<div class=\"bloco\" style=\"gap:.75em\"><span class=\"rotulo\">Follow-up</span>';\n",
      "  var hSol = htmlSolicitacoes(t); // v1.70 (Ocorrências, etapa 3)\n"
      "  var hPin = !ocorr || t.aguardandoInspecao ? htmlInspecaoPedida(t) : ''; // v1.71; v1.91: Ocorrência não pede inspeção\n"
      "  var hExe = !ocorr || (t.execucao && (t.execucao.obs || t.execucao.agendado)) ? htmlExecucao(t) : ''; // v1.56; v1.91: Ocorrência não tem Execução\n"
      "  var hAnx = '<div id=\"blocoAnexos\">' + htmlAnexos(t) + '</div>';\n"
      "  if (!ocorr) h += hSol + hPin + hExe + htmlContato(t) + hAnx; // v1.57 contato\n"
      "  var hTopo = h; h = ''; // v1.91: na ocorrência o follow-up vem logo após o relato\n"
      "  h += '<div class=\"bloco\" style=\"gap:.75em\"><span class=\"rotulo\">Follow-up</span>';\n",
      'ordem-a')
troca("  h += '</div>';\n\n  if (pode.concluir) h += '<button class=\"bt grande\" data-acao=\"concluirDet\">'",
      "  h += '</div>';\n  h = ocorr ? hTopo + h + hSol + hPin + hExe + hAnx : hTopo + h; // v1.91\n\n  if (pode.concluir) h += '<button class=\"bt grande\" data-acao=\"concluirDet\">'",
      'ordem-b')

# 11) anexos da ocorrência: bloco único "Registros"
troca("  if (nFotos || podeFoto) {\n    h += '<section class=\"bloco anx\" aria-label=\"Fotos\">",
      "  if (ehOcorrT(t) && !compra) return h + htmlRegistros(t, ax, env, pode); // v1.91\n"
      "  if (nFotos || podeFoto) {\n    h += '<section class=\"bloco anx\" aria-label=\"Fotos\">",
      'anx-desvio')
troca("function desenharAnexos() {\n",
      "/* v1.91: Ocorrência não tem Antes/Durante/Depois — fotos, vídeos e arquivos num bloco só. */\n"
      "function htmlRegistros(t, ax, env, pode) {\n"
      "  var RV = regrasVideo();\n"
      "  var fotos = ax.filter(function (a) { return !a.video && a.etapa !== 'Documento'; }), envF = env.filter(function (x) { return !x.video && x.etapa !== 'Documento'; });\n"
      "  var vids = ax.filter(function (a) { return a.video; }), envV = env.filter(function (x) { return x.video; });\n"
      "  var docs = ax.filter(function (a) { return a.etapa === 'Documento' && !a.video; }), envD = env.filter(function (x) { return x.etapa === 'Documento' && !x.video; });\n"
      "  var n = fotos.length + vids.length + docs.length;\n"
      "  if (!n && !env.length && !pode) return '';\n"
      "  var podeVid = pode && RV.pode && vids.length + envV.length < RV.porTarefa;\n"
      "  var h = '<section class=\"bloco anx\" aria-label=\"Registros\" data-drop=\"Registros\"><span class=\"rotulo\">Registros' + (n ? ' · ' + n : '') + '</span><div class=\"anx-faixa\">';\n"
      "  fotos.forEach(function (a, i) {\n"
      "    h += '<button class=\"anx-tile\" data-verfoto=\"' + esc(a.id) + '\" aria-label=\"Foto ' + (i + 1) + '\">' + (S.mini[a.id] ? '<img src=\"' + S.mini[a.id] + '\" alt=\"\">' : '<img data-mini=\"' + esc(a.id) + '\" alt=\"\">') + '</button>';\n"
      "  });\n"
      "  envF.forEach(function (x) {\n"
      "    h += '<div class=\"anx-tile enviando' + (x.estado === 'aguardando' ? ' aguardando' : '') + '\" aria-label=\"' + (x.estado === 'aguardando' ? 'Foto aguardando sinal' : 'Enviando foto') + '\">' + (x.url ? '<img src=\"' + x.url + '\" alt=\"\">' : '') +\n"
      "      '<span class=\"anx-prog\">' + (x.estado === 'aguardando' ? IC.semSinal : x.progresso ? x.progresso + '%' : '<i class=\"anx-gira\"></i>') + '</span></div>';\n"
      "  });\n"
      "  vids.forEach(function (a) {\n"
      "    var b = S.baixando[a.id];\n"
      "    h += '<button class=\"anx-tile anx-vid\" data-vervideo=\"' + esc(a.id) + '\" aria-label=\"Vídeo de ' + durTxt(a.duracao) + '\">' +\n"
      "      (a.temMini ? (S.mini[a.id] ? '<img src=\"' + S.mini[a.id] + '\" alt=\"\">' : '<img data-mini=\"' + esc(a.id) + '\" alt=\"\">') : '') +\n"
      "      '<span class=\"anx-play\">' + IC.play + '</span>' + (a.duracao ? '<span class=\"anx-dur\">' + durTxt(a.duracao) + '</span>' : '') + (b != null ? '<span class=\"anx-prog\">' + b + '%</span>' : '') + '</button>';\n"
      "  });\n"
      "  envV.forEach(function (x) {\n"
      "    h += '<div class=\"anx-tile anx-vid enviando' + (x.estado === 'aguardando' ? ' aguardando' : '') + '\" aria-label=\"' + (x.estado === 'aguardando' ? 'Vídeo aguardando sinal' : 'Enviando vídeo') + '\">' + (x.url ? '<img src=\"' + x.url + '\" alt=\"\">' : '') +\n"
      "      '<span class=\"anx-prog\">' + (x.estado === 'aguardando' ? IC.semSinal : x.progresso ? x.progresso + '%' : '<i class=\"anx-gira\"></i>') + '</span></div>';\n"
      "  });\n"
      "  if (pode && fotos.length + envF.length < 10) h += '<button class=\"anx-add\" data-anexar=\"Antes\" aria-label=\"Adicionar foto\">' + IC.mais + '<span>Foto</span></button>';\n"
      "  if (podeVid) h += '<button class=\"anx-add\" data-anexar=\"Documento\" aria-label=\"Adicionar vídeo\">' + IC.mais + '<span>Vídeo</span></button>';\n"
      "  if (pode) h += '<button class=\"anx-add\" data-anexar=\"Documento\" aria-label=\"Adicionar arquivo\">' + IC.mais + '<span>Arquivo</span></button>';\n"
      "  h += '</div>';\n"
      "  docs.forEach(function (a) {\n"
      "    var b = S.baixando[a.id];\n"
      "    h += '<div class=\"anx-arq\"><span class=\"anx-ext\"><b>' + esc(extAnexo(a)) + '</b></span>' +\n"
      "      '<button class=\"anx-arq-abrir\" data-baixar=\"' + esc(a.id) + '\"><b>' + esc(nomeCurtoAnexo(a)) + '</b><small>' +\n"
      "      (b != null ? 'Baixando… ' + b + '%' : esc(tamanhoTxt(a.tamanho) + ' · ' + a.por + ' · ' + quando(a.em))) + '</small></button>' +\n"
      "      (a.podeExcluir ? '<button class=\"anx-x\" data-excluiranx=\"' + esc(a.id) + '\" aria-label=\"Excluir ' + esc(nomeCurtoAnexo(a)) + '\">' + IC.lixo + '</button>' : '') + '</div>';\n"
      "  });\n"
      "  envD.forEach(function (x) {\n"
      "    h += '<div class=\"anx-arq enviando\"><span class=\"anx-ext\">' + (x.estado === 'aguardando' ? IC.semSinal : IC.nuvem) + '</span><span class=\"anx-arq-abrir\"><b>' + esc(x.nome) + '</b><small>' + (x.estado === 'aguardando' ? 'Aguardando sinal' : 'Enviando…') + '</small></span></div>';\n"
      "  });\n"
      "  if (!n && !env.length) h += '<span class=\"cartao-meta\">Nenhum registro ainda.' + (faixa() === 'computador' ? ' Arraste fotos, vídeos ou arquivos para cá.' : '') + '</span>';\n"
      "  return h + '</section>';\n"
      "}\n"
      "function desenharAnexos() {\n",
      'registros')

# 12) folha de anexar: na ocorrência não há etapa da foto
troca("    '<div class=\"seg seg-largo\" role=\"group\" aria-label=\"Etapa da foto\">' +\n"
      "      '<button type=\"button\" data-etapa=\"Antes\" aria-pressed=\"' + (etapa === 'Antes') + '\">Antes</button>' +\n"
      "      '<button type=\"button\" data-etapa=\"Durante\" aria-pressed=\"' + (etapa === 'Durante') + '\">Durante</button>' +\n"
      "      '<button type=\"button\" data-etapa=\"Depois\" aria-pressed=\"' + (etapa === 'Depois') + '\">Depois</button></div>' +\n",
      "    (ehOcorrT(t) ? '' : '<div class=\"seg seg-largo\" role=\"group\" aria-label=\"Etapa da foto\">' +\n"
      "      '<button type=\"button\" data-etapa=\"Antes\" aria-pressed=\"' + (etapa === 'Antes') + '\">Antes</button>' +\n"
      "      '<button type=\"button\" data-etapa=\"Durante\" aria-pressed=\"' + (etapa === 'Durante') + '\">Durante</button>' +\n"
      "      '<button type=\"button\" data-etapa=\"Depois\" aria-pressed=\"' + (etapa === 'Depois') + '\">Depois</button></div>') + // v1.91\n",
      'folha-etapa')

# 13) arrastar para "Registros": foto vira foto, o resto vira arquivo
troca("  var etapa = z.getAttribute('data-drop');\n  var fs = Array.prototype.slice.call((e.dataTransfer && e.dataTransfer.files) || []);\n",
      "  var etapa = z.getAttribute('data-drop');\n  var fs = Array.prototype.slice.call((e.dataTransfer && e.dataTransfer.files) || []);\n"
      "  if (etapa === 'Registros') { // v1.91\n"
      "    if (!fs.length) { avisar('Nenhum arquivo.', true); return; }\n"
      "    var idR = S.det.id;\n"
      "    fs.slice(0, 10).forEach(function (f) { enviarAnexo(idR, f, /^image\\//.test(f.type) ? 'Antes' : 'Documento'); });\n"
      "    return;\n"
      "  }\n",
      'drop')

# 14) chip do follow-up: na ocorrência a foto é só "Foto"
troca("esc(a.etapa === 'Documento' ? nomeCurtoAnexo(a) : 'Foto ' + ETAPA_ROT[a.etapa])",
      "esc(a.etapa === 'Documento' ? nomeCurtoAnexo(a) : ocorr ? 'Foto' : 'Foto ' + ETAPA_ROT[a.etapa])", 'chip-foto')

# 15) ações novas
troca("    case 'mudarCat': abrirMudarCategoria(); break;\n",
      "    case 'mudarCat': abrirMudarCategoria(); break;\n"
      "    case 'maisDet': abrirMaisDet(); break; // v1.91\n"
      "    case 'mudarCatMenu': fecharCamadas(); abrirMudarCategoria(); break; // v1.91\n"
      "    case 'copiarLinkDet': fecharCamadas(); if (S.det) copiarLink(S.det.id); break; // v1.91\n",
      'acoes')
troca("  if (el.id === 'selCondo') trocarCondominio(el.value);\n",
      "  if (el.id === 'selCondo') {\n"
      "    var noMenu = !!(el.closest && el.closest('.janela')); // v1.91: veio do ⋯\n"
      "    trocarCondominio(el.value);\n"
      "    if (noMenu) setTimeout(function () { var j = $('camadas').querySelector('.janela'); if (j && j.getAttribute('aria-label') === 'Mais ações') fecharCamadas(); }, 0);\n"
      "  }\n",
      'selcondo')

# 16) a empresa do síndico aparece como o condomínio também nos filtros, no PDF e na Nova tarefa
troca("empresas.map(function (e) { return '<option' + (e === c.empresa ? ' selected' : '') + '>' + esc(e) + '</option>'; }).join('') + '</select>' : '') +",
      "empresas.map(function (e) { return '<option value=\"' + esc(e) + '\"' + (e === c.empresa ? ' selected' : '') + '>' + esc(rotEmp(e, S.condo)) + '</option>'; }).join('') + '</select>' : '') + // v1.91",
      'conc-emp')
troca("'</td><td>' + esc(x.empresa) + '</td><td>'",
      "'</td><td>' + esc(ehCasa(x.empresa) ? (x.condoNome || 'Condomínio') : x.empresa) + '</td><td>'", 'pdf-emp')
troca("  if (f.empresa) filtros.push('Empresa: ' + f.empresa);",
      "  if (f.empresa) filtros.push('Tarefa está com: ' + rotEmp(f.empresa, f.condo)); // v1.91", 'pdf-filtro')
troca("'<label class=\"rl-campo\">Empresa<select id=\"rlEmpresa\"><option value=\"\">Todas</option>' + empresas.map(function (e) { return '<option>' + esc(e) + '</option>'; }).join('')",
      "'<label class=\"rl-campo\">Tarefa está com:<select id=\"rlEmpresa\"><option value=\"\">Todas</option>' + empresas.map(function (e) { return '<option value=\"' + esc(e) + '\">' + esc(rotEmp(e, S.condo)) + '</option>'; }).join('')",
      'rel-emp')
troca("    emps.map(function (e) { return '<option>' + esc(e) + '</option>'; }).join('') + '</select>' +\n    '<div class=\"jan-rodape\">",
      "    emps.map(function (e) { return '<option value=\"' + esc(e) + '\">' + esc(rotEmp(e, cod)) + '</option>'; }).join('') + '</select>' + // v1.91\n    '<div class=\"jan-rodape\">",
      'troca-emp')
troca("'<div class=\"bloco\" style=\"gap:.4em\"><label class=\"rot-campo\" for=\"novaEmp\">Empresa</label><select class=\"campo\" id=\"novaEmp\">' +\n          emps.map(function (e) { return '<option' + (e === empAtual ? ' selected' : '') + '>' + esc(e) + '</option>'; }).join('')",
      "'<div class=\"bloco\" style=\"gap:.4em\"><label class=\"rot-campo\" for=\"novaEmp\">Tarefa está com:</label><select class=\"campo\" id=\"novaEmp\">' +\n          emps.map(function (e) { return '<option value=\"' + esc(e) + '\"' + (e === empAtual ? ' selected' : '') + '>' + esc(rotEmp(e, c && c.codigo)) + '</option>'; }).join('')",
      'nova-emp')

# 17) bloco compacto do morador na ocorrência (unidade, envolvidas, responder, contato), como na prévia aprovada
_ini = "    (S.editandoUnid && pode.titulo && t.tituloUnidade\n"
_resp = "    (t.tituloUnidade && !t.portaria && (pode.descricao || t.responderMorador) ? htmlRespMorador(t.responderMorador, 'data-acao=\"respMorador\"', !pode.descricao) : '') +\n"
if s.count(_ini) != 1 or s.count(_resp) != 1: sys.exit('ERRO: trecho do morador')
i, j = s.index(_ini), s.index(_resp)
_unid = s[i:j].rstrip()
if not _unid.endswith('+'): sys.exit('ERRO: fim da unidade')
_unid = _unid[:-1].rstrip()
s = s[:i] + "    (ocorr ? '' : unidH + respH) + // v1.91: na ocorrência vão para o bloco do morador\n" + s[j + len(_resp):]
troca("  var gAssPre = ocorr ? htmlAssuntoDet(t) : '';\n",
      "  var gAssPre = ocorr ? htmlAssuntoDet(t) : '';\n  var unidH = " + _unid.strip() + ";\n  var respH = " + _resp.strip()[:-1].rstrip() + ";\n", 'unid-var')
troca("    h += htmlContato(t);\n    h += gEmp ||",
      "    var ctT = t.contato, podeCt = !!(t.pode && t.pode.contato);\n"
      "    var ctH = podeCt && !(ctT && ctT.tem) && S.editandoContato !== t.id ? '<div class=\"ct-lin\"><span>Contato do morador</span><button class=\"bt-pil\" data-acao=\"editarContato\">+ Informar</button></div>' : htmlContato(t);\n"
      "    if (unidH || respH || ctH) h += '<div class=\"bloco mor-card\">' + unidH + respH + ctH + '</div>';\n"
      "    h += gEmp ||", 'mor-card')
troca(".com-ro{gap:.25em}\n",
      ".com-ro{gap:.25em}\n"
      ".mor-card{background:#fff;border:1px solid #E7E0D2;border-radius:16px;padding:14px 16px;gap:.6em}\n"
      ".mor-card .det-unid{font-size:.9375em}\n"
      ".mor-card .resp-mor{margin:0;border:none;border-top:1px solid #F0EADF;border-radius:0;background:none;box-shadow:none;padding:.6em 0 0}\n"
      ".mor-card .contato{border-top:1px solid #F0EADF;padding-top:.6em}\n"
      ".ct-lin{display:flex;align-items:center;justify-content:space-between;gap:.5em;border-top:1px solid #F0EADF;padding-top:.6em;color:var(--suave2)}\n"
      ".bt-pil{min-height:40px;padding:0 14px;border-radius:20px;border:1px solid #DED6C6;background:transparent;color:var(--azul);font:inherit;cursor:pointer}\n"
      ".bt-pil:hover{border-color:var(--ouro)}\n", 'css-mor')

# 18) solicitações viram "Encaminhar" (uma linha quando ainda não há pedido)
troca("  h += '<span class=\"rotulo\">Solicitações a partes externas</span>';\n  if (!ss.length) h += '<p class=\"cartao-meta\">Nenhuma solicitação ainda.</p>';\n",
      "  h += '<span class=\"rotulo\">Encaminhar</span>'; // v1.91\n", 'sol-rot')
troca("  if (p.pedirParte) h += '<button class=\"bt-sol ouro\" data-sol=\"abrir\">+ Pedir a uma parte</button>';\n",
      "  if (p.pedirParte) h += '<button class=\"bt-sol ouro\" data-sol=\"abrir\">Encaminhar a uma parte (administradora, jurídico…)</button>'; // v1.91\n", 'sol-bt')

open(p, 'w', encoding='utf-8').write(s)
print('ok: 1.91 aplicado')
