# Site 1.97: (1) passo 4 da Cotação ("Ver e-mail") deixa de ficar preso em "Montando os e-mails…":
#   limite de espera de 25 s, erro na própria tela com "Tentar de novo" e "Voltar", resposta atrasada ainda é aceita,
#   resposta velha (de outro clique ou depois de voltar) é ignorada. Nada é enviado por este passo.
# (2) troca do termo "Sindicância Profissional" por "Sindicatura Profissional" (regra do Willian, 08/12/2026) em
#   index.html, perfil.html, privacidade.html e manifest.json.
# Uso: python3 aplicar_cotacao_197.py <pasta do site>   (confere o hash da 1.96 antes e imprime o da 1.97 depois)
# Cada troca: exatamente 1 ocorrência, senão PARA. Não grava nada se alguma conferência falhar.
import sys, pathlib, hashlib
pasta = pathlib.Path(sys.argv[1])
hh = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()
ANTES = 'cc3a3d06d150b6ef5f7261b329956996a9cc5ee5e9cb70f7c86e9d42ab8702f6'   # site 1.96 (654de11)

t = (pasta / 'index.html').read_text(encoding='utf-8')
if "VERSAO_SITE = '1.97'" in t:
    sys.exit('PARAR: o arquivo já está na 1.97')
if hh(t) != ANTES: sys.exit('PARAR: o index.html não é a 1.96 (654de11): ' + hh(t)[:16])

def troca(antigo, novo):
    global t
    n = t.count(antigo)
    if n != 1: sys.exit('PARAR: %d ocorrência(s) de: %s' % (n, antigo[:90]))
    t = t.replace(antigo, novo)

# 1. versão
troca("VERSAO_SITE = '1.96'", "VERSAO_SITE = '1.97'")

# 2. CSS do aviso de erro do passo 4
troca(".carregando{padding:2.5em 1em;text-align:center;color:var(--suave)}\n",
""".carregando{padding:2.5em 1em;text-align:center;color:var(--suave)}
/* v1.97: passo 4 da Cotação com erro/demora */
.pd-erro{margin:.5em 0 0;padding:1em 1.1em;border-radius:.75em;border:1.5px solid var(--ouro);background:#FFFDF8;display:flex;flex-direction:column;gap:.5em}
.pd-erro b{font-size:.9375em;color:var(--azul)}
.pd-erro p{margin:0;font-size:.875em;line-height:1.45;color:var(--texto)}
""")

# 3. tela do passo 4: espera com aviso de tempo, erro com mensagem
troca("""    if (!p.emails) h += '<div class="carregando">Montando os e-mails…</div>';
    else h += p.emails.map(""",
"""    if (!p.emails && p.erroEmail) h += '<div class="pd-erro" role="alert"><b>Não consegui montar o e-mail</b><p>' + esc(p.erroEmail) + ' Nada foi enviado.</p></div>';
    else if (!p.emails) h += '<div class="carregando" role="status">Montando os e-mails… pode levar até 20 segundos.</div>';
    else h += p.emails.map(""")

# 4. rodapé do passo 4: sem e-mail montado, só Voltar (e Tentar de novo se deu erro), sem o "Enviar para 0 fornecedores"
troca("""    var ne = p.emails ? p.emails.length : 0;
    rod = voltar + '<button class="bt claro" data-acao="pdSalvar">Salvar sem enviar</button>""",
"""    var ne = p.emails ? p.emails.length : 0;
    if (!p.emails) rod = voltar + (p.erroEmail ? '<button class="bt" data-acao="pdTentar">Tentar de novo</button>' : '<span></span>');
    else rod = voltar + '<button class="bt claro" data-acao="pdSalvar">Salvar sem enviar</button>""")

# 5. clique em "Ver e-mail" e "Tentar de novo" passam pela mesma função
troca("""  if (a === 'pdEmails') {
    p.passo = 'email'; p.emails = null; desenharPedido();
    api('tarefas.pedidoPrevia', dadosPedido()).then(function (r) {
      if (!r.ok) { avisar(r.mensagem, true); p.passo = 'fornecedores'; desenharPedido(); return; }
      p.emails = r.emails; p.editando = {}; desenharPedido();
    });
    return;
  }""",
"""  if (a === 'pdEmails' || a === 'pdTentar') { pdMontarEmails(); return; }""")

# 6. função nova, antes do clique do assistente
troca("function cliquePedido(e) {",
"""/* v1.97: monta a prévia dos e-mails da Cotação. Limite de espera de 25 s; resposta atrasada ainda é aceita; resposta de um
   clique antigo (ou depois de Voltar) é ignorada. O motor só monta o texto: nada é enviado aqui. */
var PD_ESPERA_MS = 25000;
function pdMontarEmails() {
  var p = S.ped; if (!p) return;
  var tk = p.tkEmail = (p.tkEmail || 0) + 1;
  p.passo = 'email'; p.emails = null; p.erroEmail = ''; desenharPedido();
  var atual = function () { return S.ped === p && p.tkEmail === tk && p.passo === 'email' && !p.emails; };
  var tempo = setTimeout(function () {
    if (!atual()) return;
    p.erroEmail = 'O sistema está demorando mais que o normal para montar o e-mail.'; desenharPedido();
  }, PD_ESPERA_MS);
  api('tarefas.pedidoPrevia', dadosPedido()).then(function (r) {
    clearTimeout(tempo);
    if (!atual()) return;
    if (!r || !r.ok) { p.erroEmail = (r && r.mensagem) || 'Não consegui montar o e-mail.'; desenharPedido(); return; }
    p.erroEmail = ''; p.emails = r.emails; p.editando = {}; desenharPedido();
  }, function () {
    clearTimeout(tempo);
    if (!atual()) return;
    p.erroEmail = 'Sem conexão com o sistema. Confira a internet.'; desenharPedido();
  });
}
function cliquePedido(e) {""")

# 7. troca do termo no index.html
troca("Portal da Carvalho & Abreu Sindicância Profissional.", "Portal da Carvalho & Abreu Sindicatura Profissional.")
troca("Carvalho &amp; Abreu · Sindicância Profissional</footer>", "Carvalho &amp; Abreu · Sindicatura Profissional</footer>")

novo_index = t

# 8. troca do termo nos outros arquivos do site (contagem exata, senão PARA)
outros = {'perfil.html': 5, 'privacidade.html': 5, 'manifest.json': 1}
saida = {}
for f, esperado in outros.items():
    s = (pasta / f).read_text(encoding='utf-8')
    n = s.count('Sindicância')
    if n != esperado: sys.exit('PARAR: %s tem %d "Sindicância" (esperado %d)' % (f, n, esperado))
    saida[f] = s.replace('Sindicância Profissional', 'Sindicatura Profissional')
    if 'Sindicância' in saida[f]: sys.exit('PARAR: %s ainda tem "Sindicância" fora de "Sindicância Profissional"' % f)

(pasta / 'index.html').write_text(novo_index, encoding='utf-8')
for f, s in saida.items(): (pasta / f).write_text(s, encoding='utf-8')
print('index.html 1.96', ANTES[:16], '->', hh(novo_index)[:16], '| sha256 completo:', hh(novo_index))
for f in saida: print(f, 'ok')
