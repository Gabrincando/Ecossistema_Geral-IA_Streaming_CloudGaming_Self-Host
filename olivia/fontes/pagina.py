"""HTML independente, com SVG, alternativa textual e simulação local."""
import json
from grafico import *

P=Path(__file__).parent
def ler(n):return (P/n).read_text('utf-8').strip()
def jsdata(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c').replace('&',r'\u0026')
def btn(i,t,cl=''):return f'<button id="{i}" class="{cl}" type="button">{t}</button>'
def op(i,t,cl=''):return f'<button type="button" data-op="{i}" class="{cl}">{t}</button>'
def bloco(title,body,ident=''):
    return f'<details class="block" id="{ident}"><summary>{title}</summary><div class="content">{body}</div></details>'
def tabela(cols,rows):
    head=''.join('<th scope="col">'+esc(c)+'</th>' for c in cols)
    items=''.join('<tr>'+''.join('<td>'+esc(str(o))+'</td>' for o in r)+'</tr>' for r in rows)
    return f'<div class="scroll" tabindex="0"><table><thead><tr>{head}</tr></thead><tbody>{items}</tbody></table></div>'

def texto(v):
    return f'''<details><summary>{esc(v['title'])} · {esc(v['q'])}</summary><p class="prompt">{esc(v['caption'])}</p>
    {tabela(['Etapa','Decisão','Responsável','Evidência','Se faltar'],[[n['id'],n['t']+' · '+n['sub'],n['owner'],n['proof'],n['fail']] for n in v['nodes']])}
    {tabela(['Origem e destino','Operação','Mínimo','Omitir','Permissão','Confirmação e retorno'],[[e['a']+' → '+e['b'],e['label'],e['send'],e['omit'],e['auth'],e['proof']+' '+e['fail']] for e in v['edges']])}</details>'''

def guia(d):
    return f'''<div class="three"><div><h3>O risco</h3><p class="sub">{esc(d['risk'])}</p></div>
    <div><h3>O que muda</h3><p class="sub">{esc(d['finding'])}</p></div>
    <div><h3>Como retomar</h3><p class="sub">{esc(d['action'])}</p></div></div>
    <p class="inset">Uma cliente pede duas galinhas brancas para sábado e relata um Pix. O cadastro contém duas aves.
    Antes de prometer, a loja precisa conferir a cor e o saldo para o sábado correto. Se uma reserva foi enviada sem resposta, a equipe pausa.
    Após autorização de leitura, confira a identidade da intenção e os parâmetros. Um recibo de outro pedido não serve. Gravar a conciliação exige permissão própria. A prova de crédito, a liberação de preparo e a confirmação da entrega continuam independentes.</p>
    {''.join(texto(v) for v in d['views'])}'''

def painel(d,ver,extra=None,fase=0):
    logo=Art(w=40,h=40)
    logo.logo(0,0)
    logo=logo.render('Oliv’IA','Símbolo da Oliv’IA',True)
    tabs=''
    if len(d['views'])>1:
        tabs='<nav aria-label="Vistas de arquitetura" class="tabs">'+''.join(f'<button data-view="{i}" aria-pressed="{str(i==0).lower()}"><span class="num">{i+1:02}</span>{esc(v["title"])}</button>' for i,v in enumerate(d['views']))+'</nav>'
    svgs=[]
    for i,v in enumerate(d['views']):
        svgs.append(f'<div data-scene="{i}"{"" if i==0 else " hidden"}>'+paint(Art(),v).render(v['q'],v['caption'])+'</div>')
    arq=extra is not None
    custom=ler('tecnico.inc') if arq else ''
    caminhos='''<nav class="tools" aria-label="Percursos técnicos"><button data-atalho="construir">Construir do zero</button><button data-atalho="agora">Trabalhar agora</button><button data-atalho="recuperar">Recuperar e melhorar</button><button data-atalho="buscar">Localizar prova</button></nav><div style="height:1rem"></div>''' if arq else ''
    msg=d['trial']
    branch=''.join(f'<button data-test="{i}" aria-pressed="false">{esc(q[0])}</button>' for i,q in enumerate(msg['options']))
    ops=''.join(op(i,t) for i,t in [('foto','Foto genérica'),('mudar','Mudar o sábado'),('duplicar','Mensagem repetida'),('reenviar','Tentar reenviar'),('pix','“Já fiz o Pix”'),('revogar','Revogar acesso')])
    variants=''.join(op(i,t) for i,t in [('zero','Nenhum resultado'),('dois','Duas reservas'),('diverge','Outra data'),('outra','Mesmo item, outro pedido'),('unico','Uma compatível')])
    clock='''<div class="three"><div><h3>Reprodução</h3><p id="filme" class="sub">Pausada</p></div><div><h3>Missão</h3><p id="relogio" class="sub">14h00 · até 16h00</p></div><div><h3>Permissão</h3><p id="acesso" class="sub">Até 16h05</p></div></div>
    <p class="sub">Os relógios são fictícios. Avançar o tempo da missão não muda o ponto de reprodução. Voltar a um quadro preserva as tentativas.</p>
    <div class="tools">'''+op('tempo','Avançar 30 minutos')+op('suspender','Perder a segunda cópia')+op('proteger','Verificar nova cópia')+'''</div>
    <div class="sep"></div><h3>Dois ramos independentes</h3><p class="sub">Crie uma cópia do ponto atual e altere uma condição. Apenas o ramo selecionado recebe os próximos comandos. A adoção é local.</p>
    <div class="tools">'''+btn('ramo','Criar alternativa')+btn('trocar','Alternar ramo')+btn('adotar','Adotar alternativa')+btn('salvar','Guardar nesta aba')+btn('abrir','Reabrir ponto')+'''</div>
    <div id="comparar" aria-live="polite"></div><div id="mem" class="sub">A cópia da sessão depende das permissões do navegador. O arquivo nunca envia dados.</div>
    <div class="sep"></div><h3>Histórico do ramo</h3><div id="historico"></div>'''
    trial=f'''<section class="box" id="teste"><span class="eyebrow">Experimente outra decisão</span><h2>{esc(msg['label'])}</h2>
    <p>{esc(msg['tip'])}</p><div class="tools">{branch}</div><div id="veredito" class="result" aria-live="polite">Escolha uma hipótese. O pedido de referência permanece como estava.</div></section>'''
    acoes=f'''<div class="two"><div><h3>Varie a condição</h3><div class="tools">{ops}</div></div>
    <div><h3>Resultado da consulta</h3><p class="sub">No quarto quadro, só um resultado compatível basta.</p><div class="tools">{variants}</div></div></div>'''
    modos='''<p class="tiny">Escolha uma das sete combinações. O controle humano e a versão textual continuam disponíveis.</p>
    <div class="tools"><label for="modo">Modo</label><select id="modo">'''+''.join(f'<option value="{i}"{" selected" if i==7 else ""}>'+ ' + '.join(t for n,t in enumerate(['Roteiro','Participação','Prova']) if i&(1<<n))+'</option>' for i in range(1,8))+'''</select>
    <label for="vel">Ritmo</label><select id="vel"><option value="8500">Lento</option><option value="5200" selected>Normal</option><option value="2300">Rápido</option></select></div>
    <p class="sub">Use Tab e Enter nos cartões e nas setas. Espaço pausa ou inicia o roteiro fora dos controles. Esc pausa a reprodução. Com zoom use as barras, as setas do teclado ou arraste com o dedo. Clique em um quadro concluído para rever sem desfazer. A leitura por etapas funciona sem ampliar o mapa.</p>'''
    pkg={k:d[k] for k in ['id','trial','views','source']}
    if arq:
        pkg['views'][0]['follow']=['A01','A06 · A07','A04','A02','A08 · A09','A10 · A11','A08 · A09','A12 · A13']
        pkg['views'][3]['follow']=['01','03','05','05','06','07','07','08']
    if d['id'] in ('X02','X05'):pkg['initial']='data' if d['id']=='X02' else 'zero'
    if d['id']=='X08':pkg['cicloBase']=7
    ss=[ler('reserva.cjs'),ler('motor.js'),'const DATA='+jsdata(pkg)+';',ler('painel.js')]
    additions=''
    if arq:
        ss.extend(['const BASE='+jsdata(extra)+';',ler('mascaras.js'),ler('engenharia.js')])
    for i in (range(1,fase+1) if d['id'].startswith('O') else [fase]):
        additions+=ler(f'lote{i}.inc')
        ss.append(ler(f'lote{i}.js'))
    ss.append('UI.iniciar();')
    js='\n'.join(ss)
    assert '</script' not in js
    return f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; connect-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'">
<meta name="referrer" content="no-referrer"><meta name="description" content="{esc(d["purpose"],quote=True)}">
<title>{d["id"]} · {esc(d["short"])} | Oliv’IA</title><style>{ler('tema.css')}</style></head>
<body><a class="skip" href="#conteudo">Ir para a simulação</a><header class="top"><div class="shell split brand"><div class="row"><div class="logo">{logo}Oliv’IA</div><small> &nbsp; / &nbsp; {d["kind"]}</small></div>
<div class="row"><span class="flag">Simulação offline</span><span class="ver">{d['id']} &nbsp; v{ver}</span></div></div></header>
<main class="shell" id="conteudo">
<section class="hero"><div><div class="eyebrow">{esc(d['source'])}</div><h1>{esc(d['title'])}</h1><p class="intro">{esc(d['intro'])}</p></div>
<div class="task"><span class="eyebrow">Sua tarefa</span>{esc(d['task'])}</div></section>
<noscript><p class="nojs">O desenho e a versão textual estão disponíveis. Para simular o percurso, habilite JavaScript localmente.</p></noscript>
{caminhos}{tabs}
<section id="superficie" class="surface" aria-label="Mapa interativo">
<div class="bar split"><h2 id="tituloMapa">{esc(d['views'][0]['q'])}</h2><div class="row">
{btn('menos','−')}{btn('ajuste','Ajustar')}{btn('mais','+')}{btn('ampliar','Ampliar mapa')}{btn('ler','Ler em texto')}</div></div>
<div class="stage"><div class="mapbox"><label class="text-route">Escolher etapa<select id="curta"></select></label>
<div class="canvas" id="canvas" tabindex="0" role="region" aria-label="Diagrama com rolagem e ampliação">{''.join(svgs)}</div>
<div class="legend"><span id="legenda">{esc(d['views'][0]['caption'])}</span><a href="#inspecao">Examinar uma ligação</a></div></div>
<aside aria-label="Situação de A17"><div aria-live="polite" aria-atomic="true"><div id="posicao" class="eyebrow">A17 · 01 / 08</div>
<h2 id="estado">Duas aves cadastradas</h2><p id="passo">Faltam cor, data e saldo. O pagamento foi relatado.</p><p class="tiny" id="dono"></p></div>
<div><div class="metrics" id="numeros"></div><small id="efeito"></small>
{btn('avancar','Conferir unidades e dia','primary')}<div class="alert" role="status" id="aviso"></div></div></aside></div>
<div class="track" id="trilha" aria-label="Quadros do pedido"></div>
<div class="controller"><div class="split"><div class="tools">
{btn('assistir','Assistir')}{btn('pausar','Pausar vídeo'.replace('vídeo','roteiro'))}{op('assumir','Assumir')}{op('interromper','Interromper')}{op('retomar','Retomar')}{op('cancelar','Cancelar','danger')}</div>
<div class="tools">{btn('voltar','Quadro atual')}{btn('reiniciar','Novo ensaio')}</div></div>
<p class="sub" id="proximo">A simulação aguarda sua escolha. Não executa operações reais.</p></div></section>
<div class="stack"><div class="two" id="dupla">
<section class="box" id="inspecao"><div class="split"><span class="eyebrow">Inspeção do mapa</span>{btn('viz','Vizinhança')}</div>
<h2 id="nomeNo">Selecione uma etapa</h2><div class="tools"><select id="selecionar" aria-label="Etapa ou ligação"></select></div>
<div id="inspector" aria-live="polite"></div></section>{trial}</div>
<div id="participar">{bloco("Simular uma falha ou mudar uma condição",acoes,"variar")}</div>
{additions}{bloco("Relógios, ramos e retomada",clock,"tempo")}{custom}{bloco("Controles, teclado e modos de leitura",modos,"ajuda")}
{bloco("Versão textual completa",guia(d),"texto")}</div></main>
<footer class="shell"><div class="split"><span>Oliv’IA &nbsp;·&nbsp; {d['id']} &nbsp;·&nbsp; {esc(d['kind'])} &nbsp;·&nbsp; v{ver}</span><span>Dados fictícios. Nenhum pedido, pagamento ou envio real.</span></div></footer>
<script>{js}</script></body></html>
'''
