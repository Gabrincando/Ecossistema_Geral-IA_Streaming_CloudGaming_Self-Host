"""Testes de distribuição. Use apenas o código já revisado desta edição."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
from html.parser import HTMLParser
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
VITRINE=['apresentacao.py','edicoes.py','gerar.py','grafico.py','motor.js','pagina.py','painel.js','reserva.cjs','tema.css',
         *[f'lote{n}.{ext}' for n in range(1,4) for ext in ('inc','js','txt')]]
def arquivos(dir):
    return {p.relative_to(dir).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(dir.rglob('*')) if p.is_file() and p.suffix in ('.svg','.md','.pdf','.html') and p.stem.lower() in ['o01','o02',*[f'x{k:02}' for k in range(1,11)]]}
def gerar(raiz,nome,*escolha):
    dir=raiz/nome
    args=[sys.executable,'-B','-X','utf8',str(raiz/'fontes'/'gerar.py'),str(dir)]
    if escolha:args+=['--somente',*escolha]
    subprocess.run(args,cwd=raiz,check=True,capture_output=True,timeout=90)
    return arquivos(dir)

def testar_regra(raiz):
    js="const m=require('./fontes/motor.js')(require('./fontes/reserva.cjs'));console.log(m.reproduzir(['avancar','avancar']).tentativas)"
    return int(subprocess.run(['node','-e',js],cwd=raiz,check=True,capture_output=True,timeout=10).stdout)

def testar(artefatos):
    orig=arquivos(artefatos)
    assert len(orig)==48
    with TemporaryDirectory() as tmp:
        nova=Path(tmp)/'livre'
        (nova/'fontes').mkdir(parents=True)
        for n in VITRINE:shutil.copyfile(ROOT/'fontes'/n,nova/'fontes'/n)
        vitrine=gerar(nova,'isolado','O01')
        assert len(vitrine)==4 and all(orig[k]==vitrine[k] for k in vitrine)
        assert not (nova/'fontes'/'arquitetura.py').exists() and not (nova/'atlas').exists()
        completa=Path(tmp)/'todas'
        for area in ['fontes','atlas','docs/cadernos']:
            shutil.copytree(ROOT/area,completa/area,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        assert gerar(completa,'limpo')==orig
        marca='CONTROLE-SINTETICO-9917'
        alvo=completa/'fontes'/'contratos.json'
        dados=json.loads(alvo.read_text('utf8'));dados['contratos'][1][1]+=marca
        alvo.write_text(json.dumps(dados,ensure_ascii=False),'utf8')
        mut=gerar(completa,'privado','O01','O02')
        assert all(mut[k]==orig[k] for k in vitrine)
        assert any(mut[k]!=orig[k] for k in mut if k not in vitrine)
        assert marca in (completa/'privado'/'oficiais'/'tecnico'/'o02.html').read_text('utf8')
        assert testar_regra(completa)==1
        alvo=completa/'fontes'/'reserva.cjs'
        texto=alvo.read_text('utf8')
        assert texto.count('x.saldo >= x.quantidade')==1
        alvo.write_text(texto.replace('x.saldo >= x.quantidade','x.saldo > x.quantidade'),'utf8')
        mut2=gerar(completa,'compartilhada','O01','O02')
        assert testar_regra(completa)==0
        assert sum(1 for k in mut2 if k.endswith('.html') and mut2[k]!=mut[k])==2
        for k in mut2:
            if k.endswith('.html'):assert 'x.saldo > x.quantidade' in (completa/'compartilhada'/k).read_text('utf-8')
        # Campo inesperado deve invalidar a geração, mesmo sem material privado.
        alvo=nova/'fontes'/'apresentacao.py'
        src=alvo.read_text('utf8')
        assert "dict(id='O01'" in src
        alvo.write_text(src.replace("dict(id='O01'","dict(inesperado=1,id='O01'"),'utf8')
        try:gerar(nova,'invalido','O01')
        except subprocess.CalledProcessError as erro:
            assert b'AssertionError' in erro.stderr and not arquivos(nova/'invalido')
        else:raise ValueError('Campo não autorizado passou')
    return {'artefatos':len(orig),'isolado':len(vitrine),'marcador_tecnico':'apresentação idêntica',
            'regra_compartilhada':'1 para 0 envios nos dois HTML','campo_extra':'recusado','ambiente':'outra pasta e processos no mesmo computador'}

def paridade(artefatos):
    result={}
    for f in sorted(artefatos.rglob('*.pdf')):
        k=f.stem.upper()
        h=f.with_suffix('.html').read_text('utf-8')
        m=f.with_suffix('.md').read_text('utf-8')
        g=f.with_suffix('.svg').read_text('utf-8')
        ElementTree.fromstring(g)
        info=json.loads(re.search(r'const DATA=(.+);\r?\n',h)[1])
        doc=PdfReader(f)
        assert not doc.is_encrypted
        assert doc.metadata.author=='Oliv’IA'
        assert '/OpenAction' not in doc.trailer['/Root'] and not doc.attachments
        paginas=[]
        for pp in doc.pages:
            assert not pp.get('/Annots') and not pp.get('/AA')
            text=pp.extract_text()
            assert text and '\x00' not in text and '\ufffd' not in text
            paginas.append(text)
        normal=lambda st:' '.join(st.split())
        pdf=normal(' '.join(paginas))
        assert k in pdf and k in h and k in m and m.count('~~~mermaid')==len(info['views'])
        for v in info['views']:
            for n in v['nodes']:
                for campo in ['t','proof','fail']:
                    s=normal(n[campo])
                    assert s in pdf and s in normal(m),(k,campo,s[:40])
            for e in v['edges']:
                for field in ['send','omit','auth']:
                    assert normal(e[field]) in pdf and e[field] in m,(k,field,e[field])
        for label,op,_ in info['trial']['options']:
            assert label in m and label in pdf and normal(op) in pdf and op in m,(k,label)
        assert not re.search(r'<script|(?:href|src)="(?!#)',g,re.I)
        assert len(set(re.findall(r'data-scene="(\d+)"',h)))==len(info['views'])
        assert 'prefers-reduced-motion:reduce' in h and 'focus-visible' in h and 'touch-action' in h
        assert all(f'option value="{i}"' in h for i in range(1,8))
        result[k]={'paginas':len(paginas),'vistas':len(info['views']),'concordancia':'etapas, provas, falhas, campos e alternativas'}
    assert len(result)==12
    return result

if __name__=='__main__':
    alvo=Path(sys.argv[1]).resolve() if len(sys.argv)==2 else ROOT/'diagramas'
    print(json.dumps({'paridade':paridade(alvo),'reproducao':testar(alvo)},ensure_ascii=False))
