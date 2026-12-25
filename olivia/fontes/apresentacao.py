"""Lista positiva da apresentação. Todos os exemplos são fictícios."""
from grafico import mk,node,edge,band,note

def percurso():
    v=mk('Do pedido à entrega','Posso confirmar este pedido?',
         'Siga as setas até a primeira prova ausente. A linha tracejada identifica uma interrupção ou uma volta.')
    band(v,16,14,1128,221,'01    O QUE A CLIENTE PEDIU','blue')
    band(v,16,257,1128,269,'02    O QUE A EQUIPE CONSEGUE DEMONSTRAR','jade')
    node(v,146,121,'01','Pedido A17','2 brancas para sábado','Atendimento','Quantidade, cor solicitada e dia pretendido estão na mensagem.','Confirmar qual sábado. Manter o relato do Pix separado do crédito.','blue',211,108,0)
    node(v,435,121,'02','Cadastro','Há duas aves na ficha','Equipe da loja','A ficha identifica as duas unidades. A cor e o saldo para o dia ainda faltam.','Pedir à equipe a variante e a disponibilidade das unidades.','amber',209,108,5)
    node(v,725,121,'03','Cor e data','O saldo vale para o dia?','Estoque','A equipe confere duas aves brancas livres para o sábado escolhido.','Uma foto genérica ou outro sábado exige nova conferência.','amber',218,108,2)
    node(v,1013,121,'04','Reserva','Enviar uma única vez','Estoque','A intenção inclui pedido, data, variante e quantidade. A resposta pode se perder.','Pausar com efeito incerto e manter a vaga ocupada até a conciliação.','jade',211,108,3)
    node(v,1013,379,'05','Resposta perdida','Pausar antes de consultar','Responsável da loja','O controle libera a leitura. O estoque mostra uma única reserva compatível e a equipe relê o recibo.','Com zero, duas ou outra reserva, manter o caso aberto. Jamais reenviar por silêncio.','amber',211,108,4)
    node(v,725,379,'06','Pix','O crédito chegou?','Financeiro','A referência bancária confere com o pedido e o valor esperado.','O relato ou um comprovante genérico exige conferência.','blue',218,108,1)
    node(v,435,379,'07','Preparo','Liberação da loja','Expedição','A loja autoriza preparar após conciliar a reserva e verificar o crédito.','Se a autorização mudou, manter os efeitos anteriores e aguardar.','jade',209,108,6)
    node(v,146,379,'08','Entrega','Recebimento confirmado','Atendimento','O registro de recebimento pertence ao pedido correto.','Guardar o pedido em aberto até obter a confirmação própria.','jade',211,108,8)
    edge(v,'01','02','ler','Pedido e quantidade','Telefone e endereço','Consultar cadastro',at=(291,121))
    edge(v,'02','03','conferir','Variante e data','Mensagem inteira','Ver ficha da unidade',at=(578,121))
    edge(v,'03','04','pedir','Unidades, dia e pedido','Informação financeira','Solicitar uma reserva',at=(869,121))
    edge(v,'04','05','sem resposta','Chave da tentativa','Dados da cliente','Pausar. Consultar só após liberação',key='amber',at=(1013,245),dash=True)
    edge(v,'05','06','reler','Referência do pedido e valor','Dados do estoque','Conferir crédito',at=(869,379))
    edge(v,'06','07','liberar','Baixa conferida e pedido','Extrato completo','Autorizar preparo',at=(578,379))
    edge(v,'07','08','entregar','Pedido e recibo de entrega','Dados bancários','Confirmar recebimento',at=(291,379))
    note(v,157,207,'Entrada fictícia','blue',214)
    note(v,580,207,'Cadastro não prova disponibilidade','amber',445)
    note(v,582,485,'Reserva, pagamento e entrega precisam de confirmações próprias.','jade',840)
    return v

def ficha():
    return dict(id='O01',slug='apresentacao',kind='Apresentação',title='Posso confirmar este pedido?',
        short='Do pedido à entrega',
        intro='“Quero duas galinhas brancas para sábado. Já fiz o Pix.”',
        purpose='O que a loja já sabe, o que ainda precisa conferir e quando pode prometer a entrega.',
        task='Acompanhe A17. Compare uma foto genérica com a ficha das duas unidades. Depois, recupere uma resposta perdida.',
        risk='Prometer duas aves porque aparecem no cadastro ou aceitar um pagamento só pela mensagem.',
        finding='Ao mudar apenas o sábado, a prova de saldo deixa de servir. Se o envio já ocorreu, a equipe precisa localizar a reserva anterior.',
        action='Confira a cor e o saldo do dia. Depois de um envio sem resposta, retome pela leitura autorizada do estoque.',
        source='Loja fictícia · demonstração local',views=[percurso()],
        trial=dict(label='Qual prova serve?',tip='A cliente enviou uma foto. Ela identifica as unidades do pedido?',options=[
        ['Usar a foto genérica','A imagem mostra uma ave branca. Falta ligar a cor às duas unidades e ao sábado escolhido.','esperar'],
        ['Consultar a ficha do dia','A ficha confirma as duas aves brancas e o saldo para o dia. A equipe pode solicitar a reserva uma vez.','avancar'],
        ['Mudar o sábado','A cor permanece conhecida. O saldo precisa de uma nova leitura para a data escolhida.','esperar']]))
