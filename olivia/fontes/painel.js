const DOM = {
  get: id=>document.getElementById(id),
  all: s=>[...document.querySelectorAll(s)],
  esc: x=>String(x).replace(/[&<>"']/g,a=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[a]),
  txt: (id,s)=>{document.getElementById(id).textContent=s;},
  html:(id,s)=>{document.getElementById(id).innerHTML=s;},
  norm:v=>String(v).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase(),
  table:(heads,rows)=>'<div class="scroll" tabindex="0"><table><thead><tr>'+heads.map(s=>'<th scope="col">'+DOM.esc(s)+'</th>').join('')+'</tr></thead><tbody>'+
    rows.map(row=>'<tr>'+row.map(s=>'<td>'+DOM.esc(s)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>',
  dl:p=>'<dl>'+p.map(r=>'<dt>'+DOM.esc(r[0])+'</dt><dd>'+DOM.esc(r[1])+'</dd>').join('')+'</dl>',
  options:p=>p.map(([x,y])=>'<option value="'+DOM.esc(x)+'">'+DOM.esc(y)+'</option>').join('')
};
const UI = (()=>{
  const {get,all,txt,html,esc,table,dl,options}=DOM, m=criarMotor(podeReservar);
  const storageKey='olivia-versao-1-'+DATA.id;
  let ramos=[m.inicial()],ativo=0,indice=0,selecao='',modo=7,timer=0,zoom=1,viz=false,rever=null,escolha=-1;
  let filmeInicio=0,filmeMs=0;
  const extras=[];
  const estado=()=>ramos[ativo], vista=()=>DATA.views[indice];
  const on=(id,fn)=>get(id).addEventListener('click',fn);
  const rolar=id=>get(id).scrollIntoView({block:'nearest'});
  const hora=t=>String((14+Math.floor(t/60))%24).padStart(2,'0')+'h'+String(t%60).padStart(2,'0');
  function pausar(){
    if(timer){clearInterval(timer);timer=0;filmeMs+=performance.now()-filmeInicio;}
    txt('assistir','Assistir');txt('filme','Pausada · '+Math.round(filmeMs/1000)+' s');
  }
  function rodar(op){
    rever=null;
    const antigo=estado();
    ramos[ativo]=m.executar(antigo,op);
    const s=estado();
    if(s.etapa===antigo.etapa||s.pausa||s.etapa===7||s.controle!=='livre')pausar();
    render(true);
  }
  function assistir(){
    if(timer){pausar();return;}
    if(!(modo&1)||estado().controle!=='livre'||estado().etapa>=7||estado().pausa||rever!==null) {
      txt('aviso','O roteiro está retido. Volte ao quadro atual e confira a próxima ação.');return;
    }
    if(matchMedia('(prefers-reduced-motion: reduce)').matches){rodar('avancar');txt('filme','Um quadro por vez · movimento reduzido');return;}
    filmeInicio=performance.now();txt('assistir','Pausar');txt('filme','Em reprodução');
    timer=setInterval(()=>{if(estado().pausa){pausar();return;}rodar('avancar');},Number(get('vel').value));
  }
  function inspecionar(value,move=false){
    const v=vista();
    const e=value.startsWith('e:')?v.edges[Number(value.slice(2))]:null;
    const n=v.nodes.find(n=>'n:'+n.id===value);
    if(!e&&!n)return;
    selecao=value;get('selecionar').value=value;get('curta').value=value;
    const conjunto=new Set(e?[e.a,e.b]:[n.id]);
    if(!e) v.edges.forEach(x=>{if(x.a===n.id||x.b===n.id){conjunto.add(x.a);conjunto.add(x.b);}});
    all('[data-scene="'+indice+'"] [data-node]').forEach(g=>{
      g.classList.toggle('on',n?g.dataset.node===n.id:conjunto.has(g.dataset.node));
      g.classList.toggle('fade',viz&&!conjunto.has(g.dataset.node));
    });
    all('[data-scene="'+indice+'"] [data-edge]').forEach(g=>{
      let x=v.edges[+g.dataset.edge],hit=e?e===x:(x.a===n.id||x.b===n.id);
      g.classList.toggle('on',!!e&&hit);g.classList.toggle('fade',viz&&!hit);
    });
    txt('nomeNo',n?n.id+' · '+n.t:e.a+' → '+e.b+' · '+e.label);
    html('inspector',dl(n?[['Função',n.sub],['Responsável',n.owner],['Prova',n.proof],['Se faltar',n.fail]]:
      [['Enviar',e.send],['Omitir',e.omit],['Permissão',e.auth],['Conferir',e.proof],['Retorno',e.fail]]));
    if(move){pausar();get('modo').value=String(modo|4);modos();rolar('inspecao');}
  }
  function change(i){
    if(i<0||i>=DATA.views.length)return;
    indice=i;const v=vista();
    all('[data-scene]').forEach(a=>{a.hidden=+a.dataset.scene!==i;});
    all('[data-view]').forEach(a=>a.setAttribute('aria-pressed',String(+a.dataset.view===i)));
    txt('tituloMapa',v.q);txt('legenda',v.caption);
    const opts=options(v.nodes.map(n=>['n:'+n.id,n.id+' · '+n.t]).concat(v.edges.map((e,j)=>['e:'+j,e.a+' → '+e.b+' · '+e.label])));
    html('selecionar',opts);html('curta',opts);
    ajustar(1);inspecionar('n:'+v.nodes[0].id);
  }
  function ajustar(n){
    zoom=Math.max(.65,Math.min(2.6,n));
    all('.canvas svg').forEach(el=>{el.style.width=(zoom*100)+'%';el.style.minWidth=zoom<1?'0px':'';});
    txt('ajuste',zoom===1?'Ajustar':Math.round(zoom*100)+'%');
    if(zoom===1){get('canvas').scrollLeft=0;get('canvas').scrollTop=0;}
  }
  function modos(){
    modo=Number(get('modo').value);
    if(!(modo&1))pausar();
    get('assistir').disabled=!(modo&1);
    get('teste').hidden=get('participar').hidden=!(modo&2);
    get('inspecao').hidden=!(modo&4);
    get('dupla').hidden=!(modo&6);
    get('dupla').className=(modo&6)===6?'two':'';
  }
  function render(follow=false){
    const s=estado(),i=rever===null?s.etapa:rever,p=m.passos[i];
    txt('posicao','A17 · 0'+(i+1)+' / 08 · '+(rever===null?'Ramo '+(ativo?'B':'A'):'Revisão'));
    txt('estado',p[1]);txt('passo',p[2]);txt('dono',p[3]+' · '+p[4]);
    html('numeros',[['Envios',s.tentativas],['Consultas',s.consulta],['Recibos',s.recibo]].map(x=>'<div><small>'+x[0]+'</small><b>'+x[1]+'</b></div>').join(''));
    txt('efeito','Reserva '+s.efeito+' · Pix '+(s.credito?'conferido':'relatado'));
    txt('aviso',rever===null?s.aviso:'Quadro anterior. Os contadores mostram os efeitos acumulados.');
    txt('avancar',rever===null?m.acoes[s.etapa]:'Voltar ao quadro atual');
    get('avancar').disabled=rever===null&&(s.controle!=='livre'||s.etapa===7||s.tempo>=s.limite);
    txt('proximo','Próxima ação · '+m.proxima(s)+'   /   Controle '+s.controle+'   /   '+hora(s.tempo)+'   /   Revisão '+s.rev);
    txt('relogio',hora(s.tempo)+' · até '+hora(s.limite)+(s.tempo>=s.limite?' · encerrada':''));
    txt('acesso',s.controle==='revogado'?'Revogada':('Até '+hora(s.acesso)+(s.tempo>=s.acesso?' · encerrada':'')));
    const focused=document.activeElement?.dataset?.frame;
    html('trilha',m.passos.map((k,j)=>'<button data-frame="'+j+'" class="'+(j<s.etapa?'done ':'')+(i===j&&i!==s.etapa?'past':'')+'" '+(j===s.etapa?'aria-current="step"':'')+(j>s.etapa?' disabled':'')+'><b>'+(j+1)+'</b>'+esc(k[0])+'</button>').join(''));
    if(focused!==undefined)all('[data-frame]')[+focused]?.focus({preventScroll:true});
    get('ramo').disabled=ramos.length>1;
    get('trocar').disabled=get('adotar').disabled=ramos.length===1;
    html('comparar',table(['Ramo','Quadro','Envios','Reserva','Próxima ação'],ramos.map((r,j)=>[(j===0?'A':'B')+(j===ativo?' · ativo':''),r.etapa+1,r.tentativas,r.efeito,m.proxima(r)])));
    html('historico',s.log.length?table(['Comando','Quadro','Resultado','Hora'],s.log.map(l=>[l[0],l[1]+1,l[2],hora(l[3])])):'<p class="sub">Nenhuma ação neste ramo.</p>');
    if(follow){
      const n=DATA.id==='O01'?p[5]:vista().follow?.[i];
      if(n)inspecionar('n:'+n);
    }
    extras.forEach(fn=>fn(s,escolha,ativo));
  }
  function ensaiar(i){
    pausar();escolha=i;
    const item=DATA.trial.options[i];
    all('[data-test]').forEach(x=>x.setAttribute('aria-pressed',String(+x.dataset.test===i)));
    txt('veredito',item[1]);get('veredito').classList.toggle('warn',item[2]!=='avancar');
    render();
  }
  function iniciar(){
    on('avancar',()=>{pausar();if(rever!==null){rever=null;render(true);}else rodar('avancar');});
    on('assistir',assistir);on('pausar',pausar);
    on('voltar',()=>{rever=null;render(true);});
    on('reiniciar',()=>{pausar();filmeMs=0;ramos=[m.inicial()];ativo=0;rever=null;escolha=-1;viz=false;
      all('[data-test]').forEach(x=>x.setAttribute('aria-pressed','false'));txt('veredito','Novo ensaio. Escolha uma hipótese.');
      get('veredito').classList.remove('warn');get('viz').setAttribute('aria-pressed','false');txt('filme','Pausada');change(0);render(true);});
    on('viz',()=>{viz=!viz;get('viz').setAttribute('aria-pressed',String(viz));inspecionar(selecao);});
    on('mais',()=>ajustar(zoom+.2));on('menos',()=>ajustar(zoom-.2));
    on('ajuste',()=>ajustar(zoom===1 && get('canvas').clientWidth<800 ? .99 : 1));
    get('mais').setAttribute('aria-label','Mais zoom');get('menos').setAttribute('aria-label','Menos zoom');
    on('ler',()=>{get('texto').open=true;rolar('texto');});
    on('ampliar',()=>{const full=get('superficie').classList.toggle('focus-map');txt('ampliar',full?'Mapa e painel':'Ampliar mapa');});
    on('ramo',()=>{pausar();if(ramos.length===1){ramos.push(m.reproduzir(estado().log.map(o=>o[0])));ativo=1;rever=null;render(true);}});
    on('trocar',()=>{pausar();if(ramos.length===2){ativo=1-ativo;rever=null;render(true);}});
    on('adotar',()=>{pausar();if(ramos.length===2){ativo=1;rever=null;render(true);txt('mem','B é o ramo ativo. A permanece disponível para comparação.');}});
    let memoria='';
    on('salvar',()=>{
      pausar();memoria=JSON.stringify({id:DATA.id,serie:ramos.map(s=>s.log.map(o=>o[0])),ativo,indice,selecao,modo,rever,escolha});
      try{sessionStorage.setItem(storageKey,memoria);txt('mem','Ponto salvo nesta sessão da aba. Reabrir reproduz comandos sem executar efeitos reais.');}
      catch{txt('mem','Armazenamento indisponível. A cópia fica em memória até fechar ou recarregar.');}
    });
    on('abrir',()=>{
      pausar();
      try{
        const x=JSON.parse(memoria||sessionStorage.getItem(storageKey));
        if(!x||x.id!==DATA.id||![1,2].includes(x.serie.length)||!Number.isInteger(x.ativo)||!x.serie[x.ativo]||
          !Number.isInteger(x.indice)||!DATA.views[x.indice]||!Number.isInteger(x.modo)||x.modo<1||x.modo>7||typeof x.selecao!=='string'||
          !Number.isInteger(x.escolha)||x.escolha< -1||x.escolha>=DATA.trial.options.length)throw Error();
        let novos=x.serie.map(m.reproduzir);
        if(x.rever!==null&&(!Number.isInteger(x.rever)||x.rever<0||x.rever>novos[x.ativo].etapa))throw Error();
        ramos=novos;ativo=x.ativo;rever=x.rever;get('modo').value=String(x.modo);modos();change(x.indice);inspecionar(x.selecao);
        escolha=x.escolha;if(escolha>=0)ensaiar(escolha);
        else{all('[data-test]').forEach(x=>x.setAttribute('aria-pressed','false'));txt('veredito','Nenhuma alternativa escolhida.');get('veredito').classList.remove('warn');}
        render();txt('mem','Ponto recuperado. A reprodução continua parada.');
      }catch{txt('mem','Não há ponto compatível nesta aba. O pedido atual permanece preservado.');}
    });
    for(let id of ['curta','selecionar'])get(id).addEventListener('change',e=>inspecionar(e.target.value,id==='curta'));
    get('modo').addEventListener('change',modos);get('vel').addEventListener('change',pausar);
    document.addEventListener('click',e=>{
      const t=e.target.closest('[data-op],[data-frame],[data-node],[data-edge],[data-test],[data-view]');
      if(!t||t.disabled)return;
      const z=t.dataset;
      pausar();
      if(z.op)rodar(z.op);
      if(z.view!==undefined)change(+z.view);
      if(z.test!==undefined)ensaiar(+z.test);
      if(z.frame!==undefined&&+z.frame<=estado().etapa){rever=estado().etapa===+z.frame?null:+z.frame;render(true);}
      if(z.node)inspecionar('n:'+z.node,true);
      if(z.edge!==undefined)inspecionar('e:'+z.edge,true);
    });
    document.addEventListener('keydown',e=>{
      if(e.key==='Escape')pausar();
      if((e.key==='Enter'||e.key===' ')&&e.target.matches('g[role="button"]')){e.preventDefault();e.target.dispatchEvent(new MouseEvent('click',{bubbles:true}));}
      else if(e.key===' '&&e.target===document.body){e.preventDefault();assistir();}
    });
    document.addEventListener('visibilitychange',()=>{if(document.hidden)pausar();});
    change(0);modos();render(true);
  }
  return {iniciar,estado,vista,m,rodar,change,render,inspecionar,pausar,ensaiar,aoMudar:fn=>extras.push(fn)};
})();
