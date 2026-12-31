#!/usr/bin/env python3
"""Site 1.144 (módulo Conversas, primeira versão): mensagens do WhatsApp dentro do app, com contato, unidade, situação, com quem
está, nota interna, busca, arquivos, texto modelo e tarefa ligada. O código do módulo fica em conversas_144.css e conversas_144.js
e só aparece para quem o motor 1.16.0 devolve o módulo "conversas" (nasce só para o síndico). Com motor mais antigo nada muda.
Aplica sobre o site 1.143 (index 37f29dbc0aa7)."""
import hashlib, pathlib, sys
F = pathlib.Path(__file__).resolve().parent
P = F.parent / 'index.html'
s = P.read_text(encoding='utf-8')
BASE = '37f29dbc0aa7'
if hashlib.sha256(s.encode('utf-8')).hexdigest()[:12] != BASE:
    sys.exit('index.html não é o 1.143 esperado (' + BASE + '): pare e faça o rebase.')
def troca(velho, novo, n=1):
    global s
    if s.count(velho) != n: sys.exit('trecho esperado %dx, achado %dx: %s' % (n, s.count(velho), velho[:90]))
    s = s.replace(velho, novo)
troca("var VERSAO_SITE = '1.143';", "var VERSAO_SITE = '1.144';")
# telas e estilo
troca("/* --- Botão que grava (gravar()): trava na hora", (F / 'conversas_144.css').read_text(encoding='utf-8').strip() + "\n\n/* --- Botão que grava (gravar()): trava na hora")
troca("/* ================= Módulos e endereços (v1.30, Etapa D.1) =================", (F / 'conversas_144.js').read_text(encoding='utf-8').strip() + "\n\n/* ================= Módulos e endereços (v1.30, Etapa D.1) =================")
# módulo, endereço e voltar do celular
troca("  bomdia: { pode: function () { return temBomDia(); }", "  conversas: { pode: function () { return temConversas(); }, abrir: function (arg) { cnvMontar(arg); } }, // v1.144\n  bomdia: { pode: function () { return temBomDia(); }")
troca("  if (id !== 'condominios') q.delete('cond'); // v1.36\n", "  if (id !== 'condominios') q.delete('cond'); // v1.36\n  if (id !== 'conversas') q.delete('cv'); // v1.144: conversa aberta\n")
troca("  if (S.sessao && !$('app').hidden) ir(modDaUrl(), { semHistorico: true });\n", "  if (S.sessao && !$('app').hidden) { ir(modDaUrl(), { semHistorico: true }); cnvPop(); }\n")
troca("  if (id !== modAtual) fecharCamadas();\n", "  if (id !== modAtual) fecharCamadas();\n  if (modAtual === 'conversas') cnvSair(); // v1.144\n")
# portas do motor
troca("('tarefas.moradores tarefas.notUnidadeConferir ", "('conversas.inicio conversas.mudancas conversas.abrir conversas.buscar conversas.buscarContato conversas.midia tarefas.moradores tarefas.notUnidadeConferir ")
troca("['portal.lerAvisos', 'tarefas.lerAlertas',", "['conversas.lida', 'portal.lerAvisos', 'tarefas.lerAlertas',")
# menus
troca("      (temContatos() ? mpLin('contatos',", "      (temConversas() ? mpLin('conversas', ICO_CONVERSAS, 'Conversas', 'Mensagens do WhatsApp') : '') + // v1.144\n      (temContatos() ? mpLin('contatos',")
troca("temPerfil() || temCd || temCt) ?", "temPerfil() || temCd || temCt || temConversas()) ?")
troca("      (temCd ? '<button class=\"lat-item\" data-acao=\"condominios\"", "      (temConversas() ? '<button class=\"lat-item\" data-acao=\"conversas\" data-mod=\"conversas\">' + ICO_CONVERSAS.replace('#0F2646', '#C9A46A') + '<span style=\"flex:1\">Conversas</span></button>' : '') + // v1.144\n      (temCd ? '<button class=\"lat-item\" data-acao=\"condominios\"")
troca("    case 'contatos': fecharCamadas(); ir('contatos'); break; // v1.119", "    case 'conversas': fecharCamadas(); ir('conversas'); break; // v1.144\n    case 'contatos': fecharCamadas(); ir('contatos'); break; // v1.119")
troca("function temConversas()", "var ICO_CONVERSAS = '<svg width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"#0F2646\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 5h16v11H9l-5 4z\"/><path d=\"M8 9.5h8M8 12.5h5\"/></svg>';\nfunction temConversas()")
# aviso de mensagem nova com o app aberto
troca("          recarregar();\n        });\n      }\n      return m.getToken(", "          if (cnvAberto() && /[?&]m=conversas/.test(d.link || '')) cnvAgendar(true); else recarregar(); // v1.144\n        });\n      }\n      return m.getToken(")
P.write_text(s, encoding='utf-8')
(P.parent / 'versao.json').write_text('{"versao": "1.144", "obrigatoria": "1.136"}\n', encoding='utf-8')
print('ok · index.html sha256', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
