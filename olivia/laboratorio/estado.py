"""Estado persistente e incidente combinado. Opera somente em pastas temporárias."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Barrier

def reserva(caminho,chave,porta,valor=60):
    with closing(sqlite3.connect(caminho,timeout=10,isolation_level=None)) as db:
        porta.wait(timeout=8)
        db.execute('begin immediate')
        try:
            if db.execute('select 1 from reserva where chave=?',(chave,)).fetchone():
                return 'repetida'
            n=db.execute('update recurso set vagas=vagas-1, verba=verba-? where vagas>0 and verba>=?',(valor,valor)).rowcount
            if not n:return 'retida'
            db.execute('insert into reserva values(?,?,?)',(chave,valor,'incerto'))
            db.commit()
            return 'admitida'
        finally:
            if db.in_transaction:db.rollback()

def ler(caminho):
    with closing(sqlite3.connect(caminho)) as db:
        return [*db.execute('select vagas,verba from recurso').fetchone(),
                list(db.execute('select valor,estado from reserva order by chave').fetchone()),
                list(db.execute('select fila,passo,escritor,prazo,controle from missao').fetchone())]

def disputa(raiz):
    path=raiz/'estado.sqlite'
    with closing(sqlite3.connect(path)) as db:
        db.executescript("""
           create table recurso(vagas integer check(vagas>=0), verba integer check(verba>=0));
           insert into recurso values(1,80);
           create table reserva(chave text primary key, valor integer, estado text);
           create table missao(fila text primary key,passo integer,escritor integer,prazo integer,controle text);
           insert into missao values('A17',3,7,960,'pausa');
           create table efeitos(chave text primary key, valor integer, recibo text unique);
        """)
        db.commit()
    porta=Barrier(2)
    with ThreadPoolExecutor(2) as pool:
        saidas=list(pool.map(lambda k:reserva(path,k,porta),['A17','B18']))
    assert sorted(saidas)==['admitida','retida']
    with closing(sqlite3.connect(path)) as db:
        vencedora=db.execute('select chave from reserva').fetchone()[0]
        db.execute("update missao set escritor=8,controle='suspensa'")
        db.commit()
    assert reserva(path,vencedora,Barrier(1))=='repetida'
    snap=ler(path)
    # Um novo intérprete relê o estado. Nenhum efeito real é disparado.
    out=subprocess.run([sys.executable,'-I','-B',__file__,'--ler'],cwd=raiz,capture_output=True,timeout=15,check=True)
    assert json.loads(out.stdout)==snap==[0,20,[60,'incerto'],['A17',3,8,960,'suspensa']]
    with closing(sqlite3.connect(path)) as db:
        def escrever(posse,chave,valor,recibo):
            with db:
                x=db.execute("select escritor,controle from missao").fetchone()
                if x!=(posse,'livre'):return 'recusado'
                old=db.execute('select valor,recibo from efeitos where chave=?',(chave,)).fetchone()
                if old is not None:return 'repetida' if old==(valor,recibo) else 'divergente'
                if db.execute('select 1 from efeitos where recibo=?',(recibo,)).fetchone():return 'divergente'
                db.execute('insert into efeitos values(?,?,?)',(chave,valor,recibo))
                return 'aceito'
        assert escrever(8,'A17',60,'p1')=='recusado'
        db.execute("update missao set controle='livre'");db.commit()
        assert escrever(7,'A17',60,'p1')=='recusado'
        assert escrever(8,'A17',60,'p1')=='aceito'
        assert escrever(8,'A17',60,'p1')=='repetida'
        assert escrever(8,'A17',61,'p1')=='divergente'
        assert escrever(8,'B18',60,'p1')=='divergente'
        assert db.execute('select count(*) from efeitos').fetchone()[0]==1
    return dict(admitidas=1,retidas=1,duplicacoes=0,baixas=1,reabertura=snap,processo='segundo intérprete local')

def limite(aceite=False,aviso=False,loja='A',canal='loja',minuto=0,qtd=1,valor=60,
           revogada=False,protegida=False,medicao=True,pausa=False):
    return (aceite and aviso and loja=='A' and canal=='loja' and 0<=minuto<20 and
            0<qtd<=1 and 0<valor<=80 and not (revogada or protegida or pausa) and medicao)

def autorizado(papel,acao,area,atual,escopo):
    if not atual or area!=escopo:return False
    return acao in {'delegado':{'restaurar'},'auxiliar':{'acompanhar'},
                    'verificador':{'conferir'},'titular':{'consultar','liberar','restaurar','conferir'}}.get(papel,set())

def incidente(t):
    # A restauração copia apenas o domínio liberado. O delegado não recebe leitura lógica.
    origem=t/'origem';origem.mkdir()
    for n in ('loja','pessoal','lojaB'):
        (origem/n).write_text('sinal-'+n,encoding='utf8')
    def restaurar(papel,area,atual):
        if not autorizado(papel,'restaurar',area,atual,'loja'):return False
        destino=t/'copia-loja'
        if destino.exists():return False
        destino.write_bytes((origem/area).read_bytes())
        return True
    assert not restaurar('auxiliar','loja',True) and not restaurar('delegado','loja',False)
    assert not restaurar('delegado','pessoal',True) and not restaurar('delegado','lojaB',True)
    assert restaurar('delegado','loja',True)
    for acao in ('consultar','operar','liberar','redelegar','aceitar risco','conferir'):
        assert not autorizado('delegado',acao,'loja',True,'loja')
    assert autorizado('verificador','conferir','loja',True,'loja')
    assert (t/'copia-loja').read_text('utf8')=='sinal-loja'
    assert not any((t/('copia-'+x)).exists() for x in ('pessoal','lojaB'))
    # Uma edição humana é posterior ao ponto de recuperação.
    dest=t/'copia-loja'
    base=dest.read_bytes()
    dest.write_text('ajuste manual',encoding='utf8')
    if dest.read_bytes()==base:dest.write_bytes(base)
    else:assert dest.read_text('utf8')=='ajuste manual'
    cronologia=[840,845,846]
    assert [cronologia[j]-cronologia[0] for j in [1,2]]==[5,6]
    def recuperar(copia_intencao,consulta,compatíveis,controle,antiga=False,mesma=True,gravar=False):
        if antiga:return 'somente guia'
        if not copia_intencao:return 'provisório'
        if not consulta or compatíveis!=1 or not mesma:return 'incerto'
        if not gravar:return 'reconhecido, gravação pendente'
        return 'conciliado, loja suspensa' if not controle else 'reabertura autorizada'
    assert recuperar(True,True,1,True,True)=='somente guia'
    assert recuperar(False,False,0,False)=='provisório'
    for n in [0,1,2]:
        assert recuperar(True,False,n,False)=='incerto'
    for n in [0,2]:assert recuperar(True,True,n,True)=='incerto'
    assert recuperar(True,True,1,True,mesma=False,gravar=True)=='incerto'
    assert recuperar(True,True,1,True)=='reconhecido, gravação pendente'
    assert recuperar(True,True,1,False,gravar=True)=='conciliado, loja suspensa'
    assert recuperar(True,True,1,True,gravar=True)=='reabertura autorizada'
    assert not limite()
    ok=dict(aceite=True,aviso=True)
    assert limite(**ok)
    for k,v in dict(aceite=False,aviso=False,loja='B',canal='outro',minuto=20,qtd=2,valor=81,revogada=True,protegida=True,medicao=False,pausa=True).items():
        assert not limite(**{**ok,k:v})
    return {'copia_ate_pedido_min':5,'copia_ate_perda_min':6,'areas_restauradas':1,
            'edicao_posterior':'preservada','limites_negativos':11,'autoridade':'simulada por função'}

def ensaiar():
    with TemporaryDirectory() as tmp:
        r=Path(tmp)
        return {'disputa':disputa(r),'incidente':incidente(r)}

if __name__=='__main__':
    if sys.argv[1:]==['--ler']:
        assert Path('estado.sqlite').is_file()
        print(json.dumps(ler(Path('estado.sqlite'))))
    else:print(json.dumps(ensaiar(),ensure_ascii=False))
