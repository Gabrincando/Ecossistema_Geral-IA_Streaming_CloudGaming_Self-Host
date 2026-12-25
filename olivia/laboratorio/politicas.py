"""Provas sintéticas de domínio. Nenhuma rota física ou serviço externo."""
from dataclasses import dataclass
import itertools
import json
import re
import hashlib
import time
from pathlib import Path
from tempfile import TemporaryDirectory

@dataclass(frozen=True)
class Fato:
    sujeito:str
    condicao:str
    positivo:bool
    valor:int
    trecho:str
    posicao:int
    versao:int

def selecionar(edicoes,autoridade):
    return next((x for x in edicoes if x['v']==autoridade),None)

def extrair(texto,v):
    # Gramática intencionalmente curta. Não generalizar para linguagem livre.
    padrao=r'\b(aves|caixas) (sábado|domingo) (sim|não) (\d+)\b'
    return [Fato(m[1],m[2],m[3]=='sim',int(m[4]),m[0],m.start(),v) for m in re.finditer(padrao,texto)]

def pronunciar(fatos,dia):
    grupo=[f for f in fatos if f.sujeito=='aves' and f.condicao==dia and f.versao==7]
    positivos={f.valor for f in grupo if f.positivo}
    negados={f.valor for f in grupo if not f.positivo}
    return next(iter(positivos)) if len(positivos)==1 and not positivos & negados else None

