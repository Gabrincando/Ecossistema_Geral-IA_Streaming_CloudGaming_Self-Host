"""Registro das perguntas experimentais. Cada estudo só pertence a um par."""
import importlib
from arquitetura import base
from grafico import *

SEQUENCIA={'X01':1,'X02':1,'X05':1,'X03':2,'X04':2,'X06':2,'X10':2,'X07':3,'X08':3,'X09':3}

def ficha(codigo):
    lote=SEQUENCIA[codigo]
    factory=importlib.import_module('grupo'+str(lote))
    d=getattr(factory,codigo.lower())()
    original=base()['experimentos'][int(codigo[1:])-1]
    assert original[0].startswith(codigo)
    nome=original[0].split(' · ')[1]
    return dict(id=codigo,slug=codigo.lower(),kind=f'Experimento   /   Lote {lote}',short=nome,title=nome,
        pair='Atlas · '+original[1],source=f'Lote {lote} · Estudos '+original[1][:2]+' e '+original[1].split('+ ')[1][:2],
        task=original[2],risk=original[3],**d)

def estudo(v,intro,hip,res,acao,label,tip,opt):
    assert len(opt)==3 and any(o[2]=='avancar' for o in opt) and any(o[2]=='esperar' for o in opt)
    return dict(views=[v],intro=intro,purpose=v['caption'],hyp=hip,finding=res,action=acao,
        trial=dict(label=label,tip=tip,options=opt))

def seta(v,p,q,label,minimo,omitir,perm,x=None,y=None,**kw):
    edge(v,v['nodes'][p]['id'],v['nodes'][q]['id'],label,minimo,omitir,perm,at=(x,y) if x else None,**kw)
