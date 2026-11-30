#!/usr/bin/env python3
"""Site 1.47 - Fase 3 da reorganizacao da CARACTERISTICAS (motor 0.43.0).
(a) Condominio novo em 2 passos: Identificacao + "Dados do condominio" (CNPJ, endereco, bairro, CEP, cidade; ponto no mapa opcional);
(b) sininho: novidade com link ganha o botao "Abrir" (leva direto a tela e marca como lida).
Base: site 1.46 (Bom dia etapa 3, commit f604855, hash ee1cf89fa2c3a275). Uso: aplicar_fase3_147.py <index.html 1.46> <index.html 1.47>
Feito primeiro sobre o 1.45 e refeito sobre o 1.46 em 29/11/2026, 23h35 (as trocas sao as mesmas)."""
import sys, hashlib
BASE = 'ee1cf89fa2c3a275'
src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
if not h.startswith(BASE):
    sys.exit('PARADO: o index nao e a 1.46 (hash %s). Refazer sobre o site novo.' % h[:16])
def troca(a, b):
    global t
    if t.count(a) != 1: sys.exit('PARADO: trecho nao encontrado uma vez so: ' + a[:70])
    t = t.replace(a, b)

troca("var VERSAO_SITE = '1.46';", "var VERSAO_SITE = '1.47';")

# ---------- CSS ----------
CSS = r"""/* v1.47 (Fase 3): condomínio novo em 2 passos — tokens do bloco v1.30 */
.pc-passos{display:flex;gap:var(--esp-1);margin:0 0 var(--esp-4)}
.pc-passos i{flex:1;height:.25em;border-radius:2px;background:var(--creme2)}
.pc-passos i.on{background:var(--ouro)}
.pc-quem{margin:0 0 var(--esp-1);font-family:Lora,Georgia,serif;font-weight:700;font-size:1.125em;color:var(--azul);line-height:1.25;overflow-wrap:anywhere}
.pc-quem small{display:block;font-family:Inter,system-ui,sans-serif;font-weight:700;font-size:.6875em;letter-spacing:.12em;color:#7C5E24;margin-top:.25em}
.pc-duas{display:grid;grid-template-columns:1fr;gap:0 var(--esp-3)}
.pc-duas>div{display:flex;flex-direction:column;min-width:0}
.pc-duas .pc-lbl{margin-top:var(--esp-4)}
.pc-ajuda{margin:var(--esp-1) 0 0;font-size:.8125em;color:var(--suave);line-height:1.4}
.pc-form .campo.falhou{border-color:var(--vinho)}
@media (min-width:520px){.pc-duas{grid-template-columns:1fr 11em}}
"""
troca("/* perguntas */\n.pc-prob{border-color:#E7C9C2}", CSS + "/* perguntas */\n.pc-prob{border-color:#E7C9C2}")

# ---------- comentario do modulo ----------
troca("     novo       cadastro mínimo de condomínio novo\n",
      "     novo       condomínio novo, passo 1: identificação (nome, nome curto, código)\n"
      "     novo.2     condomínio novo, passo 2: dados do condomínio (CNPJ, endereço, bairro, CEP, cidade; ponto no mapa opcional) — v1.47\n")

# ---------- rota interna ----------
troca("  if (pv === 'novo') return pcNovo();\n", "  if (pv === 'novo') return pcNovo(1);\n  if (pv === 'novo.2') return pcNovo(2); // v1.47\n")

