# Site 1.94: Vídeo da galeria → manutenção (prévia aprovada em 07/12/2026 20h23). Exige a Tarefa por vídeo (motor 0.72.0+);
# com o motor 0.74.0 a galeria vai até o parâmetro "duração máxima da galeria" (180 s) e a fonte é gravada.
# Com o motor 0.73.0 tudo funciona, com a galeria limitada à duração da câmera (60 s).
# Uso: python3 aplicar_galeria_194.py <index.html>   (confere o hash da 1.93 antes e o da 1.94 depois)
# Cada troca: exatamente 1 ocorrência, senão PARA.
import sys, pathlib, hashlib
p = pathlib.Path(sys.argv[1]); t = p.read_text(encoding='utf-8')
ANTES = '045333da842afc6e71b440913fbe655634409ff4b6682dc366618ff03260f71f'   # site 1.93 (b468ba2)
DEPOIS = 'a488cd658f1aae90e336268a2933c4468062f8af8360bdf95ce27facb95ac4e3'
hh = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()
if hh(t) == DEPOIS: sys.exit('PARAR: o arquivo já está na 1.94')
if hh(t) != ANTES: sys.exit('PARAR: o arquivo não é a 1.93 (b468ba2): ' + hh(t)[:16])
def troca(antigo, novo):
    global t
    n = t.count(antigo)
    if n != 1: sys.exit('PARAR: %d ocorrência(s) de: %s' % (n, antigo[:80]))
    t = t.replace(antigo, novo)

# 1. versão
troca("VERSAO_SITE = '1.93'", "VERSAO_SITE = '1.94'")

# 2. CSS: botão Galeria no ditado (Vídeo e Galeria compactos, ícone sobre o rótulo) + opção do vídeo compartilhado
troca(".dit-novo b{color:var(--ouro-claro)}\n",
""".dit-novo b{color:var(--ouro-claro)}
/* v1.94: Vídeo da galeria */
.dit-acoes.dit-gal{gap:.5em}
.dit-acoes.dit-gal .dit-cam{width:3.25em}
.dit-acoes.dit-gal .dit-vidbt{flex-direction:column;justify-content:center;gap:.1em;padding:.2em .7em;font-size:.75em;min-width:4.6em}
.dit-acoes.dit-gal .dit-vidbt svg{width:1.6em;height:1.6em}
.comp-vid{width:100%;display:flex;align-items:center;gap:.75em;text-align:left;min-height:3.5em;padding:.6em .9em;border-radius:.875em;border:1.5px solid var(--ouro);background:#FFF;color:var(--azul);cursor:pointer;font:inherit}
.comp-vid:focus-visible{outline:2px solid var(--azul);outline-offset:2px}
.comp-vid .comp-vid-ic{flex:none;width:2.4em;height:2.4em;border-radius:50%;background:var(--azul);display:flex;align-items:center;justify-content:center}
.comp-vid .comp-vid-ic svg{stroke:var(--ouro);width:1.25em;height:1.25em}
.comp-vid b{display:block;font-size:.9375em}
.comp-vid small{display:block;font-size:.75em;color:var(--suave2);margin-top:.1em}
.comp-ou{margin:.1em 0 -.2em;font-size:.75em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--suave2);text-align:center}
""")

# 3. tela do Nova (ditado): botão Galeria ao lado de Vídeo
troca("""    '<div class="dit-acoes"><label class="dit-cam" aria-label="Anexar foto ou vídeo">""",
      """    '<div class="dit-acoes' + (vtPode() ? ' dit-gal' : '') + '"><label class="dit-cam" aria-label="Anexar foto ou vídeo">""")
troca("""    (vtPode() ? '<button type="button" class="dit-vidbt" data-dit="video" aria-label="Gravar vídeo da tarefa">' + VT_IC.video + '<span>Vídeo</span></button>' : '') + // v1.92""",
      """    (vtPode() ? '<button type="button" class="dit-vidbt" data-dit="video" aria-label="Gravar vídeo da tarefa">' + VT_IC.video + '<span>Vídeo</span></button>' +
      '<button type="button" class="dit-vidbt" data-dit="galeria" aria-label="Escolher vídeo da galeria">' + VT_IC.galeria + '<span>Galeria</span></button>' : '') + // v1.92 + v1.94""")
