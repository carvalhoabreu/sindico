#!/usr/bin/env python3
"""Site 1.139 (Contatos E3: moradores por condomínio, unidades, ficha, A conferir, postos designados; motor 1.11.0).
Uso: python3 ferramentas/aplicar_versao_139.py [index.html] — confere o hash da base (1.137) e aplica cada troca uma vez só.
Se a base for outra (site mais novo), cada troca é conferida pelo texto; a que não achar para o script sem gravar nada."""
import hashlib, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
ARQ = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, '..', 'index.html')
BASE = 'fc6314234a2c'  # index.html do site 1.137 (commit 2c9f5c8)
s = open(ARQ, encoding='utf-8').read()
h = hashlib.sha256(s.encode('utf-8')).hexdigest()[:12]
print('base', h, '(1.137)' if h == BASE else '(OUTRA: conferindo troca a troca)')
JS = open(os.path.join(AQUI, 'contatos_139.js'), encoding='utf-8').read()
CSS = open(os.path.join(AQUI, 'contatos_139.css'), encoding='utf-8').read()
T = [
  ("var VERSAO_SITE = '1.137';", "var VERSAO_SITE = '1.139';"),
  ("contatos.buscar contatos.ficha ", "contatos.buscar contatos.ficha contatos.porCondominio contatos.unidades contatos.moradores contatos.fichaUnidade contatos.numero contatos.aConferir contatos.postos "),
  ("function temContatos() { return !!(S.portal && S.portal.usuario && S.portal.usuario.master); }",
   "function temContatos() { return !!(S.portal && ((S.portal.usuario && S.portal.usuario.master) || S.portal.contatos)); } // v1.139: também o posto designado (motor 1.11.0)"),
  ("  CNT = { aba: a ? a.aba : 'unidades', q: a ? a.q : '', cond: a ? a.cond : '', res: a ? a.res : null, ficha: a ? a.ficha : null, resumo: a ? a.resumo : null, estado: a ? a.estado : null,\n    nid: a ? a.nid : null, cf: a ? a.cf : '', sel: {}, selOn: false, mais: 60, msg: '', erro: '', conf: false };\n  moduloTela('Contatos', 'Moradores e unidades, lidos do Google Contatos', '<div class=\"cnt\" id=\"cnt\"><p class=\"vazio\">Carregando…</p></div>', function (raiz) {\n    raiz.addEventListener('click', cntClique);",
   "  CNT = { aba: a ? a.aba : 'cond', q: a ? a.q : '', cond: a ? a.cond : '', res: a ? a.res : null, ficha: a ? a.ficha : null, resumo: a ? a.resumo : null, estado: a ? a.estado : null,\n    nid: a ? a.nid : null, cf: a ? a.cf : '', sel: {}, selOn: false, mais: 60, msg: '', erro: '', conf: false,\n    lc: null, cod: a ? a.cod || '' : '', sub: a ? a.sub || 'unid' : 'unid', grade: null, mor: null, torre: a ? a.torre || '' : '', fst: '', fv: '', mq: '', uf: null, ac: null, acf: '', pcod: a ? a.pcod || '' : '', pd: null }; // v1.139\n  if (!cnmMaster()) CNT.aba = 'cond';\n  moduloTela('Contatos', cnmMaster() ? 'Moradores e unidades dos condomínios' : 'Moradores dos condomínios em que você atua', '<div class=\"cnt\" id=\"cnt\"><p class=\"vazio\">Carregando…</p></div>', function (raiz) {\n    raiz.addEventListener('click', function (e) { if (!cnmClique(e)) cntClique(e); }); // v1.139\n    raiz.addEventListener('input', cnmEntrada); raiz.addEventListener('change', cnmEntrada);"),
  ("function cntCarregar() {\n  return Promise.all(",
   "function cntCarregar() {\n  if (!cnmMaster()) { CNT.resumo = {}; CNT.estado = {}; return cnmCarregarLista().then(function () { if (CNT.cod) cnmCarregarGrade(); }); } // v1.139: posto só vê os moradores\n  if (CNT.cod && !CNT.grade) cnmCarregarGrade();\n  return Promise.all("),
  ("  var abas = [['unidades', 'Unidades'], ['completar', 'Completar vínculo' + (nC ? ' · ' + nC : '')], ['atualizar', 'Atualização']];\n  var h = '<div class=\"cnt-abas\" role=\"tablist\">' + abas.map(function (a) {\n    return '<button type=\"button\" role=\"tab\" class=\"cnt-aba\" data-cnt-aba=\"' + a[0] + '\" aria-selected=\"' + (CNT.aba === a[0]) + '\">' + esc(a[1]) + '</button>';\n  }).join('') + '</div>';\n  h += CNT.aba === 'unidades' ? cntHtmlUnidades() : CNT.aba === 'completar' ? cntHtmlCompletar() : cntHtmlAtualizar();\n  var foco = document.activeElement && document.activeElement.id, ini = null;\n  try { if (foco === 'cntQ') ini = document.activeElement.selectionStart; } catch (x) {}\n  $('cnt').innerHTML = h;\n  if (foco === 'cntQ' && $('cntQ')) { $('cntQ').focus(); try { $('cntQ').setSelectionRange(ini, ini); } catch (x2) {} }",
   "  var nAc = CNT.lc && CNT.lc.aConferir; // v1.139: Condomínios, A conferir e Postos designados (posto: só Condomínios, sem abas)\n  var abas = [['cond', 'Condomínios'], ['conferir', 'A conferir' + (nAc ? ' · ' + nAc : '')], ['unidades', 'Buscar'], ['completar', 'Completar vínculo' + (nC ? ' · ' + nC : '')], ['atualizar', 'Atualização'], ['postos', 'Postos designados']];\n  var h = !cnmMaster() ? '' : '<div class=\"cnt-abas\" role=\"tablist\">' + abas.map(function (a) {\n    return '<button type=\"button\" role=\"tab\" class=\"cnt-aba\" data-cnt-aba=\"' + a[0] + '\" aria-selected=\"' + (CNT.aba === a[0]) + '\">' + esc(a[1]) + '</button>';\n  }).join('') + '</div>';\n  h += CNT.aba === 'cond' || !cnmMaster() ? cnmHtmlCond() : CNT.aba === 'conferir' ? cnmHtmlConferir() : CNT.aba === 'postos' ? cnmHtmlPostos() : CNT.aba === 'unidades' ? cntHtmlUnidades() : CNT.aba === 'completar' ? cntHtmlCompletar() : cntHtmlAtualizar();\n  var foco = document.activeElement && document.activeElement.id, ini = null;\n  try { if (foco === 'cntQ' || foco === 'cnmQ') ini = document.activeElement.selectionStart; } catch (x) {}\n  $('cnt').innerHTML = h;\n  if ((foco === 'cntQ' || foco === 'cnmQ') && $(foco)) { $(foco).focus(); try { $(foco).setSelectionRange(ini, ini); } catch (x2) {} }"),
  ("  var h = cntHtmlConferir() + '<form class=\"cnt-busca\" role=\"search\">", "  var h = '<form class=\"cnt-busca\" role=\"search\">"),  # v1.139: unidades novas vão para A conferir
  ("  if (d.cntAba) { CNT.aba = d.cntAba; CNT.erro = ''; CNT.msg = '';", "  if (d.cntAba) { CNT.aba = d.cntAba; CNT.erro = ''; CNT.msg = ''; CNT.uf = null; if (d.cntAba === 'conferir') CNT.ac = null; if (d.cntAba === 'cond' && CNT.cod && !CNT.grade) cnmCarregarGrade();"),
  ("  var f = CNT.ficha, u = f && f.unidade; if (!u || !S.dados) {", "  var f = CNT.uf && CNT.uf.unidade ? CNT.uf : CNT.ficha, u = f && f.unidade; if (!u || !S.dados) {"),  # v1.139: também da ficha nova
  ("function evoDecidirN() {", JS + "\nfunction evoDecidirN() {"),
  ("@media (prefers-reduced-motion:reduce){.cnt-sw-t,.cnt-sw-b{transition:none}}", "@media (prefers-reduced-motion:reduce){.cnt-sw-t,.cnt-sw-b{transition:none}}\n" + CSS.strip()),
  ("    cfLinha('data-acao=\"perfis\"', ICO_PERFIS, 'Perfis de acesso', 'O que cada perfil pode fazer') +",
   "    cfLinha('data-acao=\"perfis\"', ICO_PERFIS, 'Perfis de acesso', 'O que cada perfil pode fazer') +\n    (cnmMaster() ? cfLinha('data-acao=\"ctnPostos\"', ICO_CONT, 'Contatos · Postos designados', 'Quem vê os moradores de cada condomínio') : '') + // v1.139"),
  ("    case 'contatos': fecharCamadas(); ir('contatos'); break; // v1.119",
   "    case 'contatos': fecharCamadas(); ir('contatos'); break; // v1.119\n    case 'ctnPostos': fecharCamadas(); CNT = { aba: 'postos' }; ir('contatos'); break; // v1.139: Configurações › Postos designados"),
]
for a, b in T:
    n = s.count(a)
    if n != 1:
        print('PAROU: trecho achado', n, 'vezes:', a[:90].replace('\n', ' ')); sys.exit(1)
    s = s.replace(a, b)
open(ARQ, 'w', encoding='utf-8').write(s)
open(os.path.join(os.path.dirname(ARQ), 'versao.json'), 'w', encoding='utf-8').write('{"versao": "1.139", "obrigatoria": "1.136"}\n')
print('aplicado', len(T), 'trocas · novo', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
