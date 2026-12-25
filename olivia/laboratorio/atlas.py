"""Reconta o Atlas e percorre as transições da matriz disponível no HTML."""
import itertools
from collections import Counter
import csv
from pathlib import Path
import json
import math
import subprocess

ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'atlas'
PESOS=[[30,25,20,15,10],[48,28,7,10,7],[10,10,45,25,10],[10,20,10,50,10]]
def dados(nome):
    with (DIR/nome).open(encoding='utf-8-sig',newline='') as h:
        return list(csv.reader(h,delimiter=';'))[1:]

def conferir():
    estudos=json.loads((DIR/'estudos.json').read_text('utf-8'))
    ranking=dados('Ranking-20.csv')
    assert len(estudos)==len(ranking)==20
    ordens=[]
    for j,p in enumerate(PESOS):
        def nota(i):
            return math.floor(sum(x*y for x,y in zip(estudos[i][5],p))/5+.5)
        ordem=sorted(range(len(estudos)),key=lambda i:(-nota(i),-estudos[i][5][1],-estudos[i][5][0],i))
        for pos,i in enumerate(ordem):
            if j==0:assert estudos[i][1]==ranking[pos][1]
            linha=next(l for l in ranking if l[1]==estudos[i][1])
            assert list(map(int,linha[2:7]))==estudos[i][5] and int(linha[7+j])==nota(i)
        ordens.append(estudos[ordem[0]][1])
    seq=['Pedido','Acesso','Fontes','Escolha','Ação','Prova','Retorno']
    prioridade=['Parada','Bloqueio','Efeito incerto','Decisão humana','Alternativa','Aprendizado']
    catalogo=dados('Catalogo-113.csv')
    contextos=list(dict.fromkeys(x[0] for x in catalogo if x[0]!='Em todos'))
    assert len(contextos)==15 and len({x[1] for x in catalogo})==113
    comuns=[x[1] for x in catalogo if x[0]=='Em todos']
    assert len(comuns)==30
    mapa={x[1]:x for x in catalogo}
    def ordenar(ids):
        # Projeção da primeira pendência, sem executar o efeito do domínio.
        return sorted(set(ids),key=lambda k:(prioridade.index(mapa[k][3])>=4,seq.index(mapa[k][2]),prioridade.index(mapa[k][3]),k))
    cont=Counter()
    amostras=[]
    por_area={}
    for ctx in contextos:
        locais=[r[1] for r in catalogo if r[0]==ctx]
        aplicaveis=comuns+locais
        por_area[ctx]=[len(aplicaveis),math.comb(len(aplicaveis),2)]
        for k in aplicaveis:
            assert len(mapa[k])==7 and all(mapa[k]) and len(ordenar([k,k]))==1
            cont['aplicacoes']+=1
        for a,b in itertools.combinations(aplicaveis,2):
            u=ordenar([a,b])
            assert u==ordenar([b,a]) and len(u)==2 and u[1:]==ordenar(set(u)-{u[0]})
            cont['pares']+=1
            cont['pares_com_pendencia' if prioridade.index(mapa[u[0]][3])<4 else 'pares_sem_barreira']+=1
        amostras.append([ctx,locais[0],'revoga','recibo'])
    amostras.extend([[contextos[0],'cor','ultima','pix'],[contextos[2],'incorp','edicao','cota'],
                      [contextos[5],'push','manual','versao']])
    for ctx,*trio in amostras:
        assert all(mapa[k][0] in [ctx,'Em todos'] for k in trio)
        for p in itertools.permutations(trio):
            assert ordenar(p)==ordenar(trio)
            cont['ordens_de_trios']+=1
    assert (cont['aplicacoes'],cont['pares'],len(amostras))==(533,9208,18)
    mascaras=dados('Cenarios-256.csv')
    prog="const proxima=require('./fontes/mascaras.js');console.log(JSON.stringify(Array.from({length:256},(_,i)=>proxima(i))))"
    saida=subprocess.run(['node','-e',prog],check=True,cwd=ROOT,capture_output=True,timeout=15)
    funcoes=json.loads(saida.stdout)
    assert len(mascaras)==len(funcoes)==256
    dist=Counter()
    resultados=Counter()
    prova={0:'—',1:'Conferência independente do crédito',4:'Equipe confirmou duas aves brancas',
           8:'Crédito correspondente confirmado',16:'Equipe reconferiu saldo suficiente e a reserva',
           32:'Devolução e revisão confirmadas',64:'Um único efeito correspondente foi relido'}
    def situacao(n):
        if n & (4|32):return 'Decisão humana'
        if n & 16:return 'Bloqueio'
        if (n & 9)==9 or n & 64:return 'Efeito incerto'
        if n & 8:return 'Decisão humana'
        if n & 3:return 'Rota alternativa'
        if n & 128:return 'Revisão proposta'
        return 'Caminho livre'
    for i,x in enumerate(mascaras):
        assert int(x[0])==i and list(map(int,x[1:9]))==[(i>>b)&1 for b in range(8)]
        ini=funcoes[i]
        assert (ini['etapa'],ini['causa'],ini['pendencias'])==(x[9],x[10],int(x[13])),(i,ini,x[9:])
        assert [prova[ini['bit']],situacao(i)]==x[11:13],(i,x[11:13])
        assert x[14]==('Confirmação bancária offline' if (i&9)==9 else '—')
        resultados[situacao(i)]+=1
        dist[x[9]]+=1
        estado=i
        while funcoes[estado]['bit']:
            y=funcoes[estado];n=y['proxima']
            assert n<estado and (n^estado).bit_count()==1
            assert y['pendencias']==funcoes[n]['pendencias']+1
            estado=n
            cont['transicoes']+=1
        assert (estado&124)==0 and funcoes[estado]['pendencias']==0
    assert sorted(dist.values())==[8,24,32,64,128]
    return dict(ordens=ordens,mascaras=len(mascaras),pausa=dist,desfechos=resultados,**cont,por_area=por_area,trios_nova_amostra=amostras)

if __name__=='__main__':print(json.dumps(conferir(),ensure_ascii=False,indent=2))