troca("""    (vtPode() ? '<p class="dit-novo"><b>Novo:</b> vídeo de até ' + durTxt(vtRegras().duracao) + '. Narre o que está mostrando.</p>' : '') + // v1.92""",
      """    (vtPode() ? '<p class="dit-novo"><b>Novo:</b> grave até ' + durTxt(vtRegras().duracao) + ' ou escolha um vídeo da galeria de até ' + durTxt(vtGaleriaMax()) + '.</p>' : '') + // v1.94""")
troca("""      else if (a === 'video') { parar(); var txv = junta(); D.arqs.forEach(function (x) { try { if (x.url) URL.revokeObjectURL(x.url); } catch (y) {} }); fecharCamadas(); abrirVideoTarefa(txv); } // v1.92""",
      """      else if (a === 'video') { parar(); var txv = junta(); D.arqs.forEach(function (x) { try { if (x.url) URL.revokeObjectURL(x.url); } catch (y) {} }); fecharCamadas(); abrirVideoTarefa(txv); } // v1.92
      else if (a === 'galeria') { // v1.94: direto ao seletor, sem abrir a câmera; cancelar o seletor deixa o ditado como estava
        parar(); pintar();
        escolherArquivos('videogal', function (fs) {
          var fv = vtPrimeiroVideo(fs); if (!fv) return;
          var txg = junta(); D.arqs.forEach(function (x) { try { if (x.url) URL.revokeObjectURL(x.url); } catch (y) {} });
          fecharCamadas(); vtDaGaleria(fv, 'galeria', txg);
        });
      }""")

# 4. regras + escolha de um vídeo só
troca("function vtPode() { return !!vtRegras() && vtCondos().length > 0 && !!window.HTMLCanvasElement; }",
"""function vtPode() { return !!vtRegras() && vtCondos().length > 0 && !!window.HTMLCanvasElement; }
/** v1.94: limite da galeria e do compartilhado (motor 0.74.0: parâmetro, padrão 180 s; motor anterior: o mesmo da câmera). */
function vtGaleriaMax() { var R = vtRegras() || {}; return Math.max(R.duracao || 60, R.galeria || 0); }
/** Um vídeo por vez: devolve o primeiro vídeo da lista e avisa se veio mais de um arquivo. */
function vtPrimeiroVideo(fs) {
  var vs = (fs || []).filter(ehVideoArq), f = vs[0];
  if (!f) { if ((fs || []).length) avisar('Escolha um vídeo.', true); return null; }
  if (fs.length > 1) setTimeout(function () { avisar(vs.length > 1 ? 'Um vídeo por vez: usei o primeiro.' : 'Só o vídeo vira manutenção; os outros arquivos ficaram de fora.'); }, 400);
  return f;
}""")

