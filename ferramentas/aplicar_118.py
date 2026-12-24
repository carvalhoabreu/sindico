#!/usr/bin/env python3
"""SUG-0005 etapa 2 · aplica motor 0.93.0 + site 1.118 sobre bases conferidas por hash.
Uso: aplicar_118.py <pasta do motor 0.92.0> <index.html 1.117> <saída>
Para (sem escrever nada) se algum arquivo base não tiver o hash esperado, ou se o resultado não bater com o rascunho testado."""
import sys, os, json, hashlib, subprocess, shutil
aqui = os.path.dirname(os.path.abspath(__file__)); H = json.load(open(os.path.join(aqui, 'hashes.json')))
motor, site, saida = sys.argv[1], sys.argv[2], sys.argv[3]
h = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
for f, esp in H['motor_base_0920'].items():
    if h(os.path.join(motor, f)) != esp: sys.exit('PARAR: %s não é o da 0.92.0 (base mudou). Refazer com conferência.' % f)
if h(site) != H['site_base_1117']: sys.exit('PARAR: index.html não é o 1.117 (hash %s).' % h(site))
os.makedirs(os.path.join(saida, 'motor'), exist_ok=True)
for f in H['motor_base_0920']:
    shutil.copy(os.path.join(motor, f), os.path.join(saida, 'motor', f))
    subprocess.run(['patch', '-s', os.path.join(saida, 'motor', f), os.path.join(aqui, f + '.patch')], check=True)
shutil.copy(os.path.join(aqui, '..', 'motor', 'Tarefas_Migracao93.gs'), os.path.join(saida, 'motor', 'Tarefas_Migracao93.gs'))
shutil.copy(site, os.path.join(saida, 'index.html'))
subprocess.run(['patch', '-s', os.path.join(saida, 'index.html'), os.path.join(aqui, 'index_117_para_118.patch')], check=True)
for f, esp in H['motor_0930'].items():
    if h(os.path.join(saida, 'motor', f)) != esp: sys.exit('PARAR: resultado de %s diferente do rascunho testado.' % f)
if h(os.path.join(saida, 'index.html')) != H['site_1118']: sys.exit('PARAR: index.html 1.118 diferente do rascunho testado.')
print('ok: motor 0.93.0 (6 arquivos) e site 1.118 iguais ao rascunho testado')
