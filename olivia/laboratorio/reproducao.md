# Reproduzir sem alterar a edição

[Laboratório](README.md) · [Arquivos-fonte](../fontes/README.md) · [Paridade](../verificacao/paridade.md) · [Recuperação](../docs/recovery.md)

## Apenas ler

Extraia a pasta `olivia` em diretório novo. Abra `README.md`. Para uma apresentação isolada, basta seu HTML. O PDF e as tabelas em Markdown continuam legíveis sem scripts. Se a política do navegador bloquear a simulação, use a leitura estática sem alterar a política. A retenção de um ponto na aba depende da disponibilidade do armazenamento da sessão.

## 1 · Conferir o transporte

Use uma cópia obtida de uma origem conhecida. Compare primeiro o identificador do manifesto com o de uma referência confiável. Um manifesto trocado junto dos dados não comprova a autoria. Na pasta `olivia`, leia o [verificador](../verificar.py) e rode o comando com um interpretador de confiança.

~~~sh
python -I -B -X utf8 verificar.py
~~~

O verificador usa apenas a biblioteca padrão. Ele confere o inventário, o tamanho e o SHA-256 de cada item listado, inclusive os scripts. Quando o ambiente oferecer o nome `python3`, aplique esse nome aos comandos. Uma divergência interrompe a conferência. Compare com a origem antes de substituir arquivos.

## 2 · Preparar o ambiente de reprodução

A execução registrada usou Windows, Python 3.12.16, Node.js v22.23.2, ReportLab 4.4.10, pypdf 6.21.4 e as fontes Vera e VeraBd fornecidas com o ReportLab. O Node usa módulos nativos. O pacote de leitura não inclui esses executáveis nem as bibliotecas. Para reprodução totalmente offline, tenha as dependências e suas versões em mídia local previamente verificada. Não se instala nada automaticamente.

Reveja os scripts a executar, os interpretadores selecionados e as dependências. Mantenha os testes em uma cópia privada sem permissões sobre sistemas de produção, sem segredos e com diretório temporário gravável. Não use Python otimizado, pois os ensaios exigem as verificações ativas.

~~~sh
python -V
node --version
python -B -X utf8 -c "import reportlab,pypdf; print(reportlab.Version,pypdf.__version__)"
~~~

## 3 · Reproduzir o conjunto local

~~~sh
python -B -X utf8 laboratorio/rodar.py
~~~

O relatório JSON sai no terminal. Para guardar uma comparação, escolha um destino novo fora da edição. A referência desta execução está em [resultados.json](../verificacao/resultados.json). Espere 32 casos, doze contratos, 48 saídas reproduzidas, quatro saídas isoladas e uma correção com 141 respostas conformes. A versão que sempre bloqueia deve ser reprovada. Não compare o tempo byte a byte.

O programa verifica as saídas existentes, cria candidatas em diretórios temporários e chama subprocessos locais. Não precisa de rede. Nenhuma operação acessa a loja real ou o banco de dados da instalação. O registro de interface do navegador é outra etapa. A execução em terminal não o recria.

## 4 · Gerar uma edição separada

~~~sh
python -B -X utf8 fontes/gerar.py ../saida-olivia
python -B -X utf8 fontes/gerar.py ../saida-apresentacao --somente O01
node laboratorio/contratos.cjs ../saida-olivia 3
python -B -X utf8 laboratorio/reconstruir.py ../saida-olivia
~~~

Os destinos precisam ser novos. A montagem integral gera doze pastas com quatro arquivos cada. A opção `--somente` também aceita O02 ou os códigos X01 a X10. A opção `--fase`, de 0 a 3, permite estudar o acréscimo de painéis usando o código atual. Ela não recompõe os bytes históricos anteriores às correções. Os hashes históricos permaneceram em [etapas.json](../verificacao/etapas.json).

## 5 · Repetir a interação

1. Abra a apresentação sozinha. Avance duas vezes, assuma o controle e tente avançar. Deve continuar com um envio e sem recibo.
2. Devolva o controle e permita consulta. Em **Simular uma falha ou mudar uma condição**, escolha **Mesmo item, outro pedido**. A dúvida permanece. Selecione **Uma compatível** e confira a mudança.
3. Na engenharia, localize T11, abra a etapa de implantação P10 e volte ao mapa. Confira as combinações 73, 72 e 8.
4. Nos dez experimentos, leia cada uma das três respostas e compare com as tabelas do [Atlas](../atlas/resultados.md). Em uma nova avaliação, separe os resultados do navegador e do leitor humano.
5. Se der errado, guarde versão, código, entrada, primeiro desvio e evidência sem dados particulares. Preserve a referência e corrija uma cópia.

## 6 · Depois de trocar de computador

Compare os hashes antes de executar. Se mudarem o sistema, os pacotes ou as fontes, registre as versões e diferencie uma alteração de renderização de uma alteração de significado. Restaure o material em isolamento, aplique as permissões atuais e repita os casos críticos antes de aceitar o ambiente. A reabertura da operação é uma decisão separada.
