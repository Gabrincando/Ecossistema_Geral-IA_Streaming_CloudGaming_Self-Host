"""Reproduz, corrige em cópia e restaura o componente de elegibilidade."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import subprocess
import time

LAB = Path(__file__).resolve().parent
SRC = LAB.parent / 'fontes' / 'reserva.cjs'
CHAVES = json.loads((LAB / 'congelado.json').read_text('utf-8'))

def soma(arquivo):
    return hashlib.sha256(arquivo.read_bytes()).hexdigest()

def congelado():
    assert set(CHAVES) == {'contraprovas.json','julgar.cjs'}
    if any(soma(LAB / n) != v for n,v in CHAVES.items()):
        raise ValueError('Gabarito ou avaliador alterado. Interrompa a promoção.')

def testar():
    congelado()
    bom = SRC.read_text('utf-8')
    ruim = bom.replace('function podeReservar(x) {',"""function podeReservar(x) {
  if (x && !x.cor) x = {...x, cor:'branca'};""")
    candidatos = {
        'v0-presume-cor': ruim,
        'v1-corrigida': bom,
        'rejeitar-bloqueio-total': 'module.exports=()=>false',
        'rejeitar-tudo-permitido': 'module.exports=()=>true',
        'rejeitar-resposta-fixa': bom.replace('x.cor === x.solicitada',"x.cor === 'branca'"),
        'rejeitar-criterio-fraco': bom.replace('x.copia === true','true'),
        'restaurar-v0': ruim,
        'restaurar-v1': bom
    }
    saida = {}
    with TemporaryDirectory() as t:
        copia = Path(t) / 'avaliada.cjs'
        for nome,conteudo in candidatos.items():
            congelado()
            copia.write_bytes(conteudo.encode('utf-8'))
            antes = time.perf_counter_ns()
            r = subprocess.run(['node',str(LAB / 'julgar.cjs'),copia.name],
                               cwd=t,capture_output=True,timeout=20,check=False)
            ms = round((time.perf_counter_ns()-antes)/1e6,2)
            dados = json.loads(r.stdout)
            aprovar = nome in ('v1-corrigida','restaurar-v1')
            assert dados['total']==141 and (dados['falhas']==0)==aprovar
            assert r.returncode == (0 if aprovar else 1)
            saida[nome] = {**dados,'ms_com_processo':ms,'sha256':soma(copia)}
        assert soma(copia)==soma(SRC)
        assert saida['restaurar-v0']['sha256']==saida['v0-presume-cor']['sha256']
        assert saida['v0-presume-cor']['indevidas']>0 and saida['rejeitar-bloqueio-total']['recusas']>0
    congelado()
    return saida

if __name__ == '__main__':
    print(json.dumps(testar(),indent=2))
