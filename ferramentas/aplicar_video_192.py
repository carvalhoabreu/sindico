#!/usr/bin/env python3
# Site 1.92: TAREFA POR VÍDEO (piloto; motor 0.72.0+). Prévia aprovada pelo Willian em 06/12/2026 23h54.
# Reservado como 1.90; a 1.91 (tela enxuta) saiu antes, então sai como 1.92 sobre a 1.91 (regra 6 de claude/app-versoes-reservadas).
# (a) Tela do ditado: botão "Vídeo" ao lado da foto (só com regras.videoTarefa e algum condos[].video).
# (b) Gravador: câmera traseira 720p, até N s (parâmetro), a fala vira texto ao vivo (SpeechRecognition), Galeria e Virar câmera.
#     O celular tira 1 foto por segundo do próprio preview (canvas) e escolhe 12 espalhadas; o vídeo NÃO sobe (só se o parâmetro
#     "guardar vídeo original" = Sim: MediaRecorder sem áudio, sobe como anexo comum). Galeria: o mesmo extrator, por busca no vídeo.
# (c) Conferir: 12 fotos, texto editável (com microfone), "Em qual condomínio?" (4 mais usados + Outros…; só para quem tem mais
#     de 1), avisos de privacidade, Enviar → tarefas.video pelo gravar() (idCliente). As fotos sobem em seguida pela fila de anexos
#     (tarefas.anexoIniciar com { ditado, quadro }), sem aparecer na tarefa até a equipe escolher.
# (d) Tarefa: selo "Veio de vídeo", tempo do vídeo nas fotos escolhidas e "Escolher/Trocar fotos" (tarefas.videoFotos / videoTrocar).
# Uso: python3 aplicar_video_192.py <index.html 1.91> <saida>
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
H191 = 'abb578af'  # 8 primeiros do sha256 do 1.91 (commit b9de831)
h = hashlib.sha256(t.encode('utf-8')).hexdigest()
if not h.startswith(H191):
    print('AVISO: o index.html de entrada não é o 1.91 conhecido (' + h[:8] + '). As trocas conferem cada trecho.')

def um(a, b, n=1):
    global t
    assert t.count(a) == n, (a[:90], t.count(a))
    t = t.replace(a, b)

um("var VERSAO_SITE = '1.91';", "var VERSAO_SITE = '1.92';")

