"""Executa os ensaios locais a partir dos arquivos de uma edição já revisada."""
import sys
from pathlib import Path
import json
import platform
import subprocess
import time
import hashlib
import reportlab
from atlas import conferir
from intercambio import testar as testar_intercambio
from estado import ensaiar as persistencia
from politicas import ensaiar as dominios
from reconstruir import testar,paridade,arquivos
from correcao import testar as corrigir

LAB=Path(__file__).resolve().parent
ROOT=LAB.parent
if not __debug__:raise RuntimeError('O laboratório exige verificações ativas.')

def js(arquivo,*args):
    r=subprocess.run(['node',str(LAB/arquivo),*args],capture_output=True,cwd=ROOT,timeout=45,check=True)
    return json.loads(r.stdout)

def rodar():
    t=time.perf_counter()
    alvo=ROOT/'diagramas'
    presente=arquivos(alvo)
    marcos=json.loads((ROOT/'verificacao'/'etapas.json').read_text('utf8'))
    assert marcos[-1]['itens']==presente
    casos=dominios()
    estado=persistencia()
    ui=js('roteiro.cjs')
    casos.update(ui)
    casos['T06']=estado['disputa']
    casos['T10']={'fluxo':ui['T10'],'baixas_sqlite':estado['disputa']['baixas']}
    for k in ['F04','F05','F07']:casos[k]=estado['incidente']
    correcao=corrigir()
    casos['T16']='Referência com defeito, correção em cópia e verificador em processo separado.'
    casos['T17']='Bloqueio total, liberação total, cor fixa e critério enfraquecido reprovados. Restauração relida.'
    ultimas=js('contratos.cjs',str(alvo),'3')
    testes={f'lote{i}':js('lote'+str(i)+'.cjs') for i in range(1,4)}
    atlas=conferir()
    intercambio=testar_intercambio()
    cob=paridade(alvo)
    rec=testar(alvo)
    casos['T12']=rec['ambiente']
    casos['F08']=rec
    casos['F12']='Inspeção estática dos 12 HTML. Ver registro separado do Chrome Dev. Prova humana pendente.'
    previstos={t[0][:3] for t in json.loads((ROOT/'fontes'/'contratos.json').read_text('utf8'))['testes']}
    intervencoes=casos.pop('intervencoes')
    assert len(previstos)==32 and previstos==set(casos)
    assert len(ultimas)==len(cob)==12 and arquivos(alvo)==presente
    return dict(ambiente={'python':platform.python_version(),'node':subprocess.check_output(['node','--version'],text=True).strip(),
                'reportlab':reportlab.Version,'sistema':platform.system(),'duracao_s':round(time.perf_counter()-t,3)},
                casos=dict(sorted(casos.items())),intervencoes=intervencoes,atlas=atlas,contratos=ultimas,intercambio=intercambio,
                lotes=testes,correcao=correcao,paridade=cob,limites=['sem infraestrutura externa','sem segunda máquina física',
                'sem medição humana de acessibilidade e desempenho','sem inferência ou transação real'])

if __name__=='__main__':
    print(json.dumps(rodar(),ensure_ascii=False,indent=2))