# 5. fotos do arquivo: vídeo inteiro até o limite, progresso e prazo maior para vídeos longos
troca("""/** Galeria: tira as 12 fotos procurando os pontos do vídeo (só os primeiros N s, o limite do parâmetro). */
function vtFotosDoArquivo(file, maxSeg) {
  return new Promise(function (ok, falha) {
    var u = URL.createObjectURL(file), v = document.createElement('video'), fim = false;
    var sair = function (r, e) { if (fim) return; fim = true; try { v.pause(); v.removeAttribute('src'); v.load(); } catch (x) {} URL.revokeObjectURL(u); if (e) falha(e); else ok(r); };
    var tm = setTimeout(function () { sair(null, { mensagem: 'Não deu para abrir este vídeo aqui. Grave pelo botão vermelho.' }); }, 20000);
    v.muted = true; v.playsInline = true; v.preload = 'auto';
    v.onerror = function () { clearTimeout(tm); sair(null, { mensagem: 'Não deu para abrir este vídeo aqui. Grave pelo botão vermelho.' }); };
    v.onloadedmetadata = function () {
      var dur = isFinite(v.duration) ? v.duration : 0;
      if (!dur) { clearTimeout(tm); sair(null, { mensagem: 'Não deu para ler a duração deste vídeo. Grave pelo botão vermelho.' }); return; }
      var lim = Math.min(dur, maxSeg), pontos = [];
      for (var k = 0; k < VT_QUADROS; k++) pontos.push(Math.min(lim - 0.05, lim * (k + 0.5) / VT_QUADROS));
      var fotos = [], i = 0;
      var proxima = function () {
        if (i >= pontos.length) { clearTimeout(tm); sair({ fotos: fotos.filter(Boolean), dur: Math.round(dur), cortado: dur > maxSeg + 1 }); return; }""",
"""/** Galeria e compartilhado: tira as 12 fotos espalhadas pelo vídeo inteiro (até maxSeg, o limite do parâmetro).
 *  v1.94: aoAvancar(k, n) a cada foto; vídeo longo tem até 90 s para as fotos (passou disso, segue com as que saíram). */
function vtFotosDoArquivo(file, maxSeg, aoAvancar) {
  return new Promise(function (ok, falha) {
    var u = URL.createObjectURL(file), v = document.createElement('video'), fim = false, fotos = [], dur = 0;
    var sair = function (r, e) { if (fim) return; fim = true; try { v.pause(); v.removeAttribute('src'); v.load(); } catch (x) {} URL.revokeObjectURL(u); if (e) falha(e); else ok(r); };
    var MSG = 'Não deu para abrir este vídeo aqui. Tente outro vídeo ou grave pelo botão Vídeo.';
    var tm = setTimeout(function () { sair(null, { mensagem: MSG }); }, 20000);
    v.muted = true; v.playsInline = true; v.preload = 'auto';
    v.onerror = function () { clearTimeout(tm); sair(null, { mensagem: MSG }); };
    v.onloadedmetadata = function () {
      dur = isFinite(v.duration) ? v.duration : 0;
      if (!dur) { clearTimeout(tm); sair(null, { mensagem: 'Não deu para ler a duração deste vídeo. Tente outro vídeo ou grave pelo botão Vídeo.' }); return; }
      var lim = Math.min(dur, maxSeg), pontos = [];
      for (var k = 0; k < VT_QUADROS; k++) pontos.push(Math.min(lim - 0.05, lim * (k + 0.5) / VT_QUADROS));
      var i = 0;
      var pronto = function () { clearTimeout(tm); sair({ fotos: fotos.filter(Boolean), dur: Math.round(dur), cortado: dur > maxSeg + 1 }); };
      clearTimeout(tm); tm = setTimeout(pronto, 90000);
      var proxima = function () {
        if (fim) return;
        if (aoAvancar) { try { aoAvancar(Math.min(i, pontos.length), pontos.length); } catch (x) {} }
        if (i >= pontos.length) { pronto(); return; }""")