# ---------- tela ----------
ini = t.index("/* ---------- Condomínio novo ---------- */\nfunction pcNovo() {")
fim = t.index("function pcSugerirCodigo(curto) {")
NOVO = r"""/* ---------- Condomínio novo (v1.47: 2 passos; o voltar do navegador volta um passo sem perder o que foi digitado) ---------- */
var PC_NOVO_CAMPOS = { cnpj: 'pcCnpj', endereco: 'pcEnd', bairro: 'pcBairro', cep: 'pcCep', cidade: 'pcCidade', ponto: 'pcPonto', nome: 'pcNome', nomeCurto: 'pcCurto', codigo: 'pcCod' };
function pcSoNumeros(v) { return String(v == null ? '' : v).replace(/\D/g, ''); }
function pcMascaraCnpj(v) {
  var s = pcSoNumeros(v).slice(0, 14), o = s.slice(0, 2);
  if (s.length > 2) o += '.' + s.slice(2, 5);
  if (s.length > 5) o += '.' + s.slice(5, 8);
  if (s.length > 8) o += '/' + s.slice(8, 12);
  if (s.length > 12) o += '-' + s.slice(12);
  return o;
}
function pcMascaraCep(v) { var s = pcSoNumeros(v).slice(0, 8); return s.length > 5 ? s.slice(0, 5) + '-' + s.slice(5) : s; }
/* Mesma conta do motor (dois dígitos verificadores): pega número trocado antes de gravar. */
function pcCnpjOk(v) {
  var s = pcSoNumeros(v);
  if (s.length !== 14 || /^(\d)\1{13}$/.test(s)) return false;
  var dv = function (b) { var soma = 0, peso = b.length - 7; for (var i = 0; i < b.length; i++) { soma += Number(b.charAt(i)) * peso; peso = peso === 2 ? 9 : peso - 1; } var r = soma % 11; return r < 2 ? 0 : 11 - r; };
  return dv(s.slice(0, 12)) === Number(s.charAt(12)) && dv(s.slice(0, 13)) === Number(s.charAt(13));
}
function pcNovoFalha(m, id) {
  var er = $('pcNovoErro'); if (!er) return;
  er.textContent = m; er.hidden = false;
  Array.prototype.forEach.call(document.querySelectorAll('#pcNovoForm .campo.falhou'), function (c) { c.classList.remove('falhou'); c.removeAttribute('aria-invalid'); });
  var el = id && $(id);
  if (el) { el.classList.add('falhou'); el.setAttribute('aria-invalid', 'true'); el.focus(); }
}
/* Confere o passo 1; devolve true se pode seguir. */
function pcNovoPasso1Ok(mostrar) {
  var n = PC.novo, f = function (m, id) { if (mostrar) pcNovoFalha(m, id); return false; };
  if (!n) return false;
  if (n.nome.trim().length < 3) return f('Escreva o nome completo do condomínio.', 'pcNome');
  if (n.curto.trim().length < 2) return f('Escreva o nome curto.', 'pcCurto');
  if (!/^[A-Z]{4}$/.test(n.codigo)) return f('O código tem 4 letras (ex.: JDAQ).', 'pcCod');
  if (PC.lista && PC.lista.condominios.some(function (c) { return c.codigo === n.codigo; })) return f('Já existe um condomínio com o código ' + n.codigo + '.', 'pcCod');
  return true;
}
function pcNovo(passo) {
  PC.novo = PC.novo || { nome: '', curto: '', codigo: '', codigoMexido: false, ativo: false, cnpj: '', endereco: '', bairro: '', cep: '', cidade: '', ponto: '' };
  var n = PC.novo;
  if (passo === 2 && !pcNovoPasso1Ok(false)) { pcIr('novo', true); return; } // abriu o passo 2 sem o passo 1 (ex.: recarregou a página)
  var passos = '<div class="pc-passos" role="img" aria-label="Passo ' + passo + ' de 2"><i class="on"></i><i' + (passo === 2 ? ' class="on"' : '') + '></i></div>';
  var h;
  if (passo === 2) {
    pcCab('Condomínio novo', 'Passo 2 de 2 · Dados do condomínio');
    h = '<div class="pc-larg pc-estreito">' + pcVoltar('novo', 'Identificação') + '<form class="pc-card pc-form" id="pcNovoForm" novalidate>' + passos +
      '<p class="pc-quem">' + esc(n.curto.trim()) + '<small>' + esc(n.codigo) + '</small></p>' +
      '<label class="pc-lbl" for="pcCnpj">CNPJ</label><input class="campo" id="pcCnpj" inputmode="numeric" maxlength="18" autocomplete="off" placeholder="00.000.000/0000-00" value="' + esc(n.cnpj) + '">' +
      '<label class="pc-lbl" for="pcEnd">Endereço <small>(rua e número)</small></label><input class="campo" id="pcEnd" maxlength="120" autocomplete="off" placeholder="Ex.: Rua das Palmeiras, 500" value="' + esc(n.endereco) + '">' +
      '<div class="pc-duas"><div><label class="pc-lbl" for="pcBairro">Bairro</label><input class="campo" id="pcBairro" maxlength="60" autocomplete="off" value="' + esc(n.bairro) + '"></div>' +
      '<div><label class="pc-lbl" for="pcCep">CEP</label><input class="campo" id="pcCep" inputmode="numeric" maxlength="9" autocomplete="off" placeholder="00000-000" value="' + esc(n.cep) + '"></div></div>' +
      '<label class="pc-lbl" for="pcCidade">Cidade <small>(com o estado)</small></label><input class="campo" id="pcCidade" maxlength="60" autocomplete="off" placeholder="Ex.: São José dos Campos - SP" value="' + esc(n.cidade) + '">' +
      '<label class="pc-lbl" for="pcPonto">Ponto no mapa <small>(opcional)</small></label><input class="campo" id="pcPonto" maxlength="600" autocomplete="off" placeholder="-23.175749,-45.847217" aria-describedby="pcPontoAjuda" value="' + esc(n.ponto) + '">' +
      '<p class="pc-ajuda" id="pcPontoAjuda">As coordenadas do portão deixam o Como chegar exato. Vale colar o link do Google Maps aberto no computador. Em branco, a rota usa o endereço.</p>' +
      '<p class="pc-erro" id="pcNovoErro" role="alert" hidden></p>' +
      '<div class="pc-acoes pc-acoes-col"><button class="bt" type="button" data-pcacao="novoSalvar" data-depois="eu"><span>Salvar e responder eu mesmo</span></button>' +
      '<button class="bt claro" type="button" data-pcacao="novoSalvar" data-depois="enviar"><span>Salvar e enviar ao contato principal</span></button></div>' +
      '<p class="pc-nota">O contato principal (ex-síndico, conselheiro ou administradora) recebe o link de Relacionamento. Tudo o que ele responder passa por você antes de valer.</p></form></div>';
  } else {
    pcCab('Condomínio novo', 'Passo 1 de 2 · Identificação');
    h = '<div class="pc-larg pc-estreito">' + pcVoltar('', 'Todos os condomínios') + '<form class="pc-card pc-form" id="pcNovoForm" novalidate>' + passos +
      '<label class="pc-lbl" for="pcNome">Nome completo do condomínio</label><input class="campo" id="pcNome" maxlength="80" autocomplete="off" placeholder="Ex.: Residencial Jardim Aquarius" value="' + esc(n.nome) + '">' +
      '<label class="pc-lbl" for="pcCurto">Nome curto <small>(como aparece no app e nos e-mails)</small></label><input class="campo" id="pcCurto" maxlength="30" autocomplete="off" placeholder="Ex.: Jardim Aquarius" value="' + esc(n.curto) + '">' +
      '<label class="pc-lbl" for="pcCod">Código <small>(4 letras, não muda depois)</small></label><input class="campo pc-cod" id="pcCod" maxlength="4" autocomplete="off" autocapitalize="characters" placeholder="JDAQ" value="' + esc(n.codigo) + '">' +
      '<label class="pc-check"><input type="checkbox" id="pcAtivo"' + (n.ativo ? ' checked' : '') + '><span><b>Já está ativo</b><small>Deixe desmarcado durante a transição: as rotinas automáticas (boletos, contas, relatórios) ainda não incluem o condomínio.</small></span></label>' +
      '<p class="pc-erro" id="pcNovoErro" role="alert" hidden></p>' +
      '<div class="pc-acoes pc-acoes-col"><button class="bt" type="button" data-pcacao="novoPasso2"><span>Continuar</span></button></div>' +
      '<p class="pc-nota">No próximo passo: CNPJ, endereço, bairro, CEP e cidade. Nada é gravado antes de você tocar em Salvar.</p></form></div>';
  }
  pcCorpo(h);
}
"""
t = t[:ini] + NOVO + t[fim:]

