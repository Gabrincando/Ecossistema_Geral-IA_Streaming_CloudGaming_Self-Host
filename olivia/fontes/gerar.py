"""Gera uma edição offline sem ler o ambiente pessoal."""
from pathlib import Path
from grafico import Art,paint
from pagina import painel
from edicoes import pdf,md
from apresentacao import ficha as publico
import argparse
import json

if not __debug__:raise RuntimeError('Gere a edição com as verificações ativas.')
BASE=Path(__file__).resolve().parent
OF=['O01','O02']
LOTES=[['X01','X02','X05'],['X03','X04','X06','X10'],['X07','X08','X09']]
CHAVES={'id','slug','kind','title','short','intro','purpose','task','risk','finding','action','source','views','trial'}

def local(dest,codigo):
    if codigo in OF:
        return dest/'oficiais'/('apresentacao' if codigo=='O01' else 'tecnico')
    for k,g in enumerate(LOTES,1):
        if codigo in g:return dest/'experimentos'/f'lote-{k:02}'/codigo.lower()
    raise KeyError(codigo)

def definir(codigo):
    if codigo=='O01':
        d=publico()
        assert set(d)==CHAVES and d['id']=='O01' and len(d['views'])==1
        assert set(d['trial'])=={'label','tip','options'}
        for v in d['views']:
            assert set(v)=={'title','q','caption','nodes','edges','bands','notes','deco'}
            for n in v['nodes']:
                assert set(n)=={'id','x','y','w','h','t','sub','owner','proof','fail','key','icon'}
            for e in v['edges']:
                assert set(e)=={'a','b','label','send','omit','auth','proof','fail','via','key','at','dash'}
        return d,None
    if codigo=='O02':
        import arquitetura
        return arquitetura.ficha(),arquitetura.catalogo()
    from experimentos import ficha
    return ficha(codigo),None

def gerar(dest,codigo,fase):
    d,extra=definir(codigo)
    folder=local(dest,codigo)
    folder.mkdir(parents=True,exist_ok=True)
    ver=('1.3.2' if fase==3 else f'1.{fase}') if codigo in OF else '1.0.2'
    grupos=range(1,fase+1) if codigo in OF else [fase]
    melhorias=[(BASE/f'lote{i}.txt').read_text('utf-8').strip() for i in grupos]
    h=painel(d,ver,extra,fase)
    graf=paint(Art(),d['views'][0],True).render(d['short'],d['purpose'],True)
    files={'html':h,'md':md(d,ver,extra,melhorias),'svg':graf+'\n','pdf':pdf(d,ver,extra,melhorias)}
    for ext,b in files.items():
        dst=folder/(codigo.lower()+'.'+ext)
        if dst.exists():raise FileExistsError(dst)
        dst.write_bytes(b if isinstance(b,bytes) else b.encode('utf-8'))
    print(codigo,ver,len(files['html']),len(files['pdf']))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('destino',type=Path,help='Nova pasta para esta compilação')
    p.add_argument('--fase',type=int,choices=range(4),default=3)
    p.add_argument('--somente',nargs='+',choices=[*OF,*sum(LOTES,[])])
    args=p.parse_args()
    if args.destino.exists():p.error('Escolha um destino novo para preservar a edição anterior.')
    codigos=args.somente or [*OF,*sum(LOTES[:args.fase],[])]
    for codigo in codigos:
        etapa=args.fase if codigo in OF else next(i for i,g in enumerate(LOTES,1) if codigo in g)
        gerar(args.destino,codigo,etapa)
if __name__=='__main__':main()