# 6. caminho único da galeria e do compartilhado: fotos → Conferir
troca("""/** Gravador: mostre e fale. A fala vira texto ao vivo; 1 foto por segundo do próprio preview; nada de vídeo sobe (salvo o parâmetro). */""",
"""/** v1.94: vídeo da galeria ou compartilhado → tira as fotos (com progresso) → Conferir. fonte: 'galeria' | 'compartilhado'.
 *  Fechar a janela "Um instante" no meio desiste (as fotos que saíram são descartadas). */
function vtDaGaleria(f, fonte, texto) {
  var R = vtRegras(); if (!R || !f) return;
  var lim = vtGaleriaMax(), raizP = null;
  var h0 = '<div class="jan-corpo vt-prep"><i class="anx-gira" aria-hidden="true"></i><span id="vtPrepTx" aria-live="polite">Tirando as fotos do vídeo…</span></div>';
  abrirJanela(fonte === 'compartilhado' ? 'Vídeo compartilhado' : 'Vídeo da galeria', 'Um instante', h0, 'centro vt-jan', function (raiz) { raizP = raiz; });
  var vivo = function () { return raizP && document.body.contains(raizP); };
  vtFotosDoArquivo(f, lim, function (k, n) { var s = vivo() && raizP.querySelector('#vtPrepTx'); if (s) s.textContent = 'Tirando as fotos do vídeo… ' + k + ' de ' + n; }).then(function (r) {
    if (!vivo()) { r.fotos.forEach(function (x) { try { URL.revokeObjectURL(x.url); } catch (e) {} }); return; }
    if (!r.fotos.length) throw { mensagem: 'Não saiu nenhuma foto deste vídeo. Tente outro vídeo ou grave pelo botão Vídeo.' };
    fecharCamadas();
    vtConferir({ texto: texto || '', fotos: r.fotos, seg: Math.max(1, Math.min(r.dur, lim)), lim: lim, cortado: r.cortado, arquivo: R.guardar && !r.cortado ? f : null, galeria: true, fonte: fonte === 'compartilhado' ? 'compartilhado' : 'galeria' });
  }).catch(function (e) { if (!vivo()) return; fecharCamadas(); avisar((e && e.mensagem) || 'Não deu para abrir este vídeo.', true); });
}
/** Gravador: mostre e fale. A fala vira texto ao vivo; 1 foto por segundo do próprio preview; nada de vídeo sobe (salvo o parâmetro). */""")
troca("""  var galeria = function () {
    escolherArquivos('videogal', function (fs) {
      var f = fs[0]; if (!f) return;
      fechar();
      var h0 = '<div class="jan-corpo vt-prep"><i class="anx-gira" aria-hidden="true"></i><span>Tirando as fotos do vídeo…</span></div>';
      abrirJanela('Vídeo da galeria', 'Um instante', h0, 'centro vt-jan');
      vtFotosDoArquivo(f, R.duracao).then(function (r) {
        if (!r.fotos.length) throw { mensagem: 'Não saiu nenhuma foto deste vídeo. Grave pelo botão vermelho.' };
        fecharCamadas();
        vtConferir({ texto: V.texto, fotos: r.fotos, seg: Math.min(r.dur, R.duracao), cortado: r.cortado, arquivo: R.guardar && !r.cortado ? f : null, galeria: true });
      }).catch(function (e) { fecharCamadas(); avisar((e && e.mensagem) || 'Não deu para abrir este vídeo.', true); });
    });
  };""",
"""  var galeria = function () { // v1.94: mesmo caminho do botão Galeria do Nova (vídeo inteiro até o limite da galeria)
    escolherArquivos('videogal', function (fs) {
      var f = vtPrimeiroVideo(fs); if (!f) return;
      fechar();
      vtDaGaleria(f, 'galeria', V.texto);
    });
  };""")

# 7. Conferir: rótulo, microfone já ouvindo, "Escolher outro", fonte para o motor
troca("""(V.cortado ? ' Só os primeiros ' + durTxt(R.duracao) + ' viraram fotos.' : '') + '</span></p>' +
    '<label class="vt-rot" for="vtTa">O que você falou</label>' +""",
"""(V.cortado ? ' Só os primeiros ' + durTxt(V.lim || R.duracao) + ' viraram fotos.' : '') + '</span></p>' +
    '<label class="vt-rot" for="vtTa">' + (V.galeria ? 'Conte o que o vídeo mostra' : 'O que você falou') + '</label>' +""")
troca("""'<div class="vt-acoes"><button type="button" class="bt claro" data-vt="refazer">Gravar de novo</button><button type="button" class="bt" data-vt="enviar"><span>Enviar</span></button></div></div>';""",
"""'<div class="vt-acoes"><button type="button" class="bt claro" data-vt="refazer">' + (V.galeria ? 'Escolher outro' : 'Gravar de novo') + '</button><button type="button" class="bt" data-vt="enviar"><span>Enviar</span></button></div></div>';""")
troca("""      var dados = { texto: ta.value.trim(), quadros: V.fotos.length, duracao: V.seg };
      if (escolha) dados.condo = escolha;""",
"""      var dados = { texto: ta.value.trim(), quadros: V.fotos.length, duracao: V.seg };
      if (escolha) dados.condo = escolha;
      if (V.fonte) dados.fonte = V.fonte; // v1.94 (motor 0.74.0 grava em FONTE DO VÍDEO; sem fonte = câmera)""")