# ---------- salvar ----------
ini = t.index("function pcNovoSalvar(depois) {")
fim = t.index("/* ---------- Perguntas do formulário ---------- */")
SALVAR = r"""function pcNovoSalvar(depois) {
  var n = PC.novo, er = $('pcNovoErro');
  if (!n || !er) return;
  er.hidden = true;
  if (!pcNovoPasso1Ok(false)) { pcIr('novo', true); pcNovoPasso1Ok(true); return; }
  if (!pcSoNumeros(n.cnpj)) return pcNovoFalha('Escreva o CNPJ do condomínio.', 'pcCnpj');
  if (!pcCnpjOk(n.cnpj)) return pcNovoFalha('O CNPJ não confere. São 14 números; veja se algum foi trocado.', 'pcCnpj');
  if (n.endereco.trim().length < 5) return pcNovoFalha('Escreva o endereço (rua e número).', 'pcEnd');
  if (n.bairro.trim().length < 2) return pcNovoFalha('Escreva o bairro.', 'pcBairro');
  if (pcSoNumeros(n.cep).length !== 8) return pcNovoFalha('O CEP tem 8 números.', 'pcCep');
  if (n.cidade.trim().length < 2) return pcNovoFalha('Escreva a cidade (ex.: São José dos Campos - SP).', 'pcCidade');
  var pt = n.ponto.trim();
  if (pt && !/^-?\d{1,3}(\.\d+)?\s*[,; ]\s*-?\d{1,3}(\.\d+)?$/.test(pt) && !/^https:\/\//i.test(pt)) return pcNovoFalha('Não consegui ler o ponto no mapa. Cole no formato -23.175749,-45.847217 ou deixe em branco.', 'pcPonto');
  // o gravar() trava o botão tocado e os campos; o outro botão de salvar trava aqui, para não haver dois destinos em disputa
  var outro = document.querySelector('#pcNovoForm [data-pcacao="novoSalvar"]:not([data-depois="' + depois + '"])');
  if (outro) outro.disabled = true;
  api('perfil.condominioNovo', { nome: n.nome.trim(), nomeCurto: n.curto.trim(), codigo: n.codigo, ativo: !!n.ativo,
    cnpj: pcSoNumeros(n.cnpj), endereco: n.endereco.trim(), bairro: n.bairro.trim(), cep: pcSoNumeros(n.cep), cidade: n.cidade.trim(), ponto: pt }).then(function (r) {
    if (r.ignorado) return;
    if (outro && document.body.contains(outro)) outro.disabled = false;
    if (!r.ok) {
      if (r.codigo === 'REDE' || r.codigo === 'EM_CURSO') return; // o gravar() já avisou, com Tentar de novo
      var id = PC_NOVO_CAMPOS[r.campo] || '';
      if (/^pc(Nome|Curto|Cod)$/.test(id) || /c[oó]digo|nome curto/i.test(r.mensagem || '')) { pcIr('novo', true); pcNovoFalha(r.mensagem, /nome curto/i.test(r.mensagem || '') ? 'pcCurto' : (id || 'pcCod')); }
      else pcNovoFalha(r.mensagem, id);
      return;
    }
    avisar(r.nome + ' cadastrado (linha ' + r.linha + ' da CARACTERÍSTICAS)');
    PC.novo = null; PC.lista = null; PC.cond = null;
    if (depois === 'enviar') { PC.gerarRel = r.codigo; PC.destaque = 'pcEnviar'; pcIr('c.' + r.codigo, true); }
    else pcIr('k.' + r.codigo, true);
  });
}

"""
t = t[:ini] + SALVAR + t[fim:]

