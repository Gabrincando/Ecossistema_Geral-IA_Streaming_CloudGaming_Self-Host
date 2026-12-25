"""Exercício de portabilidade. Não carrega documentos nem credenciais do ambiente."""
from pathlib import Path
import copy,datetime,json,re,subprocess,itertools

LAB=Path(__file__).resolve().parent
MODELO=json.loads((LAB.parent/'fontes'/'esquema.json').read_text('utf8'))
ORIGINAL=json.loads((LAB/'retomada.json').read_text('utf8'))

def forma(v,s):
    # Subconjunto fechado de JSON Schema usado pelo exemplo local.
    if 'const' in s:return type(v)==type(s['const']) and v==s['const']
    if 'enum' in s:return v in s['enum']
    if 'anyOf' in s:return any(forma(v,z) for z in s['anyOf'])
    t=s['type']
    if t=='object':
        return type(v)==dict and set(v)==set(s['required']) and all(forma(v[k],q) for k,q in s['properties'].items())
    if t=='array':
        return (type(v)==list and len(v)>=s.get('minItems',0) and all(forma(z,s['items']) for z in v)
                and (not s.get('uniqueItems') or len(set(v))==len(v)))
    if t=='string':return type(v)==str and re.fullmatch(s['pattern'],v)!=None
    if t=='integer':return type(v)==int and v>=s['minimum']
    if t=='null':return v is None
    if t=='boolean':return type(v)==bool
    return False

def conferir(x):
    if not forma(x,MODELO):return False
    m=x['missao'];op=x['operacao']
    itens=[m,op,*x['provas'],*x['decisoes']]
    if any(v['area']!=x['area'] for v in itens) or len({v['id'] for v in itens})!=len(itens):return False
    try:datetime.datetime.strptime(m['prazo_utc'],'%Y-%m-%dT%H:%M:%SZ')
    except ValueError:return False
    if m['id']!=op['missao'] or m['dependencias']!=[m['decisao']]:return False
    d={i['id']:i for i in x['decisoes']}
    p={i['id']:i for i in x['provas']}
    visto=set();k=m['decisao'];rev=m['revisao']
    while k:
        if k in visto or k not in d:return False
        v=d[k]
        if v['prova'] not in p or p[v['prova']]['revisao']!=v['revisao']:return False
        if (not visto and v['revisao']!=rev) or (visto and v['revisao']>=rev):return False
        visto.add(k);k=v['substitui'];rev=v['revisao']
    if len(visto)!=len(d) or len(visto)<2 or {i['prova'] for i in d.values()}!=set(p):return False
    if m['controle']!='em revisão' and op['consulta']:return False
    if (m['acao']=='conferir recibo')!=op['consulta']:return False
    if (op['estado']=='incerto')!=(op['recibo'] is None):return False
    return True

def reler(x):
    assert conferir(x)
    b=json.dumps(x,ensure_ascii=False).encode('utf-8')
    out=subprocess.run(['node',str(LAB/'reler.cjs')],input=b,capture_output=True,timeout=15,check=True)
    return json.loads(out.stdout)

def migrar(legado):
    v=copy.deepcopy(legado)
    if v['versao']!=0 or 'tentativas' in v['operacao']:raise ValueError('Versão de origem inesperada')
    v['versao']=1
    v['operacao']['tentativas']=v['operacao'].pop('envios')
    if not conferir(v):raise ValueError('Conversão não validada')
    return v

def resultado(leitura,registros,escrita):
    if not leitura:return 'aguardar'
    if len(registros)!=1:return 'incerto'
    if registros[0]!=('I17','SABADO-12',2,'R17'):return 'incerto'
    return 'registrar' if escrita else 'reconhecer'

def testar():
    v=copy.deepcopy(ORIGINAL)
    fixo=[1,'L01','A17',7,'suspensa','2030-03-04T16:00:00Z','aguardar autorização',
          'D06','cadastro','D07','prova por unidade','F17',7,'B03',
          'E17','I17','A17','SABADO-12',2,8,'incerto',1,False,False,None,'laboratório']
    assert reler(v)==fixo
    v['decisoes'].reverse();v['provas'].reverse()
    assert reler(v)==fixo
    v['versao']=0
    v['operacao']['envios']=v['operacao'].pop('tentativas')
    assert not conferir(v) and reler(migrar(v))==fixo and v['versao']==0 and 'envios' in v['operacao']
    ocupada=copy.deepcopy(ORIGINAL)
    ocupada['missao'].update(controle='em revisão',acao='conferir recibo')
    ocupada['operacao'].update(consulta=True,estado='reconhecido',recibo='R17')
    assert conferir(ocupada) and reler(ocupada)[20:25]==['reconhecido',1,True,False,'R17']
    negativas=[
        ('formato',('versao',),2),('exportação',('exportacao',),'apresentação'),
        ('missão',('missao','id'),'B18'),('referência',('missao','dependencias'),['D99']),
        ('ciclo',('decisoes',0,'substitui'),'D07'),('revisão',('decisoes',1,'revisao'),6),
        ('prova',('decisoes',1,'prova'),'P09'),('domínio',('provas',0,'area'),'L02'),
        ('localizador',('provas',1,'localizador'),''),('identidade',('operacao','id'),'A17'),
        ('repetição',('operacao','tentativas'),2),('controle',('operacao','consulta'),True),
        ('autoridade',('operacao','gravacao'),True),('recibo',('operacao','recibo'),'R17'),
        ('hora',('missao','prazo_utc'),'2030-02-30T16:00:00Z'),('campo inesperado',('extra',),'sem uso')]
    for nome,caminho,valor in negativas:
        alterado=copy.deepcopy(ORIGINAL);dest=alterado
        for k in caminho[:-1]:dest=dest[k]
        dest[caminho[-1]]=valor
        assert not conferir(alterado),nome
    aberturas=[]
    certo=('I17','SABADO-12',2,'R17')
    for ler,escrever in itertools.product([False,True],repeat=2):
        for registros in [[],[certo,certo],[('I18',*certo[1:])],[('I17','SABADO-19',2,'R17')],[certo]]:
            estado=resultado(ler,registros,escrever)
            esperado='aguardar' if not ler else 'incerto' if registros!=[certo] else 'registrar' if escrever else 'reconhecer'
            assert estado==esperado
            aberturas.append(estado)
    assert aberturas.count('registrar')==aberturas.count('reconhecer')==1
    assert conferir(ORIGINAL)
    return {'campos_relidos':len(fixo),'leituras_node':4,'migracao':'v0 para v1 em cópia',
            'rejeicoes':[n[0] for n in negativas],'combinacoes_de_permissao_e_resultado':len(aberturas),
            'limite':'Exemplo local sem acesso ao destino. O arquivo não concede permissão.'}

if __name__=='__main__':print(json.dumps(testar(),ensure_ascii=False,indent=2))