# ---------------- CSS ----------------
A_CSS = '.dit-acoes .dit-env:disabled{opacity:.6}\n'
um(A_CSS, A_CSS + """/* v1.92: Tarefa por vídeo */
.dit-acoes .dit-vidbt{flex:0 0 auto;min-height:max(3.25em,44px);padding:0 1em;border-radius:999px;border:1px solid var(--ouro);background:transparent;color:#F8F4EC;display:inline-flex;align-items:center;gap:.45em;font-weight:600;font-size:.9375em;cursor:pointer}
.dit-acoes .dit-vidbt svg{stroke:var(--ouro);width:1.25em;height:1.25em}
.dit-novo{margin:0;font-size:.75em;line-height:1.45;color:rgba(248,244,236,.82);text-align:center}
.dit-novo b{color:var(--ouro-claro)}
.vt .grav-palco{overflow:hidden}
.vt .grav-palco video{width:100%;height:100%;object-fit:cover}
.vt-fala{margin:.6em 1em 0;background:rgba(15,38,70,.9);border:1px solid rgba(201,164,106,.4);border-radius:.875em;padding:.55em .85em;min-height:3.4em}
.vt-fala-r{display:block;font-size:.6875em;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--ouro-claro);margin-bottom:.15em}
.vt-fala p{margin:0;font-size:.9375em;line-height:1.45;max-height:4.35em;overflow:hidden;overflow-wrap:anywhere}
.vt-fala p i{font-style:normal;color:rgba(248,244,236,.6)}
.vt .grav-rod{justify-content:space-around}
.vt-lado{min-width:4.5em;min-height:44px;display:flex;flex-direction:column;align-items:center;gap:.3em;background:none;border:none;color:#C9D0DC;font-size:.75em;font-weight:600;cursor:pointer;padding:0}
.vt-lado span{width:3.2em;height:3.2em;border-radius:50%;border:1px solid #4B5B76;display:inline-flex;align-items:center;justify-content:center}
.vt-lado svg{width:1.45em;height:1.45em;stroke:#fff}
.vt-lado:disabled{opacity:.4;cursor:default}
.janela.vt-jan{width:32em}
.vt-conf{display:flex;flex-direction:column;gap:.85em}
.vt-rot{display:block;font-size:.6875em;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--suave)}
.vt-grade{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:.4em}
.vt-q{position:relative;aspect-ratio:1;border-radius:.6em;overflow:hidden;background:var(--creme)}
.vt-q img{width:100%;height:100%;object-fit:cover;display:block}
.vt-q span,.vt-esc span{position:absolute;left:.25em;bottom:.25em;font-size:.625em;font-weight:600;color:#fff;background:rgba(15,38,70,.78);border-radius:.4em;padding:0 .35em;font-variant-numeric:tabular-nums}
.vt-mais{aspect-ratio:1;border-radius:.6em;border:1.5px dashed var(--ouro);background:#fff;color:#7A5C22;font-weight:700;font-size:.875em;cursor:pointer;min-height:44px;padding:0}
.vt-nota,.vt-lgpd{margin:0;display:flex;gap:.55em;align-items:flex-start;font-size:.8125em;line-height:1.45;border-radius:.75em;padding:.6em .8em}
.vt-nota{background:var(--creme);color:var(--suave)}
.vt-lgpd{border:1px solid var(--ouro);color:var(--azul);background:#FFFCF6}
.vt-nota svg,.vt-lgpd svg{flex:none;width:1.15em;height:1.15em;stroke:#7A5C22}
.vt-ta-w{position:relative}
.vt-ta-w textarea{width:100%;box-sizing:border-box;min-height:5.2em;resize:vertical;border:1px solid var(--linha);border-radius:.75em;padding:.6em 3.5em .6em .75em;font:inherit;font-size:.9375em;line-height:1.45;color:var(--azul);background:#fff}
.vt-ta-w textarea:focus{outline:2px solid var(--ouro);outline-offset:1px}
.vt-voz{position:absolute;right:.4em;top:.4em;width:2.75em;height:2.75em;min-width:44px;min-height:44px;border-radius:50%;border:1px solid var(--linha);background:#fff;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;padding:0}
.vt-voz svg{width:1.2em;height:1.2em;stroke:var(--azul)}
.vt-voz.ouvindo{background:var(--vinho);border-color:var(--vinho)}
.vt-voz.ouvindo svg{stroke:#fff}
.vt-ops .dit-op[aria-checked="true"]{background:var(--azul);border-color:var(--azul);color:#fff}
.vt-acoes{display:flex;gap:.6em;justify-content:flex-end;flex-wrap:wrap}
.vt-acoes .bt{min-height:44px;flex:1 1 9em}
.vt-det{display:flex;flex-wrap:wrap;align-items:center;gap:.6em;padding:.7em 1em;border:1px solid var(--linha);border-radius:.875em;background:#fff;font-size:.875em;color:var(--azul)}
.vt-selo{display:inline-flex;align-items:center;gap:.4em;font-size:.75em;font-weight:600;color:#7A5C22;border:1px solid var(--ouro);border-radius:999px;padding:.25em .7em}
.vt-selo svg{width:1.05em;height:1.05em;stroke:currentColor}
.vt-det-tx{flex:1 1 12em;color:var(--suave)}
.vt-det .agw-bt{min-height:44px}
.vt-esc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.5em}
.vt-esc button{position:relative;aspect-ratio:1;border-radius:.75em;overflow:hidden;border:3px solid transparent;padding:0;background:var(--creme);cursor:pointer;min-height:44px}
.vt-esc button[aria-pressed="true"]{border-color:var(--ouro)}
.vt-esc img{width:100%;height:100%;object-fit:cover;display:block}
.vt-esc i{position:absolute;top:.3em;right:.3em;width:1.6em;height:1.6em;border-radius:50%;background:var(--azul);display:none;align-items:center;justify-content:center}
.vt-esc i svg{width:1em;height:1em;stroke:var(--ouro)}
.vt-esc button[aria-pressed="true"] i{display:inline-flex}
.vt-cont{margin:0;font-size:.8125em;color:var(--suave)}
.vt-prep{display:flex;flex-direction:column;align-items:center;gap:.8em;padding:1.5em 0;color:var(--suave);font-size:.875em}
.anx-tile .anx-dur.vt-t{position:absolute;right:.3em;bottom:.3em;background:rgba(15,38,70,.78);color:#fff;font-size:.6875em;font-weight:600;border-radius:.4em;padding:.05em .4em;font-variant-numeric:tabular-nums}
@media (min-width:768px){.vt-esc{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (prefers-reduced-motion:no-preference){.vt-esc button{transition:border-color .15s ease}}
""")

# ---------------- leitura nova ----------------
um("portal.visibilidade portal.visibilidadePrevia tarefas.chamaveis').split(' ')",
   "portal.visibilidade portal.visibilidadePrevia tarefas.chamaveis tarefas.videoFotos').split(' ')")

# ---------------- fila de anexos: fotos do vídeo ----------------
um("  if (item.item) base.item = item.item; // v1.27: foto de item da inspeção\n",
   "  if (item.item) base.item = item.item; // v1.27: foto de item da inspeção\n"
   "  if (item.quadro !== undefined && item.quadro !== null) { base.quadro = item.quadro; base.ditado = item.ditado; } // v1.92: foto tirada do vídeo\n")
um("  filaApagar(item.idCliente);\n  tirarEnvio(item.idTarefa, tmp);\n  if (!r.ok) { avisar(r.mensagem, true); desenharAnexos(); return r; }",
   "  filaApagar(item.idCliente);\n  tirarEnvio(item.idTarefa, tmp);\n"
   "  if (item.quadro !== undefined && item.quadro !== null) { if (!r.ok) S.vtFalhas = (S.vtFalhas || 0) + 1; return r; } // v1.92: foto do vídeo (oculta até a equipe escolher): sem aviso por foto\n"
   "  if (!r.ok) { avisar(r.mensagem, true); desenharAnexos(); return r; }")
um("      if (tmp && tmp.estado === 'enviando') { proximo(); return; }\n",
   "      if (tmp && tmp.estado === 'enviando') { proximo(); return; }\n      if (S.vtEnviando && S.vtEnviando[item.idCliente]) { proximo(); return; } // v1.92: foto do vídeo já subindo\n")
