#!/usr/bin/env python3
"""Site 1.149 sobre o 1.148 (commit ffd619f, index sha256 973e5169bba0…), com conferência de hash.
Navegação nova · N1a: a casca (barra de 5 itens, barra fixa dos perfis simples, lateral por grupos, tela Módulos), atrás do
interruptor nav.json. Só ACRESCENTA um bloco de CSS e um bloco de JS e troca o número da versão: nenhuma linha existente
muda (os blocos da M6: BNG, CNR/Fase A e enviarObs ficam byte a byte como na base; o script confere).
Uso: aplicar_versao_149.py <index.html 1.148> <nav2_149.css> <nav2_149.js> <pasta de saída> [--ligar-para e-mail ...]
Gera index.html, versao.json e nav.json (desligado, salvo --ligar-para).
REBASE: se outra sessão publicar antes, troque BASE/VERSAO_DE/VERSAO_PARA abaixo; as 3 âncoras precisam casar 1 vez."""
import sys, hashlib, os, json, re
BASE, VERSAO_DE, VERSAO_PARA, OBRIGATORIA = '973e5169bba0', '1.148', '1.149', '1.136'
args = sys.argv[1:]
ligar = []
if '--ligar-para' in args:
    i = args.index('--ligar-para'); ligar = args[i + 1:]; args = args[:i]
src, fcss, fjs, dst = args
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
# os blocos da M6 continuam iguais (gravação no banco BNG, leitura da Fase A, enviarObs)
for nome, ini, fim in [('BNG (gravação no banco)', '/* ================= v1.147 (Migração da Manutenção', '/* ================= v1.143: faixa de aviso geral'),
                       ('enviarObs', 'function enviarObs(', '\nfunction enviarObsMotor(')]:
    a, b = antes.find(ini), s.find(ini)
    if a < 0 or b < 0: sys.exit('bloco não encontrado: ' + nome)
    ta, tb = antes[a:antes.find(fim, a)], s[b:s.find(fim, b)]
    if ta != tb or not ta: sys.exit('bloco da M6 mudou: ' + nome)
    print('  igual à base:', nome, hashlib.sha256(ta.encode()).hexdigest()[:12], len(ta), 'caracteres')
for fn in ['function cnrConectar(', 'function faLer(', 'function bngComentar(']:
    if antes.count(fn) != s.count(fn) or s.count(fn) != 1: sys.exit('função da M6 não confere: ' + fn)

def cod(e):  # o mesmo código curto do site (nav2Cod)
    M = 0xFFFFFFFF
    def imul(a, b): return ((a & M) * (b & M)) & M
    h1, h2 = 0xdeadbeef, 0x41c6ce57
    u = e.strip().lower().encode('utf-16-le')
    for i in range(0, len(u), 2):
        c = u[i] | (u[i + 1] << 8)
        h1 = imul(h1 ^ c, 2654435761); h2 = imul(h2 ^ c, 1597334677)
    h1 = imul(h1 ^ (h1 >> 16), 2246822507) ^ imul(h2 ^ (h2 >> 13), 3266489909)
    h2 = imul(h2 ^ (h2 >> 16), 2246822507) ^ imul(h1 ^ (h1 >> 13), 3266489909)
    return format(4294967296 * (2097151 & h2) + (h1 & M), 'x')

os.makedirs(dst, exist_ok=True)
open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(s)
open(os.path.join(dst, 'versao.json'), 'w', encoding='utf-8').write(json.dumps({'versao': VERSAO_PARA, 'obrigatoria': OBRIGATORIA}) + '\n')
nav = {'ligado': bool(ligar), 'todos': False, 'empresas': [], 'pessoas': [cod(e) for e in ligar]}
open(os.path.join(dst, 'nav.json'), 'w', encoding='utf-8').write(json.dumps(nav, ensure_ascii=False, indent=2) + '\n')
print('base', h[:12], '→', hashlib.sha256(s.encode()).hexdigest()[:12], '| versao.json', VERSAO_PARA, '| nav.json', json.dumps(nav))