troca("""      else if (a === 'refazer') { pararVoz(); var tx = ta.value; liberar(); fecharCamadas(); abrirVideoTarefa(tx); }""",
"""      else if (a === 'refazer' && V.galeria) { // v1.94: outro vídeo da galeria; cancelar o seletor deixa o Conferir como estava
        pararVoz();
        escolherArquivos('videogal', function (fs) { var fo = vtPrimeiroVideo(fs); if (!fo) return; var txo = ta.value; liberar(); fecharCamadas(); vtDaGaleria(fo, 'galeria', txo); });
      }
      else if (a === 'refazer') { pararVoz(); var tx = ta.value; liberar(); fecharCamadas(); abrirVideoTarefa(tx); }""")
troca("""    ta.addEventListener('input', urg);
    urg();
  });
}
/** As fotos sobem uma de cada vez pela fila de anexos""",
"""    ta.addEventListener('input', urg);
    urg();
    if (V.galeria && Rec && !ta.value.trim()) setTimeout(function () { if (document.body.contains(raiz) && !ouvindo) ditar(); }, 350); // v1.94: já ouvindo
  });
}
/** As fotos sobem uma de cada vez pela fila de anexos""")

# 8. compartilhar: vídeo recebido + ação "Tarefa por vídeo" → "Nova manutenção pelo vídeo" no topo
troca("""  var soFotos = fs.length && fs.every(function (f) { return /^image\\//.test(f.type); });
  S.compEtapa = soFotos ? 'Antes' : 'Documento';""",
"""  var soFotos = fs.length && fs.every(function (f) { return /^image\\//.test(f.type); });
  S.compEtapa = soFotos ? 'Antes' : 'Documento';
  var vidComp = vtPode() && fs.some(ehVideoArq); // v1.94""")
troca("""    (fs.length ? '<div class="comp-recebidos">' + miniaturas + '</div>' : '') +
    (txt ? '<div class="comp-msg">""",
"""    (fs.length ? '<div class="comp-recebidos">' + miniaturas + '</div>' : '') +
    (vidComp ? '<button type="button" class="comp-vid" data-compvid=""><span class="comp-vid-ic">' + VT_IC.video + '</span><span><b>Nova manutenção pelo vídeo</b><small>A equipe monta a tarefa com as fotos do vídeo</small></span></button>' +
      '<p class="comp-ou">ou anexe a uma tarefa</p>' : '') +
    (txt ? '<div class="comp-msg">""")
troca("""      var tt = e.target.closest('[data-compt]');
      if (tt) { aplicarCompartilhado(tt.getAttribute('data-compt'), raiz); return; }""",
"""      if (e.target.closest('[data-compvid]')) { vtDoCompartilhado(); return; } // v1.94
      var tt = e.target.closest('[data-compt]');
      if (tt) { aplicarCompartilhado(tt.getAttribute('data-compt'), raiz); return; }""")
troca("""function novaPeloCompartilhado(busca, raiz) {""",
"""/** v1.94: o vídeo recebido vira manutenção pela Tarefa por vídeo (fotos no celular, a equipe monta). Um vídeo por vez. */
function vtDoCompartilhado() {
  var c = S.comp; if (!c) return;
  var fs = arquivosCompartilhados(c), f = vtPrimeiroVideo(fs); if (!f) return;
  var txt = textoCompartilhado(c);
  S.comp = null; compApagar(); fecharCamadas(); S.compAberto = false;
  vtDaGaleria(f, 'compartilhado', txt ? txt.slice(0, 2000) : '');
}
function novaPeloCompartilhado(busca, raiz) {""")

if DEPOIS != 'DEPOIS_194' and hh(t) != DEPOIS: sys.exit('PARAR: resultado diferente do esperado: ' + hh(t)[:16])
p.write_text(t, encoding='utf-8')
print('ok 1.94', hh(t))
