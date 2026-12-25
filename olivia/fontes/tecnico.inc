<details class="block" id="construir"><summary>Do zero à recuperação · 15 etapas e inventário técnico</summary><div class="content">
<p class="callout">Plano de implantação. As etapas abaixo orientam decisões futuras. Nenhum serviço é instalado por esta simulação.</p>
<div class="tools prompt"><label for="etapaP">Etapa</label><select id="etapaP"></select><button id="anteriorP">Anterior</button><button id="seguinteP">Seguinte</button></div>
<div id="trilhaP" aria-live="polite"></div>
<details><summary>O que já existia nas 13 funções</summary><p class="sub">Inventário documental de 25 de dezembro de 2026. Presença de arquivos não prova operação em equipamento.</p><div id="existente"></div></details>
<details><summary>Relacionar as sete vistas às contraprovas</summary><div id="cruzar"></div></details>
<button id="retomarMapa">Voltar ao mapa sem reiniciar</button></div></details>
<details class="block" id="indice"><summary>Pesquisar a arquitetura e as provas</summary><div class="content">
<p>Busque uma função, etapa, autoridade ou ensaio. Os filtros se aplicam apenas ao catálogo técnico desta edição.</p>
<div class="scan prompt"><label>Termo<input id="consulta" type="search" placeholder="Ex. escritor, reserva, A07"></label><label>Origem<select id="origem"></select></label><label>Revisão<select id="versao"><option value="">Todas</option><option>r6</option><option>1.2.1</option></select></label></div>
<div class="scan"><label>Dependência<input type="search" id="dep" placeholder="Ex. estoque"></label><label>Prova ou retorno<input type="search" id="prov" placeholder="Ex. crédito"></label><button id="limpar">Limpar filtros</button></div>
<p id="qtd" class="sub" role="status"></p><div id="busca"></div></div></details>
<details class="block" id="incidentes"><summary>Atlas · 15 contextos, 113 eventos e 256 combinações</summary><div class="content">
<div class="two"><section><h3>Confirme uma causa por vez</h3><p class="sub">O conjunto original compara a primeira pausa. Aqui cada confirmação retira somente a causa indicada e recalcula o restante.</p>
<div class="tools prompt"><label for="mask">Combinação de 0 a 255</label><input type="number" min="0" max="255" value="255" id="mask"></div>
<div id="bits" class="chips"></div><div class="tools"><button id="resolver" class="primary">Tratar a primeira causa</button><button id="repor">Repor as oito</button></div>
<div id="pausas" class="result" aria-live="polite"></div></section><section><h3>Casos por atividade</h3><p class="sub">Os 30 eventos comuns se somam aos específicos de cada contexto. A lista inclui ações alternativas e situações sem pausa obrigatória.</p>
<div class="tools prompt"><select id="area" aria-label="Contexto do evento"></select></div><div id="eventos"></div></section></div></div></details>
<details class="block" id="laboratorio"><summary>Operação contínua, autoridade e recuperação</summary><div class="content">
<div class="two"><section><h3>Quem pode fazer o quê?</h3><div class="tools prompt"><select id="pessoa" aria-label="Perspectiva"></select></div><div id="papel"></div></section>
<section><h3>Perda da sede e da rede</h3><p class="sub">Cópia às 14h00. Pedido às 14h05. Perda às 14h06. A restauração acontece em área isolada.</p><div class="chips prompt" id="recChecks"></div><div class="result" id="retorno" aria-live="polite"></div></section></div>
<div class="sep"></div><div class="two"><section><h3>O que continua sem contato?</h3><div class="tools prompt"><select id="missao" aria-label="Tipo de missão"></select></div><div id="vigencia" class="inset"></div></section>
<section><h3>Dois documentos, dois resultados</h3><p class="sub">As fichas existem. Um arquivo ficou retido e o outro aguarda a releitura da cópia remota. O marcador de versão sozinho não decide a integridade do conteúdo.</p>
<div class="tools"><button id="relerNuvem">Consultar cópia</button><button id="avaliar">Rever o critério</button><button id="novoAcervo">Reiniciar caso</button></div><div id="docEstado" class="inset" aria-live="polite"></div></section></div>
</div></details>
