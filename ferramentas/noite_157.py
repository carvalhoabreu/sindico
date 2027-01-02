# noite_157.py: gera o modo noturno do Conversas a partir do próprio CSS do módulo (cada cor troca conforme o papel: fundo, texto ou borda).
# Uso: python3 ferramentas/noite_157.py — reescreve em index.html o trecho entre /* noite:ini */ e /* noite:fim */. Rodar de novo quando mudar uma cor do módulo.
import re,sys
f='index.html'; s=open(f,encoding='utf8').read()
a=s.index('.cnv{height:100%;'); b=s.index('/* --- Botão que grava (gravar())',a); css=re.sub(r'/\*.*?\*/','',s[a:b] if '/* noite:ini */' not in s[a:b] else s[a:s.index('/* noite:ini */')],flags=re.S)
V={'--azul':('#3A66A8','','#7D9CCB'),'--cnv-msg':('#2A7A55','','#5FB98C'),'--cnv-nota':('#87631F','','#C9A46A'),'--vinho':('#B23B3B','','#E07B7B'),'--creme':('','',''),'--creme2':('','',''),'--ouro-fundo':('','',''),'--cnv-msg-f':('','',''),'--cnv-nota-f':('','',''),'--ouro':('','',''),'--linha':('','',''),'--linha2':('','',''),'--texto':('','',''),'--suave':('','',''),'--suave2':('','',''),'--ouro-claro':('','',''),'--verde':('','','')}
B={'#DDEBE0':'#14202F','#FFF8E1':'#33301F','#fff':'#172234','#1B3A6B':'#0A111D','#E8EEF8':'#1E2D47','#EEF1F9':'#1E2D47','#EDF8F2':'#13241F','#FBF4E4':'#2F2A1C','#E6EDFA':'#1E2D47','#F3F7FE':'#131D2D','#2F5FA8':'#3A66A8','#FBE9E4':'#3D2230','#0F2646':'#131D2D','#F3E6CC':'#40351D','#E1F3EA':'#1A3D30','#B9C0CC':'#4A5A75','#1F8A55':'#5CC98F','#D6A400':'#F2C84B','#DE6A00':'#FF9D52','#74213F':'#F57FA3','#111':'#FFFFFF'}
T={'#4B2E83':'#C9B6F2','#fff':'#fff','#DCE5F5':'#C6D1E3','#16325C':'#DCE7F7','#16508C':'#93B4E6','#1769AA':'#7FB5F0','#8A2E2E':'#FFA3A3','#234A85':'#B7CDF2','#7A2A1C':'#FFB9A8','#D5DDEB':'#BDC8D9','#2F5FA8':'#93B4E6','#74541A':'#E8CB90','#1F6B45':'#84D6AA','#1B2A41':'#DCE7F7','#0F2646':'#DCE7F7'}
L={'#111':'#FFFFFF','#8A94A8':'#4A5A75','#C4E3D3':'#3E7A60','#E3CFA4':'#7D6735','#CBD3E6':'#3D4E6A','#2F5FA8':'#6488C4','#1F8A55':'#5CC98F','#fff':'#172234','#D6A400':'#F2C84B','#DE6A00':'#FF9D52','#74213F':'#F57FA3'}
falta=set()
def papel(p): return 0 if p.startswith('background') else 2 if p.startswith('border') or p in('outline','outline-color') else 1
def troca(p,v):
    r=papel(p)
    def vr(m):
        n=m[1]
        if n not in V: 
            if n.startswith('--c') or n.startswith('--b'): return m[0]
            falta.add(n); return m[0]
        return V[n][r] or m[0]
    def hx(m):
        h='#fff' if m[0].lower() in('#fff','#ffffff') else m[0]; t=(B,T,L)[r]
        if h not in t: falta.add((r,h,p)); return m[0]
        return t[h]
    return re.sub(r'var\((--[\w-]+)\)',vr,re.sub(r'#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b',hx,v))
PR=re.compile(r'^(background|background-color|color|border|border-(top|right|bottom|left|color|(top|right|bottom|left)-color)|fill|stroke|outline)$')
def regra(sel,corpo):
    ds=[]
    for d in re.split(r';(?![^(]*\))',corpo):
        if ':' not in d: continue
        p,v=d.split(':',1); p=p.strip()
        if PR.match(p): ds.append(p+':'+troca(p,v.strip()))
    if not ds or 'folhaA4' in sel: return ''
    def q(x):
        x=x.strip(); return re.sub(r'^body','body.cnv-noite',x) if x.startswith('body') else 'body.cnv-noite '+x
    sel=','.join(q(x) for x in re.split(r',(?![^(]*\))',sel)); return sel+'{'+';'.join(ds)+'}\n'