um("        tmp = { tmp: item.idCliente, etapa: item.etapa, nome: item.nome, progresso: 0, url: item.mini ? URL.createObjectURL(item.mini) : null, estado: 'aguardando', video: !!item.video, duracao: item.duracao || 0, item: item.item || 0 };\n        lista.push(tmp);",
   "        tmp = { tmp: item.idCliente, etapa: item.etapa, nome: item.nome, progresso: 0, url: item.mini ? URL.createObjectURL(item.mini) : null, estado: 'aguardando', video: !!item.video, duracao: item.duracao || 0, item: item.item || 0 };\n        if (item.quadro === undefined || item.quadro === null) lista.push(tmp); // v1.92: foto do vídeo não aparece na tarefa")
um("      if (lista.some(function (x) { return x.tmp === item.idCliente; })) return;\n      lista.push({ tmp: item.idCliente,",
   "      if (lista.some(function (x) { return x.tmp === item.idCliente; })) return;\n      if (item.quadro !== undefined && item.quadro !== null) return; // v1.92\n      lista.push({ tmp: item.idCliente,")

# ---------------- fotos escolhidas: tempo do vídeo no ladrilho ----------------
um("""        h += '<button class="anx-tile" data-verfoto="' + esc(a.id) + '" aria-label="Foto ' + ETAPA_ROT[e] + ' ' + (i + 1) + '">' +
          (S.mini[a.id] ? '<img src="' + S.mini[a.id] + '" alt="">' : '<img data-mini="' + esc(a.id) + '" alt="">') + '</button>';""",
   """        h += '<button class="anx-tile" data-verfoto="' + esc(a.id) + '" aria-label="Foto ' + ETAPA_ROT[e] + ' ' + (i + 1) + (a.quadro != null ? ', do vídeo, ' + durTxt(a.quadro) : '') + '">' +
          (S.mini[a.id] ? '<img src="' + S.mini[a.id] + '" alt="">' : '<img data-mini="' + esc(a.id) + '" alt="">') +
          (a.quadro != null ? '<span class="anx-dur vt-t">' + durTxt(a.quadro) + '</span>' : '') + '</button>'; // v1.92""")

# ---------------- detalhe: Veio de vídeo + Trocar fotos ----------------
um("  h += htmlDitadoDet(t); // v1.83: em triagem / pendência / desfazer\n",
   "  h += htmlDitadoDet(t); // v1.83: em triagem / pendência / desfazer\n  h += htmlVideoDet(t); // v1.92: Veio de vídeo · Trocar fotos\n")
um("    case 'dtAbrir': abrirDitadoSino(b.getAttribute('data-dt')); break; // v1.83\n",
   "    case 'dtAbrir': abrirDitadoSino(b.getAttribute('data-dt')); break; // v1.83\n    case 'vtTrocar': vtTrocar(b.getAttribute('data-id')); break; // v1.92\n")

# ---------------- tela do ditado: botão Vídeo ----------------
um("""<input type="file" accept="image/*,video/*" multiple data-dit-arq="1"></label>' +
    '<button type="button" class="dit-env" data-dit="enviar">""",
   """<input type="file" accept="image/*,video/*" multiple data-dit-arq="1"></label>' +
    (vtPode() ? '<button type="button" class="dit-vidbt" data-dit="video" aria-label="Gravar vídeo da tarefa">' + VT_IC.video + '<span>Vídeo</span></button>' : '') + // v1.92
    '<button type="button" class="dit-env" data-dit="enviar">""")
um("""    '<button type="button" class="dit-link" data-dit="form">Prefiro preencher o formulário</button>' +
    '</div></div>';
  abrirJanela('Diga o que precisa', 'Onde é e o que está acontecendo', h,""",
   """    (vtPode() ? '<p class="dit-novo"><b>Novo:</b> vídeo de até ' + durTxt(vtRegras().duracao) + '. Narre o que está mostrando.</p>' : '') + // v1.92
    '<button type="button" class="dit-link" data-dit="form">Prefiro preencher o formulário</button>' +
    '</div></div>';
  abrirJanela('Diga o que precisa', vtPode() ? 'Ou grave um vídeo mostrando' : 'Onde é e o que está acontecendo', h,""")
um("      else if (a === 'form') { parar(); fecharCamadas(); abrirNova(); }\n",
   "      else if (a === 'form') { parar(); fecharCamadas(); abrirNova(); }\n"
   "      else if (a === 'video') { parar(); var txv = junta(); D.arqs.forEach(function (x) { try { if (x.url) URL.revokeObjectURL(x.url); } catch (y) {} }); fecharCamadas(); abrirVideoTarefa(txv); } // v1.92\n")

