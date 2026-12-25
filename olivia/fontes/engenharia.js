(()=>{
  const {get,txt,html,dl,table,options,norm,esc,all}=DOM;
  const escolha=get('etapaP');
  html('etapaP',options(BASE.trilhas.map((t,i)=>[i,t.t])));
  function detalhar(i) {
    i=Math.max(0,Math.min(14,i));escolha.value=String(i);
    get('anteriorP').disabled=i===0;get('seguinteP').disabled=i===14;
    const d=BASE.trilhas[i];
    html('trilhaP','<h2>'+esc(d.t)+'</h2>'+dl([['Depende de',d.dep],['Prova esperada',d.saida],['Retorno',d.ret]])+
      '<ol>'+d.itens.map(s=>'<li>'+esc(s)+'</li>').join('')+'</ol>');
  }
  escolha.onchange=()=>detalhar(+escolha.value);
  get('anteriorP').onclick=()=>detalhar(+escolha.value-1);
  get('seguinteP').onclick=()=>detalhar(+escolha.value+1);
  get('retomarMapa').onclick=()=>get('superficie').scrollIntoView({block:'start'});
  html('existente',table(['Função','Referência','Primeira prova que falta'],BASE.inventario));
  html('cruzar',table(['Vista','Responsabilidades e marcos','Ensaios'],BASE.matriz));
  detalhar(0);
  all('[data-atalho]').forEach(b=>b.onclick=()=>{
    UI.pausar();
    let a=b.dataset.atalho;
    if(a==='agora'){UI.change(3);UI.render(true);get('superficie').scrollIntoView({block:'start'});return;}
    let id=a==='buscar'?'indice':'construir';
    get(id).open=true;
    if(a!=='buscar')detalhar(a==='recuperar'?10:0);
    get(id).scrollIntoView({block:'start'});
    if(a==='buscar')get('consulta').focus({preventScroll:true});else escolha.focus({preventScroll:true});
  });
  let fichas=[];
  DATA.views.forEach((v,i)=>{
    v.nodes.forEach(n=>fichas.push([n.id+' · '+n.t,v.title,'r6',n.owner,n.proof,n.fail,i,'n:'+n.id]));
    v.edges.forEach((e,j)=>fichas.push([e.a+' → '+e.b+' · '+e.label,v.title,'r6',e.auth+' · '+e.send,e.proof,e.fail,i,'e:'+j]));
  });
  BASE.testes.forEach(t=>fichas.push([t[0],'Ensaios','r6',t[1],t[2],'Critério previsto. Requer evidência própria.']));
  BASE.passos.forEach(t=>fichas.push(['Passo '+t[0],'Referência','1.2.1',t[1],t[2],'A tecnologia da referência é substituível.']));
  const origens=[...new Set(fichas.map(x=>x[1]))];
  html('origem',options([['','Todas'],...origens.map(x=>[x,x])]));
  function buscar(){
    let [q,o,v,d,p]=['consulta','origem','versao','dep','prov'].map(x=>norm(get(x).value).trim());
    const rows=fichas.map((e,i)=>[e,i]).filter(([e])=>
      (!o||norm(e[1])===o)&&(!v||norm(e[2])===v)&&norm(e[3]).includes(d)&&norm(e[4]+' '+e[5]).includes(p)&&
      q.split(/\s+/).every(t=>norm(e.slice(0,6).join(' ')).includes(t)));
    txt('qtd',rows.length+' de '+fichas.length+' registros nesta edição.');
    html('busca','<div class="scroll">'+rows.map(([e,i])=>'<details><summary>'+esc(e[0]+' · '+e[1]+' / '+e[2])+'</summary>'+dl([['Depende de',e[3]],['Prova',e[4]],['Retorno',e[5]]])+(e.length>6?'<button data-ir="'+i+'">Localizar no mapa</button>':'')+'</details>').join('')+'</div>');
  }
  const filtros=['consulta','origem','versao','dep','prov'];
  filtros.forEach(id=>get(id).addEventListener('input',buscar));
  get('limpar').onclick=()=>{filtros.forEach(k=>get(k).value='');buscar();};
  get('busca').onclick=e=>{let b=e.target.closest('[data-ir]');if(!b)return;const x=fichas[Number(b.dataset.ir)];
    UI.pausar();UI.change(x[6]);UI.inspecionar(x[7],true);};
  buscar();
  let atuais=['Internet indisponível','Modelo indisponível','Falta a cor','Pix não localizado','Disputa de estoque','Intervenção humana','Resposta perdida','Revisão após falha'];
  let mascara=255;
  html('bits',atuais.map((t,i)=>'<label><input type="checkbox" data-bit="'+(1<<i)+'">'+esc(t)+'</label>').join(''));
  function exibir(){
    get('mask').value=mascara;
    all('[data-bit]').forEach(c=>c.checked=Boolean(mascara&Number(c.dataset.bit)));
    const r=BASE.mascaras[mascara],prox=causaAtlas(mascara).bit;
    get('resolver').disabled=!prox;
    const extra=[];
    if(mascara&1)extra.push('Rede indisponível. A prova bancária externa pode continuar pendente.');
    if(mascara&2)extra.push('Modelo alternativo somente se elegível.');
    if(mascara&128)extra.push('Revisão proposta. Sem promoção automática.');
    html('pausas','<strong>'+esc(r[9])+' · '+esc(r[10])+'</strong><p>'+esc(prox?r[11]:'Sem barreira obrigatória na referência inicial.')+'</p><p>'+esc(extra.join(' '))+'</p>');
    get('pausas').classList.toggle('warn',!!prox);
  }
  get('resolver').onclick=()=>{mascara=causaAtlas(mascara).proxima;exibir();};
  get('repor').onclick=()=>{mascara=255;exibir();};
  get('mask').onchange=e=>{mascara=Math.max(0,Math.min(255,Math.trunc(+e.target.value||0)));exibir();};
  all('[data-bit]').forEach(c=>c.onchange=()=>{mascara^=Number(c.dataset.bit);exibir();});
  exibir();
  const contextos=[...new Set(BASE.eventos.map(r=>r[0]))].filter(t=>t!=='Em todos');
  html('area',options(contextos.map(t=>[t,t])));get('area').value='Atendimento e estoque';
  function listar(){
    let casos=BASE.eventos.filter(e=>['Em todos',get('area').value].includes(e[0])).sort((a,b)=>Number(a[0]==='Em todos')-Number(b[0]==='Em todos'));
    html('eventos','<p>'+casos.length+' situações aplicáveis</p><div class="scroll">'+casos.map(e=>'<details><summary>'+esc(e[4])+'</summary>'+dl([['Etapa',e[2]],['Tratamento',e[3]],['Resposta',e[5]],['Confirmar',e[6]]])+'</details>').join('')+'</div>');
  }
  get('area').onchange=listar;listar();
  function escolhas(id,out,m){
    html(id,options(m.map((a,i)=>[i,a[0]])));get(id).value='0';
    get(id).onchange=()=>{html(out,dl(m[+get(id).value].slice(1)));};get(id).onchange();
  }
  escolhas('pessoa','papel',[
    ['Solicitante',['Conhece','O pedido e as próprias mensagens.'],['Pode','Corrigir o dia. O banco confirma o crédito.']],
    ['Coordenação',['Conhece','Objetivo, dependências, prazo e ordem.'],['Pode','Distribuir blocos independentes e verificar quem responde por cada alvo.']],
    ['Executor',['Conhece','Somente a parte delegada, na revisão vigente.'],['Pode','Executar o efeito delimitado e devolver prova. Sem redelegação.']],
    ['Auditoria',['Conhece','Critérios e evidências admitidas.'],['Pode','Rejeitar uma conclusão ou pedir contraprova. Sem alterar o gabarito.']],
    ['Titular',['Conhece','Políticas e limites do domínio.'],['Pode','Assumir, pausar ou revogar. Delegar a recuperação de uma área separada.']],
    ['Retorno',['Conhece','Último efeito, revisão e pendências documentadas.'],['Pode','Reconstituir o ponto. Uma tentativa incerta exige consulta autorizada.']]
  ]);
  escolhas('missao','vigencia',[
    ['Disponível 24 horas',['Sem evento','Nenhuma inferência ociosa.'],['Sem contato','Somente trabalho local, reversível e pré-autorizado.']],
    ['Janela de duas horas',['14h00 a 16h00','Pausa às 15h40. Às 16h10 a missão expirou.'],['Retorno','Uma nova missão exige decisão própria.']],
    ['Até a meta',['14h35','O aceite encerra o trabalho mesmo com orçamento disponível.'],['Sem avanço','Após duas tentativas equivalentes, variar hipótese ou registrar o evento necessário.']],
    ['Mandato offline sem prazo',['Exigência','Objetivo e limites prévios com medição disponível.'],['Parada','Perda da medição, revogação recebida, meta atingida ou limite alcançado.']],
    ['Manutenção progressiva',['Independente','Atualizar somente a parte comprovadamente isolada.'],['Compartilhada','Preparar e testar em cópia. Ativar após confirmar a suspensão.']],
    ['Suspensão integral',['Comando','Recebida, parando, parada ou sem confirmação por máquina.'],['Manutenção','Aguardar todas as confirmações até para preparar e testar. Reativar expressamente.']]
  ]);
  html('recChecks',['Delegação atual para esta loja','Sobreviveu uma intenção externa','Leitura protegida liberada','Um recibo compatível relido','Autoridade separada para reabrir'].map((s,i)=>'<label><input type="checkbox" data-rec="'+i+'">'+s+'</label>').join(''));
  function restaurar(){
    const [d,a,l,r,o]=all('[data-rec]').map(c=>c.checked);
    txt('retorno',!d?'Guia técnico acessível. A delegação pode ter sido revogada. Mantenha a área fechada.':!a?'Restaure só a loja isolada. A17 está fora da cópia de 14h. Não se sabe se houve efeito.':!l?'A intenção sobreviveu. Aguarde autorização até para consultar.':!r?'Consulta liberada. Aguarde prova única compatível, sem repetir a cobrança.':!o?'Efeito conciliado. A loja permanece suspensa até a ordem de reabertura.':'Efeito conciliado e reabertura autorizada neste exemplo. O escritor anterior permanece inválido.');
    get('retorno').classList.toggle('warn',!(d&&a&&l&&r&&o));
  }
  all('[data-rec]').forEach(c=>c.onchange=restaurar);restaurar();
  let releituras=0,corrigido=false;
  function docs(){
    html('docEstado',dl([['Aurora',releituras>1?'Uma cópia confirmada por releitura. Um envio.':releituras?'Ainda ausente no destino. Consulte outra vez, sem reenviar.':'Incorporado localmente. Um envio, sem confirmação remota.'],
      ['Horizonte',corrigido?'Critério corrigido. Integridade por comprovar. Preservar retenção e bloquear indexação.':'Retido. A interpretação do marcador precisa ser revista.']]));
  }
  get('relerNuvem').onclick=()=>{releituras++;docs();};get('avaliar').onclick=()=>{corrigido=true;docs();};
  get('novoAcervo').onclick=()=>{releituras=0;corrigido=false;docs();};docs();
})();