# ---------- eventos ----------
troca("    case 'novoSalvar': pcNovoSalvar(b.getAttribute('data-depois')); break;\n",
      "    case 'novoSalvar': pcNovoSalvar(b.getAttribute('data-depois')); break;\n"
      "    case 'novoPasso2': if (pcNovoPasso1Ok(true)) pcIr('novo.2'); break; // v1.47\n")
troca("""function pcEntrada(e) {
  var t = e.target, n = PC.novo;
  if (!n || !/^pc(Nome|Curto|Cod)$/.test(t.id)) return;
""", """function pcEntrada(e) {
  var t = e.target, n = PC.novo;
  if (n && /^pc(Cnpj|End|Bairro|Cep|Cidade|Ponto)$/.test(t.id)) { // v1.47: passo 2 (dados do condomínio)
    if (t.id === 'pcCnpj') { var c = pcMascaraCnpj(t.value); if (t.value !== c) t.value = c; n.cnpj = c; }
    else if (t.id === 'pcCep') { var p = pcMascaraCep(t.value); if (t.value !== p) t.value = p; n.cep = p; }
    else n[{ pcEnd: 'endereco', pcBairro: 'bairro', pcCidade: 'cidade', pcPonto: 'ponto' }[t.id]] = t.value;
    t.classList.remove('falhou'); t.removeAttribute('aria-invalid');
    $('pcNovoErro').hidden = true;
    return;
  }
  if (!n || !/^pc(Nome|Curto|Cod)$/.test(t.id)) return;
  t.classList.remove('falhou'); t.removeAttribute('aria-invalid');
""")
troca("  else if (/^pc(Nome|Curto|Cod)$/.test(e.target.id)) e.preventDefault();",
      "  else if (/^pc(Nome|Curto|Cod)$/.test(e.target.id)) { e.preventDefault(); var b1 = document.querySelector('#pc [data-pcacao=\"novoPasso2\"]'); if (b1) b1.click(); } // v1.47: Enter = Continuar\n"
      "  else if (/^pc(Cnpj|End|Bairro|Cep|Cidade|Ponto)$/.test(e.target.id)) e.preventDefault(); // no passo 2, salvar é sempre pelo botão (são dois destinos)")