def bloco(t):
    out='';i=0
    while True:
        j=t.find('{',i)
        if j<0: return out
        sel=t[i:j].strip(); n=1;k=j+1
        while n: n+={'{':1,'}':-1}.get(t[k],0); k+=1
        corpo=t[j+1:k-1]
        if sel.startswith('@media'):
            x=bloco(corpo) if 'print' not in sel else ''; out+=sel+'{'+x+'}\n' if x else ''
        elif not sel.startswith('@'): out+=regra(sel,corpo)
        i=k
ESC='body.cnv-noite .cnv,body.cnv-noite #camadas .janela,body.cnv-noite #camadas .menu'
fixo='body.cnv-noite .cnv,body.cnv-noite #camadas{--azul:#DCE7F7;--azul2:#fff;--texto:#E1E7F0;--texto2:#BDC8D9;--suave:#A6B3C8;--suave2:#BDC8D9;--linha:#2C3A52;--linha2:#26344B;--creme:#0E1726;--creme2:#22304A;--ouro-fundo:#40351D;--ouro-claro:#E3C894;--vinho:#FFA3A3;--vinho-fundo:#3D2230;--cnv-msg:#84D6AA;--cnv-msg-f:#1A3D30;--cnv-nota:#E8CB90;--cnv-nota-f:#40351D;color-scheme:dark}\n'
fixo+='body.cnv-noite #camadas .janela,body.cnv-noite #camadas .menu{background:#172234;color:var(--texto);border-color:var(--linha)}\nbody.cnv-noite #camadas .jan-cab{background:#0A111D}\nbody.cnv-noite #camadas .jan-cab b{color:#fff}\nbody.cnv-noite #camadas .fundo{background:rgba(3,7,14,.66)}\nbody.cnv-noite #camadas .campo,body.cnv-noite #camadas input:not([type=checkbox]),body.cnv-noite #camadas select,body.cnv-noite #camadas textarea{background:#0E1726;border-color:#4A5A75;color:var(--texto)}\n'
fixo+='body.cnv-noite #camadas .jan-corpo .menu-item,body.cnv-noite #camadas .menu-item.anx-doc{background:#172234;border-color:var(--linha)}\nbody.cnv-noite #camadas .menu-item:hover{background:#26344B}\nbody.cnv-noite .cnv ::placeholder,body.cnv-noite #camadas ::placeholder{color:#93A2BA;opacity:1}\nbody.cnv-noite #camadas .cnv-chk input{accent-color:#7D9CCB}\n'
fim='body.cnv-noite .cnv .voz-bt,body.cnv-noite #camadas .voz-bt{background:#22304A;border-color:#4A5A75;color:#DCE7F7}\nbody.cnv-noite .cnv .voz-bt svg,body.cnv-noite #camadas .voz-bt svg{stroke:#DCE7F7}\nbody.cnv-noite .cnv .campo,body.cnv-noite .cnv select{background-color:#0E1726;border-color:#4A5A75;color:var(--texto)}\nbody.cnv-noite .cnv-jan{background:#0E1726}\nbody.cnv-noite .cnv .cnv-sorri{background:#22304A;color:#BDC8D9}\nbody.cnv-noite .cnv-m .cit{background:rgba(255,255,255,.07)}\n'
for x,y in [('#EFE8DA','#22304A'),('#BFCBE2','#2C4870'),('#8FA3CB','#3F669F'),('#5A74A8','#6490CF'),('#2F4B80','#93B7EA'),('#0F2646','#DCE7F7')]: fim+='body.cnv-noite .cnv-rel [fill="%s"],body.cnv-noite .cnv-q [fill="%s"]{fill:%s}\n'%(x,x,y)
fim+='body.cnv-noite .cnv-q svg text{fill:#DCE7F7}\nbody.cnv-noite .cnv-q svg [stroke="#0F2646"]{stroke:#DCE7F7}\n'
g=bloco(css); print('sem troca:',sorted(map(str,falta)),file=sys.stderr)
novo='/* noite:ini */\n'+fixo+g+fim+'/* noite:fim */\n'
if '/* noite:ini */' in s: s=s[:s.index('/* noite:ini */')]+novo+s[s.index('/* noite:fim */\n')+len('/* noite:fim */\n'):]
else: s=s[:b]+novo+s[b:]
open(f,'w',encoding='utf8').write(s); print(len(novo),'caracteres')
