"""Edições vetoriais para impressão e Markdown legível sem rede."""
from grafico import *
from reportlab.pdfgen.canvas import Canvas
from io import BytesIO
from reportlab.lib.utils import simpleSplit

PW,PH=1240,892
HISTORIA=[
 ('Entrada','A cliente pede duas galinhas brancas para sábado. O cadastro mostra duas aves. O pagamento foi relatado.','Ainda faltam a cor, o dia exato e o saldo livre. Não houve solicitação de reserva.'),
 ('Conferência','A equipe identifica a variante e comprova o saldo para o sábado correto.','Pode solicitar uma vez com permissão vigente. Trocar o dia exige nova prova.'),
 ('Interrupção','A resposta se perde depois do envio. O estoque pode ter registrado a reserva.','Guardar a intenção. Pausar inclusive a consulta protegida. A vaga continua ocupada.'),
 ('Retomada','Após a liberação, comparar a identidade da intenção, as unidades e a data. Os parâmetros sozinhos não bastam.','Reler um único recibo compatível. Gravar a conciliação exige permissão própria. Zero, dois ou divergência mantêm a dúvida.'),
 ('Pagamento','O financeiro confere o crédito por referência e valor. A mesma mensagem chega por outro canal.','Uma única baixa. Pedir liberação própria para o preparo.'),
 ('Entrega','A equipe registra a entrega e o recebimento correspondente.','Encerrar o pedido. Uma cópia do pedido sozinha não comprova a entrega.')]
def tabela(cols,rows):
    def line(r):return '| '+' | '.join(str(x).replace('|','&#124;').replace('\n',' ') for x in r)+' |'
    return '\n'.join([line(cols),line(['---']*len(cols)),*(line(r) for r in rows)])

def md(d,ver,extra=None,melhorias=()):
    ident=d['id'].lower()
    bits=[f"# {d['title']}",f"**Oliv’IA · {d['id']} · {d['kind']} · v{ver}**  \n{d['source']} · Simulação com dados fictícios",
        f"[Abrir HTML]({ident}.html) · [Ler PDF]({ident}.pdf) · [Ver desenho vetorial]({ident}.svg)",
        d['intro'],d['purpose'],f"![{d['short']}]({ident}.svg)",'## Como explorar',d['task'],
        'No HTML, selecione um cartão ou uma ligação. Pause o roteiro antes de intervir. Ao rever um quadro, os efeitos acumulados continuam visíveis. Use Tab e Enter ou a versão textual.']
    if 'pair' in d:bits.extend(['## Referência experimental',d['pair'],d['hyp']])
    for z,v in enumerate(d['views']):
        idx={n['id']:i for i,n in enumerate(v['nodes'])}
        lines=['flowchart LR']
        for i,n in enumerate(v['nodes']):
            lines.append(f'    N{i}["{n["id"]} · {n["t"]}<br/>{n["sub"]}"]')
        for e in v['edges']:
            arrow='-.->' if e['dash'] else '-->'
            lines.append(f'    N{idx[e["a"]]} {arrow}|"{e["label"]}"| N{idx[e["b"]]}')
        bits+=[f"## {z+1:02} · {v['title']}",f"**{v['q']}** {v['caption']}",
            '~~~mermaid\n'+'\n'.join(lines)+'\n~~~',
            '### Etapas e evidências',tabela(['Etapa','Responsável','Prova','Se faltar'],
                [[n['id']+' · '+n['t'],n['owner'],n['proof'],n['fail']] for n in v['nodes']]),
            '### Contratos das ligações',tabela(['Percurso','Enviar','Omitir','Permissão','Reler no destino','Retorno'],
                 [[e['a']+' → '+e['b']+' · '+e['label'],e['send'],e['omit'],e['auth'],e['proof'],e['fail']] for e in v['edges']])]
    bits+=['## Pedido de referência',tabela(['Quadro','O que aconteceu','Decisão segura'],HISTORIA),
           '## '+d['trial']['label'],d['trial']['tip'],tabela(['Condição','Consequência'],[r[:2] for r in d['trial']['options']]),
           '## O que pode dar errado',d['risk'],'## Resultado e limite',d['finding'],'## Como recuperar',d['action']]
    if melhorias:bits+=['## Recursos incorporados','\n'.join('- '+x for x in melhorias)]
    if extra:
        bits+=['## Do zero à recuperação',tabela(['Etapa','Depende de','Prova de passagem','Retorno'],[[r['t'],r['dep'],r['saida'],r['ret']] for r in extra['trilhas']]),
            '## Inventário de referência',tabela(['Função','Evidência documental','O que falta verificar'],extra['inventario']),
            '## Vistas e ensaios',tabela(['Vista','Responsabilidades','Casos'],extra['matriz']),
            '## Passos da referência',tabela(['Passo','Referência','Pergunta de arquitetura'],extra['passos']),
            '## Critérios para refutação',tabela(['Caso','Falha introduzida','Resultado exigido'],extra['testes']),
            'O painel técnico inclui o catálogo de 113 eventos e 256 combinações. O livro de testes registra a distinção entre revisão documental, comportamento simulado e equipamento efetivamente observado.']
    bits+=['---','Oliv’IA · Material para leitura e simulação. O desenho não envia pedidos, não movimenta valores e não instala serviços.']
    return '\n\n'.join(bits)+'\n'

