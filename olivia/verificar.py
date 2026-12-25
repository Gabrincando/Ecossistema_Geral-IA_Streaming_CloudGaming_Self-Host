"""Confere a integridade da distribuição. Apenas leitura e biblioteca padrão."""
import hashlib,json,os,sys
from pathlib import Path

RAIZ=Path(__file__).resolve().parent
def ler(arq):return hashlib.sha256(arq.read_bytes()).hexdigest()
def apontador(p):
    return p.is_symlink() or bool(getattr(p.lstat(),'st_file_attributes',0)&1024)
def conferir():
    m=RAIZ/'manifesto.json'
    if apontador(m):raise ValueError('O manifesto exige um arquivo regular.')
    info=json.loads(m.read_text('utf8'))
    itens=info['arquivos']
    if info['algoritmo']!='SHA-256' or not itens or info['total']!=len(itens):
        raise ValueError('Manifesto inconsistente.')
    atual={}
    for raiz,dirs,nomes in os.walk(RAIZ,followlinks=False):
        for nome in dirs+nomes:
            f=Path(raiz)/nome
            if apontador(f):raise ValueError('O pacote contém um redirecionamento.')
        for nome in nomes:
            f=Path(raiz)/nome
            if not f.is_file():raise ValueError('Arquivo não regular.')
            if f!=m:atual[f.relative_to(RAIZ).as_posix()]=f
    divergentes=sum(1 for k in set(itens)&set(atual)
        if atual[k].stat().st_size!=itens[k]['bytes'] or ler(atual[k])!=itens[k]['sha256'])
    ausentes=len(set(itens)-set(atual))
    extras=len(set(atual)-set(itens))
    if ausentes or extras or divergentes:
        raise ValueError(f'{ausentes} ausentes, {extras} adicionais, {divergentes} alterados. Preserve as versões antes de corrigir.')
    print(f"Oliv’IA {info['edicao']} · {len(atual)} arquivos verificados. Manifesto SHA-256 {ler(m)}")
if __name__=='__main__':
    try:conferir()
    except (OSError,KeyError,TypeError,ValueError) as falha:sys.exit(str(falha))
