#!/usr/bin/env python3
"""Site 1.140 (Contatos E3.1: lista de condomínios guardada no aparelho e conferida em segundo plano; motor 1.12.0).
Uso: python3 ferramentas/aplicar_versao_140.py [index.html] — base 1.139 conferida por hash; troca a troca."""
import hashlib, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
ARQ = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, '..', 'index.html')
BASE = 'f192d779bd7c'  # site 1.139 (commit 2dfb20b)
s = open(ARQ, encoding='utf-8').read()
h = hashlib.sha256(s.encode('utf-8')).hexdigest()[:12]
print('base', h, '(1.139)' if h == BASE else '(OUTRA: conferindo troca a troca)')
T = [
  ("var VERSAO_SITE = '1.139';", "var VERSAO_SITE = '1.140';"),
  ("""function cnmCarregarLista() {
  return api('contatos.porCondominio').then(function (r) {
    if (!$('cnt')) return;
    if (!r.ok) { CNT.erro = r.mensagem || 'Não foi possível abrir os condomínios.'; cntDesenhar(); return; }
    CNT.lc = r; cntDesenhar();
  });
}""", """function cnmChaveLc() { return 'cnmLc:' + String((S.portal && S.portal.usuario && S.portal.usuario.email) || ''); }
/* v1.140: a lista abre na hora com a última contagem guardada no aparelho e é conferida em segundo plano (motor 1.12.0 guarda por 10 min). */
function cnmCarregarLista(novo) {
  if (!CNT.lc) { try { var g = JSON.parse(localStorage.getItem(cnmChaveLc()) || 'null'); if (g && g.condominios) { CNT.lc = g; CNT.lcVelho = true; cntDesenhar(); } } catch (e) {} }
  return api('contatos.porCondominio', novo ? { novo: true } : {}).then(function (r) {
    if (!$('cnt')) return;
    if (!r.ok) { if (!CNT.lc) CNT.erro = r.mensagem || 'Não foi possível abrir os condomínios.'; CNT.lcVelho = false; cntDesenhar(); return; }
    CNT.lc = r; CNT.lcVelho = false; try { localStorage.setItem(cnmChaveLc(), JSON.stringify(r)); } catch (e) {}
    cntDesenhar();
  });
}"""),
  ("""    (m && CNT.lc.aConferir ? '<button type="button" class="cnm-selo-bt" data-cnt-aba="conferir">A conferir · ' + CNT.lc.aConferir + '</button>' : '') + '</div>';""",
   """    (m && CNT.lc.aConferir ? '<button type="button" class="cnm-selo-bt" data-cnt-aba="conferir">A conferir · ' + CNT.lc.aConferir + '</button>' : '') + '</div>' +
    '<p class="cnm-hora">' + (CNT.lcVelho ? 'Conferindo a contagem…' : 'Contagem de ' + esc(String(CNT.lc.guardadaEm || '').slice(11, 16) || 'agora')) +
    (CNT.lcVelho ? '' : ' <button type="button" class="cnm-atu" data-cnm="atualizarLista">Atualizar</button>') + '</p>';"""),
  ("""    case 'maisMor': CNT.maisMor = (CNT.maisMor || 200) + 200; cntDesenhar(); return true;""",
   """    case 'maisMor': CNT.maisMor = (CNT.maisMor || 200) + 200; cntDesenhar(); return true;
    case 'atualizarLista': CNT.lcVelho = true; cntDesenhar(); cnmCarregarLista(true); return true; // v1.140"""),
  ("""    CNT.erro = ''; CNT.lc = null; CNT.grade = null; cnmCarregarConf();""", """    CNT.erro = ''; CNT.grade = null; cnmCarregarConf(); cnmCarregarLista(); // v1.140: a lista guardada continua na tela enquanto confere"""),
  ("""    CNT.lc = null; cnmCarregarConf();
  });""", """    cnmCarregarConf(); cnmCarregarLista(); // v1.140
  });"""),
  (".cnm-intro{margin:0;font-size:.875rem;color:var(--suave)}", ".cnm-intro{margin:0;font-size:.875rem;color:var(--suave)}\n.cnm-hora{margin:0;font-size:.75rem;color:var(--suave);display:flex;align-items:center;gap:6px}.cnm-atu{min-height:44px;padding:0 10px;border:0;background:none;color:var(--azul);font:inherit;font-weight:600;text-decoration:underline;cursor:pointer}"),
]
for a, b in T:
    n = s.count(a)
    if n != 1:
        print('PAROU: trecho achado', n, 'vezes:', a[:90].replace('\n', ' ')); sys.exit(1)
    s = s.replace(a, b)
open(ARQ, 'w', encoding='utf-8').write(s)
open(os.path.join(os.path.dirname(ARQ), 'versao.json'), 'w', encoding='utf-8').write('{"versao": "1.140", "obrigatoria": "1.136"}\n')
print('aplicado', len(T), 'trocas · novo', hashlib.sha256(s.encode('utf-8')).hexdigest()[:12])