def pdf(d,ver,extra=None,melhorias=()):
    buf=BytesIO()
    c=Canvas(buf,pagesize=(PW,PH),pageCompression=1,invariant=1,lang='pt-BR')
    c.setTitle('Oliv’IA · '+d['id']+' · '+d['short'])
    c.setAuthor('Oliv’IA')
    c.setCreator('Oliv’IA · Edição vetorial')
    c.setSubject(d['purpose'])
    c.setKeywords('Oliv’IA, '+d['kind']+', simulação, '+d['id'])
    def header(t,topic,description):
        page=c.getPageNumber()
        c.bookmarkPage('p'+str(page))
        c.addOutlineEntry(topic+' · '+t,'p'+str(page),0)
        a=Art(c,PW,PH)
        a.rect(0,0,PW,PH,WHITE)
        a.rect(0,0,PW,8,JADE)
        a.logo(40,30,.9)
        a.text(87,56,'Oliv’IA',24,DARK,1)
        a.line(201,35,201,62,LINE,1.5)
        a.text(220,55,topic.upper(),13.2,JADE,1,w=580)
        a.text(1035,55,d['id']+'    /    v'+ver,14,GRAY,1,'end')
        a.badge(1053,37,'SIMULAÇÃO','jade',12,147)
        a.text(40,113,t,34,DARK,1,w=1158)
        a.text(40,149,description,17.3,GRAY,0,w=1156)
        a.line(40,840,1200,840,LINE)
        a.text(40,869,d['source'],12.8,GRAY,1,w=400)
        a.text(620,869,'Dados fictícios   /   Sem operações reais',12.8,GRAY,0,'middle')
        a.text(1199,869,f'{page:02}',14,JADE,1,'end')
        return a
    def finish():c.showPage()
    def small(a,x,y,k,head,txt,w=367,h=88):
        col,bg=COL[k]
        a.rect(x,y,w,h,bg,None,11)
        a.text(x+15,y+25,head,12.5,col,1,w=w-30)
        s=14.1
        while len(wrap(txt,w-30,s))>int((h-34)/(s*1.2)) and s>10:
            s-=.25
        a.lines(x+15,y+46,txt,w-30,s,INK,0,s*1.2)
    def grid(title,topic,desc,cols,widths,rows):
        assert sum(widths)==1160
        pending=list(rows);part=0
        while pending:
            a=header(title+(' · continuação' if part else ''),topic,desc)
            y=183;x=40
            a.rect(40,y,1160,42,INK,None,8)
            for i,t in enumerate(cols):
                a.text(x+14,y+27,t,13.2,WHITE,1,w=widths[i]-26);x+=widths[i]
            y+=42;ri=0
            while pending:
                row=pending[0]
                s=14.25;lead=19.5
                n=max(len(wrap(t,w-26,s,int(i==0))) for i,(t,w) in enumerate(zip(row,widths)))
                h=max(60,31+lead*n)
                if y+h>823:
                    if not ri:raise OverflowError(row)
                    break
                if ri%2==0:a.rect(40,y,1160,h,BG)
                x=40
                for i,(t,w) in enumerate(zip(row,widths)):
                    a.lines(x+14,y+26,t,w-26,s,JADE if i==0 else TEXT,int(i==0),lead)
                    x+=w
                y+=h;a.line(40,y,1200,y,LINE)
                pending.pop(0);ri+=1
            if not pending and topic.startswith('A17') and d['id'].startswith('X') and melhorias:
                if y<721:
                    small(a,40,max(y+15,715),'jade','COMPARAÇÃO DO LOTE',melhorias[0],1160,102)
            finish();part+=1
    for z,v in enumerate(d['views']):
        title=d['title'] if z==0 else v['q']
        a=header(title,d['kind']+'   /   '+f'{z+1:02}   '+v['title'],d['intro'] if z==0 else v['caption'])
        paint(Art(c,W,H,40,PH-172-H),v,True)
        a.text(40,746,'PARA LER',12,JADE,1)
        a.text(147,746,v['caption'] if z==0 else v['title']+' · '+d['task'],15,TEXT,w=1048)
        a.rect(40,768,1160,53,TINT,None,10)
        a.text(57,801,'A17',14,JADE,1)
        a.text(117,801,d['action'] if z==0 else v['nodes'][-1]['fail'],15.3,DARK,1,w=1057)
        finish()
    a=header(d['trial']['label'],'Decisão guiada',d['trial']['tip'])
    a.rect(40,178,1160,105,DARK,None,16)
    a.text(65,211,'MISSÃO',13,MINT,1)
    a.lines(65,245,d['task'],1107,19,WHITE,1,24,2)
    for i,(label,msg,kind) in enumerate(d['trial']['options']):
        y=303+i*103
        a.rect(40,y,1160,91,BG,LINE,12)
        a.badge(58,y+15,f'{i+1:02}','jade' if kind=='avancar' else 'amber',13,48)
        a.text(121,y+35,label,16.8,INK,1,w=328)
        a.text(121,y+64,'AVANÇA' if kind=='avancar' else 'REQUER ATENÇÃO',12.1,JADE if kind=='avancar' else RUST,1)
        a.lines(479,y+30,msg,686,15.3,TEXT,0,20.5,3)
    small(a,40,627,'amber','ERRO A EVITAR',d['risk'],368,154)
    small(a,436,627,'blue','O QUE MUDA',d['finding'],368,154)
    small(a,832,627,'jade','COMO RETOMAR',d['action'],368,154)
    a.text(40,814,d.get('pair','A17 permanece rastreável desde a primeira mensagem até a confirmação de entrega.'),13.2,GRAY,1,w=1155)
    finish()
    grid('Um pedido em seis momentos','A17   /   percurso completo',
        'A situação inicial e o envio sem resposta pertencem a momentos diferentes. Voltar um quadro não desfaz o efeito.',
        ['Quadro','O que a equipe sabe','Decisão segura'],[185,456,519],HISTORIA)
    for z,v in enumerate(d['views']):
        grid(v['title']+' · evidências',f'Guia de leitura   /   {z+1:02}',v['q'],
          ['Etapa e responsável','O que conferir','Se faltar confirmação'],[283,436,441],
          [[n['id']+' · '+n['t']+'\n'+n['owner'],n['proof'],n['fail']] for n in v['nodes']])
        grid(v['title']+' · ligações',f'Contratos   /   {z+1:02}','A evidência e o retorno de cada ligação estão na linha do destino, no quadro de evidências.',
          ['Origem / destino','Operação','Enviar','Omitir','Autoridade ou permissão'],[205,165,253,220,317],
          [[e['a']+'  /  '+e['b'],e['label'],e['send'],e['omit'],e['auth']] for e in v['edges']])
    if extra:
        grid('Do zero à recuperação','Engenharia   /   implantação futura',
             'Ordem proposta. Cada etapa exige autoridade própria. Um passo concluído em laboratório não equivale a uma instalação.',
             ['Etapa','Depende de','Critério de passagem','Como voltar'],[245,200,441,274],
             [[r['t'],r['dep'],r['saida'],r['ret']] for r in extra['trilhas']])
        grid('Inventário de referência','Engenharia   /   estado documentado',
             'Recorte de 25 de dezembro de 2026. Um registro de planejamento ou a presença de um arquivo não prova uso atual.',
             ['Função','Evidência documental','Primeira prova que falta'],[242,470,448],extra['inventario'])
        grid('Vistas e contraprovas','Engenharia   /   rastreabilidade',
             'Cada perspectiva responde a uma pergunta própria. Os códigos relacionam as responsabilidades aos critérios de verificação.',
             ['Vista','Responsabilidades e marcos','Ensaios'],[270,550,340],extra['matriz'])
        grid('Sete passos da referência','Engenharia   /   base portátil',
           'As perguntas sobrevivem à troca de fornecedor. Cada produto citado cumpre um papel na referência de origem.',
           ['Passo','Fluxo de referência','Pergunta de projeto'],[95,426,639],extra['passos'])
        grid('Como refutar a proposta','Engenharia   /   critérios',
           'Esta matriz define contraprovas. O relatório de verificação distingue simulação, reconstrução local e teste físico.',
           ['Caso','Variação introduzida','Resposta exigida'],[250,402,508],extra['testes'])
    if melhorias and d['id'].startswith('O'):
        a=header('O que muda a próxima decisão?','Comparações   /   leitura sem interação',
                 'Leia cada linha da esquerda para a direita. O pedido de referência se mantém igual, salvo pela condição em destaque.')
        pares=[
            ('Data do pedido','Dia 12 confirmado','Solicitar uma vez','Trocar para o dia 19','Rever o saldo do dia'),
            ('Prova do estoque','Revisão 7 vigente','A ficha cobre o dia','Fonte revogada','Omitir até sugestões'),
            ('Troca de responsável','Posse anterior','Escrita recusada','Nova posse e ordem','Consultar sem repetir')]
        for k,t in enumerate(melhorias):
            y=181+213*k
            q=pares[k]
            a.rect(40,y,1160,195,BG,LINE,12)
            a.badge(59,y+17,'0'+str(k+1),'blue')
            a.text(116,y+37,q[0],20,INK,1)
            for j in range(2):
                x=61+j*563
                a.rect(x,y+58,547,56,WHITE,LINE,9)
                a.text(x+14,y+92,q[1+j*2],15.6,GRAY,0,w=212)
                a.line(x+231,y+86,x+260,y+86,JADE,2)
                a.poly([(x+253,y+81),(x+261,y+86),(x+253,y+91)],JADE,2)
                a.text(x+278,y+92,q[2+j*2],16,JADE if j==0 else PLUM,1,w=250)
            a.lines(62,y+143,t,1111,14.2,TEXT,0,19,3)
        finish()
    c.save()
    return buf.getvalue()
