#!/usr/bin/env python3
"""Site 1.151 → 1.152 (Navegação nova · N1c: Início por perfil, buscar em tudo, Criar no Início do computador, logo abre o Início,
ambientes vindos do motor). SÓ ACRESCENTA: um bloco de CSS no fim da folha principal e um bloco de JS logo depois do bloco da 1.151
(antes do iniciar()), e troca o número da versão. Nada do que existe muda: os blocos da N1a, da N1b, da 1.151 e os da M6
(BNG, CNR/Fase A, enviarObs) ficam byte a byte como na base; o script confere. O nav.json não muda (o mesmo interruptor).
Uso: aplicar_versao_152.py <index.html 1.151> <nav2_152.css> <nav2_152.js> <pasta de saída>
Gera index.html e versao.json.
REBASE: se outra sessão publicar antes, troque BASE/VERSAO_DE/VERSAO_PARA abaixo; as 3 âncoras precisam casar 1 vez."""
import sys, hashlib, os, json, re
BASE, VERSAO_DE, VERSAO_PARA, OBRIGATORIA = '89cb5c82d300', '1.151', '1.152', '1.136'
src, fcss, fjs, dst = sys.argv[1:]
s = open(src, encoding='utf-8').read()
h = hashlib.sha256(s.encode()).hexdigest()
if h[:12] != BASE: sys.exit('index.html diferente da base ' + VERSAO_DE + ' conferida: ' + h[:12] + '. Refazer sobre o que está no ar.')
css, js = open(fcss, encoding='utf-8').read(), open(fjs, encoding='utf-8').read()
antes = s

def troca(a, c, nome):
    global s
    if s.count(a) != 1: sys.exit(f'troca "{nome}": casou {s.count(a)} vez(es), esperado 1')
    s = s.replace(a, c)

troca("var VERSAO_SITE = '%s';" % VERSAO_DE, "var VERSAO_SITE = '%s';" % VERSAO_PARA, 'versão')
troca("\n</style>\n</head>\n<body>\n", "\n" + css.rstrip('\n') + "\n</style>\n</head>\n<body>\n", 'CSS no fim da folha principal')
troca("\niniciar();\n", "\n" + js.rstrip('\n') + "\n\niniciar();\n", 'JS antes do iniciar()')

# conferência: tirando os dois blocos e o número da versão, o arquivo é a base, byte a byte
volta = s.replace("\n" + css.rstrip('\n') + "\n</style>", "\n</style>").replace("\n" + js.rstrip('\n') + "\n\niniciar();\n", "\niniciar();\n").replace("var VERSAO_SITE = '%s';" % VERSAO_PARA, "var VERSAO_SITE = '%s';" % VERSAO_DE)
if volta != antes: sys.exit('conferência falhou: há diferença fora dos blocos acrescentados')
# os blocos que não podem mudar: os da M6 (gravação no banco BNG, leitura da Fase A, enviarObs) e as etapas anteriores da navegação
for nome, ini, fim in [('BNG (gravação no banco)', '/* ================= v1.147 (Migração da Manutenção', '/* ================= v1.143: faixa de aviso geral'),
                       ('enviarObs', 'function enviarObs(', '\nfunction enviarObsMotor('),
                       ('NAV2 da N1a (JS)', '/* ================= v1.149 (Navegação nova · N1a)', "setTimeout(nav2Verificar, 900);\n"),
                       ('NAV2 da N1a (CSS)', '/* ---------- v1.149 (Navegação nova · N1a)', '@media (prefers-reduced-motion:no-preference){.n2-mod{transition:border-color .15s}}'),
                       ('NAV2 da N1b (JS)', '/* ================= v1.150 (Navegação nova · N1b)', "    nav2Marca();\n  } catch (e) {}\n};\n"),
                       ('NAV2 da N1b (CSS)', '/* ---------- v1.150 (Navegação nova · N1b)', '  #n2R{max-height:min(56dvh,30em)}\n}'),
                       ('ajustes da 1.151 (JS)', '/* ================= v1.151 (Navegação nova', "  return par;\n};\n"),
                       ('ajustes da 1.151 (CSS)', '/* ---------- v1.151 (Navegação nova', 'padding-top:var(--topo-seg,0px)}\n}')]:
    a, b = antes.find(ini), s.find(ini)
    if a < 0 or b < 0: sys.exit('bloco não encontrado: ' + nome)
    ta, tb = antes[a:antes.find(fim, a)], s[b:s.find(fim, b)]
    if ta != tb or not ta: sys.exit('bloco mudou: ' + nome)
    print('  igual à base:', nome, hashlib.sha256(ta.encode()).hexdigest()[:12], len(ta), 'caracteres')
for fn in ['function cnrConectar(', 'function faLer(', 'function bngComentar(']:
    if antes.count(fn) != s.count(fn) or s.count(fn) != 1: sys.exit('função da M6 não confere: ' + fn)
# o bloco novo fica depois do da 1.151; não grava, não fala com o banco e só chama duas ações do motor
if s.find('/* ================= v1.152 (Navegação nova') < s.find('/* ================= v1.151 (Navegação nova'): sys.exit('o bloco novo tem de vir depois do da 1.151')
for proibido in ['gravar(', 'fetch(', 'CNR.', 'BNG', 'bng', 'enviarObs', 'faLer', 'firebase', 'XMLHttpRequest', 'localStorage', 'contatos.']:
    if proibido in js: sys.exit('o bloco novo não pode usar: ' + proibido)
acoes = sorted(set(re.findall(r"\bapi\('([^']+)'", js)))
if acoes != ['portal.buscarTudo', 'portal.trocarAmbiente'] or len(re.findall(r"\bapi\(", js)) != 2: sys.exit('o bloco novo só pode chamar portal.buscarTudo e portal.trocarAmbiente: ' + str(acoes))
if "API_LEITURA['portal.buscarTudo'] = 1;" not in js: sys.exit('portal.buscarTudo tem de entrar na lista de leituras')

os.makedirs(dst, exist_ok=True)
open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(s)
open(os.path.join(dst, 'versao.json'), 'w', encoding='utf-8').write(json.dumps({'versao': VERSAO_PARA, 'obrigatoria': OBRIGATORIA}) + '\n')
print('base', h[:12], '→', hashlib.sha256(s.encode()).hexdigest()[:12], '| versao.json', VERSAO_PARA, '| nav.json sem mudança | ações do motor no bloco:', ', '.join(acoes))
