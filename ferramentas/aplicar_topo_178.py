#!/usr/bin/env python3
# Site 1.78 · Passo 2 do novo topo de Tarefas: abas sublinhadas (Manutenção/Ocorrência) + botão redondo da Agenda (só quem planeja a agenda).
# Uso: python3 aplicar_topo_178.py ENTRADA_index.html SAIDA_index.html   (base: site 1.77, sha256 e3d254f8c32f92c7...)
import sys, hashlib
ent, sai = sys.argv[1], sys.argv[2]
t = open(ent, encoding='utf-8').read()
assert "VERSAO_SITE = '1.77'" in t, 'base não é a 1.77; parar e refazer sobre a versão nova'
def uma(a, b, rot):
    global t
    assert t.count(a) == 1, 'trecho não encontrado exatamente uma vez: ' + rot + ' (' + str(t.count(a)) + ')'
    t = t.replace(a, b)
uma("VERSAO_SITE = '1.77'", "VERSAO_SITE = '1.78'", 'versão')

CSS = r'''
/* ---------- v1.78 (topo novo, passo 2): abas sublinhadas + botão redondo da agenda ---------- */
.cats{display:flex;align-items:center;gap:.5em;margin:0;border-bottom:1px solid var(--linha)}
.cats .cats-rolo{flex:1 1 0;min-width:0;gap:.25em;padding:0 .25em}
.cats .cat-b{min-height:max(2.75em,44px);padding:0 .6em;gap:.4em;border:0;border-bottom:3px solid transparent;border-radius:0;background:transparent;color:var(--suave);font-size:.9375em;font-weight:600;margin-bottom:-1px}
.cats .cat-b .ci{color:var(--suave)}
.cats .cat-b[aria-pressed="true"]{background:transparent;color:var(--azul);border-bottom-color:var(--ouro);font-weight:700}
.cats .cat-b[aria-pressed="true"] .ci{color:#7A5C27}
.cats .cat-b[aria-pressed="true"] .n{background:var(--ouro);color:var(--azul)}
.cats .cat-urg{top:.55em;right:-.1em}
.cats::before,.cats::after{display:none}
.bt-agd{flex:none;width:max(2.75em,44px);height:max(2.75em,44px);margin:0 0 .25em;padding:0;border-radius:50%;border:1.5px solid var(--ouro);background:#fff;color:var(--azul);display:inline-flex;align-items:center;justify-content:center;cursor:pointer}
.bt-agd:hover,.bt-agd:active{background:var(--creme2)}
.bt-agd svg{width:20px;height:20px}
@media (max-width:440px){.cats .cat-b .ci{display:none}.cats .cat-b{padding:0 .5em}}
'''
uma(".cat-urg{position:absolute;top:-.25em;right:-.25em;width:.7em;height:.7em;border-radius:50%;background:var(--ouro);border:2px solid #fff}\n",
    ".cat-urg{position:absolute;top:-.25em;right:-.25em;width:.7em;height:.7em;border-radius:50%;background:var(--ouro);border:2px solid #fff}" + CSS, 'css')

uma("  }).join('') + '</div>';\n  var rolo = $('catsRolo');",
    "  }).join('') + '</div>' + (agdPlaneja() ? '<button type=\"button\" class=\"bt-agd\" data-acao=\"agenda\" aria-label=\"Agenda da equipe\" title=\"Agenda da equipe\">' + AGD_IC + '</button>' : '');\n  var rolo = $('catsRolo');", 'botão agenda')
open(sai, 'w', encoding='utf-8').write(t)
print('ok', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16], len(t.encode('utf-8')), 'bytes')