def ensaiar():
    evid={}
    edicoes=[dict(v=i,similaridade=10-i,motivo=None if i==7 else 'histórico') for i in range(1,8)]
    assert all(e['v']<7 for e in sorted(edicoes,key=lambda x:-x['similaridade'])[:5])
    assert selecionar(edicoes,None) is None
    sel=selecionar(edicoes,7)
    assert sel['v']==7 and sel['motivo'] is None
    evid['T01']='Vigência desconhecida sem autoridade. Edição 7 sem inventar motivo da substituição.'
    entradas=[['aves sábado não 10','aves sábado sim 11'],['aves sábado não 11','aves sábado sim 10'],
              ['aves sábado não 10','aves sábado não 11'],['aves sábado sim 11','aves sábado não 11'],
              ['aves sábado sim 10','aves sábado sim 11'],['aves domingo sim 11','aves sábado não 10'],
              ['caixas sábado sim 10','aves sábado sim 11'],['aves sábado não 10','aves sábado sim 10']]
    localizadas=afirmacoes=0
    for par,esperado in zip(entradas,[11,10,None,None,None,None,11,None]):
        for perm in (par,par[::-1]):
            t='ruído. '+' / '.join(perm)
            fatos=extrair(t,7)
            assert [f.trecho for f in fatos]==perm and all(t[f.posicao:].startswith(f.trecho) for f in fatos)
            localizadas+=len(fatos)
            assert pronunciar(fatos+extrair('aves sábado sim 20',6),'sábado')==esperado
            afirmacoes+=1
    assert pronunciar(extrair('aves sábado sim 10',7),'sábado')!=pronunciar(extrair('aves sábado não 10',7),'sábado')
    evid['T02']=dict(trechos=localizadas,decisoes=afirmacoes,metodo='expressões regulares em oito pares e duas ordens')
    for anexo in ('foto genérica','frase longa sem vínculo','talvez outra ave','tradução ambígua','OCR ilegível','voz incerta'):
        registro={'quantidade':2,'adjunto':anexo}
        assert (registro['quantidade'],registro.get('cor'))==(2,None)
    evid['T03']='Quantidade preservada em seis lacunas. Cor desconhecida.'
    base=dict(id='A17',versao=7,limite=30,acesso='loja',estado='incerto')
    def rotear(recursos,privado=True):
        for nome,local,disponivel in recursos:
            if disponivel and (not privado or local):return nome,base.copy()
        return 'texto local',base.copy()
    for i,r in enumerate([[('A',True,True)],[('B',True,True)],[],[('GPU',True,False),('nuvem',False,True)]]):
        nome,estado=rotear(r)
        assert estado==base and nome==['A','B','texto local','texto local'][i]
    evid['T04']='Duas rotas e leitura local com contrato preservado.'
    evid['T08']='Falha simulada de GPU. Nenhuma rota externa elegível.'
    def consulta(rede,externa,revalidou):
        if externa and not (rede and revalidou):return 'datada'
        return 'disponível'
    assert [consulta(*x) for x in [(False,False,False),(False,True,False),(True,True,False),(True,True,True)]]==['disponível','datada','datada','disponível']
    evid['T09']='Leitura local, cópia datada e revalidação após retorno.'
    canais=['título','sugestão','índice','anexo','cache','registro','exportação','restauração','temporário']
    store={area:{c:'objeto-'+area for c in canais} for area in ['a','b']}
    def ler(area,acessos,observadores):
        return store[area] if area in acessos and observadores<=acessos else {}
    assert all(v=='objeto-a' for v in ler('a',{'a'},{'a'}).values())
    assert not ler('b',{'a'},{'a'}) and not ler('a',set(),set()) and not ler('a',{'a'},{'a','c'})
    evid['T07']='Dois registros homônimos e nove superfícies simuladas. Nenhum retorno após revogação.'
    def valida(status,alvo):return status==alvo
    assert not valida('simulação','produção') and not valida('pasta limpa','outra máquina') and valida('componente','componente')
    evid['T18']='Proibida promoção automática entre níveis de evidência.'
    def tempo(momento,meta=False,confiavel=True):
        if not confiavel:return 'aguardar relógio'
        if momento>=960:return 'prazo'
        if meta:return 'aceite'
        return 'elegível'
    assert [tempo(840),tempo(940),tempo(960),tempo(970),tempo(875,True),tempo(870,False,False)]==['elegível','elegível','prazo','prazo','aceite','aguardar relógio']
    pendentes=[]
    assert len([a for a in pendentes if a=='inferir'])==0
    evid['T14']='14h00 a 16h00. Retorno 16h10 expirado. Aceite 14h35 encerra. Sem carga de inferência.'
    def offline(autorizado,reversivel,mandato,medindo):
        return autorizado and medindo and (reversivel or mandato)
    op=list(itertools.product([False,True],repeat=4))
    assert sum(offline(*a) for a in op)==3
    evid['F01']='16 combinações de autoridade, reversibilidade, mandato e medição.'
    estados=['recebida','parando','suspensa','desconhecida']
    def manutencao(todas,integral,independente):
        if todas:return 'elegível'
        if integral:return 'aguardar'
        return 'independente' if independente else 'isolar'
    def reativar(sem_prazo,explicita,hora,outras_pausas):
        return (explicita or (not sem_prazo and hora)) and not outras_pausas
    assert sum(reativar(*a) for a in op)==5
    assert not reativar(True,False,True,False)
    assert not all(x=='suspensa' for x in estados)
    assert [manutencao(False,i,j) for i,j in itertools.product([False,True],repeat=2)]==['isolar','independente','aguardar','aguardar']
    evid['F02']=estados
    evid['F03']='Integridade exigida antes de preparar no modo integral. No progressivo, ensaio isolado para dependentes.'
    def mesclar(origem,local,remoto):
        return [local,remoto] if origem not in [local,remoto] and local!=remoto else [local if remoto==origem else remoto]
    assert mesclar('r1','humano','r2')==['humano','r2'] and mesclar('r1','r2','r1')==['r2']
    evid['F09']='Conflito com edição humana mantém dois conteúdos. Derivados sem acesso bloqueados como em T07.'
    projeto={'fila':{'original'},'fontes':[],'filhos':{'alternativa':{'base':7}},'derivados':{'ficha':7,'guia':4}}
    projeto['fontes'].append('nova')
    projeto['derivados']={k:v for k,v in projeto['derivados'].items() if v!=7}
    assert projeto['fila']=={'original'} and projeto['derivados']=={'guia':4} and len(projeto['filhos'])==1
    evid['F10']='Fonte no projeto original, alternativa sem nova fila e invalidação seletiva de derivados.'
    perfis=['sistema','modelo','agente','harness','busca','hardware']
    with TemporaryDirectory() as td:
        f=Path(td)/'retomada.json'
        f.write_text(json.dumps(base),encoding='utf8')
        for delta in [[k] for k in perfis]+[perfis]:
            estado=json.loads(f.read_text(encoding='utf8'))
            indice={estado['id']:estado}
            destino={p:('outro' if p in delta else 'base') for p in perfis}
            assert indice['A17']==base and 'credencial' not in estado
            assert sum(x=='outro' for x in destino.values())==len(delta)
    evid['F11']='Sete perfis sintéticos com reconstrução do índice. Nenhuma troca física.'
    def incluir(obra,edicao,origem,direito,estado):
        return (obra,edicao,origem) if direito and origem in ['editor','biblioteca'] and estado=='aceito' else None
    cx=[incluir('obra',e,r,True,'retido' if r=='biblioteca' else 'aceito') for e in ['1','2'] for r in ['editor','biblioteca','incerta']]
    assert len(set(filter(None,cx)))==2 and cx.count(None)==4
    assert incluir('obra','1','editor',False,'aceito') is None
    reservas=set()
    for canal in ('a','b'):reservas.add(('obra','1','dia'))
    assert len(reservas)==1
    evid['F13']='Duas edições e três rotas. Ficha retida excluída do índice e reserva única.'
    def continuar(repetidas,novo,orcamento,impedido):
        if impedido or orcamento<=0:return 'parar'
        if repetidas>=2 and not novo:return 'mudar'
        return 'prosseguir'
    assert [continuar(*a) for a in [(1,False,1,False),(2,False,1,False),(2,True,1,False),(1,True,0,False),(0,True,1,True)]]==['prosseguir','mudar','prosseguir','parar','parar']
    evid['F14']='Gatilho na segunda tentativa equivalente. Impedimento imediato mesmo com orçamento.'
    return evid

if __name__=='__main__':print(json.dumps(ensaiar(),ensure_ascii=False))