# ---------------- módulo Tarefa por vídeo ----------------
A_MOD = '/** Ditado "Recebido" (ainda sem tarefa): o que foi dito e quando a equipe abre a tarefa. */\n'
um(A_MOD, r"""/* ---------- v1.92: Tarefa por vídeo (piloto; motor 0.72.0+) ---------- */
var VT_IC = {
  video: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10.5l5-3v9l-5-3z"/></svg>',
  galeria: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/></svg>',
  virar: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 0 1 15.5-6.3L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-15.5 6.3L3 16"/><path d="M3 21v-5h5"/></svg>',
  cadeado: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
  olho: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/><path d="M4 4l16 16"/></svg>'
};
var VT_QUADROS = 12, VT_LADO = 1600;
function vtRegras() { return (S.dados && S.dados.regras && S.dados.regras.videoTarefa) || null; }
function vtCondos() { return ((S.dados && S.dados.condos) || []).filter(function (c) { return c.video; }).map(function (c) { return c.codigo; }); }
function vtPode() { return !!vtRegras() && vtCondos().length > 0 && !!window.HTMLCanvasElement; }
/** n itens espalhados por igual (o primeiro e o último entram). */
function vtEspalhar(lista, n) {
  if (lista.length <= n) return lista.slice();
  var out = [];
  for (var k = 0; k < n; k++) out.push(lista[Math.round(k * (lista.length - 1) / (n - 1))]);
  return out;
}
/** Tira uma foto (1600 px) e a miniatura (320 px) do quadro atual de um <video>. */
function vtFoto(v, seg) {
  return new Promise(function (ok) {
    var w = v.videoWidth, hh = v.videoHeight;
    if (!w || !hh) { ok(null); return; }
    var c = document.createElement('canvas'), k = Math.min(1, VT_LADO / Math.max(w, hh));
    c.width = Math.round(w * k); c.height = Math.round(hh * k);
    try { c.getContext('2d').drawImage(v, 0, 0, c.width, c.height); } catch (e) { ok(null); return; }
    var m = document.createElement('canvas'), km = Math.min(1, 320 / Math.max(c.width, c.height));
    m.width = Math.round(c.width * km); m.height = Math.round(c.height * km);
    m.getContext('2d').drawImage(c, 0, 0, m.width, m.height);
    c.toBlob(function (b) {
      if (!b) { ok(null); return; }
      m.toBlob(function (mb) { ok({ seg: Math.round(seg * 10) / 10, blob: b, mini: mb, url: URL.createObjectURL(mb || b) }); }, 'image/jpeg', 0.7);
    }, 'image/jpeg', 0.78);
  });
}
/** Galeria: tira as 12 fotos procurando os pontos do vídeo (só os primeiros N s, o limite do parâmetro). */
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
        if (i >= pontos.length) { clearTimeout(tm); sair({ fotos: fotos.filter(Boolean), dur: Math.round(dur), cortado: dur > maxSeg + 1 }); return; }
        var alvo = Math.max(0, pontos[i]), passou = false;
        var t2 = setTimeout(function () { if (!passou) { passou = true; i++; proxima(); } }, 4000);
        v.onseeked = function () {
          if (passou) return; passou = true; clearTimeout(t2);
          vtFoto(v, alvo).then(function (f) { fotos.push(f); i++; proxima(); });
        };
        try { v.currentTime = alvo; } catch (e) { passou = true; clearTimeout(t2); i++; proxima(); }
      };
      proxima();
    };
    v.src = u;
  });
}
/** Gravador: mostre e fale. A fala vira texto ao vivo; 1 foto por segundo do próprio preview; nada de vídeo sobe (salvo o parâmetro). */
function abrirVideoTarefa(textoInicial) {
  var R = vtRegras(); if (!R) return;
  var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
  var V = { texto: String(textoInicial || '').trim(), parcial: '', fotos: [], t0: 0, seg: 0, gravando: false, ouvindo: false, rec: null, frente: false, stream: null, tick: null, cap: null, mr: null, partes: [], arquivo: null, fechado: false };
  var galeria = function () {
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
  };
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { avisar('Este aparelho não grava pelo app: escolha um vídeo da galeria.'); galeria(); return; }
  var el = document.createElement('div');
  el.className = 'grav vt'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-label', 'Gravar vídeo da tarefa');
  el.innerHTML = '<div class="grav-topo"><div><b>Mostre e fale</b><br><small>Até ' + durTxt(R.duracao) + ' · a fala vira texto</small></div>' +
    '<button type="button" class="grav-x" data-vt="fechar" aria-label="Fechar">' + IC.fechar + '</button></div>' +
    '<div class="grav-palco"><video id="vtVid" playsinline muted autoplay></video><div class="grav-tempo" id="vtTempo" hidden><i></i><span>0:00 / ' + durTxt(R.duracao) + '</span></div></div>' +
    '<div class="vt-fala"><span class="vt-fala-r">O que você está dizendo</span><p id="vtFala" aria-live="polite"></p></div>' +
    '<p class="grav-msg" id="vtMsg">Toque no botão vermelho e fale enquanto mostra o problema.</p>' +
    '<div class="grav-rod"><button type="button" class="vt-lado" data-vt="galeria"><span>' + VT_IC.galeria + '</span>Galeria</button>' +
    '<button type="button" class="grav-rec" id="vtRec" data-vt="rec" aria-label="Começar a gravar"><i></i></button>' +
    '<button type="button" class="vt-lado" data-vt="virar"><span>' + VT_IC.virar + '</span>Virar</button></div>';
  document.body.appendChild(el);
  var vid = el.querySelector('#vtVid'), tempo = el.querySelector('#vtTempo'), msg = el.querySelector('#vtMsg'), fala = el.querySelector('#vtFala');
  var pintarFala = function () {
    fala.innerHTML = V.texto || V.parcial ? esc(V.texto) + (V.parcial ? ' <i>' + esc(V.parcial) + '</i>' : '') : '<i>' + (V.gravando ? 'Ouvindo…' : 'Sua fala aparece aqui.') + '</i>';
    fala.scrollTop = fala.scrollHeight;
  };
  var pararVoz = function () { V.ouvindo = false; if (V.rec) { try { V.rec.stop(); } catch (e) {} } };
  var ouvir = function () {
    if (!Rec || V.ouvindo || V.fechado) return;
    var rec = new Rec(); rec.lang = 'pt-BR'; rec.interimResults = true; rec.continuous = false; rec.maxAlternatives = 1;
    V.rec = rec; V.ouvindo = true;
    rec.onresult = function (e) {
      var p = '';
      for (var i = e.resultIndex; i < e.results.length; i++) {
        var tx = e.results[i][0].transcript;
        if (e.results[i].isFinal) V.texto = (V.texto + ' ' + tx).replace(/\s+/g, ' ').trim().slice(0, 2000); else p += tx;
      }
      V.parcial = p.trim(); pintarFala();
    };
    rec.onerror = function (e) { if (e && (e.error === 'not-allowed' || e.error === 'service-not-allowed')) { V.ouvindo = false; msg.textContent = 'Microfone bloqueado: grave assim mesmo e escreva o texto na próxima tela.'; } };
    rec.onend = function () {
      V.rec = null;
      if (V.parcial) { V.texto = (V.texto + ' ' + V.parcial).trim().slice(0, 2000); V.parcial = ''; }
      if (V.ouvindo && V.gravando && !V.fechado) { V.ouvindo = false; ouvir(); return; }
      V.ouvindo = false; pintarFala();
    };
    try { rec.start(); } catch (e) { V.ouvindo = false; }
  };
  var ligarCamera = function () {
    if (V.stream) V.stream.getTracks().forEach(function (k) { k.stop(); });
    return navigator.mediaDevices.getUserMedia({ video: { facingMode: V.frente ? 'user' : 'environment', width: { ideal: 1280 }, height: { ideal: 720 } }, audio: false }).then(function (s) {
      if (V.fechado) { s.getTracks().forEach(function (k) { k.stop(); }); return; }
      V.stream = s; vid.srcObject = s; try { var pp = vid.play(); if (pp && pp.catch) pp.catch(function () {}); } catch (e) {} // fechar no meio interrompe o play: sem erro no console
    });
  };
  var fechar = function () {
    V.fechado = true; clearInterval(V.tick); clearInterval(V.cap); pararVoz();
    try { if (V.mr && V.mr.state !== 'inactive') { V.mr.onstop = null; V.mr.stop(); } } catch (e) {}
    if (V.stream) V.stream.getTracks().forEach(function (k) { k.stop(); });
    if (el.parentNode) el.parentNode.removeChild(el);
    document.removeEventListener('keydown', tecla);
  };
  var tecla = function (e) { if (e.key === 'Escape') { V.fotos.forEach(function (f) { try { URL.revokeObjectURL(f.url); } catch (x) {} }); fechar(); } };
  document.addEventListener('keydown', tecla);
  var capturar = function () {
    if (!V.gravando || vid.readyState < 2) return;
    var s = (Date.now() - V.t0) / 1000;
    vtFoto(vid, s).then(function (f) { if (f && !V.fechado) V.fotos.push(f); });
  };
  var comecar = function () {
    V.gravando = true; V.t0 = Date.now(); V.fotos = [];
    tempo.hidden = false;
    var b = el.querySelector('#vtRec'); b.classList.add('parar'); b.setAttribute('aria-label', 'Parar de gravar');
    el.querySelector('[data-vt="galeria"]').disabled = true;
    if (R.guardar) el.querySelector('[data-vt="virar"]').disabled = true; // o arquivo gravado não troca de câmera no meio
    msg.textContent = 'Gravando… mostre e fale. Toque no quadrado para parar.';
    if (R.guardar && window.MediaRecorder && V.stream) {
      try { V.partes = []; V.mr = new MediaRecorder(V.stream, { videoBitsPerSecond: 2000000 }); V.mr.ondataavailable = function (e) { if (e.data && e.data.size) V.partes.push(e.data); }; V.mr.start(1000); } catch (e) { V.mr = null; }
    }
    setTimeout(capturar, 200); // a 1ª foto sai em 0:00 (as outras de segundo em segundo)
    V.cap = setInterval(capturar, 1000);
    V.tick = setInterval(function () {
      var s = Math.floor((Date.now() - V.t0) / 1000);
      tempo.querySelector('span').textContent = durTxt(s) + ' / ' + durTxt(R.duracao);
      if (s >= R.duracao) parar();
    }, 250);
    ouvir(); pintarFala();
  };
  var parar = function () {
    if (!V.gravando) return;
    V.gravando = false; clearInterval(V.tick); clearInterval(V.cap);
    V.seg = Math.max(1, Math.min(R.duracao, Math.round((Date.now() - V.t0) / 1000)));
    pararVoz();
    msg.textContent = 'Separando as fotos…';
    var ultima = vtFoto(vid, V.seg).then(function (f) { if (f) V.fotos.push(f); });
    var arquivo = new Promise(function (ok) {
      if (!V.mr || V.mr.state === 'inactive') { ok(null); return; }
      V.mr.onstop = function () { var tipo = (V.mr.mimeType || 'video/webm').split(';')[0]; ok(new File([new Blob(V.partes, { type: tipo })], 'video-tarefa.' + (/mp4/.test(tipo) ? 'mp4' : 'webm'), { type: tipo })); };
      try { V.mr.stop(); } catch (e) { ok(null); }
    });
    Promise.all([ultima, arquivo, new Promise(function (ok) { setTimeout(ok, 450); })]).then(function (rs) {
      if (V.parcial) { V.texto = (V.texto + ' ' + V.parcial).trim(); V.parcial = ''; }
      var todas = V.fotos.slice().sort(function (a, b) { return a.seg - b.seg; });
      var doze = vtEspalhar(todas, VT_QUADROS);
      todas.forEach(function (f) { if (doze.indexOf(f) < 0) { try { URL.revokeObjectURL(f.url); } catch (e) {} } });
      V.fotos = []; fechar();
      if (!doze.length) { avisar('Não saiu nenhuma foto. Grave de novo, com mais luz.', true); return; }
      vtConferir({ texto: V.texto, fotos: doze, seg: V.seg, arquivo: rs[1] });
    });
  };
  el.addEventListener('click', function (e) {
    var b = e.target.closest('[data-vt]'); if (!b || b.disabled) return;
    var a = b.getAttribute('data-vt');
    if (a === 'fechar') { V.fotos.forEach(function (f) { try { URL.revokeObjectURL(f.url); } catch (x) {} }); fechar(); }
    else if (a === 'rec') { if (V.gravando) parar(); else comecar(); }
    else if (a === 'galeria') galeria();
    else if (a === 'virar') { V.frente = !V.frente; ligarCamera().catch(function () { V.frente = !V.frente; avisar('Não deu para trocar a câmera.', true); }); }
  });
  pintarFala();
  ligarCamera().catch(function () {
    fechar();
    avisar('Sem acesso à câmera. Escolha um vídeo da galeria.', true);
    galeria();
  });
}
/** Conferir e enviar: fotos, texto (editável, com microfone), condomínio (só para quem tem mais de 1) e privacidade. */
function vtConferir(V) {
  var R = vtRegras(); if (!R) return;
  var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
  var cods = vtCondos(), escolha = cods.length === 1 ? cods[0] : '', abertas = false;
  var uso = {}; (S.dados.tarefas || []).forEach(function (x) { uso[x.condo] = (uso[x.condo] || 0) + 1; });
  var ops = cods.slice().sort(function (a, b) { return (uso[b] || 0) - (uso[a] || 0) || cmpNome(nomeCondo(a), nomeCondo(b)); });
  var grade = function () {
    var mostra = abertas || V.fotos.length <= 6 ? V.fotos : V.fotos.slice(0, 5);
    return mostra.map(function (f, k) { return '<div class="vt-q"><img src="' + f.url + '" alt="Foto ' + (k + 1) + ' do vídeo, ' + durTxt(f.seg) + '"><span>' + durTxt(f.seg) + '</span></div>'; }).join('') +
      (mostra.length < V.fotos.length ? '<button type="button" class="vt-mais" data-vt="mais" aria-label="Ver as ' + V.fotos.length + ' fotos">+' + (V.fotos.length - mostra.length) + '</button>' : '');
  };
  var bt = function (k, oculto) { return '<button type="button" class="dit-op" role="radio" aria-checked="' + (k === escolha) + '"' + (oculto ? ' hidden data-vt-mais="1"' : '') + ' data-vt-condo="' + esc(k) + '">' + esc(nomeCondo(k)) + '</button>'; };
  var h = '<div class="jan-corpo vt-conf">' +
    '<span class="vt-rot">' + V.fotos.length + ' fotos tiradas do vídeo</span>' +
    '<div class="vt-grade" id="vtGrade">' + grade() + '</div>' +
    '<p class="vt-nota">' + VT_IC.cadeado + '<span>' + (V.arquivo ? 'Vão as fotos, o texto e o vídeo (Configurações: guardar vídeo original).' : 'Só as fotos e o texto são enviados. O vídeo fica no seu celular.') + (V.cortado ? ' Só os primeiros ' + durTxt(R.duracao) + ' viraram fotos.' : '') + '</span></p>' +
    '<label class="vt-rot" for="vtTa">O que você falou</label>' +
    '<div class="vt-ta-w"><textarea id="vtTa" rows="3" maxlength="2000"' + (Rec ? ' data-mic="1"' : '') + ' placeholder="Diga ou escreva o que o vídeo mostra e onde é">' + esc(V.texto || '') + '</textarea>' +
    (Rec ? '<button type="button" class="vt-voz" data-vt="voz" aria-label="Ditar o texto">' + DIT_IC.mic + '</button>' : '') + '</div>' +
    '<div id="vtUrg"></div>' +
    (cods.length > 1 ? '<span class="vt-rot" id="vtCondoR">Em qual condomínio?</span><div class="dit-ops vt-ops" role="radiogroup" aria-labelledby="vtCondoR">' +
      ops.map(function (k, n) { return bt(k, n >= 4 && k !== escolha); }).join('') +
      (ops.length > 4 ? '<button type="button" class="dit-op" data-vt="maisCondos">Outros…</button>' : '') + '</div>' : '') +
    '<p class="vt-lgpd">' + VT_IC.olho + '<span>Evite filmar rostos e placas. A equipe escolhe ' + (R.escolher || 2) + ' fotos para a tarefa e as demais são apagadas.</span></p>' +
    '<p class="dit-erro" id="vtErro" role="alert" hidden style="color:var(--vinho)"></p>' +
    '<div class="vt-acoes"><button type="button" class="bt claro" data-vt="refazer">Gravar de novo</button><button type="button" class="bt" data-vt="enviar"><span>Enviar</span></button></div></div>';
  var liberar = function () { V.fotos.forEach(function (f) { try { URL.revokeObjectURL(f.url); } catch (e) {} }); };
  abrirJanela('Conferir e enviar', 'Vídeo de ' + durTxt(V.seg) + ' · a equipe faz o resto', h, 'centro vt-jan', function (raiz) {
    var ta = raiz.querySelector('#vtTa'), er = raiz.querySelector('#vtErro'), rec = null, ouvindo = false;
    var urg = function () { var p = dtPalavra(ta.value); raiz.querySelector('#vtUrg').innerHTML = p ? '<div class="dit-urg" style="color:var(--vinho);border-color:var(--vinho)">' + DIT_IC.alerta + '<span>"' + esc(p) + '": vai como <b>Urgência</b> e o aviso sai na hora.</span></div>' : ''; };
    var pararVoz = function () { ouvindo = false; if (rec) { try { rec.stop(); } catch (e) {} } var b = raiz.querySelector('.vt-voz'); if (b) b.classList.remove('ouvindo'); };
    var ditar = function () {
      if (ouvindo) { pararVoz(); return; }
      rec = new Rec(); rec.lang = 'pt-BR'; rec.interimResults = false; rec.continuous = false; ouvindo = true;
      raiz.querySelector('.vt-voz').classList.add('ouvindo');
      rec.onresult = function (e) { for (var i = e.resultIndex; i < e.results.length; i++) if (e.results[i].isFinal) ta.value = (ta.value + ' ' + e.results[i][0].transcript).replace(/\s+/g, ' ').trim().slice(0, 2000); urg(); };
      rec.onend = function () { rec = null; pararVoz(); };
      try { rec.start(); } catch (e) { pararVoz(); }
    };
    var enviar = function () {
      pararVoz();
      if (cods.length > 1 && !escolha) { er.textContent = 'Escolha o condomínio.'; er.hidden = false; var b1 = raiz.querySelector('[data-vt-condo]'); if (b1) b1.focus(); return; }
      er.hidden = true;
      var dados = { texto: ta.value.trim(), quadros: V.fotos.length, duracao: V.seg };
      if (escolha) dados.condo = escolha;
      gravar('tarefas.video', dados).then(function (r) {
        if (r.ignorado) return;
        if (!r.ok && r.codigo === 'PRECISA_CONDO') { er.textContent = 'Escolha o condomínio.'; er.hidden = false; return; }
        if (!r.ok) { er.textContent = r.codigo === 'REDE' ? 'Sem internet. Nada foi perdido: tente de novo.' : r.mensagem; er.hidden = false; return; }
        var id = r.tarefa.id, dit = r.ditado.id, fotos = V.fotos.slice();
        fecharCamadas();
        vtSubirFotos(id, dit, fotos);
        if (V.arquivo) enviarAnexo(id, V.arquivo, 'Documento', { duracao: V.seg });
        var quando = r.ditado && r.ditado.rodadaTxt ? ' (' + r.ditado.rodadaTxt + ')' : '';
        avisar((r.palavra && !r.nota ? 'Tarefa aberta como Urgência' : 'Tarefa aberta') + ' no ' + nomeCondo(r.tarefa.condo) + ' · a equipe escolhe ' + (R.escolher || 2) + ' fotos e organiza' + quando, false, { rotulo: 'Ver', seg: 8, fn: function () { abrirTarefa(id); } });
        if (r.nota) setTimeout(function () { avisar(r.nota, true); }, 8200);
        recarregar();
      });
    };
    raiz.addEventListener('click', function (e) {
      var bc = e.target.closest('[data-vt-condo]');
      if (bc) { escolha = bc.getAttribute('data-vt-condo'); raiz.querySelectorAll('[data-vt-condo]').forEach(function (x) { x.setAttribute('aria-checked', String(x === bc)); }); er.hidden = true; return; }
      var b = e.target.closest('[data-vt]'); if (!b) return;
      var a = b.getAttribute('data-vt');
      if (a === 'mais') { abertas = true; raiz.querySelector('#vtGrade').innerHTML = grade(); }
      else if (a === 'maisCondos') { raiz.querySelectorAll('[data-vt-mais]').forEach(function (x) { x.hidden = false; }); b.remove(); }
      else if (a === 'voz') ditar();
      else if (a === 'refazer') { pararVoz(); var tx = ta.value; liberar(); fecharCamadas(); abrirVideoTarefa(tx); }
      else if (a === 'enviar') enviar();
    });
    ta.addEventListener('input', urg);
    urg();
  });
}
/** As fotos sobem uma de cada vez pela fila de anexos (sem sinal, ficam no aparelho e vão depois). Não aparecem até a escolha. */
function vtSubirFotos(id, dit, fotos) {
  S.vtFalhas = 0;
  var k = 0, base = Date.now();
  var proxima = function () {
    if (k >= fotos.length) {
      fotos.forEach(function (f) { try { URL.revokeObjectURL(f.url); } catch (e) {} });
      if (S.vtFalhas) avisar(S.vtFalhas + (S.vtFalhas === 1 ? ' foto do vídeo não foi enviada.' : ' fotos do vídeo não foram enviadas.') + ' A equipe usa as que chegaram.', true);
      return;
    }
    var f = fotos[k], n = k++;
    var item = { idCliente: novoIdCliente(), idTarefa: id, etapa: 'Antes', origem: 'app', idObs: '', original: f.blob.size, criadoEm: base + n, video: false, duracao: 0, item: 0,
      quadro: f.seg, ditado: dit, blob: f.blob, mini: f.mini, nome: 'video-' + ('0' + (n + 1)).slice(-2) + '.jpg', tipo: 'image/jpeg' };
    var tmp = { tmp: item.idCliente, etapa: 'Antes', progresso: 0, estado: 'preparando' };
    S.vtEnviando = S.vtEnviando || {}; S.vtEnviando[item.idCliente] = 1;
    filaGravar(item).then(function () { return enviarItem(item, tmp); }).then(function (r) {
      // a marca fica nas que subiram (a fila do aparelho pode ler o item antes de a exclusão terminar); sem sinal, sai para a fila reenviar
      if (r && !r.ok && r.codigo === 'REDE') delete S.vtEnviando[item.idCliente];
      if (r && !r.ok && r.codigo === 'REDE') { fotos.slice(k).forEach(function (g, j) { var it2 = { idCliente: novoIdCliente(), idTarefa: id, etapa: 'Antes', origem: 'app', idObs: '', original: g.blob.size, criadoEm: base + k + j, video: false, duracao: 0, item: 0, quadro: g.seg, ditado: dit, blob: g.blob, mini: g.mini, nome: 'video-' + ('0' + (k + j + 1)).slice(-2) + '.jpg', tipo: 'image/jpeg' }; filaGravar(it2); }); k = fotos.length; }
      proxima();
    }, function () { delete S.vtEnviando[item.idCliente]; proxima(); });
  };
  proxima();
}
/** Selo e ação no detalhe da tarefa. */
function htmlVideoDet(t) {
  if (!t || !t.veioDeVideo) return '';
  var i = t.videoInfo || {};
  return '<div class="vt-det"><span class="vt-selo">' + VT_IC.video + 'Veio de vídeo</span>' +
    '<span class="vt-det-tx">' + (i.escolhidas ? 'Fotos de antes tiradas do vídeo' + (i.duracao ? ' de ' + durTxt(i.duracao) : '') + '.' : 'A equipe escolhe as fotos do vídeo.') + '</span>' +
    (i.trocar ? '<button type="button" class="agw-bt" data-acao="vtTrocar" data-id="' + esc(t.id) + '">' + (i.escolhidas ? 'Trocar fotos' : 'Escolher fotos') + '</button>' : '') + '</div>';
}
/** Escolher/trocar as fotos de antes entre as do vídeo (quem abriu ou o Master; até 7 dias da escolha). */
function vtTrocar(id) {
  if (!id) return;
  var R = vtRegras() || { escolher: 2 }, max = R.escolher || 2;
  abrirJanela('Fotos do vídeo', 'Carregando…', '<div class="jan-corpo vt-prep"><i class="anx-gira" aria-hidden="true"></i><span>Buscando as fotos…</span></div>', 'centro vt-jan', function (raiz) {
    api('tarefas.videoFotos', { id: id }).then(function (r) {
      if (!document.body.contains(raiz)) return;
      if (!r.ok) { fecharCamadas(); avisar(r.mensagem || 'Não deu para abrir as fotos do vídeo.', true); return; }
      var sel = r.fotos.filter(function (f) { return f.escolhida; }).map(function (f) { return f.id; });
      var corpo = raiz.querySelector('.jan-corpo');
      var pintar = function () {
        corpo.className = 'jan-corpo vt-conf';
        corpo.innerHTML = '<p class="vt-cont" id="vtCont" aria-live="polite">' + sel.length + ' de ' + max + ' escolhidas · toque para marcar ou desmarcar</p>' +
          '<div class="vt-esc">' + r.fotos.map(function (f, k) {
            return '<button type="button" aria-pressed="' + (sel.indexOf(f.id) >= 0) + '" data-vt-f="' + esc(f.id) + '" aria-label="Foto ' + (k + 1) + ', ' + esc(f.tempo) + '">' +
              (f.mini ? '<img src="data:image/jpeg;base64,' + f.mini + '" alt="">' : '') + '<span>' + esc(f.tempo) + '</span><i>' + DIT_IC.ok + '</i></button>';
          }).join('') + '</div>' +
          '<p class="vt-nota">' + VT_IC.olho + '<span>As que não forem escolhidas continuam fora da tarefa e são apagadas.</span></p>' +
          '<div class="vt-acoes"><button type="button" class="bt claro" data-vt="cancelar">Cancelar</button><button type="button" class="bt" data-vt="salvar"' + (sel.length ? '' : ' disabled') + '><span>Salvar</span></button></div>';
      };
      var sub = raiz.querySelector('.jan-cab small'); if (sub) sub.textContent = r.escolhidas ? 'Trocar as fotos de antes' : 'Escolher as fotos de antes';
      pintar();
      raiz.addEventListener('click', function (e) {
        var bf = e.target.closest('[data-vt-f]');
        if (bf) {
          var fid = bf.getAttribute('data-vt-f'), k = sel.indexOf(fid);
          if (k >= 0) sel.splice(k, 1); else if (sel.length < max) sel.push(fid); else { sel.shift(); sel.push(fid); }
          raiz.querySelectorAll('[data-vt-f]').forEach(function (x) { x.setAttribute('aria-pressed', String(sel.indexOf(x.getAttribute('data-vt-f')) >= 0)); });
          raiz.querySelector('#vtCont').textContent = sel.length + ' de ' + max + ' escolhidas · toque para marcar ou desmarcar';
          raiz.querySelector('[data-vt="salvar"]').disabled = !sel.length;
          return;
        }
        var b = e.target.closest('[data-vt]'); if (!b) return;
        if (b.getAttribute('data-vt') === 'cancelar') { fecharCamadas(); return; }
        if (b.getAttribute('data-vt') === 'salvar') {
          gravar('tarefas.videoTrocar', { id: id, fotos: sel.slice() }).then(function (rs) {
            if (rs.ignorado) return;
            if (!rs.ok) { if (rs.codigo !== 'REDE') avisar(rs.mensagem, true); return; }
            fecharCamadas();
            avisar('Fotos de antes: ' + (rs.tempos || []).join(' e '));
            abrirTarefa(id, true);
          });
        }
      });
    });
  });
}
""" + A_MOD)

open(dst, 'w', encoding='utf-8').write(t)
print('ok · ' + dst + ' · sha256 ' + hashlib.sha256(t.encode('utf-8')).hexdigest()[:16])