# ---------- sininho: novidade com link ----------
troca("""function executarAviso(tipo, ref) {
  if (tipo === 'pedido') abrirPedidos(ref);""", """/* v1.47: novidade com link (coluna LINK da aba Novidades). "?m=..." abre a tela do próprio app; https abre em outra aba. */
function abrirLinkAviso(ref) {
  ref = String(ref || '');
  if (ref.charAt(0) === '?') {
    var q; try { q = new URLSearchParams(ref.slice(1)); } catch (e) { return; }
    var m = q.get('m') || 'tarefas';
    if (!MODULOS.hasOwnProperty(m) || !MODULOS[m].pode()) { avisar('Este atalho não está disponível para o seu acesso.'); return; }
    if (m === 'tarefas') q.delete('m');
    var txt = q.toString();
    try { history.pushState({ m: m }, '', location.pathname + (txt ? '?' + txt : '')); } catch (e) {}
    if (m === 'perfil' && modAtual === 'perfil' && PC && $('pc')) pcMostrar(pcPv());
    else mostrarModulo(m);
    return;
  }
  if (/^https:\\/\\//i.test(ref)) { try { window.open(ref, '_blank', 'noopener'); } catch (e) {} }
}
function executarAviso(tipo, ref) {
  if (tipo === 'link') { // abrir já conta como lido: o aviso some na abertura seguinte do sininho
    var ids = avisosPortal().filter(function (a) { return !a.lido && a.acao && a.acao.tipo === 'link' && a.acao.ref === ref; }).map(function (a) { a.lido = true; return a.id; });
    if (ids.length) { desenharSino(); api('portal.lerAvisos', { ids: ids }); }
    abrirLinkAviso(ref);
    return;
  }
  if (tipo === 'pedido') abrirPedidos(ref);""")

open(out, 'w', encoding='utf-8').write(t)
print('Site 1.47 gerado em', out, '· sha256', hashlib.sha256(t.encode('utf-8')).hexdigest()[:16])
